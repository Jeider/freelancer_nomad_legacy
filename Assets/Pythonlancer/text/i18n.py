import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

from text.infocards import InfocardBuilder, INFO_SHIP_TABLE, INFO_SHIP_KEYS, INFO_SHIP_VALUES
from text.translate import Lang_EN
from universe.content.main_objects import NamedObject, JumpableObject, DockableObject


LOCALIZATION = Path(__file__).parent / 'localization'
FORMATS = re.compile(r'%(?:[!sFd]\d+|ls|[dus]|%)')


def load_language(language, section):
    path = LOCALIZATION / language / f'{section}.json'
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except FileNotFoundError:
        if language in ('ru', 'en'):
            raise
        return {}


def object_key(item):
    if isinstance(item, DockableObject):
        return item.get_base_nickname()
    return f'{item.get_inspace_nickname()}.{item.get_full_alias()}'


def story_keys(core):
    keys = {}
    used = set()
    for row in core.ids.story.ids:
        key = row.key
        # Some mission objects register once for the points and again for the definitions.
        if key in used:
            key = f'{key}.definition'
        if not key or key in used:
            raise ValueError(f'Invalid mission key {key} for IDS {row.id}')
        used.add(key)
        keys[row] = key

    for row in core.ids.story_save.ids:
        keys[row] = row.key or f'start.{row.id}'

    for index, item in core.story.history_manager.histories.items():
        keys[item.name] = index

    for mission in core.script.get_missions():
        for line in mission.get_space_lines():
            keys[line.ids_sub] = mission.SPACE_CLASS.get_name_for_line(line)

    return keys


class ShipLanguage:
    def __init__(self, labels):
        self.TRANSLATIONS = labels


class ContentTexts:
    def __init__(self, core, language):
        self.core = core
        self.language = language
        self.text = load_language(language, 'content')
        self.values = {}

    def add_ships(self):
        labels = self.text.get('ship_labels', {})
        for key, value in Lang_EN.TRANSLATIONS.items():
            if not labels.get(key):
                self.core.ids.missing_translations.append(f'{self.language} | ship_labels | {key} | en')
                labels[key] = value
        labels = ShipLanguage(labels)
        for ship in self.core.shiparch_v2.ships:
            text = self.text.get('ships', {}).get(ship.get_archetype(), {})
            stats = ship.get_infocard_values()
            self.values[ship.ids_name] = text.get('name')
            self.values[ship.ids_info] = InfocardBuilder.build_infocard(INFO_SHIP_TABLE, stats, labels)
            if text.get('title') and text.get('description'):
                self.values[ship.ids_info1] = InfocardBuilder.build_equip_infocard(
                    escape(text['title']), [escape(text['description'])]
                )
            self.values[ship.ids_info2] = InfocardBuilder.build_infocard(INFO_SHIP_KEYS, {}, labels)
            self.values[ship.ids_info3] = InfocardBuilder.build_infocard(INFO_SHIP_VALUES, stats, labels)

        for ship in self.core.shiparch_v2.capitals:
            text = self.text.get('capitals', {}).get(ship.__class__.__name__, {})
            self.values[ship.ids_name] = text.get('name')
            self.values[ship.ids_info] = text.get('description')

    def add_commodities(self):
        store = self.core.store
        transports = self.text.get('transports', {})
        for item in store.get_commodities():
            text = self.text.get('commodities', {}).get(item.get_nickname(), {})
            name = text.get('name')
            self.values[item.ids_name] = name
            if name and text.get('description'):
                self.values[item.ids_info] = InfocardBuilder.build_equip_infocard(
                    escape(name), [escape(text['description'])]
                )
            for archetype, row in item.depot_names.items():
                if name and transports.get(archetype):
                    self.values[row] = transports[archetype].format(cargo=name)

        depot = self.text.get('depot', {})
        self.values[store.depot_fixture_name] = depot.get('name')
        self.values[store.depot_fixture_info] = depot.get('description')
        self.values[store.legal_depot_ids_info] = depot.get('cargo')

    def add_factions(self):
        for faction in self.core.factions.get_all():
            text = self.text.get('factions', {}).get(faction.CODE, {})
            if not faction.FORCE_IDS_NAME:
                self.values[faction.ids_full_name] = text.get('name')
                self.values[faction.ids_offer1] = text.get('offer1')
                self.values[faction.ids_offer2] = text.get('offer2')
                self.values[faction.ids_offer3] = text.get('offer3')
                self.values[faction.ids_offer4] = text.get('offer4')
            if not faction.FORCE_IDS_SHORT_NAME:
                self.values[faction.ids_short_name] = text.get('short')
            if not faction.FORCE_IDS_INFO:
                self.values[faction.ids_info] = text.get('description')

    def add_key(self, key, name, system):
        text = self.text.get('keys', {})
        if not name or not text.get('name'):
            return
        title = text['name'].format(name=name)
        self.values[key.ids_name] = title
        if not system or not text.get('access') or not text.get('hint'):
            return
        self.values[key.ids_info] = InfocardBuilder.build_equip_infocard(
            escape(title), [
                escape(text['access'].format(name=name, system=system)),
                escape(text['hint']),
            ]
        )

    def add_universe(self):
        systems = self.text.get('systems', {})
        objects = self.text.get('objects', {})
        for system in self.core.universe.get_universe_root().get_all_systems():
            system_text = systems.get(system.NAME, {})
            name = system_text.get('name')
            self.values[system.ids_name] = name
            self.values[system.ids_info] = system_text.get('description')

            for item in system.statics_list:
                if not isinstance(item, NamedObject):
                    continue

                text = objects.get(object_key(item), {})
                if isinstance(item, JumpableObject):
                    destination = systems.get(item.TARGET_SYSTEM_NAME, {}).get('name')
                    item_name = f'{name} > {destination}' if name and destination else None
                else:
                    item_name = text.get('name')

                self.values[item.ids_name] = item_name
                self.values[item.ids_info1] = text.get('description')
                if item.have_double_info():
                    self.values[item.ids_info2] = text.get('details')

                key = getattr(item, 'key', None)
                if key and key.unlockable:
                    self.add_key(key, item_name, name)

    def get_values(self):
        self.add_ships()
        self.add_commodities()
        self.add_factions()
        self.add_universe()

        for db in (self.core.ids.static, self.core.ids.generic_misc):
            translations = self.text.get(db.db_name, {})
            for row in db.ids:
                self.values[row] = translations.get(str(row.id))
        return self.values


def get_ids_xml(databases, language, section, translations, extra=None, missing=None, keys=None):
    root = ET.Element(section, language=language)
    seen = set()
    for db in databases:
        for row in db.ids:
            if row.id in seen:
                raise ValueError(f'Duplicate {db.db_name} IDS {row.id}')
            seen.add(row.id)

            if language == 'ru':
                value = row.text.get_ru()
            elif language == 'en':
                value = row.text.get_en()
            else:
                value = translations.get(row)
                source = row.text.get_en()
                problem = None
                if value is None or (source.strip() and not value.strip()):
                    problem = 'Missing translation'
                elif FORMATS.findall(source) != FORMATS.findall(value):
                    problem = 'Invalid format'

                if problem:
                    if missing is None:
                        raise ValueError(f'{problem} for {language} {db.db_name} IDS {row.id}')
                    fallback = 'en' if source.strip() else 'ru'
                    value = source if fallback == 'en' else row.text.get_ru()
                    key = f' | {keys[row]}' if keys else ''
                    missing.append(f'{language} | {db.db_name} | IDS {row.id}{key} | {fallback} | {problem}')

            # Some static names contain RDL, while faction infocards are plain text.
            if value.startswith('<?xml'):
                tag = 'Infocard'
            else:
                tag = 'String'
                value = value.replace('\\n', '\n')
                if section == 'Strings':
                    value = value.strip()
            ET.SubElement(root, tag, id=str(row.id)).text = value

    if extra:
        for ids, value in extra.items():
            if int(ids) in seen:
                raise ValueError(f'Duplicate story IDS {ids}')
            ET.SubElement(root, 'String', id=ids).text = value

    ET.indent(root, space='  ')
    return ET.tostring(root, encoding='utf-8', xml_declaration=True)
