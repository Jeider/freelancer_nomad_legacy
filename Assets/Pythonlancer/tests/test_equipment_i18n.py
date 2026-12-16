import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET
from unittest.mock import patch

from export_equipment import EquipmentExport
from text.equipment.i18n import EquipmentTexts, get_equipment_xml, LANGUAGES
from text.strings import NAME
from tools.data_folder import DataFolder
from world.gun import Gun


class TestEquipmentI18n(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.core = EquipmentExport()

    def test_complete_export(self):
        rows = self.core.ids.equip.ids + self.core.ids.weapon.ids
        expected = [str(row.id) for row in rows]
        self.assertEqual(len(expected), len(set(expected)))
        exported = []
        for code, content in self.core.ids.get_equipment_localizations():
            exported.append(code)
            with self.subTest(language=code):
                root = ET.fromstring(content)
                self.assertEqual(root.get('language'), code)
                self.assertEqual([node.get('id') for node in root], expected)
                for row, node in zip(rows, root):
                    self.assertTrue(node.text.strip())
                    self.assertNotIn('{', node.text)
                    self.assertNotIn('}', node.text)
                    if code == 'ru':
                        self.assertEqual(node.text, row.text.get_ru())
                    if code == 'en':
                        self.assertEqual(node.text, row.text.get_en())
                    if row.kind == NAME:
                        self.assertEqual(node.tag, 'String')
                    else:
                        self.assertEqual(node.tag, 'Infocard')
                        card = ET.fromstring(node.text)
                        self.assertEqual(card.tag, 'RDL')
                        self.assertTrue(card.findtext('TEXT').strip())

        self.assertEqual(exported, ['ru', 'en', *LANGUAGES])

    def test_missing_model_reports_language_and_key(self):
        gun = self.core.weapons.guns_list[0]
        with patch.dict(LANGUAGES['de'].GUNS):
            del LANGUAGES['de'].GUNS[gun.BASE_NICKNAME]
            with self.assertRaises(ValueError) as raised:
                self.core.ids.get_equipment_localizations()
            self.assertIn('for de:', str(raised.exception))
            self.assertIn(gun.BASE_NICKNAME, str(raised.exception))

    def test_equipment_localization_folder(self):
        content = get_equipment_xml(self.core, 'de')
        with TemporaryDirectory() as root:
            direct = DataFolder(root=root)
            package = DataFolder(root=root, build_to_folder='RU_NORMAL')
            package.sync_equipment_localization('de', content)
            filename = Path('DATA_EXTRA/LOCALIZATION/equipment_de.xml')
            self.assertEqual((Path(root) / 'BUILDS/RU_NORMAL' / filename).read_bytes(), content)
            self.assertFalse((Path(root) / filename).exists())

            direct.sync_equipment_localization('de', content)
            self.assertEqual((Path(root) / filename).read_bytes(), content)
            with self.assertRaises(ValueError):
                direct.sync_equipment_localization('../de', content)

    def test_new_gun_before_existing_models(self):
        old = self.core.weapons.guns_list
        original = list(Gun.subclasses)
        try:
            class NewModel(type(old[0])):
                BASE_NICKNAME = 'i18n_fixture'

            Gun.subclasses[:] = [NewModel] + original
            expanded = EquipmentExport().weapons.guns_list
        finally:
            Gun.subclasses[:] = original

        added = len(expanded) - len(old)
        self.assertGreater(added, 0)
        self.assertNotEqual(old[0].ids_name.id, expanded[added].ids_name.id)

        for code, language in LANGUAGES.items():
            with self.subTest(language=code):
                before = EquipmentTexts(language)
                after = EquipmentTexts(language)
                with self.assertRaises(KeyError):
                    after.add_gun(expanded[0])
                with patch.dict(language.GUNS, {'i18n_fixture': ('A & B', 'Test')}):
                    for gun in expanded[:added]:
                        after.add_gun(gun)
                        title = ET.fromstring(after.infocards[gun.ids_info.id]).findtext('TEXT')
                        self.assertIn('A & B', title)

                for first, second in zip(old, expanded[added:]):
                    before.add_gun(first)
                    after.add_gun(second)
                    self.assertEqual(first.get_nickname(), second.get_nickname())
                    self.assertEqual(before.names[first.ids_name.id], after.names[second.ids_name.id])
                    self.assertEqual(before.infocards[first.ids_info.id], after.infocards[second.ids_info.id])

    def test_values_come_from_equipment(self):
        misc = self.core.misc_equip
        thruster = misc.thrusters_list[0]
        armor = misc.armors_list[0]
        launcher = self.core.weapons.launchers_list[0]
        with patch.object(thruster, 'get_speed', return_value=12345), \
                patch.object(armor, 'get_volume', return_value=23456), \
                patch.object(launcher, 'get_ammo_limit', return_value=34567):
            for code, language in LANGUAGES.items():
                with self.subTest(language=code):
                    texts = EquipmentTexts(language)
                    texts.add_misc(misc)
                    texts.add_launcher(launcher)
                    self.assertIn('12345', texts.infocards[thruster.ids_info.id])
                    self.assertIn('23456', texts.infocards[armor.ids_info.id])
                    self.assertIn('34567', texts.infocards[launcher.ids_info.id])
                    self.assertIn('34567', texts.infocards[launcher.ammo_ids_info.id])
