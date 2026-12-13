"""Verify imports and rollback using disposable copies. Never update the game."""
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import import_strings as ids


def test_dumps(tmp_path):
    sample = tmp_path / 'sample.ini'
    sample.write_text('150002\nNAME\nOne\\nTwo\nThree\n150001\nNAME\n Four \n',
                      encoding='utf-8-sig')
    assert list(ids.read_dump(sample)) == [
        (150002, 'NAME', 'One\nTwo\nThree'), (150001, 'NAME', ' Four ')]
    for bad in ['bad\nNAME\ntext', '150002\nUNKNOWN\nbad', '150001\nNAME\nA\nwrong\nNAME\nB']:
        sample.write_text(bad, encoding='utf-8')
        try:
            list(ids.read_dump(sample))
        except ValueError:
            continue
        raise AssertionError('Malformed dump accepted')


def test_install(tmp_path):
    game = ids.GAME.resolve()
    updates = {}
    entries = {}
    for language in ['ru', 'en']:
        jobs = ids.read_jobs(game, language, [])
        for path, records in jobs.items():
            original = path.read_bytes()
            target = tmp_path / f'{language}_{path.name}'
            target.write_bytes(original)
            new = ids.prepare(path, original, records, tmp_path / 'staging.dll')
            assert path.read_bytes() == original
            entries[target] = records
            if new != original:
                updates[target] = (original, new)
    assert entries

    # All writes below are confined to individually created test files.
    assert all(path.parent == tmp_path for path in updates)
    with patch.object(ids.subprocess, 'check_output', return_value=b''):
        ids.install(updates)
    for path, records in entries.items():
        data = ids.win.resources(path)
        assert ids.changes_for(data, records) == ({}, 0), path
        ids.verify(path, data, records)

    first = tmp_path / 'first.dll'
    second = tmp_path / 'second.dll'
    first.write_bytes(b'old')
    second.write_bytes(b'concurrent edit')
    with patch.object(ids.subprocess, 'check_output', return_value=b''):
        try:
            ids.install({first: (b'old', b'new'), second: (b'old', b'new')})
        except RuntimeError as error:
            assert 'changed during import' in str(error)
        else:
            raise AssertionError('Concurrent edit was ignored')
    assert first.read_bytes() == b'old' and second.read_bytes() == b'concurrent edit'
    print('PASS: all IDs verified after installation on copies, repeat import unchanged, rollback verified')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory(prefix='fl_ids_test_') as directory:
        test_dumps(Path(directory))
        test_install(Path(directory))
