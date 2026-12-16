import unittest
from io import StringIO
import xml.etree.ElementTree as ET
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from managers.ids import IDsManager
from text.equipment.i18n import LANGUAGES
from text.i18n import ContentTexts, get_ids_xml, load_language
from text.strings import IDsDatabase, MultiString as MS
from tools.data_folder import DataFolder


class TestContentI18n(unittest.TestCase):

    def test_insert_before_object(self):
        for start in (68200, 68700):
            db = IDsDatabase('universe', start)
            name = db.new_name(MS('Имя', 'Name'))
            details = db.new_name(MS('Строка 1\\nСтрока 2', 'Line 1\\nLine 2'))
            values = {name: 'Name', details: 'Zeile 1\\nZeile 2'}
            xml = get_ids_xml([db], 'de', 'Content', values)
            root = ET.fromstring(xml)
            self.assertEqual(root[0].get('id'), str(start + 1))
            self.assertEqual(root[1].get('id'), str(start + 2))
            self.assertEqual(root[1].text, 'Zeile 1\nZeile 2')

    def test_card_format_and_placeholders(self):
        db = IDsDatabase('static', 100)
        plain = db.new_info(MS('Текст', 'Text'))
        message = db.new_name(MS('Пункт %s0', 'Point %s0'))
        rdl = '<?xml version="1.0" encoding="UTF-16"?><RDL><TEXT>A &amp; B</TEXT></RDL>'
        card = db.new_name(MS(rdl, rdl))
        values = {plain: 'Text', message: 'Ziel %s0', card: rdl}
        xml = get_ids_xml([db], 'de', 'Content', values)
        root = ET.fromstring(xml)
        self.assertEqual(root[0].tag, 'String')
        self.assertEqual(root[2].tag, 'Infocard')
        self.assertEqual(ET.fromstring(root[2].text).findtext('TEXT'), 'A & B')
        values[message] = 'Ziel %s1'
        with self.assertRaises(ValueError):
            get_ids_xml([db], 'de', 'Content', values)

        missing = []
        root = ET.fromstring(get_ids_xml([db], 'de', 'Content', values, missing=missing))
        self.assertEqual(root[1].text, 'Point %s0')
        self.assertIn('Invalid format', missing[0])

    def test_missing_translation_during_build(self):
        core = SimpleNamespace()
        core.ids = IDsManager(core)
        core.story = SimpleNamespace(history_manager=SimpleNamespace(histories={}))
        core.script = SimpleNamespace(get_missions=lambda: [], missing_subtitles=[])
        core.shiparch_v2 = SimpleNamespace(ships=[], capitals=[])
        core.store = SimpleNamespace(get_commodities=lambda: [], depot_fixture_name=None,
                                     depot_fixture_info=None, legal_depot_ids_info=None)
        core.factions = SimpleNamespace(get_all=lambda: [])
        core.universe = SimpleNamespace(get_universe_root=lambda: SimpleNamespace(get_all_systems=lambda: []))
        core.ids.static.ids.clear()
        source = core.ids.static.add_force(239481, MS('Груз — %d0', 'Cargo — %d0'))
        core.ids.static.add_force(239482, MS('Транспорт', 'Transport'))
        cache = load_language('de', 'content')
        cache['static'] = {'239482': 'Transporter'}
        cache['generic_misc'] = {}

        def translations(language, section):
            if section == 'content':
                return cache
            return load_language(language, section)

        empty = core.ids.generic_misc.new_name(MS('Курс', 'Route'))
        mission = core.ids.story.new_name(MS('Старт', 'Start'), key='mission.test')

        with TemporaryDirectory() as root, patch('files.writer.OUTPUT_FOLDER', Path(root)), \
                patch.object(IDsManager, 'get_equipment_localizations', return_value=[]), \
                patch('text.i18n.load_language', side_effect=translations), \
                patch.dict(LANGUAGES, {'de': LANGUAGES['de']}, clear=True), \
                patch('sys.stdout', new_callable=StringIO) as console:
            files = core.ids.get_localizations()
            core.ids.write_translation_log()
            xml = {(lang, section): ET.fromstring(data) for lang, section, data in files}

            content = xml['de', 'content']
            self.assertEqual(content.findtext(f"./String[@id='{source.id}']"), 'Cargo — %d0')
            self.assertEqual(content.findtext(f"./String[@id='{empty.id}']"), 'Route')
            self.assertEqual(content.findtext("./String[@id='239482']"), 'Transporter')
            self.assertEqual(xml['de', 'story'].findtext(f"./String[@id='{mission.id}']"), 'Start')
            self.assertEqual(xml['ru', 'content'].findtext(f"./String[@id='{source.id}']"), 'Груз — %d0')
            log = Path(root) / 'i18n.log'
            lines = log.read_text(encoding='utf-8')
            self.assertIn('de | static | IDS 239481 | en', lines)
            self.assertIn('mission.test', lines)
            self.assertIn('NOTICE: Please warm up the translation cache.', console.getvalue())
            self.assertTrue(console.getvalue().isascii())
            self.assertEqual(console.getvalue().count('NOTICE'), 1)

            core.ids.static.ids.remove(source)
            core.ids.generic_misc.ids.remove(empty)
            core.ids.story.ids.remove(mission)
            core.ids.get_localizations()
            core.ids.write_translation_log()
            self.assertEqual(log.read_text(encoding='utf-8'), '')
            self.assertEqual(console.getvalue().count('NOTICE'), 1)

    def test_missing_translation_keeps_card_and_checks_duplicates(self):
        db = IDsDatabase('ship', 100)
        card = '<?xml version="1.0"?><RDL><TEXT>Ship</TEXT></RDL>'
        row = db.new_info(MS(card, card))
        missing = []
        root = ET.fromstring(get_ids_xml([db], 'de', 'Content', {row: '  '}, missing=missing))
        self.assertEqual(root[0].tag, 'Infocard')
        self.assertEqual(root[0].text, card)
        self.assertEqual(missing, ['de | ship | IDS 101 | en | Missing translation'])
        db.add_force(row.id, MS('Имя', 'Name'))
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            get_ids_xml([db], 'de', 'Content', {}, missing=missing)

    def test_rumors_stay_in_original_database(self):
        core = SimpleNamespace()
        core.ids = IDsManager(core)
        rumor = core.ids.rumors.new_name(MS('Слух', 'Rumor'))
        self.assertIn(core.ids.rumors, core.ids.get_databases())
        core.story = SimpleNamespace(history_manager=SimpleNamespace(histories={}))
        core.script = SimpleNamespace(get_missions=lambda: [])
        with patch.object(IDsManager, 'get_equipment_localizations', return_value=[]), \
                patch.object(ContentTexts, 'get_values', return_value={r:r.text.get_en() for r in core.ids.static.ids}):
            for language, section, content in core.ids.get_localizations():
                root = ET.fromstring(content)
                self.assertIsNone(root.find(f"./*[@id='{rumor.id}']"))

    def test_localization_folder(self):
        with TemporaryDirectory() as root:
            data = DataFolder(root=root, build_to_folder='RU_NORMAL')
            for section in ('story', 'content', 'equipment', 'subtitles'):
                data.sync_localization('de', section, b'test')
                directory = 'SUBTITLES' if section == 'subtitles' else 'LOCALIZATION'
                path = Path(root) / 'BUILDS/RU_NORMAL/DATA_EXTRA' / directory / f'{section}_de.xml'
                self.assertEqual(path.read_bytes(), b'test')
            self.assertFalse((Path(root) / 'DATA_EXTRA').exists())
            with self.assertRaises(ValueError):
                data.sync_localization('de', '../bad', b'test')

    def test_all_languages(self):
        for section in ('story', 'content', 'waypoints', 'subtitles'):
            german = load_language('de', section)
            for code in LANGUAGES:
                with self.subTest(section=section, code=code):
                    text = load_language(code, section)
                    self.assertEqual(text.keys(), german.keys())
                    for key, value in german.items():
                        if isinstance(value, dict):
                            self.assertEqual(text[key].keys(), value.keys())
