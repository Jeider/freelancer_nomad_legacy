"""Freeport bar contacts. The encounter owns the actor, the RPG group owns the conversation."""
import datetime
from pathlib import Path
import re

from files.rpg_runtime import dialog_ini
from managers.courier_owners import asset_path
from managers.parking_commandants import GENERIC_HEADS, one, parse, session
from managers.rpg_audio import RpgAudioManager
from managers.rpg_scene import RpgSceneManager
from story.rpg.script import RpgScript


CONTACT = r"""[RpgContact]
nickname = broker_{base}
enabled = true
base = {base}
rtc = RPG\broker\{base}.ini
"""

ENCOUNTER = r"""[CharacterEncounter]
Location = {base}, Bar
choices = true
icon = rumor
dialog = RPG\broker\{base}_dialog.ini

[Reserve]
spot = {spot}

[Char]
npc = broker_{base}
actor = freeport_broker
spot = {spot}
fidget = scripts\extras\fidget_stand_male_01.thn

[NPC]
nickname = broker_{base}
body = {body}
head = {head}
lefthand = benchmark_male_hand_left
righthand = benchmark_male_hand_right
affiliation = {faction}
voice = rvp101
individual_name = 239639
"""


def freeports(universe):
    from universe.content.main_objects import Freeport

    bases = []
    for system in universe.universe_root.get_all_systems():
        if not system.have_dynamic_content():
            continue
        for obj in system.get_dockable_objects():
            if isinstance(obj, Freeport) and obj.IS_BASE and not obj.LOCKED_DOCK:
                bases.append(obj.get_base_nickname().lower())
    return sorted(bases)


def plan(project, folder, bases, script):
    def read(path):
        return asset_path(project, folder, path).read_bytes()

    definitions = {}
    for kind, row in parse(read('UNIVERSE/universe.ini')):
        if kind == 'base':
            definitions[one(row, 'nickname').lower()] = one(row, 'file')

    reserved = {base: set() for base in bases}
    factions = {}
    base = ''
    for kind, row in parse(read('MISSIONS/mbases.ini')):
        if kind == 'mbase':
            base = one(row, 'nickname').lower()
            factions[base] = one(row, 'local_faction')
        if base in reserved and kind == 'mroom' and one(row, 'nickname').lower() == 'bar':
            for fixture in row.get('fixture', []):
                reserved[base].add(fixture.split(',')[1].strip().lower())

    for catalog in ('contacts', 'parking_contacts', 'courier_contacts'):
        for kind, row in parse(read(f'RPG/{catalog}.ini')):
            base = one(row, 'base').lower()
            if kind != 'rpgcontact' or base not in reserved or one(row, 'enabled').lower() not in ('true', '1'):
                continue
            for section, contact in parse(read(one(row, 'rtc'))):
                if section == 'reserve':
                    reserved[base].update(spot.lower() for spot in contact.get('spot', []))

    parts = {one(row, 'nickname').lower() for kind, row in parse(read('CHARACTERS/bodyparts.ini'))}
    contacts = []
    files = {}
    for index, base in enumerate(bases):
        bar = next(row for kind, row in parse(read(definitions[base]))
                   if kind == 'room' and one(row, 'nickname').lower() == 'bar')
        layout = b'\n'.join(read(path) for kind, row in parse(read(one(bar, 'file')))
                            if kind == 'room_info' for path in row.get('set_script', []))
        # A standing conversation requires both cameras and Trent's position.
        candidates = sorted(set(re.findall(rb'Zg/NPC/m[A-Za-z0-9_/]+/A/Stand', layout)))
        for candidate in candidates:
            spot = candidate.decode()
            prefix = candidate.replace(b'Zg/', b'Zs/', 1).removesuffix(b'/A/Stand')
            if spot.lower() in reserved[base]:
                continue
            if all(prefix + part in layout for part in (b'/P/Stand', b'/PCU/Camera', b'/ACU/Camera')):
                break
        else:
            raise ValueError('No free broker conversation position at ' + base)

        head = GENERIC_HEADS[index % len(GENERIC_HEADS)]
        body = 'pi_pirate' + str(1 + index % 4) + '_body'
        if head not in parts or body not in parts or not factions[base]:
            raise ValueError('Incomplete broker appearance or faction at ' + base)
        contacts.append(CONTACT.format(base=base))
        encounter = ENCOUNTER.format(base=base, head=head, body=body, spot=spot, faction=factions[base])
        files[f'RPG/broker/{base}.ini'] = encounter.encode('utf-8')
        dialog = dialog_ini(script).replace('nickname = ' + script.name + '\n',
                                            f'nickname = broker_{base}_dialog\nbroker_base = {base}\nsession_group = {script.name}\n', 1)
        files[f'RPG/broker/{base}_dialog.ini'] = dialog.encode('utf-8')

    files['RPG/broker_contacts.ini'] = '\n'.join(contacts).encode('utf-8')
    files[f'SCRIPTS/RPG/{script.name}/conversation.thn'] = session(script)
    return files


def generate(project, folder, bases, dry_run=False):
    script = RpgScript.load(project / 'story/rpg/rm0300.json')
    languages = ('ru', 'en')
    audio = RpgAudioManager(project, script, folder.get_root())
    scenes = RpgSceneManager(project, script, folder.get_root())
    register = not folder.build_to_folder or folder.rpg_bin_path('freelancer.ini').is_file()
    recordings, configs, _ = audio.plan(languages, register_sounds=register)
    scene_files, catalogs = scenes.plan(languages, recordings)
    contacts = plan(project, folder, bases, script)
    if not dry_run:
        backup = project / 'results/trade_brokers/backups' / datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        folder.sync_rpg_audio(script.name, recordings, configs, backup / 'audio')
        folder.sync_rpg_scenes(script.name, scene_files, backup / 'scenes')
        folder.sync_trade_brokers(contacts, backup / 'contacts')
    return contacts, catalogs


def sync_from_universe(universe, folder):
    project = Path(__file__).resolve().parents[1]
    generate(project, folder, freeports(universe))


def configured_freeports(folder):
    rules = folder.get_root() / 'DATA_EXTRA/TRADE/career.ini'
    sections = [row for kind, row in parse(rules.read_bytes()) if kind == 'freeport']
    if len(sections) != 1:
        raise ValueError('Expected one [Freeport] section in ' + str(rules))
    bases = sorted(name.lower() for name in sections[0].get('base', []))
    if not bases or len(set(bases)) != len(bases):
        raise ValueError('Missing or duplicate Freeport base in ' + str(rules))
    if any(not re.fullmatch(r'[a-z0-9_]+_base', name) for name in bases):
        raise ValueError('Invalid Freeport nickname in ' + str(rules))
    return bases


if __name__ == '__main__':
    from tools.data_folder import DataFolder

    project = Path(__file__).resolve().parents[1]
    folder = DataFolder(root=project.parent.parent)
    bases = configured_freeports(folder)
    generate(project, folder, bases)
    print('Trade brokers installed:', ', '.join(bases))
