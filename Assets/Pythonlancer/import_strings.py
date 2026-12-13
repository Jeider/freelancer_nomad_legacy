"""Import Pythonlancer NAME and INFOCARD dumps by global IDS. Preview unless --apply."""
import argparse
import ctypes
from collections import Counter, defaultdict
from pathlib import Path
import os
import re
import subprocess
import sys
import tempfile

from tools import win_resources as win


GAME = Path(__file__).resolve().parents[2]


def read_dump(path):
    text = path.read_text(encoding='utf-8-sig')
    if not text.strip():
        return
    # A value can occupy several lines. Only an ID followed by its type starts a record.
    headers = list(re.finditer(r'(?m)^([0-9]+)\n([A-Z][A-Z_0-9]*)\n', text))
    if not headers or headers[0].start() != 0:
        raise ValueError(f'{path}: expected an ID and a resource type')
    for index, header in enumerate(headers):
        number = int(header[1])
        kind = header[2]
        if kind not in ('NAME', 'INFOCARD'):
            raise ValueError(f'{path}: unknown type {kind} for {number}')
        end = headers[index + 1].start() if index + 1 < len(headers) else len(text)
        value = text[header.end():end].removesuffix('\n')
        if '\0' in value or re.search(r'(?m)^(NAME|INFOCARD)$', value):
            raise ValueError(f'{path}: malformed record at {number}')
        yield number, kind, value.replace(r'\n', '\n')


def section(path, name):
    # Keep duplicate DLL keys in their original order.
    raw = path.read_bytes()
    try:
        text = raw.decode('utf-8-sig')
    except UnicodeDecodeError:
        text = raw.decode('mbcs')
    active = False
    for line in text.splitlines():
        line = line.partition(';')[0].strip()
        if line.startswith('['):
            active = line.lower() == f'[{name}]'
        elif active and '=' in line:
            key, value = line.split('=', 1)
            yield key.strip().lower(), value.strip()


def game_file(game, name, suffix):
    path = (game / 'bin' / name).resolve()
    if not path.is_relative_to(game) or path.suffix.lower() != suffix or not path.is_file():
        raise ValueError(f'Invalid resource path: {path}')
    return path


def resource_map(game, language):
    config = game / 'bin/nomad_legacy_engine.ini'
    options = dict(section(config, 'language.' + language))
    ini = game_file(game, options['freelancer_ini'], '.ini')
    # WinMain registers module zero before the [Resources] list.
    files = [options['resources']]
    files.extend(value for key, value in section(ini, 'resources') if key == 'dll')
    return [game_file(game, name, '.dll') for name in files]


def read_jobs(game, language, names):
    folder = game / 'Assets/Pythonlancer/results' / language
    paths = []
    if names:
        for name in names:
            path = Path(name)
            if not path.suffix:
                path = Path('strings_' + name.removeprefix('strings_') + '.ini')
            if path.parent == Path('.'):
                path = folder / path
            paths.append(path)
    else:
        paths = sorted(folder.glob('strings_*.ini'))
    if not paths:
        raise ValueError(f'No dumps in {folder}')

    modules = resource_map(game, language)
    jobs = defaultdict(dict)
    sources = {}
    for path in paths:
        if path.suffix.lower() != '.ini' or 'settings' in path.name.lower() or path.is_symlink():
            raise ValueError(f'Expected an INI dump: {path}')
        if path.parent.name.lower() in ('ru', 'en') and path.parent.name.lower() != language:
            raise ValueError(f'{path}: wrong language for {language}')
        for number, kind, value in read_dump(path):
            if number in sources:
                raise ValueError(f'Duplicate ID {number} in {sources[number]} and {path}')
            sources[number] = path
            index = number >> 16
            if index >= len(modules):
                raise ValueError(f'{path}: ID {number} refers to missing module {index}')
            jobs[modules[index]][number] = (kind, value)
    return jobs


def card_data(value):
    # FL_DEV cards in the game have a BOM, two trailing spaces and one padding byte.
    return b'\xff\xfe' + value.encode('utf-16-le') + b' \0 \0\0'


def changes_for(before, entries):
    blocks = {}
    changes = {}
    changed = set()
    variants = defaultdict(list)
    for kind, name, lang in before:
        variants[kind, name].append(lang)
    for number, (kind, value) in entries.items():
        local = number & 0xffff
        if kind == 'NAME':
            block = local // 16 + 1
            slot = local % 16
            for lang in variants[6, block] or [1033]:
                key = (6, block, lang)
                if key not in blocks:
                    blocks[key] = win.decode_block(before.get(key, bytes(32)))
                if blocks[key][slot] != value:
                    blocks[key][slot] = value
                    changed.add(number)
        else:
            data = card_data(value) if value else None
            for lang in variants[23, local] or [1033]:
                key = (23, local, lang)
                if before.get(key) != data:
                    changes[key] = data
                    changed.add(number)
    for key, values in blocks.items():
        original = before.get(key, bytes(32))
        if values != win.decode_block(original):
            changes[key] = win.encode_block(values)
    return changes, len(changed)


def update_copy(path, changes):
    handle = win.check(win.begin(str(path), False))
    try:
        for (kind, name, lang), data in changes.items():
            buffer = ctypes.create_string_buffer(data) if data else None
            win.check(win.update(handle, kind, name, lang, buffer, len(data) if data else 0))
    except BaseException:
        win.end(handle, True)
        raise
    win.check(win.end(handle, False))


def verify(path, expected, entries):
    if win.resources(path) != expected:
        raise ValueError(f'{path}: unexpected resource change')
    # Use the same language lookup, 16-slot blocks and low word as GetIdsStringW.
    module = win.check(win.load(str(path), None, 2))
    try:
        for number, (kind, value) in entries.items():
            local = number & 0xffff
            if kind == 'NAME':
                resource = win.find(module, 6, (local >> 4) + 1, 0)
            else:
                resource = win.find(module, 23, local, 0)
            if not resource:
                if value:
                    raise ValueError(f'{path}: missing {kind} {number}')
                continue
            handle = win.check(win.load_res(module, resource))
            data = ctypes.string_at(win.check(win.lock(handle)), win.size(module, resource))
            if kind == 'NAME':
                actual = win.decode_block(data)[local & 15]
            else:
                if not data.startswith(b'\xff\xfe') or not data.endswith(b' \0 \0\0'):
                    raise ValueError(f'{path}: invalid INFOCARD {number}')
                actual = data[2:-5].decode('utf-16-le')
            if actual != value:
                raise ValueError(f'{path}: value mismatch for {number}')
    finally:
        win.check(win.free(module))


def prepare(path, original, entries, temp):
    temp.write_bytes(original)
    before = win.resources(temp)
    changes, count = changes_for(before, entries)
    if changes:
        update_copy(temp, changes)
        for key, data in changes.items():
            if data is None:
                del before[key]
            else:
                before[key] = data
    verify(temp, before, entries)
    types = Counter(kind for kind, value in entries.values())
    print(f'{path}  NAME {types["NAME"]}  INFOCARD {types["INFOCARD"]}  changed {count}')
    return temp.read_bytes() if changes else original


def replace_file(path, old, new):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as file:
        temp = Path(file.name)
    try:
        temp.write_bytes(new)
        if path.read_bytes() != old:
            raise RuntimeError(f'{path} changed during import')
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def install(updates):
    processes = subprocess.check_output(['tasklist', '/FO', 'CSV', '/NH']).lower()
    for name in (b'freelancer.exe', b'flserver.exe', b'freelancer_window.exe'):
        if b'"' + name + b'"' in processes:
            raise RuntimeError('Close Freelancer and FLServer before applying resources')
    written = []
    try:
        for path, (old, new) in updates.items():
            replace_file(path, old, new)
            written.append(path)
        for path, (old, new) in updates.items():
            if path.read_bytes() != new:
                raise RuntimeError(f'Installed file mismatch: {path}')
    except BaseException as error:
        failed = []
        for path in reversed(written):
            old, new = updates[path]
            try:
                replace_file(path, new, old)
            except (OSError, RuntimeError) as problem:
                failed.append(str(problem))
        if failed:
            raise RuntimeError(f'{error}. Rollback failed: {failed}') from error
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('language', choices=['ru', 'en', 'both'])
    parser.add_argument('dumps', nargs='*', help='script, strings_script.ini, or full INI paths')
    parser.add_argument('--all', action='store_true', help='all strings_*.ini in the selected results folder')
    parser.add_argument('--apply', action='store_true', help='replace changed DLLs after verifying all copies')
    parser.add_argument('--game', type=Path, default=GAME)
    args = parser.parse_intermixed_args()
    if (args.dumps and args.all) or (not args.dumps and not args.all):
        parser.error('specify one or more dumps or --all')
    game = args.game.resolve()
    jobs = {}
    for language in (['ru', 'en'] if args.language == 'both' else [args.language]):
        for path, entries in read_jobs(game, language, args.dumps).items():
            if path in jobs:
                parser.error(f'Both languages target the same DLL: {path}')
            jobs[path] = entries

    updates = {}
    with tempfile.TemporaryDirectory(prefix='fl_ids_') as folder:
        for index, (path, entries) in enumerate(jobs.items()):
            old = path.read_bytes()
            new = prepare(path, old, entries, Path(folder) / f'{index}.dll')
            if new != old:
                updates[path] = (old, new)
    print(f'Verified {sum(len(entries) for entries in jobs.values())} IDs, {len(updates)} changed DLLs')
    if not args.apply:
        print('Preview only. Use --apply to import.')
    elif updates:
        install(updates)
        print('Installed and verified.')
    else:
        print('Already up to date.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, RuntimeError, ValueError, KeyError) as error:
        sys.exit(f'Import failed: {error}')
