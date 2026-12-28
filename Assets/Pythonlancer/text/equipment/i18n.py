import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

from text.infocards import InfocardBuilder
from text.strings import NAME
from world.hardware import CloakingDevice
from world.launcher import CM
from world.weapon import Weapon

from text.equipment import ar, bg, cs, de, es_es, fa, fr, hu, ja, ko, pl, pt_br, tr, zh_hans


LANGUAGES = {
    'de': de,
    'fr': fr,
    'zh-Hans': zh_hans,
    'bg': bg,
    'pl': pl,
    'cs': cs,
    'es-ES': es_es,
    'ja': ja,
    'ko': ko,
    'pt-BR': pt_br,
    'fa': fa,
    'ar': ar,
    'hu': hu,
    'tr': tr,
}


class EquipmentTexts:
    def __init__(self, language, allow_missing=False):
        self.language = language
        self.allow_missing = allow_missing
        self.missing_models = {}
        self.names = {}
        self.infocards = {}

    def add(self, name_id, info_id, name, title, content):
        if name_id in self.names or info_id in self.infocards:
            raise ValueError(f'Duplicate equipment IDS: {name_id}, {info_id}')

        self.names[name_id] = name
        self.infocards[info_id] = InfocardBuilder.build_equip_infocard(
            escape(title),
            [escape(line) for line in content],
        )

    def missing_model(self, item, models, key):
        if not self.allow_missing or key in models:
            return False

        self.missing_models[item.ids_name.id] = key
        self.missing_models[item.ids_info.id] = key
        return True

    def add_gun(self, gun):
        text = self.language
        if self.missing_model(gun, text.GUNS, gun.BASE_NICKNAME):
            return
        model, description = text.GUNS[gun.BASE_NICKNAME]
        name = f'{model} {gun.get_mark_name()}'
        content = gun.get_description_content(
            text.EFFICIENCY,
            text.GUN_RATES,
            text.SHIELD_GUN_HINT,
            text.GAS_HINT,
            text.GUN_FEATURES,
        )
        self.add(gun.ids_name.id, gun.ids_info.id, name, f'{description} — {name}', content)

    def add_launcher(self, item):
        text = self.language
        if isinstance(item, CM):
            if self.missing_model(item, text.COUNTERMEASURES, item.mark):
                return
            name, title = text.COUNTERMEASURES[item.mark]
            info = text.COUNTERMEASURE_INFO
            ammo = name
            content = [info]
        else:
            code = item.WEAPON_CODE
            if self.missing_model(item, text.LAUNCHERS, code):
                return
            if self.missing_model(item, text.LAUNCHERS[code], item.faction):
                return
            if self.missing_model(item, text.MARK_NAMES, item.mark):
                return
            model, description = text.LAUNCHERS[code][item.faction]
            mark = text.MARK_NAMES[item.mark]
            kind = text.LAUNCHER_KINDS[code]
            name = text.MODEL_NAME.format(model=model, kind=kind) + ' ' + mark
            title = f'{description} — {model} {mark}'
            info = text.LAUNCHER_INFO[code]
            ammo = f'{model} {mark}'
            content = [info, text.EXPLOSION_INFO, text.LAUNCHER_FEATURES[item.faction]]

        limit = text.AMMO_LIMIT.format(limit=item.get_ammo_limit())
        content.append(limit)
        content.append(text.AMMO_REQUIRED.format(name=name))
        self.add(item.ids_name.id, item.ids_info.id, name, title, content)

        self.add(
            item.ammo_ids_name.id,
            item.ammo_ids_info.id,
            f'{text.AMMO_NAME}: {ammo}',
            text.AMMO_FULL.format(name=name),
            [info, limit, text.AMMO_USE.format(name=name)],
        )

    def efficiency(self, item):
        labels = self.language.EFFICIENCY
        return item.get_equip_efficiency(
            labels[Weapon.EQUIP_MAIN],
            labels[Weapon.EQUIP_CIV],
            labels[Weapon.EQUIP_PIRATE],
        )

    def add_internal(self, item, models, short, full, features, ship_features, hints):
        text = self.language
        if self.missing_model(item, models, item.equip_type):
            return
        model = models[item.equip_type]
        mark = item.get_mark_name()
        ship = item.ship_class
        name = text.MODEL_NAME.format(model=model, kind=short)
        title = text.MODEL_NAME.format(model=model, kind=full)
        content = [
            self.efficiency(item),
            features[item.get_faction()],
            text.RESTRICTIONS[ship],
        ]
        if ship_features and ship_features[ship]:
            content.append(ship_features[ship])
        content.extend(hints)

        self.add(
            item.ids_name.id,
            item.ids_info.id,
            f'{name} {mark} [{text.SHIP_SHORT[ship]}]',
            f'{title} {mark} ({text.SHIP_CLASS[ship]})',
            content,
        )

    def add_misc(self, manager):
        text = self.language
        for item in manager.engines_list:
            self.add_internal(
                item, text.ENGINE_NAMES, text.ENGINE_SHORT, text.ENGINE_FULL,
                text.ENGINE_FEATURES, text.ENGINE_SHIP_FEATURES,
                [text.ENGINE_WARNING, text.ENGINE_HINT],
            )

        for item in manager.powerplants_list:
            self.add_internal(
                item, text.POWER_NAMES, text.POWER_SHORT, text.POWER_FULL,
                text.POWER_FEATURES, None, [text.POWER_WARNING],
            )

        for item in manager.shields_list + manager.npc_shields_list:
            self.add_internal(
                item, text.SHIELD_NAMES, text.SHIELD_SHORT, text.SHIELD_FULL,
                text.SHIELD_FEATURES, text.SHIELD_SHIP_FEATURES, [text.SHIELD_HINT],
            )

        for item in manager.thrusters_list:
            if self.missing_model(item, text.THRUSTER_NAMES, item.equip_type):
                continue
            name = f'{text.THRUSTER_NAMES[item.equip_type]} {item.get_mark_name()}'
            self.add(item.ids_name.id, item.ids_info.id, name, name, [
                self.efficiency(item),
                text.THRUSTER_FEATURES[item.get_faction()],
                text.SPEED.format(speed=int(item.get_speed())),
                text.THRUSTER_HINT,
            ])

        for item in manager.armors_list:
            if self.missing_model(item, text.ARMOR_NAMES, item.equip_type):
                continue
            name = f'{text.ARMOR_NAMES[item.equip_type]} {item.get_mark_name()}'
            self.add(item.ids_name.id, item.ids_info.id, name, name, [
                self.efficiency(item),
                text.ARMOR_FEATURES[item.get_faction()],
                text.VOLUME.format(volume=int(item.get_volume())),
                text.ARMOR_HINT,
            ])

        for item in manager.misc_list:
            if isinstance(item, CloakingDevice):
                if self.missing_model(item, text.DEVICES, item.get_nickname()):
                    continue
                name, title, extra = text.DEVICES[item.get_nickname()]
                content = [text.CLOAK_INFO_1, text.CLOAK_INFO_2, text.CLOAK_INFO_3, extra]
            else:
                if self.missing_model(item, text.SUPPLIES, (item.WEAPON_CODE, item.mark)):
                    continue
                name, title, info = text.SUPPLIES[item.WEAPON_CODE, item.mark]
                content = [info]
            self.add(item.ids_name.id, item.ids_info.id, name, title, content)


def get_equipment_xml(core, code, missing=None):
    root = ET.Element('Equipment', language=code)
    if code not in ('ru', 'en'):
        texts = EquipmentTexts(LANGUAGES[code], allow_missing=missing is not None)
        texts.add_misc(core.misc_equip)
        for gun in core.weapons.guns_list:
            texts.add_gun(gun)
        for launcher in core.weapons.launchers_list:
            texts.add_launcher(launcher)

    for db in (core.ids.equip, core.ids.weapon):
        for row in db.ids:
            if code == 'ru':
                value = row.text.get_ru()
            elif code == 'en':
                value = row.text.get_en()
            else:
                values = texts.names if row.kind == NAME else texts.infocards
                if missing is not None and not values.get(row.id):
                    key = texts.missing_models.get(row.id, '')
                    missing.append(f'{code} | {db.db_name} | IDS {row.id} | {key} | en')
                    value = row.text.get_en()
                else:
                    value = values[row.id]

            tag = 'String' if row.kind == NAME else 'Infocard'
            ET.SubElement(root, tag, id=str(row.id)).text = value

    ET.indent(root, space='  ')
    return ET.tostring(root, encoding='utf-8', xml_declaration=True)


def export_equipment(core, directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    for language, content in core.ids.get_equipment_localizations():
        path = directory / f'equipment_{language}.xml'
        path.write_bytes(content)
