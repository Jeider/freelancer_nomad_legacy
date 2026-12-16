"""Выгрузка локализованных имён и инфокарточек без сборки мира и синхронизации DATA."""

from pathlib import Path

from difficulty import NormalDifficulty
from managers.ids import IDsManager
from managers.misc_equip import MiscEquipManager
from managers.weapon import WeaponManager
from text.equipment.i18n import export_equipment


class EquipmentExport:
    def __init__(self):
        self.difficulty = NormalDifficulty
        self.ids = IDsManager(self)
        self.misc_equip = MiscEquipManager(self)
        self.weapons = WeaponManager(self)


if __name__ == '__main__':
    export_equipment(EquipmentExport(), Path(__file__).parent / 'results' / 'localization')
