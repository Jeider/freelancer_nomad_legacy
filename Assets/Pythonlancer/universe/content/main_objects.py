import random
from random import randint

from fx.space import Dust
import fx.neuralnet as nn
from fx.sound import AutoSoundFX

from world.names import *
from world.equipment import Icon, IconProps
from universe import markets

from universe.content import meta
from universe.content.system_object import SystemObject, TOP, BOTTOM, LEFT, RIGHT, DIRECTIONS, POS_KEY, ROT_KEY, SIZE_KEY
from universe.content.zones import DynamicZone, DynamicSphereZone, RawZone
from universe.content import interior
from universe.content.locked_dock_key import LockedDockKey
from universe.audio.space_voice import SpaceVoice, SpaceCostume
from universe.content.loadout import Loadout, ManufacturingPlatformLoadout
from universe import connection
from universe import faction
from text.content import mineable_info, dockable_info
from universe.content import diversion
from universe.content import encounter

from tools.system_template import ObjectTemplateLoader
from templates.space_object_template import SpaceObjectTemplate
from story.math import relocate_point
from text.dividers import SINGLE_DIVIDER, DIVIDER
from text.infocards import InfocardBuilder
from text.strings import MultiString as MS
from templates.solar import hacker_panel

TLR_HUGE_SIZE_RINGS_COUNT = 5
TLR_SMALL_SIZE_RINGS_COUNT = 4

DEFENCE_SIMPLE = 'simple'
DEFENCE_MEDIUM = 'medium'
DEFENCE_HIGH = 'high'

VISIT_SUPRISE = 16

AST_TYPES = ['om15', 'ku_tgk', 'co_cur', 'li_cal', 'tau37', 'green']


def merge_props(props: dict):
    return SINGLE_DIVIDER.join(['{} = {}'.format(key, value) for key, value in props.items()])


class Sattelite:
    ALIAS = None
    ARCHETYPE = None
    LOADOUT = None
    OFFSET = [0, 0, 0]
    ROTATE = [0, 0, 0]
    ORIENT_TOGETHER = False
    ROTATE_RANDOM = False
    VISIT = None

    def __init__(self, parent, *args, **kwargs):
        self.parent = parent
        super().__init__(*args, **kwargs)
        if not self.ALIAS:
            raise Exception(f'Related obj {self} should have alias')
        if not self.ARCHETYPE:
            raise Exception(f'Related obj {self} have not archetype')

    def get_space_content(self):
        parent_pos = self.parent.get_position()
        satt_pos = self.OFFSET.copy()
        satt_rot = (
            [randint(0, 360), randint(0, 360), randint(0, 360)]
            if self.ROTATE_RANDOM
            else self.ROTATE.copy()
        )
        if self.ORIENT_TOGETHER:
            parent_rot = self.parent.get_rotate()[1]
            satt_pos = relocate_point(satt_pos, rotate_y=-parent_rot)
            satt_rot[1] += parent_rot

        satt_pos = [
            parent_pos[0] + satt_pos[0],
            parent_pos[1] + satt_pos[1],
            parent_pos[2] + satt_pos[2]
        ]

        params = [
            '[Object]',
            f'nickname = {self.parent.get_inspace_nickname()}_related_{self.ALIAS}',
            f'pos = {satt_pos[0]:0.3f}, {satt_pos[1]:0.3f}, {satt_pos[2]:0.3f}',
            f'rotate = {satt_rot[0]:0.3f}, {satt_rot[1]:0.3f}, {satt_rot[2]:0.3f}',
            f'archetype = {self.ARCHETYPE}',
        ]
        if self.LOADOUT:
            params.append(f'loadout = {self.LOADOUT}')
        if self.VISIT:
            params.append(f'visit = {self.VISIT}')
        return SINGLE_DIVIDER.join(params)


class SupriseSattelite(Sattelite):
    VISIT = VISIT_SUPRISE


class AppearableObject(SystemObject):
    SPACE_OBJECT_TEMPLATE = None
    SPACE_OBJECT_NAME = None
    RELATED_OBJECT = None
    RELATED_OBJECT_INDEX = 0
    ARCHETYPE = None
    LOADOUT = None
    STORY = False
    SPACE_NAME = None
    TEMPLATE_ARCHETYPE = False
    TEMPLATE_ROTATE = False
    TEMPLATE_LOADOUT = False

    AUTO_KEY_LOADOUT_FOR_BASE = None

    SATTELITES = []

    LOCKED_DOCK = False
    KEY_COLLECT_FX = None

    ARCHETYPE_TEMPLATE = '''[Object]
nickname = {nickname}
pos = {pos}
rotate = {rotate}
archetype = {archetype}'''

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.connections = []
        self.auto_loadout = None

        if self.AUTO_KEY_LOADOUT_FOR_BASE:
            self.auto_loadout = self.get_auto_loadout()

    def get_auto_loadout(self):
        loadout = Loadout(loadout_nickname=f'auto_loadout_{self.get_space_object_name()}')
        base_instance = self.system.get_static_by_class(self.AUTO_KEY_LOADOUT_FOR_BASE)
        base_key = base_instance.get_key_name()
        loadout.add_cargo(base_key)
        return loadout

    def get_loadouts(self):
        loadouts = []
        if self.AUTO_KEY_LOADOUT_FOR_BASE:
            loadouts.append(self.auto_loadout)

        return loadouts

    def get_key_archetype_name(self):
        raise NotImplementedError

    def add_connection(self, the_conn):
        self.connections.append(the_conn)

    def has_appearance(self):
        return (self.ARCHETYPE or self.SPACE_OBJECT_TEMPLATE or self.TEMPLATE_ARCHETYPE) and not self.is_story()

    def is_story(self):
        return self.STORY

    def get_system_content(self):
        if self.is_story():
            return ''  # hide story content

        if self.SPACE_OBJECT_TEMPLATE is not None:
            return self.get_templated_content()
        else:
            return self.get_single_object_content()

    def get_space_object_name(self):
        if self.SPACE_OBJECT_NAME:
            return self.SPACE_OBJECT_NAME
        else:
            return self.get_inspace_nickname()

    def get_root_props(self):
        return ''

    def get_dock_props(self):
        return ''

    def get_simple_root_props(self):
        return {
            'ids_name': self.get_ids_name(),
            'ids_info': self.get_ids_info(),
        }

    def get_templated_content(self):
        position = self.get_position()
        if not position:
            raise Exception('POS is required for getting object instance when it has appaerance')

        content = self.SPACE_OBJECT_TEMPLATE().get_instance(
            root_props=self.get_root_props(),
            dock_props=self.get_dock_props(),
            new_space_object_name=self.get_space_object_name(),
            move_to=position,
        )
        sattelites = self.get_sattelites()
        if len(sattelites):
            content += DIVIDER + DIVIDER.join(sattelites)

        return content

    def get_archetype(self):
        if self.TEMPLATE_ARCHETYPE:
            return self.system.template.get_item_archetype(self.get_full_alias())
        return self.ARCHETYPE

    def get_loadout(self):
        if self.AUTO_KEY_LOADOUT_FOR_BASE:
            return self.auto_loadout.get_loadout_nickname()

        if self.TEMPLATE_LOADOUT:
            return self.system.template.get_item_loadout(self.get_full_alias())

        return self.LOADOUT

    def get_ids_name(self):
        return 1

    def get_ids_info(self):
        return 1

    def get_single_object_content(self):
        content = [
            self.ARCHETYPE_TEMPLATE.format(
                nickname=self.get_inspace_nickname(),
                archetype=self.get_archetype(),
                pos='{}, {}, {}'.format(*self.get_position()),
                rotate='{}, {}, {}'.format(*self.get_rotate()),
            )
        ]

        if loadout := self.get_loadout():
            content.append('loadout = {}'.format(loadout))

        content.append(self.get_dock_props())

        for key, value in self.get_inspace_parameters().items():
            content.append('{} = {}'.format(key, value))

        item = SINGLE_DIVIDER.join(content)

        sattelites = self.get_sattelites() + self.get_root_sattelites()

        return DIVIDER.join([item] + sattelites)

    def get_sattelites(self):
        return []

    def get_root_sattelites(self):
        sattelites = []
        for satt in self.SATTELITES:
            sattelites.append(
                satt(parent=self).get_space_content()
            )
        return sattelites

    def get_inspace_nickname(self):
        print(self.__class__.__name__)
        raise NotImplementedError

    def get_inspace_parameters(self):
        return {}

    def get_extra_params(self):
        return {}


class StaticObject(AppearableObject):
    ASTEROID_ZONES = []
    AST_EXCLUSION_ZONE_SIZE = 3000
    AST_ZONE_NAME_TEMPLATE = 'Zone_{space_name}_ast_{zone_code}_exclusion'
    AST_EXCLUSION_ZONE_PARAMS = {}

    NEBULA_ZONES = []
    NEBULA_EXCLUSION_ZONE_SIZE = 3000
    NEBULA_ZONE_NAME_TEMPLATE = 'Zone_{space_name}_nebula_exclusion'
    EXCLUSION_PARAMS = {}
    NEBULA_EXCLUSION_EDGE_FRACTION = 0.2
    NEBULA_EXCLUSION_ZONE_PARAMS = {}

    RING_ZONE_NAME_TEMPLATE = 'Zone_{space_name}_ring'
    RING_FILE_TEMPLATE = 'solar\\rings\\{ring_file_name}.ini'
    RING = False
    RING_ZONE_ALIAS = None
    RING_ZONE_INDEX = None
    RING_FILE_NAME = None

    DEFENCE_ZONE_SIZE = 5000
    DEFENCE_LEVEL = None
    DEFENCE_ZONE_BACKDRIFT = 0
    DEFENCE_ZONE_NAME_TEMPLATE = 'Zone_{space_name}_pop_defence'

    LLIGHT_CLOUD_ZONE_NAME_TEMPLATE = 'Zone_{space_name}_llight_cloud'
    LLIGHT_CLOUD = False
    LLIGHT_CLOUD_NAME = None
    LLIGHT_CLOUD_FILE_TEMPLATE = 'solar\\nebula_mod\\{llight_cloud_name}.ini'
    LLIGHT_CLOUD_RANGE = 600000

    USE_LIFTER = False

    FORCE_CONNECTIONS = []

    LOCKED_DOCK = False

    def get_base(self):
        return None

    def get_force_connections(self):
        return self.FORCE_CONNECTIONS

    def get_ast_exclusion_zone_name(self, ast_zone):
        return self.AST_ZONE_NAME_TEMPLATE.format(
            zone_code=ast_zone.get_zone_alias(),
            space_name=self.get_inspace_nickname(),
        )

    def get_nebula_exclusion_zone_name(self):
        return self.NEBULA_ZONE_NAME_TEMPLATE.format(
            space_name=self.get_inspace_nickname(),
        )

    def get_ring_zone_name(self):
        return self.RING_ZONE_NAME_TEMPLATE.format(
            space_name=self.get_inspace_nickname(),
        )

    def get_defence_zone_name(self):
        return self.DEFENCE_ZONE_NAME_TEMPLATE.format(
            space_name=self.get_inspace_nickname(),
        )

    def get_llight_cloud_zone_name(self):
        return self.LLIGHT_CLOUD_ZONE_NAME_TEMPLATE.format(
            space_name=self.get_inspace_nickname(),
        )

    def get_defence_zone_position(self):
        pos_x, pos_y, pos_z = self.get_position()
        if self.REL == LEFT:
            pos_x += self.DEFENCE_ZONE_BACKDRIFT
        if self.REL == RIGHT:
            pos_x -= self.DEFENCE_ZONE_BACKDRIFT
        if self.REL == TOP:
            pos_z += self.DEFENCE_ZONE_BACKDRIFT
        if self.REL == BOTTOM:
            pos_z -= self.DEFENCE_ZONE_BACKDRIFT
        return (pos_x, pos_y, pos_z)

    def has_lifter(self):
        return self.USE_LIFTER

    def get_lawful_defence_zone_params(self):
        population_class = self.get_lawful_population_class()
        if self.DEFENCE_LEVEL == DEFENCE_SIMPLE:
            return population_class.get_simple_defence_params()
        elif self.DEFENCE_LEVEL == DEFENCE_MEDIUM:
            return population_class.get_medium_defence_params(use_lifter=self.has_lifter())
        elif self.DEFENCE_LEVEL == DEFENCE_HIGH:
            return population_class.get_high_defence_params(use_lifter=self.has_lifter())

        raise Exception('Unknown defence class for object %s' % self.__class__.__name__)

    def get_unlawful_defence_zone_params(self):
        population_class = self.get_unlawful_population_class()
        return population_class.get_pirate_defence_params(self.get_faction())

    def get_defence_zone(self):
        return DynamicSphereZone(
            system=self.system,
            space_nickname=self.get_defence_zone_name(),
            alias=self.ALIAS,
            index=self.INDEX,
            position=self.get_defence_zone_position(),
            size=self.DEFENCE_ZONE_SIZE,
            merged_params=(
                self.get_lawful_defence_zone_params()
                if self.is_lawful() else
                self.get_unlawful_defence_zone_params()
            )
        )

    def get_dynamic_zones(self):
        zones = []
        for ast_zone in self.ASTEROID_ZONES:
            zones.append(
                DynamicSphereZone(
                    system=self.system,
                    space_nickname=self.get_ast_exclusion_zone_name(ast_zone),
                    alias=self.ALIAS,
                    index=self.INDEX,
                    size=(ast_zone.ASTEROID_DEFINITION_CLASS.EXCLUSION_SIZE_OVERRIDE
                          if ast_zone.ASTEROID_DEFINITION_CLASS.EXCLUSION_SIZE_OVERRIDE > 0 else
                            self.AST_EXCLUSION_ZONE_SIZE),
                    **self.AST_EXCLUSION_ZONE_PARAMS,
                )
            )
        if len(self.NEBULA_ZONES) != 0:
            zones.append(
                DynamicSphereZone(
                    system=self.system,
                    space_nickname=self.get_nebula_exclusion_zone_name(),
                    alias=self.ALIAS,
                    index=self.INDEX,
                    size=self.NEBULA_EXCLUSION_ZONE_SIZE,
                    edge_fraction=self.NEBULA_EXCLUSION_EDGE_FRACTION,
                    **self.NEBULA_EXCLUSION_ZONE_PARAMS,
                )
            )
        if self.RING:
            if not self.RING_ZONE_ALIAS and not self.RING_ZONE_INDEX:
                raise Exception('ring for object %s have not enough data' % self.__class__.__name__)
            zones.append(
                DynamicZone(
                    system=self.system,
                    space_nickname=self.get_ring_zone_name(),
                    alias=self.RING_ZONE_ALIAS,
                    index=self.RING_ZONE_INDEX,
                )
            )
        if self.LLIGHT_CLOUD:
            zones.append(
                RawZone(
                    system=self.system,
                    zone_params={
                        'nickname': self.get_llight_cloud_zone_name(),
                        'size': '{}, {}, {}'.format(self.LLIGHT_CLOUD_RANGE, 0, self.LLIGHT_CLOUD_RANGE),
                        'position': '{}, {}, {}'.format(0, 0, 0),
                        'shape': 'RING',
                    }
                )
            )

        if self.DEFENCE_LEVEL and self.system.have_population() and not self.STORY:
            zones.append(
                self.get_defence_zone(),
            )
        return zones

    def get_inspace_parameters(self):
        params = super().get_inspace_parameters()
        if self.RING:
            if not self.RING_FILE_NAME:
                raise Exception('unknown file for ring %s' % self.__class__.__name__)

            params['ring'] = '{zone}, {ring_file}'.format(
                zone=self.get_ring_zone_name(),
                ring_file=self.RING_FILE_TEMPLATE.format(ring_file_name=self.RING_FILE_NAME),
            )
        elif self.LLIGHT_CLOUD:
            if not self.LLIGHT_CLOUD_NAME:
                raise Exception('unknown file for llight cloud ring %s' % self.__class__.__name__)

            params['ring'] = '{zone}, {llight_cloud}'.format(
                zone=self.get_llight_cloud_zone_name(),
                llight_cloud=self.LLIGHT_CLOUD_FILE_TEMPLATE.format(llight_cloud_name=self.LLIGHT_CLOUD_NAME),
            )


        return params

    def is_lawful(self):
        is_lawful = self.get_faction() in self.system.get_lawful_factions()
        if not is_lawful and self.get_faction() not in self.system.get_unlawful_factions():
            raise Exception('Faction %s isnt defined in system for object %s' % (self.get_faction(), self.__class__.__name__))
        return is_lawful


class NotAppearableObject(StaticObject):
    ALIAS = 'not_appear'

    def has_appearance(self):
        return False

    def get_inspace_nickname(self):
        return '{system_name}_{alias}_staticobj_{index}'.format(system_name=self.system.NAME, alias=self.ALIAS, index=self.INDEX)


class AutoStaticObject(StaticObject):
    ALIAS = 'static'
    TEMPLATE_ARCHETYPE = True
    TEMPLATE_LOADOUT = True  # Enable when you want it

    def get_inspace_nickname(self):
        return '{system_name}_{alias}_staticobj_{index}'.format(system_name=self.system.NAME, alias=self.ALIAS, index=self.INDEX)


class MultipleStaticObjects(StaticObject):
    ALIAS = 'static'
    START_INDEX = 1
    MAX_OBJECTS = 5

    def has_appearance(self):
        return True

    def get_system_content(self):
        content = []

        for i in range(self.START_INDEX, self.MAX_OBJECTS+1):
            full_alias = f'{self.ALIAS}{i}'
            try:
                pos = self.system.template.get_item_pos(full_alias)
            except Exception:
                continue  # skip and try again

            rot = self.system.template.get_item_rotate(full_alias)
            archetype = self.system.template.get_item_archetype(full_alias)

            content.append(
                self.ARCHETYPE_TEMPLATE.format(
                    nickname=f'{self.system.NAME}_auto_{self.ALIAS}_{i}',
                    archetype=archetype,
                    pos='{}, {}, {}'.format(*pos),
                    rotate='{}, {}, {}'.format(*rot),
                )
            )

        return DIVIDER.join(content)


class NamedObject(StaticObject):
    LAZY_NAME = False

    RU_NAME = None
    RU_TYPE = None
    RU_FIRST_DESCRIPTION = None
    RU_SECOND_DESCRIPTION = None
    DOUBLE_INFO = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.ids_name = None

        if not self.LAZY_NAME:
            self.set_space_name()

        self.ids_info1 = self.get_new_info(self.get_first_description())
        if self.have_double_info():
            self.ids_info2 = self.system.ids.new_name(
                self.get_second_description()
            )

    def have_double_info(self):
        return self.DOUBLE_INFO is not False

    def get_first_description(self):
        ru = []
        en = []

        if self.RU_TYPE:
            ru.append(f'Тип: {self.RU_TYPE.get_ru()}')
            en.append(f'Type: {self.RU_TYPE.get_en()}')

        if self.RU_FIRST_DESCRIPTION:
            ru.append("\\n")
            ru.append(self.RU_FIRST_DESCRIPTION.get_ru())
            en.append("\\n")
            en.append(self.RU_FIRST_DESCRIPTION.get_en())

        if not ru:
            return MS(' ', ' ')  # empty

        ru_text = "\\n"+"\\n".join(ru)
        en_text = "\\n"+"\\n".join(en)

        # A complete RDL document already contains its own heading.
        if self.RU_FIRST_DESCRIPTION:
            if self.RU_FIRST_DESCRIPTION.get_ru().startswith('<?xml'):
                ru_text = self.RU_FIRST_DESCRIPTION.get_ru()
            if self.RU_FIRST_DESCRIPTION.get_en().startswith('<?xml'):
                en_text = self.RU_FIRST_DESCRIPTION.get_en()

        return MS(ru_text, en_text)

    def get_second_description(self):
        return MS(' ', ' ')  # empty

    def set_space_name(self):
        space_name = self.get_space_name()

        if not space_name:
            raise Exception(f'System object {self} have no name')

        self.ids_name = self.get_new_name(space_name)

    def get_new_name(self, space_name):
        return self.system.ids.new_name(space_name)

    def get_new_info(self, space_info):
        if space_info.get_ru().startswith('<?xml') and space_info.get_en().startswith('<?xml'):
            return self.system.ids.new_info(space_info)
        return self.system.ids.new_name(space_info)

    def get_name(self):
        return self.RU_NAME

    def get_space_name(self):
        return MS(
            self.get_name().get_ru().replace('+', ''),
            self.get_name().get_en().replace('+', '')
        )

    def get_base_string_id(self):
        return self.get_ids_name()

    def get_ids_name(self):
        if self.ids_name is None:
            raise Exception(f'object {self} have no name')
        return self.ids_name.id

    def get_tradelane_ids_name(self):
        return self.get_ids_name()

    def get_ids_info(self):
        return self.ids_info1.id

    def get_ids_info1(self):
        return self.ids_info1.id

    def get_ids_info2(self):
        if not self.have_double_info():
            raise Exception(f'{self} is not double info object')
        return self.ids_info2.id

    def get_infocard_map(self):
        return f'Map = {self.get_ids_info1()}, {self.get_ids_info2() if self.have_double_info() else "1"}'


class VirtualDepot(NamedObject):
    ALIAS = 'virtual'

    def get_system_content(self):
        return ''

    def get_inspace_nickname(self):
        return '{system_name}_virtual_{index}'.format(system_name=self.system.NAME, index=self.INDEX)


class NavBuoy(StaticObject):
    ALIAS = 'virtual'
    REL = LEFT
    RU_NAME = MS('Точка', "Point")
    REL_DRIFT = 0
    REL_APPEND = 0
    MIN_REL_IGNORE = True

    def get_system_content(self):
        return ''

    def get_inspace_nickname(self):
        return '{system_name}_nav_buoy_{index}'.format(system_name=self.system.NAME, index=self.INDEX)


class RawText(SystemObject):
    SPACE_CONTENT = ''

    def get_system_content(self):
        return self.SPACE_CONTENT


class JumpableObject(NamedObject):
    TARGET_SYSTEM_NAME = None
    CONNECTION_KIND = connection.CONNECTION_LAWFUL
    FORCE_INSPACE_NAME = None
    FORCE_TARGET_NAME = None
    LAZY_NAME = True

    LOCKED_DOCK = False
    KEY_COLLECT_FX = nn.FX_GOT_KEY_ASTEROID  # Temporary!

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.target_system = None

        if self.TARGET_SYSTEM_NAME is None:
            raise Exception('Jumpgate %s have no target system' % self.__class__.__name__)

        self.key = None  # Key should be initiated only after getting target system

        if self.LOCKED_DOCK:
            if not self.KEY_COLLECT_FX:
                # Try to check it immediately and not wait for define of target system
                raise Exception('Dockable locked base have no fx for key %s' % self.__class__.__name__)

    def load_key(self):
        key_name = MS(
            f'Ключ «{self.get_space_name().get_ru()}»',
            f'Key for {self.get_name().get_en()}'
        )
        key_desc = MS(
            InfocardBuilder.build_equip_infocard(
                key_name.get_ru(),
                [
                    f'Открывает доступ к объекту «{self.get_space_name().get_ru()}» в системе {self.system.get_ru_name()}.',
                    'После использования ключ можно продать. При необходимости вы сможете добыть его снова.'
                ]
            ),
            InfocardBuilder.build_equip_infocard(
                key_name.get_en(),
                [
                    f'Opens access to {self.get_space_name().get_en()} in {self.system.get_en_name()} system',
                    'You can sell the key after use. You can always obtain it again if needed.'
                ]
            )
        )

        return LockedDockKey(
            system=self.system,
            locked_bases=[self.get_inspace_nickname()],
            unlocks_bases=[self.get_inspace_nickname()],
            key_archetype_nickname=self.get_key_archetype_name(),
            key_fx=self.KEY_COLLECT_FX,
            key_name=key_name,
            key_description=key_desc,
        )

    def get_key_archetype_name(self):
        return f'key_{self.get_space_object_name()}_unlock'

    def get_key(self):
        if not self.LOCKED_DOCK:
            raise Exception(f'Dockable {self} have no keys')
        if self.key is None:
            raise Exception(f'Key for {self} still not initialized')
        return self.key

    def get_key_name(self):
        if not self.key:
            raise Exception(f'Base {self} could not be unlocked')

        return self.key.get_equip_name()

    def init_connection(self):
        self.target_system = self.system.get_universe_root().get_system_by_name(self.TARGET_SYSTEM_NAME)
        self.set_space_name()

        if self.LOCKED_DOCK:
            self.key = self.load_key()

    def get_target_system(self):
        if not self.target_system:
            raise Exception('Jumpgate %s have no initiated connection with system' % self.__class__.__name__)

        return self.target_system

    def get_jump_effect(self):
        raise Exception('unknown jump effect')

    def get_inspace_nickname(self):
        if self.FORCE_INSPACE_NAME:
            return self.FORCE_INSPACE_NAME

        return '{system_name}_{alias}_to_{target_system_name}'.format(
            alias=self.ALIAS,
            system_name=self.system.NAME,
            target_system_name=self.TARGET_SYSTEM_NAME,
        )

    def get_target_jump_object_nickname(self):
        if self.FORCE_TARGET_NAME:
            return self.FORCE_TARGET_NAME

        return '{target_system_name}_{alias}_to_{system_name}'.format(
            alias=self.ALIAS,
            system_name=self.system.NAME,
            target_system_name=self.TARGET_SYSTEM_NAME,  # Should not be initialized
        )

    def get_goto(self):
        return '{target_system_nickname}, {target_jumpgate_name}, {gate_tunnel}'.format(
            target_system_nickname=self.get_target_system().NAME,  # Should be initialized
            target_jumpgate_name=self.get_target_jump_object_nickname(),
            gate_tunnel=self.system.JUMP_EFFECT.GATE_TUNNEL
        )

    def get_target_jumpgate(self):
        # Should be initialized
        return self.get_target_system().get_jumpgate_instance(self.system.NAME)

    def get_msg_id_prefix(self):
        return self.get_target_system().get_system_msg()

    def get_inspace_parameters(self):
        params = super().get_inspace_parameters()
        params.update({
            'ids_name': self.get_ids_name(),
            'ids_info': self.get_ids_info(),
            'jump_effect': self.get_jump_effect(),
            'reputation': self.get_space_faction_code(),
            'goto': self.get_goto(),
            'msg_id_prefix': self.get_msg_id_prefix(),
        })
        return params

    def get_name(self):
        return MS(
            f'{self.system.get_ru_name()} > {self.get_target_system().get_ru_name()}',
            f'{self.system.get_en_name()} > {self.get_target_system().get_en_name()}'
        )


class Jumpgate(JumpableObject):
    ALIAS = 'jg'
    REL_DRIFT = 500
    REL_APPEND = 2000

    IDS_INFO = 238153
    ARCHETYPE = 'jumpgate'

    LOADOUT = 'jumpgate_rh'

    Y_ROTATE_PER_REL = {
        LEFT: -90,
        RIGHT: 90,
        TOP: 180,
        BOTTOM: 0,
    }
    ROTATE_BY_TEMPLATE = False

    DEFENCE_ZONE_SIZE = 4000
    DEFENCE_LEVEL = DEFENCE_SIMPLE

    CONNECTION_KIND = connection.CONNECTION_LAWFUL

    JUMP_OUT_POINT = None

    def get_y_rotate(self):
        self.get_jump_out_point()
        return (
            self.system.template.get_item_rotate(self.get_full_alias())[1]
            if self.ROTATE_BY_TEMPLATE
            else self.Y_ROTATE_PER_REL[self.REL]
        )

    def get_rotate(self):
        return 0, self.get_y_rotate(), 0

    def get_jump_effect(self):
        return self.system.JUMP_EFFECT.JUMP_EFFECT

    def get_ids_info(self):
        return self.IDS_INFO

    def get_jump_out_point(self):
        if self.JUMP_OUT_POINT is not None:
            point_pos = self.system.template.get_item_pos(self.JUMP_OUT_POINT)
            item_pos = self.get_position()

            final_pos = [
                item_pos[0] - point_pos[0],
                item_pos[1] - point_pos[1],
                item_pos[2] - point_pos[2],
            ]

            print(final_pos)

            return


class Jumphole(JumpableObject):
    ALIAS = 'jh'
    REL_DRIFT = 500
    REL_APPEND = 2000

    IDS_NAME = 196718
    IDS_INFO = 238154
    ARCHETYPE = 'jumphole'
    LOADOUT = 'hole_effect_edge'

    VISUAL_STYLE = None
    BASE_COLOR = None
    VORTEX_COLOR = None
    REFRACTION = None
    DUST = None

    DEFENCE_LEVEL = None

    CONNECTION_KIND = connection.CONNECTION_UNLAWFUL

    def get_jump_effect(self):
        return self.system.JUMP_EFFECT.HOLE_EFFECT

    def get_ids_info(self):
        return self.IDS_INFO

    def get_inspace_parameters(self):
        params = super().get_inspace_parameters()

        if self.VISUAL_STYLE:
            params['jumphole_style'] = self.VISUAL_STYLE
        if self.BASE_COLOR is not None:
            params['jumphole_base_color'] = '{}, {}, {}'.format(*self.BASE_COLOR)
        if self.VORTEX_COLOR is not None:
            params['jumphole_vortex_color'] = '{}, {}, {}'.format(*self.VORTEX_COLOR)
        if self.REFRACTION is not None:
            params['jumphole_refraction'] = self.REFRACTION
        if self.DUST is not None:
            params['jumphole_dust'] = self.DUST

        return params


class JumpgateAlt(Jumpgate):
    LOADOUT = 'jumpgate_special'

    def get_jump_effect(self):
        return self.system.JUMP_EFFECT.JUMP_EFFECT_ALT


class DangeonTradelane(NamedObject):
    TARGET_INDEX = None
    ALIAS = 'tlr'
    ARCHETYPE = 'dangeon_tradelane'

    LOCKED_DOCK = True
    MAKE_KEYS = False
    ALLOW_UNLOCK_FIRST_GATE = True
    ALLOW_UNLOCK_SECOND_GATE = False
    UNLOCK_ANOTHER_DANGEON_TLR = None

    KEY_COLLECT_FX = nn.FX_GOT_KEY_ASTEROID  # Temporary!

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.key = None
        if self.LOCKED_DOCK:
            if not self.KEY_COLLECT_FX:
                raise Exception('Dockable locked base have no fx for key %s' % self.__class__.__name__)

            self.key = self.load_keys()

    def load_keys(self):
        key_name = MS(
            f'Ключ «{self.get_space_name().get_ru()}»',
            f'Key for {self.get_name().get_en()}'
        )
        key_desc = MS(
            InfocardBuilder.build_equip_infocard(
                key_name.get_ru(),
                [
                    f'Открывает доступ к объекту «{self.get_space_name().get_ru()}» в системе {self.system.get_ru_name()}.',
                    'После использования ключ можно продать. При необходимости вы сможете добыть его снова.'
                ]
            ),
            InfocardBuilder.build_equip_infocard(
                key_name.get_en(),
                [
                    f'Opens access to {self.get_space_name().get_en()} in {self.system.get_en_name()} system',
                    'You can sell the key after use. You can always obtain it again if needed.'
                ]
            )
        )

        locked_bases = [
            self.get_inspace_nickname(),
            self.get_second_inspace_nickname(),
        ]
        unlocks_bases = []

        if self.MAKE_KEYS:
            unlocks_bases += [
                self.get_inspace_nickname(),
                self.get_second_inspace_nickname(),
            ]

        if self.ALLOW_UNLOCK_FIRST_GATE:
            unlocks_bases.append(
                self.get_inspace_nickname()
            )

        if self.ALLOW_UNLOCK_SECOND_GATE:
            unlocks_bases.append(
                self.get_second_inspace_nickname()
            )

        if self.UNLOCK_ANOTHER_DANGEON_TLR is not None:
            another_tlr = self.system.get_static_by_class(self.UNLOCK_ANOTHER_DANGEON_TLR)

            if another_tlr.ALLOW_UNLOCK_FIRST_GATE:
                unlocks_bases.append(
                    another_tlr.get_inspace_nickname()
                )

            if another_tlr.ALLOW_UNLOCK_SECOND_GATE:
                unlocks_bases.append(
                    another_tlr.get_second_inspace_nickname()
                )

        return LockedDockKey(
            system=self.system,
            locked_bases=locked_bases,
            unlocks_bases=unlocks_bases,
            key_archetype_nickname=self.get_key_archetype_name(),
            key_fx=self.KEY_COLLECT_FX,
            key_icon=Icon.get_icon_path('commod_tradelaneparts.3db', IconProps.NN_ICONS),
            key_name=key_name,
            key_description=key_desc,
        )

    def get_key_archetype_name(self):
        return f'key_{self.get_inspace_nickname()}_unlock'

    def get_key(self):
        if not self.LOCKED_DOCK:
            raise Exception(f'Dockable {self} have no keys')
        return self.key

    def get_key_name(self):
        if not self.key:
            raise Exception('this base could not be locked')

        return self.key.get_equip_name()

    def get_system_content(self):
        system_name = self.system.NAME
        name1 = self.get_inspace_nickname()
        name2 = self.get_second_inspace_nickname()
        pos1 = self.get_position()
        rot1 = self.get_rotate()
        pos2 = self.get_second_position()
        rot2 = self.get_second_rotate()
        return f'''
[Object]
nickname = {name1}
ids_name = 068025
pos = {pos1[0]:0.2f}, {pos1[1]:0.2f}, {pos1[2]:0.2f}
rotate = {rot1[0]:0.2f}, {rot1[1]:0.2f}, {rot1[2]:0.2f}
archetype = {self.ARCHETYPE}
jump_effect = jump_effect_dangeon_tlr
ids_info = 068003
goto = {system_name}, {name2}, gate_tunnel_airlock

[Object]
nickname = {name2}
ids_name = 068025
pos = {pos2[0]:0.2f}, {pos2[1]:0.2f}, {pos2[2]:0.2f}
rotate = {rot2[0]:0.2f}, {rot2[1]:0.2f}, {rot2[2]:0.2f}
archetype =  {self.ARCHETYPE}
jump_effect = jump_effect_dangeon_tlr
ids_info = 068003
goto = {system_name}, {name1}, gate_tunnel_airlock
 '''

    def get_inspace_nickname(self):
        return '{system_name}_dangeon_tlr_{index}'.format(system_name=self.system.NAME, index=self.INDEX)

    def get_second_inspace_nickname(self):
        return '{system_name}_dangeon_tlr_{index}'.format(system_name=self.system.NAME, index=self.TARGET_INDEX)

    def get_second_full_alias(self):
        return self.FULL_ALIAS_TEMPLATE.format(
            alias=self.get_alias(),
            index=self.TARGET_INDEX,
        )

    def get_second_position(self):
        return self.system.template.get_item_pos(self.get_second_full_alias())

    def get_second_rotate(self):
        return self.system.template.get_item_rotate(self.get_second_full_alias())


class GenericSphere(StaticObject):
    SPHERE_RADIUS = None

    DRAG_ZONE_NAME_TEMPLATE = 'Zone_{parent}_drag'
    DEATH_ZONE_NAME_TEMPLATE = 'Zone_{parent}_death'

    ATMOSPHERE_SPACEDUST = None
    ATMOSPHERE_SPACEDUST_MAXPARTICLES = None

    DRAG_ZONE_INTERFERENCE = 0.001
    DAMAGE_ZONE_DAMAGE = 200000000
    DAMAGE_ZONE_SORT = 99.5

    DRAG_MODIFIER = 1
    CRUISE_SPEED_LIMIT = None

    def get_sphere_radius(self):
        if not self.SPHERE_RADIUS:
            raise Exception('sphere radius isnt defined %s' % self.__class__.__name__)
        return self.SPHERE_RADIUS

    def get_atmosphere_range(self):
        raise NotImplementedError

    def get_drag_zone_size(self):
        raise NotImplementedError

    def get_death_zone_size(self):
        raise NotImplementedError

    def get_zones_force_position(self):
        return None

    def get_sphere_damage_zones(self):
        parent_name = self.get_inspace_nickname()
        drag_zone = DynamicSphereZone(
            system=self.system,
            space_nickname=self.DRAG_ZONE_NAME_TEMPLATE.format(parent=parent_name),
            position=self.get_zones_force_position(),
            alias=self.ALIAS,
            index=self.INDEX,
            size=self.get_drag_zone_size(),
            interference=self.DRAG_ZONE_INTERFERENCE,
            drag_modifier=self.DRAG_MODIFIER,
            cruise_speed_limit=self.CRUISE_SPEED_LIMIT,
            spacedust=self.ATMOSPHERE_SPACEDUST,
            spacedust_maxparticles=self.ATMOSPHERE_SPACEDUST_MAXPARTICLES,
            sort=self.DAMAGE_ZONE_SORT,
        )
        damage_zone = DynamicSphereZone(
            system=self.system,
            space_nickname=self.DEATH_ZONE_NAME_TEMPLATE.format(parent=parent_name),
            position=self.get_zones_force_position(),
            alias=self.ALIAS,
            index=self.INDEX,
            size=self.get_death_zone_size(),
            damage=self.DAMAGE_ZONE_DAMAGE,
        )
        return [drag_zone, damage_zone]

    def get_dynamic_zones(self):
        dynamic_zones = super().get_dynamic_zones()
        return dynamic_zones + self.get_sphere_damage_zones()


class Sun(GenericSphere, NamedObject):
    ALIAS = 'sun'
    RU_NAME = MS('Звезда', 'Star')

    ARCHETYPE = 'sun_2000'

    IDS_NAME = 253954
    IDS_INFO = 65541

    LOADOUT = None
    STAR = None
    ATMOSHPERE_RANGE = 11000
    DEATH_ZONE_SIZE = 7000
    DEATH_ZONE_DAMAGE = 200000000
    DRAG_ZONE_SIZE = 10500
    DRAG_MODIFIER = 5

    def get_new_name(self, space_name):
        return self.system.core.ids.space_misc.new_name(space_name)

    def get_new_info(self, space_info):
        return self.system.core.ids.space_misc.new_name(space_info)

    def get_atmosphere_range(self):
        return self.ATMOSHPERE_RANGE

    def get_drag_zone_size(self):
        return self.DRAG_ZONE_SIZE

    def get_death_zone_size(self):
        return self.DEATH_ZONE_SIZE

    def get_inspace_parameters(self):
        params = super().get_inspace_parameters()
        params.update({
            'star': self.STAR,
            'atmosphere_range': self.get_atmosphere_range(),
            'ids_name': self.get_ids_name(),
            'ids_info': self.get_ids_info(),
        })
        return params

    def get_inspace_nickname(self):
        return '{system_name}_sun_{index}'.format(system_name=self.system.NAME, index=self.INDEX)

    def get_first_description(self):
        if not self.RU_FIRST_DESCRIPTION:
            return self.system.core.get_next_desc('stars')
        return self.RU_FIRST_DESCRIPTION


class SunSmall(Sun):
    ARCHETYPE = 'sun_1000'
    RU_TYPE = MS('Звезда', 'Star')

    ATMOSHPERE_RANGE = 5000
    DEATH_ZONE_SIZE = 4000
    DEATH_ZONE_DAMAGE = 200000000
    DRAG_ZONE_SIZE = 6000
    DRAG_MODIFIER = 4


class Planet(GenericSphere, NamedObject):
    ALIAS = 'planet'
    RU_TYPE = MS('Планета', 'Planet')

    PLANET_RADIUSES = (1500, 2000, 2500, 3000, 4000, 5000)
    PLANET_CIRCLE_ARCHETYPE_TEMPLATE = 'planet_{radius}_circle'
    PLANET_CIRCLE_TEMPLATE = '''[Object]
nickname = {parent_planet}_planet_circle
pos = {position}
rotate = {rotate}
archetype = {circle_archetype}
{planet_spin}
parent = {parent_planet}'''

    PLANET_CIRCLE = True
    PLANET_CIRCLE_DEFAULT_ROTATE = (0, 30, 0)
    ATMOSPHERE_RANGE_APPEND = 350
    ATMOSPHERE_SPACEDUST = Dust.ATMOSPHERE
    ATMOSPHERE_SPACEDUST_MAXPARTICLES = 500
    DOCK_RING_OFFSET = 300
    DEATH_ZONE_APPEND = 150
    DRAG_ZONE_APPEND = 300
    PLANET_CIRCLE_Y_DRIFT = 10
    SPIN = 0.01
    DRAG_MODIFIER = 3

    RELATED_DOCK_RING = None
    DOUBLE_INFO = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.related_dock_ring = self.get_related_ring_obj()

        if self.related_dock_ring:
            self.related_dock_ring.set_related_planet(self)

    def have_dock_ring(self):
        return self.RELATED_DOCK_RING is not None

    def get_spin(self):
        if self.SPIN > 0:
            return f'0, {self.SPIN}, 0'
        return None

    def get_planet_circle(self):
        if not self.PLANET_CIRCLE:
            return

        if self.get_sphere_radius() not in self.PLANET_RADIUSES:
            raise Exception('planet %s have invalid radius' % self.__class__.__name__)

        pos_x, pos_y, pos_z = self.get_position()
        spin = ''
        spin_data = self.get_spin()
        if spin_data:
            spin = f'spin = {spin_data}'

        rotate = self.get_rotate()
        if sum(rotate) == 0:
            rotate = self.PLANET_CIRCLE_DEFAULT_ROTATE

        return self.PLANET_CIRCLE_TEMPLATE.format(
            parent_planet=self.get_inspace_nickname(),
            position='{}, {}, {}'.format(pos_x, pos_y+self.PLANET_CIRCLE_Y_DRIFT, pos_z),
            rotate='{}, {}, {}'.format(*rotate),
            circle_archetype=self.PLANET_CIRCLE_ARCHETYPE_TEMPLATE.format(radius=self.get_sphere_radius()),
            planet_spin=spin,
        )

    def get_sattelites(self):
        sattelites = []
        circle = self.get_planet_circle()
        if circle:
            sattelites.append(circle)
        return sattelites

    def get_inspace_nickname(self):
        return '{system_name}_planet_{index}'.format(system_name=self.system.NAME, index=self.INDEX)

    def get_related_ring_obj(self):
        if self.RELATED_DOCK_RING:
            return self.system.get_static_by_class(self.RELATED_DOCK_RING)

    def get_inspace_parameters(self):
        params = super().get_inspace_parameters()
        params['atmosphere_range'] = self.get_atmosphere_range()
        spin_data = self.get_spin()
        if spin_data:
            params['spin'] = spin_data

        params.update(self.get_simple_root_props())

        if related_dock_ring := self.get_related_ring_obj():
            params.update(related_dock_ring.get_raw_base_props())

        return params

    def get_atmosphere_range(self):
        return self.get_sphere_radius() + self.ATMOSPHERE_RANGE_APPEND

    def get_drag_zone_size(self):
        return self.get_sphere_radius() + self.DRAG_ZONE_APPEND

    def get_death_zone_size(self):
        return self.get_sphere_radius() + self.DEATH_ZONE_APPEND

    def get_position_for_dock_ring(self):
        pos_x, pos_y, pos_z = self.system.template.get_item_pos(self.RELATED_DOCK_RING.get_full_alias())
        planet_drift = self.SPHERE_RADIUS + self.DOCK_RING_OFFSET
        if self.RELATED_DOCK_RING.REL == LEFT:
            pos_x -= planet_drift
        elif self.RELATED_DOCK_RING.REL == RIGHT:
            pos_x += planet_drift
        elif self.RELATED_DOCK_RING.REL == TOP:
            pos_z -= planet_drift
        elif self.RELATED_DOCK_RING.REL == BOTTOM:
            pos_z += planet_drift

        return (pos_x, pos_y, pos_z)

    def get_zones_force_position(self):
        if self.RELATED_DOCK_RING is not None:
            return self.get_position_for_dock_ring()

    def get_position(self):
        if self.RELATED_DOCK_RING is not None:
            return self.get_position_for_dock_ring()
        else:
            return super().get_position()

    def get_space_name(self):
        if related_dock_ring := self.get_related_ring_obj():
            return related_dock_ring.get_name()

        return self.get_name()

    def get_first_description(self):
        if self.have_dock_ring():
            return MS(' ', ' ')  # Temporary empty!

        if self.ARCHETYPE.startswith('planet_ice'):
            return self.system.core.get_next_desc('planet_ice')

        if self.ARCHETYPE.startswith('planet_des'):
            return self.system.core.get_next_desc('planet_desert')

        if self.ARCHETYPE.startswith('planet_gas'):
            return self.system.core.get_next_desc('planet_gas')

        if (self.ARCHETYPE.startswith('planet_moonblu') or
                self.ARCHETYPE.startswith('planet_crater') or
                self.ARCHETYPE.startswith('planet_rckmnt')):
            return self.system.core.get_next_desc('planet_moon')

        if self.ARCHETYPE.startswith('planet_moonred') or self.ARCHETYPE.startswith('planet_rckdes'):
            return self.system.core.get_next_desc('planet_lava')

        if self.ARCHETYPE.startswith('planet_earth'):
            return self.system.core.get_next_desc('planet_terra')

        raise Exception(f'Planet {self} with archetype {self.ARCHETYPE} have no available description')


class NotDockableObject(StaticObject):
    DEFENCE_LEVEL = None
    RU_TYPE = MS('Нестыкуемый объект', 'Not dockable object')

    def get_root_props(self):
        return merge_props(self.get_simple_root_props())

    def get_inspace_nickname(self):
        return '{system_name}_{alias}_{index}'.format(
            system_name=self.system.NAME,
            alias=self.ALIAS,
            index=self.INDEX
        )


class StationRuins(NotDockableObject, NamedObject):
    RU_FIRST_DESCRIPTION = mineable_info.STATION_RUINS
    RU_TYPE = MS('Руины станции', 'Ruins of station')


class DockableReference(NotDockableObject, NamedObject):
    RU_TYPE = MS('Стыкуемый объект', 'Dockable object')
    REFERENCED_DOCKABLE = None

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if not self.REFERENCED_DOCKABLE:
            raise Exception(f'Referenced station {self} have not connected station')

        self.connected_dockable = self.system.get_system_object_instance(self.REFERENCED_DOCKABLE)

    def get_dock_props(self):
        return merge_props(self.get_raw_root_props())

    def get_raw_root_props(self):
        base_name = self.connected_dockable.get_base_nickname()
        return {
            'ids_name': self.get_ids_name(),
            'ids_info': self.get_ids_info(),
            'base': base_name,
            'dock_with': base_name,
            'reputation': self.get_space_faction_code(),
            'behavior': 'NOTHING',
        }


class TradePoint:
    def __init__(self, archetype, nickname, position):
        self.archetype = archetype
        self.nickname = nickname
        self.position = position


class DockableObject(NamedObject):
    ARCHETYPE = 'depot'
    KEY_ICON = None
    HACKING_ICON_PER_ARCHETYPE = {
        'suprise_rh_battleship': 'hack_rh_battleship.3db',
        'suprise_br_battleship': 'hack_br_battleship.3db',
        'suprise_ku_battleship': 'hack_ku_battleship.3db',
        'suprise_li_dreadnought': 'hack_li_dreadnought.3db',
        'suprise_or_osiris': 'hack_or_osiris.3db',
        'suprise_luxury_liner': 'hack_luxury_liner.3db',
        'suprise_prison_liner': 'hack_prison_liner.3db',
        'space_police01': 'hack_space_police01.3db',
        'freeport7_dock': 'hack_freeport7_dock.3db',
        'prison': 'hack_prison.3db',
        'solar_plant_old': 'hack_solar_plant.3db',
        'space_medium_control_tower': 'hack_xenos_control.3db',
    }

    DOUBLE_INFO = True
    INTERIOR_CLASS = interior.CustomFileInterior  # custom interior
    INTERIOR_EXTRA_ROOMS = []
    INTERIORS_FOLDER = 'GENERATED_INTERIORS'
    INTERIOR_CUSTOM_START_ROOM = None
    INTERIOR_EXTRA_ROOM_FILES = []
    DEALERS = None
    IS_BASE = True
    EQUIP_SET = None
    SHIP_SET = None
    BASE_INDEX = None
    WEAPON_FACTION = None
    MISC_EQUIP_TYPE = None
    EQUIP_FACTION = None
    MISC_EQUIP_GEN_TYPE = None
    BASE_PROPS = None
    SELL_AMMO = True
    DOCK_ONLY = False
    MSG_PREFIX = None
    RU_TYPE = MS('Стыкуемый объект', 'Dockable object')

    AUTOSAVE_FORBIDDEN = False

    INTERIOR_BG1 = None
    INTERIOR_BG2 = None
    BG1_KEY = 'terrain_tiny'
    BG2_KEY = 'terrain_sml'

    CALC_STORE = True

    # Physical cargo for contracts, separate from the commodity dealer.
    CARGO_MARKET = None
    CARGO_EXPORTS = ()
    CARGO_IMPORTS = ()
    HAVE_CHARACTERS = True

    ROOM_SUBFOLDER = None

    INTERIOR_DEFINITION_TEMPLATE = '''[Base]
nickname = {base_name}
system = {system_name}
strid_name = {ids_name}
file = {file_location}.ini
BGCS_base_run_by = W02bF44'''

    INTERIOR_LOCATION_GENERATED_TEMPLATE = 'Universe\\{interiors_folder}\\{interior_file_name}'
    INTERIOR_LOCATION_CUSTOM_TEMPLATE = 'Universe\\{system_root}\\{system_folder}\\{interior_file_name}'

    AUDIO_PREFIX = None
    SPACE_VOICE = None
    SPACE_COSTUME = None
    RANDOM_ROBOT = False
    ALLOW_SPACE_COSTUME = True

    DEFENCE_LEVEL = DEFENCE_MEDIUM

    TRADE_DEPOT_ARCHETYPES = []
    TRADE_POINT_ARCHETYPE: diversion.TradingTerminal = diversion.TradingTerminal

    TRADE_POINTS_OFFSETS = []
    TRADE_POINT_Y = -500
    TRADE_POINT_Z = 1000
    TRADE_POINT_ORIENTS = [45, 135, 225, 315]
    TRADE_POINT_ADJUST_ROOT_ORIENT = False
    TRADE_POINTS_ORIENT_COUNT = 0
    TRADE_POINT_RANDOM = False
    TRADE_POINT_SIDES = False
    TRADE_POINT_EMPTY_ARCHETYPE = None
    USE_PROD_COMMODITIES = True

    TRADE_MISSION_BY_ITSELF = False
    TRADE_MISSION_BY_TRADE_POINT = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if not self.BASE_INDEX:
            raise Exception('Dockable base have no base index %s' % self.__class__.__name__)

        self.base = None

        self.interior = None
        if self.INTERIOR_CLASS:
            subfolder = self.ROOM_SUBFOLDER if self.ROOM_SUBFOLDER else self.system.ROOM_SUBFOLDER
            self.interior = self.INTERIOR_CLASS(self, subfolder)

        self.key = None
        if self.LOCKED_DOCK:
            if not self.KEY_COLLECT_FX:
                raise Exception('Dockable locked base have no fx for key %s' % self.__class__.__name__)

            self.key = self.load_key()

        self.trade_points = []

    def get_key_icon(self):
        if self.KEY_ICON:
            return Icon.get_icon_path(self.KEY_ICON, IconProps.STATIONS)

        archetype = self.get_archetype()
        if archetype in self.HACKING_ICON_PER_ARCHETYPE:
            icon = self.HACKING_ICON_PER_ARCHETYPE[archetype]
            return Icon.get_icon_path(icon, IconProps.HACKING)

        return LockedDockKey.DEFAULT_ICON

    def load_key(self):
        key_name = MS(
            f'Ключ «{self.get_space_name().get_ru()}»',
            f'Key for {self.get_name().get_en()}'
        )
        key_desc = MS(
            InfocardBuilder.build_equip_infocard(
                key_name.get_ru(),
                [
                    f'Открывает доступ к объекту «{self.get_space_name().get_ru()}» в системе {self.system.get_ru_name()}.',
                    'После использования ключ можно продать. При необходимости вы сможете добыть его снова.'
                ]
            ),
            InfocardBuilder.build_equip_infocard(
                key_name.get_en(),
                [
                    f'Opens access to {self.get_space_name().get_en()} in {self.system.get_en_name()} system',
                    'You can sell the key after use. You can always obtain it again if needed.'
                ]
            )
        )

        return LockedDockKey(
            system=self.system,
            locked_bases=[self.get_inspace_nickname()],
            unlocks_bases=[self.get_inspace_nickname()],
            key_archetype_nickname=self.get_key_archetype_name(),
            key_fx=self.KEY_COLLECT_FX,
            key_icon=self.get_key_icon(),
            key_name=key_name,
            key_description=key_desc,
        )

    def get_key_archetype_name(self):
        return f'key_{self.get_base_nickname()}_unlock'

    def get_key_help_zone(self, nickname, position, size):
        return DynamicSphereZone(
            system=self.system,
            space_nickname=f'Zone_{nickname}_key',
            alias=self.ALIAS,
            index=self.INDEX,
            position=position,
            size=size,
            merged_params=f'help_object = {self.get_inspace_nickname()}',
        )

    def get_key(self):
        if not self.LOCKED_DOCK:
            raise Exception(f'Dockable {self} have no keys')
        return self.key

    def get_key_name(self):
        if not self.key:
            raise Exception(f'Base {self} could not be locked')

        return self.key.get_equip_name()

    def get_second_description(self):
        if info := getattr(dockable_info, self.get_base_nickname(), None):
            return info

        return MS(' ', ' ')  # empty

    def get_weapon_faction(self):
        return self.WEAPON_FACTION

    def get_equip_type(self):
        if self.MISC_EQUIP_TYPE:
            return self.MISC_EQUIP_TYPE
        elif self.MISC_EQUIP_GEN_TYPE:
            if not self.EQUIP_FACTION:
                raise Exception(f'base {self.get_base_nickname()} have no equip set')

            return TYPE_PER_GEN_TYPE[self.EQUIP_FACTION][self.MISC_EQUIP_GEN_TYPE]

        raise Exception(f'base {self.get_base_nickname()} have no any equip type')

    def set_base(self, base):
        self.base = base

    def get_base(self):
        return self.base

    def get_refer_msg(self):
        return self.MSG_PREFIX if self.MSG_PREFIX else self.get_base_nickname()

    def get_audio_prefix(self):
        return self.AUDIO_PREFIX if self.AUDIO_PREFIX else self.get_base_msg()

    def get_base_msg(self):
        return f'gcs_refer_base_{self.get_refer_msg()}'

    def get_base_msg_relative(self):
        return f'gcs_refer_base_{self.get_refer_msg()}-'

    def get_ru_name(self):
        return self.RU_NAME

    def get_inspace_nickname(self):
        return '{system_name}_{base_index:02d}'.format(system_name=self.system.NAME, base_index=self.BASE_INDEX)

    def get_base_nickname(self):
        return '{system_name}_{base_index:02d}_base'.format(system_name=self.system.NAME, base_index=self.BASE_INDEX)

    def get_interior_file_name(self):
        return 'gen_{base_nickname}'.format(base_nickname=self.get_base_nickname())

    def get_interior_content(self):
        if not self.interior:
            raise Exception('Impossible to load interior for dockable base %s' % self.__class__.__name__)

        return self.interior.get_base_info()

    def get_interior_definition(self):
        file_location = (
            self.INTERIOR_LOCATION_CUSTOM_TEMPLATE.format(
                system_root=self.system.SYSTEMS_ROOT,
                system_folder=self.system.SYSTEM_FOLDER,
                interior_file_name=self.get_base_nickname(),
            )
            if self.interior.CUSTOM_INTERIOR_FILE else
            self.INTERIOR_LOCATION_GENERATED_TEMPLATE.format(
                interiors_folder=self.INTERIORS_FOLDER,
                interior_file_name=self.get_interior_file_name(),
            )
        )

        definition = [
            self.INTERIOR_DEFINITION_TEMPLATE.format(
                base_name=self.get_base_nickname(),
                system_name=self.system.NAME,
                ids_name=self.get_base_string_id(),
                file_location=file_location,
            )
        ]
        if self.INTERIOR_BG1:
            definition.append('{} = {}'.format(self.BG1_KEY, self.INTERIOR_BG1))
        if self.INTERIOR_BG2:
            definition.append('{} = {}'.format(self.BG2_KEY, self.INTERIOR_BG2))
        if self.AUTOSAVE_FORBIDDEN is True:
            definition.append('autosave_forbidden = true')

        return SINGLE_DIVIDER.join(definition)

    def get_extra_rooms(self):
        if not self.interior:
            return []
        return self.interior.get_extra_rooms()

    def get_mbases_content(self):
        if not self.interior:
            raise Exception('%s have not interior' % self.__class__.__name__)
        return self.interior.get_mbase()

    def get_raw_root_props(self):
        base_name = self.get_base_nickname()
        return {
            'ids_name': self.get_ids_name(),
            'ids_info': self.get_ids_info(),
            'base': base_name,
            'reputation': self.get_space_faction_code(),
            'behavior': 'NOTHING',
        }

    def get_raw_base_props(self):
        base_name = self.get_base_nickname()
        return {
            'base': base_name,
            'reputation': self.get_space_faction_code(),
            'behavior': 'NOTHING',
        }

    def get_root_props(self):
        return merge_props(self.get_raw_root_props())

    def get_dock_props(self):
        base_name = self.get_base_nickname()
        props = {
            'ids_name': self.get_ids_name(),
            'ids_info': self.get_ids_info(),
            'dock_with': base_name,
            'reputation': self.get_space_faction_code(),
            'behavior': 'NOTHING',
        }
        if not self.DOCK_ONLY:
            props['base'] = base_name

        if self.ALLOW_SPACE_COSTUME:
            if self.RANDOM_ROBOT:
                props['voice'] = SpaceVoice.VOICE_ROBOT_RU if self.system.core.russian else SpaceVoice.VOICE_ROBOT_EN
                props['space_costume'] = SpaceCostume.random_robot()
            else:
                base_faction = self.get_faction()

                if base_faction.is_pirate():
                    costume = self.system.char_factory.get_pirate(base_faction.get_costume())
                elif base_faction.is_military():
                    costume = self.system.char_factory.get_military(base_faction.get_costume())
                elif base_faction.is_civilian():
                    costume = self.system.char_factory.get_peasant(base_faction.get_costume())
                else:
                    costume = self.system.char_factory.get_journeyman(base_faction.get_costume())

                props['space_costume'] = costume.get_space_config()

                if costume.is_male:
                    if self.system.core.russian:
                        props['voice'] = SpaceVoice.VOICE_MALE_RU
                    else:
                        props['voice'] = SpaceVoice.VOICE_MALE_EN
                else:
                    if self.system.core.russian:
                        props['voice'] = SpaceVoice.VOICE_FEMALE_RU
                    else:
                        props['voice'] = SpaceVoice.VOICE_FEMALE_EN

        return SINGLE_DIVIDER.join(['{} = {}'.format(key, value) for key, value in props.items()])

    def have_bar(self):
        return self.interior.have_bar()

    def have_equip_dealer(self):
        if not self.interior.have_equip():
            return False

        if not self.EQUIP_SET:
            raise Exception('Base %s have no equip set for equip dealer' % self.__class__.__name__)

        return True

    def have_trader(self):
        if not self.interior.have_trader():
            return False

        if not self.BASE_PROPS:
            raise Exception('Base %s have no defined economics base props' % self.__class__.__name__)

        return True

    def have_ship_parking(self):
        if not self.IS_BASE or self.is_story() or self.system.IS_STORY:
            return False

        return self.have_bar() and self.have_shipdealer()

    def have_shipdealer(self):
        if not self.interior.have_shipdealer():
            return False

        if not self.SHIP_SET:
            raise Exception('Base %s have no ship set for ship dealer' % self.__class__.__name__)

        return True

    def get_main_rotate(self):
        raise NotImplementedError

    def get_sattelites(self):
        satts = super().get_sattelites()
        if self.TRADE_POINTS_ORIENT_COUNT > 0:
            return self.get_trade_points_orient()
        return satts

    def have_trade_missions(self):
        return self.TRADE_MISSION_BY_ITSELF or self.TRADE_MISSION_BY_TRADE_POINT

    def get_player_trade_point(self):
        if not self.have_trade_missions():
            return None

        return self.trade_points[0]

    def add_trade_point(self, point):
        self.trade_points.append(point)

    def get_trade_points(self):
        return self.trade_points

    def get_trade_points_front(self):
        space_objects = []
        root_name = self.get_space_object_name()
        root_pos = self.get_position()
        main_rotate = self.get_main_rotate()
        rel = self.get_rel()

        i = 1
        for fixture_offset in self.TRADE_POINTS_OFFSETS:
            if main_rotate != 0:
                fixture_offset = relocate_point(fixture_offset, rotate_y=main_rotate)

            if rel in [RIGHT, LEFT]:
                fixture_pos = [
                    root_pos[0] + fixture_offset[0],
                    root_pos[1] + fixture_offset[1],
                    root_pos[2] + fixture_offset[2],
                ]
            else:
                fixture_pos = [
                    root_pos[0] + fixture_offset[0],
                    root_pos[1] + fixture_offset[1],
                    root_pos[2] - fixture_offset[2],
                ]

            point_object_name = f'{root_name}_tr_point{i}'
            point_arch = self.TRADE_POINT_ARCHETYPE.get_real_archetype(i)

            self.add_trade_point(TradePoint(point_arch, point_object_name, fixture_pos))

            space_objects.append(f'''[Object]
nickname = {point_object_name}
pos = {fixture_pos[0]:0.7f}, {fixture_pos[1]:0.7f}, {fixture_pos[2]:0.7f} 
rotate = 0, {main_rotate}, 0
archetype = {point_arch}
ids_name = {self.system.core.store.get_depot_fixture_name_id()}
ids_info = {self.system.core.store.get_depot_fixture_info_id()}
behavior = NOTHING
reputation = {self.get_space_faction_code()}
dock_with = {self.get_base_nickname()}
''')

            empty_point_index = random.randint(1, len(self.TRADE_POINT_ARCHETYPE.TRANSPORT_POINTS))

            j = 1
            for fixture_point in self.TRADE_POINT_ARCHETYPE.TRANSPORT_POINTS:
                break  # ignore
                depot_archetype: diversion.TradingTrain = (
                    self.TRADE_POINT_EMPTY_ARCHETYPE
                    if j == empty_point_index else
                    random.choice(self.TRADE_DEPOT_ARCHETYPES)
                )

                if depot_archetype is not None:

                    point_init_pos = [
                        fixture_point,
                        0,
                        depot_archetype.FRONT_OFFSET
                    ]
                    if main_rotate != 0:
                        point_init_pos = relocate_point(point_init_pos, rotate_y=-main_rotate)

                    point_pos = [
                        point_init_pos[0] + fixture_pos[0],
                        point_init_pos[1] + fixture_pos[1],
                        point_init_pos[2] + fixture_pos[2],
                    ]

                    obj = f'''[Object]
nickname = {root_name}_tr_point{i}_moor_obj{j}
pos = {point_pos[0]:0.7f}, {point_pos[1]:0.7f}, {point_pos[2]:0.7f} 
rotate = 0, {main_rotate}, 0
archetype = {depot_archetype.ARCHETYPE}
loadout = {depot_archetype.LOADOUT}
behavior = NOTHING
'''
                    if not depot_archetype.EMPTY:
                        faction = self.get_faction()
                        comm_alias = random.choice(
                            faction.COMMODITY_PRODS if self.USE_PROD_COMMODITIES else faction.COMMODITY
                        )
                        commodity = self.system.core.store.get_by_name(comm_alias)
                        obj += f'{SINGLE_DIVIDER}loadout = {depot_archetype.get_loadout_name(commodity)}'
                        obj += f'{SINGLE_DIVIDER}reputation = {self.get_space_faction_code()}'

                        ids_name = commodity.get_depot_name(depot_archetype.ARCHETYPE)
                        obj += f'{SINGLE_DIVIDER}ids_name = {ids_name}'
                        obj += f'{SINGLE_DIVIDER}ids_info = {self.system.core.store.get_legal_depot_id()}'

                    space_objects.append(obj)

                j += 1

            i += 1

        return space_objects

    def get_trade_points_orient(self):
        if len(self.TRADE_POINT_ORIENTS) == 0:
            return []

        space_objects = []
        root_name = self.get_space_object_name()
        root_pos = self.get_position()

        if self.TRADE_POINTS_ORIENT_COUNT > 1 and self.TRADE_POINT_RANDOM is True:
            raise Exception(f'Point of {self} cannot be random')

        if self.TRADE_POINT_SIDES is True and self.TRADE_POINTS_ORIENT_COUNT != 2:
            raise Exception(f'Point of {self} cannot be used with sides')

        orients = self.TRADE_POINT_ORIENTS.copy()

        root_or = self.get_rotate()[1]

        if self.TRADE_POINT_ADJUST_ROOT_ORIENT:
            orients = [o+root_or for o in orients]

        if self.TRADE_POINT_RANDOM:
            random.shuffle(orients)
        if self.TRADE_POINT_SIDES:
            orients = [orients[0], orients[2]]

        i = 1
        for fixture_orient in orients:
            if i > self.TRADE_POINTS_ORIENT_COUNT:
                break

            fixture_offset = [
                0, self.TRADE_POINT_Y, self.TRADE_POINT_Z
            ]
            fixture_offset = relocate_point(fixture_offset, rotate_y=fixture_orient)

            fixture_pos = [
                root_pos[0] + fixture_offset[0],
                root_pos[1] + fixture_offset[1],
                root_pos[2] + fixture_offset[2],
            ]

            point_object_name = f'{root_name}_tr_point{i}'
            point_arch = self.TRADE_POINT_ARCHETYPE.get_real_archetype(i)

            self.add_trade_point(TradePoint(point_arch, point_object_name, fixture_pos))

            space_objects.append(f'''[Object]
nickname = {point_object_name}
pos = {fixture_pos[0]:0.2f}, {fixture_pos[1]:0.2f}, {fixture_pos[2]:0.2f} 
rotate = 0, {-fixture_orient}, 0
archetype = {point_arch}
ids_name = {self.system.core.store.get_depot_fixture_name_id()}
ids_info = {self.system.core.store.get_depot_fixture_info_id()}
behavior = NOTHING
reputation = {self.get_space_faction_code()}
dock_with = {self.get_base_nickname()}
''')

            empty_point_index = random.randint(1, len(self.TRADE_POINT_ARCHETYPE.TRANSPORT_POINTS))

            j = 1
            for fixture_point in self.TRADE_POINT_ARCHETYPE.TRANSPORT_POINTS:
                break  # ignore
                depot_archetype: diversion.TradingTrain = (
                    self.TRADE_POINT_EMPTY_ARCHETYPE
                    if j == empty_point_index else
                    random.choice(self.TRADE_DEPOT_ARCHETYPES)
                )

                if depot_archetype is not None:

                    point_init_pos = [
                        fixture_point,
                        0,
                        depot_archetype.FRONT_OFFSET
                    ]
                    point_init_pos = relocate_point(point_init_pos, rotate_y=fixture_orient)

                    point_pos = [
                        point_init_pos[0] + fixture_pos[0],
                        point_init_pos[1] + fixture_pos[1],
                        point_init_pos[2] + fixture_pos[2],
                    ]

                    obj = f'''[Object]
nickname = {root_name}_tr_point{i}_moor_obj{j}
pos = {point_pos[0]:0.7f}, {point_pos[1]:0.7f}, {point_pos[2]:0.7f}
rotate = 0, {-fixture_orient}, 0
archetype = {depot_archetype.ARCHETYPE}
loadout = {depot_archetype.LOADOUT}
behavior = NOTHING
'''
                    if not depot_archetype.EMPTY:
                        faction = self.get_faction()
                        comm_alias = random.choice(
                            faction.COMMODITY_PRODS if self.USE_PROD_COMMODITIES else faction.COMMODITY
                        )
                        commodity = self.system.core.store.get_by_name(comm_alias)
                        obj += f'{SINGLE_DIVIDER}loadout = {depot_archetype.get_loadout_name(commodity)}'
                        obj += f'{SINGLE_DIVIDER}reputation = {self.get_space_faction_code()}'

                        ids_name = commodity.get_depot_name(depot_archetype.ARCHETYPE)
                        obj += f'{SINGLE_DIVIDER}ids_name = {ids_name}'
                        obj += f'{SINGLE_DIVIDER}ids_info = {self.system.core.store.get_legal_depot_id()}'
                    space_objects.append(obj)

                j += 1

            i += 1

        return space_objects


class Dockring(DockableObject):
    ALIAS = 'dockring'
    ARCHETYPE = 'dock_ring'
    REL_DRIFT = 1000
    REL_APPEND = 3000
    DOCK_ONLY = True
    DOUBLE_INFO = True
    RU_TYPE = MS('Стыковочное кольцо', 'Docking ring')

    DOCKING_FIXTURE_TEMPLATE = '''[Object]
nickname = {parent_object}_docking_fixture_1
ids_name = 253953
pos = {pos}
rotate = {rotate}
archetype = docking_fixture
ids_info = 238152
dock_with = {parent_base}
reputation = {reputation}
behavior = NOTHING
'''

    INTERIOR_CLASS = None  # should be overrided

    AUDIO_PREFIX = None  # should be overrided

    Y_ROTATE_PER_REL = {
        LEFT: 90,
        RIGHT: -90,
        TOP: 0,
        BOTTOM: 180,
    }

    FIXTURE_POSITION_APPEND = (0, 350, 0)
    HAVE_FIXTURE = True

    DEFENCE_ZONE_SIZE = 5000
    DEFENCE_LEVEL = DEFENCE_HIGH
    DEFENCE_ZONE_BACKDRIFT = 2000
    USE_LIFTER = True

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.related_planet = None

    def get_related_planet(self):
        return self.related_planet

    def set_related_planet(self, planet):
        self.related_planet = planet

    def get_infocard_map(self):
        if self.related_planet:
            return f'Map = {self.related_planet.get_ids_info1()}, {self.get_ids_info2()}'

    def get_main_rotate(self):
        return self.Y_ROTATE_PER_REL[self.REL]

    def get_rotate(self):
        return (0, self.get_main_rotate(), 0)

    def get_interior_content(self):
        raise Exception('Interior for dock ring planets should be only manual created')

    def get_sattelites(self):
        position = self.get_position()

        sattelites = super().get_sattelites()

        # DOCKING FIXTURE

        fixture_position = (
            self.FIXTURE_POSITION_APPEND[0] + position[0],
            self.FIXTURE_POSITION_APPEND[1] + position[1],
            self.FIXTURE_POSITION_APPEND[2] + position[2],
        )

        sattelites.append(
            self.DOCKING_FIXTURE_TEMPLATE.format(
                parent_object=self.get_space_object_name(),
                pos='{}, {}, {}'.format(*fixture_position),
                rotate='{}, {}, {}'.format(*self.get_rotate()),
                parent_base=self.get_base_nickname(),
                reputation=self.get_space_faction_code(),
            )
        )

        sattelites.extend(
            self.get_trade_points_front()
        )

        return sattelites

    def get_space_name(self):
        return MS('Стыковочное кольцо', 'Docking ring')

    def get_tradelane_ids_name(self):
        return self.related_planet.get_ids_name()

    def get_base_string_id(self):
        if self.related_planet:
            return self.related_planet.get_ids_name()
        return self.get_ids_name()


class LargePlanetDockring(Dockring):
    BASE_PROPS = meta.LargePlanet()
    MISC_EQUIP_GEN_TYPE = GEN_PIRATE
    EQUIP_SET = markets.MainPlanetSet
    RU_TYPE = MS('Многонаселённая планета', 'High-populated planet')

    TRADE_POINTS_OFFSETS = [
        [500, 200, -150],
        [-500, 200, -150],
        [500, -200, -150],
        [-500, -200, -150],
    ]
    TRADE_DEPOT_ARCHETYPES = [diversion.TradingTrain,
                              diversion.TradingLargeTransport,
                              diversion.TradingTrainCargo]
    TRADE_POINT_EMPTY_ARCHETYPE = diversion.TradingTrainCargoEmpty
    USE_PROD_COMMODITIES = False


class MiningPlanetDockring(Dockring):
    BASE_PROPS = meta.MiningPlanet()
    EQUIP_SET = markets.CivPlanetSet
    MISC_EQUIP_GEN_TYPE = GEN_CIV
    RU_TYPE = MS('Добывающая планета', 'Mining planet')

    TRADE_POINTS_OFFSETS = [
        [500, 200, -150],
        [-500, 200, -150],
        [500, -200, -150],
        [-500, -200, -150],
    ]
    TRADE_DEPOT_ARCHETYPES = [diversion.TradingLargeTransport, diversion.TradingSmallTransport]


class ResortPlanetDockring(Dockring):
    BASE_PROPS = meta.ResortPlanet()
    EQUIP_SET = markets.CivPlanetSet
    MISC_EQUIP_GEN_TYPE = GEN_CIV
    RU_TYPE = MS('Курорт', 'Resort')

    TRADE_POINTS_OFFSETS = [
        [500, -100, -150],
        [-500, -100, -150],
    ]
    TRADE_DEPOT_ARCHETYPES = [diversion.TradingSmallTransport]


class WaterPlanetDockring(Dockring):
    BASE_PROPS = meta.WaterPlanet()
    EQUIP_SET = markets.CivPlanetSet
    MISC_EQUIP_GEN_TYPE = GEN_CIV
    RU_TYPE = MS('Планета с водяными платформами', 'Planet with water platforms')

    TRADE_POINTS_OFFSETS = [
        [500, -100, -150],
        [-500, -100, -150],
    ]
    TRADE_DEPOT_ARCHETYPES = [diversion.TradingSmallTransport]


class Station(DockableObject):
    ALIAS = 'station'
    BASE_PROPS = meta.SpaceStation()
    EQUIP_SET = markets.StationSet
    MISC_EQUIP_GEN_TYPE = GEN_CIV
    RU_TYPE = MS('Станция', 'Station')

    TRADE_POINT_Y = -700
    TRADE_POINT_Z = 1000


class MilitaryStation(Station):
    TRADE_POINTS_ORIENT_COUNT = 2
    TRADE_POINT_RANDOM = False


class ProductionStation(Station):
    TRADE_POINTS_ORIENT_COUNT = 4
    TRADE_POINT_RANDOM = False


class LargeStation(Station):
    EQUIP_SET = markets.LargeStationSet
    MISC_EQUIP_GEN_TYPE = GEN_MAIN
    RU_TYPE = MS('Большая станция', 'Large station')
    TRADE_POINTS_ORIENT_COUNT = 4
    TRADE_POINT_RANDOM = False


class TradelaneSupportStation(Station):
    BASE_PROPS = meta.TradelaneSupportStation()
    RU_TYPE = MS('Станция поддержки торговых путей', 'Tradelane support station')


class ResearchStation(Station):
    BASE_PROPS = meta.Research()
    EQUIP_SET = markets.ResearchSet
    MISC_EQUIP_GEN_TYPE = GEN_CIV
    RU_TYPE = MS('Исследовательская станция', 'Research station')
    TRADE_POINT_Y = -1000
    TRADE_POINT_Z = 0
    TRADE_POINT_RANDOM = True
    TRADE_POINTS_ORIENT_COUNT = 1


class GasMiningStation(Station):
    BASE_PROPS = meta.GasMiningStation()
    RU_TYPE = MS('Газодобывающая станция', 'Gas mining station')
    TRADE_POINTS_ORIENT_COUNT = 2


class RoidMinerStation(Station):
    BASE_PROPS = meta.RoidMiningStation()
    RU_TYPE = MS('Станция обеспечения добычи руды', 'Roid mining support station')

    TRADE_POINTS_ORIENT_COUNT = 2
    TRADE_POINT_RANDOM = False
    TRADE_POINT_SIDES = True
    TRADE_POINT_Y = -1000


class AbandonedAsteroid(DockableObject):
    AUDIO_PREFIX = SpaceVoice.RESEARCH_BASE
    RANDOM_ROBOT = True
    BASE_PROPS = meta.LockedAsteroid()
    EQUIP_SET = None
    SELL_AMMO = False
    KEY_ICON = 'key_asteroid_base.3db'
    KEY_COLLECT_FX = nn.FX_GOT_KEY_ASTEROID
    RU_FIRST_DESCRIPTION = mineable_info.ASTEROID_ROCK
    FORCE_FACTION = faction.Unknown
    DEFENCE_LEVEL = None
    RU_TYPE = MS('Заброшенная астероидная база', 'Abandoned asteroid base')


class AbandonedAsteroidIce(DockableObject):
    AUDIO_PREFIX = SpaceVoice.RESEARCH_BASE
    RANDOM_ROBOT = True
    BASE_PROPS = meta.LockedAsteroid()
    SELL_AMMO = False
    EQUIP_SET = None
    KEY_ICON = 'key_ice_base.3db'
    KEY_COLLECT_FX = nn.FX_GOT_KEY_ASTEROID
    RU_FIRST_DESCRIPTION = mineable_info.ASTEROID_ICE
    FORCE_FACTION = faction.Unknown
    DEFENCE_LEVEL = None
    RU_TYPE = MS('Заброшенная астероидная база', 'Abandoned asteroid base')


class GasMinerOld(Station):
    RANDOM_ROBOT = True
    SELL_AMMO = False
    EQUIP_SET = None
    AUDIO_PREFIX = SpaceVoice.GAS_MINER
    KEY_ICON = 'key_gas_miner.3db'
    KEY_COLLECT_FX = nn.FX_GOT_KEY_GAS_MINER
    RU_FIRST_DESCRIPTION = mineable_info.GAS_MINER_OLD
    DEFENCE_LEVEL = None
    RU_TYPE = MS('Газодобытчик', 'Gas Miner')


class SolarGen:
    def __init__(self, root):
        self.root = root
        self.loadout = None
        self.archetype = None

    def set_loadout(self, loadout):
        self.loadout = loadout

    def set_archetype(self, archetype):
        self.archetype = archetype

    def get_archetype(self):
        if self.archetype is None:
            raise Exception(f'SolarGen {self.root} have no archetype')
        return self.archetype

    def get_loadout(self):
        if self.loadout is None:
            raise Exception(f'SolarGen {self.root} have no loadout')
        return self.loadout

    def have_loadout(self):
        return self.loadout is not None

    def have_archetype(self):
        return self.archetype is not None


class SolarPlant(Station):
    ALIAS = 'solar'
    RANDOM_ROBOT = True
    BASE_PROPS = meta.LockedSolarPlant()
    SELL_AMMO = False
    KEY_ICON = 'key_solar_plant.3db'
    KEY_COLLECT_FX = nn.FX_GOT_KEY_STATION
    RU_FIRST_DESCRIPTION = mineable_info.SOLAR_PLANT
    FORCE_FACTION = faction.Unknown
    AUDIO_PREFIX = SpaceVoice.SOLAR_PLANT
    DEFENCE_LEVEL = None
    RU_TYPE = MS('Солнечный генератор', 'Solar Plant')

    CARGO_IMPORTS = [SOLAR_PLANT_PARTS, POWER_SOLAR_EMPTY]
    CARGO_EXPORTS = [POWER_SOLAR]

    GENS_COUNT = 8
    EMPTY_GENS = 4

    GEN_ARCHETYPE_NORMAL = 'solar_satellite_core'
    GEN_ARCHETYPE_ULTRA = 'solar_satellite_core_ultra'

    GEN_LOADOUT_EMPTY = 'solar_plant_activator00'
    GEN_LOADOUTS_LOADED = [
        'solar_plant_activator01',
        'solar_plant_activator02',
        'solar_plant_activator03',
    ]
    GEN_ORIENT_DRIFT = 5
    GEN_RADIUS_DRIFT = 150
    GEN_RADIUS = 1000
    GEN_HEIGHT_DRIFT = 100
    GEN_SINGLE_EQUIP = 'solar_satellite_generator'
    GEN_HARDPOINTS = ['HpGen01', 'HpGen02', 'HpGen03']

    def get_dynamic_zones(self):
        zones = super().get_dynamic_zones()
        if self.LOCKED_DOCK:
            zones.append(self.get_key_help_zone(
                nickname=self.get_inspace_nickname(),
                position=self.get_position(),
                size=self.GEN_RADIUS + self.GEN_RADIUS_DRIFT + 1000,
            ))
        return zones

    def get_ultra_loadout_name(self):
        return f'{self.get_base_nickname()}_gen_open_key'

    def get_gen_ultra_loadout(self):
        loadout = Loadout(loadout_nickname=self.get_ultra_loadout_name())
        base_key = self.get_key_name()
        loadout.add_cargo(base_key)

        if bool(random.getrandbits(1)):  # fast choice true / false
            loadout.add_equip(self.GEN_SINGLE_EQUIP, random.choice(self.GEN_HARDPOINTS))

        return loadout

    def get_loadouts(self):
        return [self.get_gen_ultra_loadout()]

    def get_sattelites(self):
        sattelites = super().get_sattelites()

        items = []
        for _ in range(self.GENS_COUNT):
            item = SolarGen(self)
            items.append(item)
            item.set_archetype(self.GEN_ARCHETYPE_NORMAL)

        winner = random.choice(items)
        winner.set_archetype(self.GEN_ARCHETYPE_ULTRA)
        winner.set_loadout(self.get_ultra_loadout_name())

        for item in random.choices(items, k=self.EMPTY_GENS):
            if item.have_loadout():
                continue
            item.set_loadout(self.GEN_LOADOUT_EMPTY)

        for item in items:
            if item.have_loadout():
                continue

            item.set_loadout(random.choice(self.GEN_LOADOUTS_LOADED))

        root_name = self.get_inspace_nickname()
        root_pos = self.get_position()

        orient = random.randint(0, 360)
        orient_step = 360 / self.GENS_COUNT

        i = 1
        for item in items:
            orient += random.randint(-self.GEN_ORIENT_DRIFT, self.GEN_ORIENT_DRIFT)
            radius = self.GEN_RADIUS + random.randint(-self.GEN_RADIUS_DRIFT, self.GEN_RADIUS_DRIFT)

            gen_pos = relocate_point([radius, 0, 0], rotate_y=orient)

            gen_pos = [
                root_pos[0] + gen_pos[0],
                root_pos[1] + gen_pos[1] + random.randint(-self.GEN_HEIGHT_DRIFT, self.GEN_HEIGHT_DRIFT),
                root_pos[2] + gen_pos[2]
            ]

            sattelites.append(f'''[Object]
nickname = {root_name}_storage{i:02d}
pos = {gen_pos[0]:0.3f}, {gen_pos[1]:0.3f}, {gen_pos[2]:0.3f} 
rotate = 0, {random.randint(0, 360)}, 0
archetype = {item.get_archetype()}
loadout = {item.get_loadout()}
''')

            orient += orient_step

            i += 1

        return sattelites













class RoidMiner(Station):
    RANDOM_ROBOT = True
    ROTATE_RANDOM = False
    BASE_PROPS = meta.LockedRoidMiner()
    SELL_AMMO = False
    EQUIP_SET = None
    KEY_ICON = 'key_roid_miner.3db'
    KEY_COLLECT_FX = nn.FX_GOT_KEY_ROID_MINER
    RU_FIRST_DESCRIPTION = mineable_info.ROID_MINER
    AUDIO_PREFIX = SpaceVoice.ROID_MINER
    DEFENCE_LEVEL = None
    RU_TYPE = MS('Рудодобывающее судно', 'Roid Mining Vessel')

    ASTEROID_OFFSET = (0, 5, -235)
    ASTEROID_ROTATE = (145, -30, 34)
    ASTEROID_ARCHETYPE = 'om15_mining_asteroid'

    ASTEROID_TEMPLATE = '''[Object]
nickname = {parent_roidminer}_ast
pos = {position}
rotate = {rotate}
archetype = {archetype}
visit = 128'''


    def get_asteroid(self):
        pos_x, pos_y, pos_z = self.get_position()
        offset_x, offset_y, offset_z = self.ASTEROID_OFFSET

        return self.ASTEROID_TEMPLATE.format(
            parent_roidminer=self.get_inspace_nickname(),
            position='{}, {}, {}'.format(pos_x+offset_x, pos_y+offset_y, pos_z+offset_z),
            rotate='{}, {}, {}'.format(*self.ASTEROID_ROTATE),
            archetype=self.ASTEROID_ARCHETYPE,
        )


    def get_sattelites(self):
        return super().get_sattelites() + [self.get_asteroid()]

    def get_rotate(self):
        return 0, 0, 0


class DebrisManufactoring(Station):
    AUDIO_PREFIX = SpaceVoice.FACTORY
    RANDOM_ROBOT = True
    BASE_PROPS = meta.LockedSmelter()
    SELL_AMMO = False
    EQUIP_SET = None
    KEY_ICON = 'key_smelter.3db'
    KEY_COLLECT_FX = nn.FX_GOT_KEY_FACTORY
    RU_FIRST_DESCRIPTION = mineable_info.DEBRIS_MANUFACTORING
    DEFENCE_LEVEL = None
    RU_TYPE = MS('Промышленная платформа', 'Manufactoring platform')

    def get_cargo_pods(self):
        # Each half of the drum has four hardpoints.
        if len(self.CARGO_EXPORTS) not in (1, 2):
            raise ValueError(f'{self.get_space_object_name()} needs one or two drum commodities')

        store = self.system.core.store
        first = store.get_by_name(self.CARGO_EXPORTS[0])
        second = store.get_by_name(self.CARGO_EXPORTS[-1])
        pods = {}
        for index in range(1, 5):
            pods[f'HpCargo{index:02}'] = first
        for index in range(5, 9):
            pods[f'HpCargo{index:02}'] = second
        return pods

    def get_loadout(self):
        if not self.CARGO_EXPORTS:
            return super().get_loadout()
        return f'mplatform_{self.get_space_object_name()}'

    def get_loadouts(self):
        if not self.CARGO_EXPORTS:
            return super().get_loadouts()
        return [ManufacturingPlatformLoadout(self.get_loadout(), self.LOADOUT, self.get_cargo_pods())]


class Outpost(DockableObject):
    ALIAS = 'outpost'
    BASE_PROPS = meta.Outpost()
    EQUIP_SET = markets.PoliceOutpostSet
    MISC_EQUIP_GEN_TYPE = GEN_PIRATE
    RU_TYPE = MS('Аванпост', 'Outpost')
    TRADE_POINTS_ORIENT_COUNT = 1
    TRADE_POINT_RANDOM = True


class Prison(DockableObject):
    ALIAS = 'prison'
    BASE_PROPS = meta.Prison()
    EQUIP_SET = markets.PrisonSet
    MISC_EQUIP_GEN_TYPE = GEN_PIRATE
    RU_TYPE = MS('Тюрьма', 'Prison')
    TRADE_POINTS_ORIENT_COUNT = 1
    TRADE_POINT_RANDOM = True


class Shipyard(DockableObject):
    ALIAS = 'shipyard'
    BASE_PROPS = meta.Shipyard()
    EQUIP_SET = markets.ShipyardSet
    MISC_EQUIP_GEN_TYPE = GEN_PIRATE
    RU_TYPE = MS('Верфь', 'Shipyard')
    TRADE_POINTS_ORIENT_COUNT = 2
    TRADE_POINT_RANDOM = False
    TRADE_POINT_SIDES = True


class LargeShipyard(Shipyard):
    EQUIP_SET = markets.LargeStationSet
    MISC_EQUIP_GEN_TYPE = GEN_PIRATE
    RU_TYPE = MS('Большая верфь', 'Large shipyard')
    TRADE_POINTS_ORIENT_COUNT = 4
    TRADE_POINT_RANDOM = False


class TradingBase(DockableObject):
    ALIAS = 'trading'
    BASE_PROPS = meta.TradingBase()
    EQUIP_SET = markets.StationSet
    MISC_EQUIP_GEN_TYPE = GEN_CIV
    RU_TYPE = MS('Торговая база', 'Trading base')

    TRADE_POINT_Y = -500
    TRADE_POINT_Z = 1000
    TRADE_POINT_ORIENTS = [45, 135, 225, 315]
    TRADE_DEPOT_ARCHETYPES = [diversion.TradingTrain, diversion.TradingLargeTransport]
    TRADE_POINT_ARCHETYPE = diversion.TradingTerminal
    TRADE_POINTS_ORIENT_COUNT = 4

    USE_LIFTER = True


class Battleship(DockableObject):
    ALIAS = 'bship'
    BASE_PROPS = meta.Battleship()
    EQUIP_SET = markets.BattleshipSet
    MISC_EQUIP_GEN_TYPE = GEN_MAIN
    RU_TYPE = MS('Линкор', 'Battleship')


class RheinlandBattleship(Battleship):
    ARCHETYPE = 'r_battleship'
    LOADOUT = 'rh_battleship_station'


class LibertyBattleship(Battleship):
    ARCHETYPE = 'l_dreadnought'
    LOADOUT = 'li_dreadnought_station'


class BretoniaBattleship(Battleship):
    ARCHETYPE = 'b_battleship'
    LOADOUT = 'br_battleship_station'


class KusariBattleship(Battleship):
    ARCHETYPE = 'k_battleship'
    LOADOUT = 'ku_battleship_station'


class LuxuryLiner(Battleship):
    ARCHETYPE = 'luxury_liner'
    LOADOUT = 'ge_liner_co_01'
    BASE_PROPS = meta.LuxuryLiner()
    EQUIP_SET = markets.StationSet
    MISC_EQUIP_GEN_TYPE = GEN_CIV
    RU_TYPE = MS('Круизный лайнер', 'Luxury Liner')


class Freeport(DockableObject):
    ALIAS = 'freeport'
    BASE_PROPS = meta.Freeport()
    EQUIP_SET = markets.StationSet
    MISC_EQUIP_GEN_TYPE = GEN_PIRATE
    RU_TYPE = MS('Свободный порт', 'Freeport')
    TRADE_POINTS_ORIENT_COUNT = 2
    TRADE_POINT_RANDOM = False
    TRADE_POINT_SIDES = True


class JunkerBase(DockableObject):
    ALIAS = 'junker'
    BASE_PROPS = meta.JunkerBase()
    EQUIP_SET = markets.PirateSet
    MISC_EQUIP_GEN_TYPE = GEN_PIRATE
    RU_TYPE = MS('База, собранная из мусора', 'Base, created by junk')


class PirateBase(DockableObject):
    ALIAS = 'pirate'
    EQUIP_SET = markets.PirateSet
    MISC_EQUIP_GEN_TYPE = GEN_PIRATE
    RU_TYPE = MS('Пиратская база', 'Pirate base')


class PirateStation(PirateBase):
    BASE_PROPS = meta.PirateStation()
    RU_TYPE = MS('Пиратская станция', 'Pirate station')


class PirateGasMiner(PirateBase):
    BASE_PROPS = meta.PirateGasMiner()
    RU_TYPE = MS('Пиратский газодобытчик', 'Pirate gas miner')


class PirateAsteroid(PirateBase):
    BASE_PROPS = meta.PirateAsteroid()
    RU_TYPE = MS('Пиратская астероидная база', 'Pirate asteroid base')


class Refinery(DockableObject):
    ALIAS = 'alg'
    BASE_PROPS = meta.Refinery()
    EQUIP_SET = markets.StationSet
    MISC_EQUIP_GEN_TYPE = GEN_CIV
    RU_TYPE = MS('Мусороперерабатывающая станция', 'Refinery station')
    TRADE_POINTS_ORIENT_COUNT = 2
    TRADE_POINT_RANDOM = False


class Hackable(DockableObject):
    HACKABLE_SOLAR_CLASS = None
    LOCKED_DOCK = True
    DEFENCE_LEVEL = None
    RANDOM_ROBOT = True
    BASE_PROPS = meta.LockedHackableOutpost()
    CALC_STORE = False
    SELL_AMMO = False
    EQUIP_SET = None
    FORCE_FACTION = faction.Unknown
    RU_TYPE = MS('Заблокированный объект', 'Locked object')

    def get_position(self):
        if self.RELATED_OBJECT:
            if not self.RELATED_OBJECT.SPACE_OBJECT_TEMPLATE:
                raise Exception('Related object must have template')
            offset = self.RELATED_OBJECT.SPACE_OBJECT_TEMPLATE.get_locked_object_offset(self.RELATED_OBJECT_INDEX)
            position = self.system.get_object_position(self.RELATED_OBJECT)
            return offset[0]+position[0], offset[1]+position[1], offset[2]+position[2]
        else:
            return super().get_position()

    def get_archetype(self):
        return self.HACKABLE_SOLAR_CLASS.ARCHETYPE

    def get_dynamic_zones(self):
        zones = super().get_dynamic_zones()
        if self.LOCKED_DOCK:
            zones.append(self.get_key_help_zone(
                nickname=self.get_inspace_nickname(),
                position=self.get_hacker_panel_position(),
                size=1200,
            ))
        return zones

    def get_hacker_panel_position(self):
        pos_x, pos_y, pos_z = self.get_position()
        offset_x, offset_y, offset_z = self.HACKABLE_SOLAR_CLASS.OFFSET
        return (pos_x+offset_x, pos_y+offset_y, pos_z+offset_z)

    def get_rotate(self):
        return self.HACKABLE_SOLAR_CLASS.ROTATE

    def get_hacker_name(self):
        return f'{self.get_base_nickname()}_hacker_panel'

    def get_hacker_panel(self):
        hacker_name = self.get_hacker_name()
        hacker_position = '{}, {}, {}'.format(*self.get_hacker_panel_position())
        rotate_str = '{}, {}, {}'.format(*hacker_panel.ROTATE_PER_REL[self.HACKABLE_SOLAR_CLASS.PANEL_RELATION])

        space_panel = f'''[Object]
nickname = {hacker_name}
pos = {hacker_position}
rotate = {rotate_str}
archetype = hacker_plate_interactive
reputation = {self.get_space_faction_code()}
loadout = {hacker_name}
behavior = NOTHING'''

        # space_panel = panel.get_space_content(
        #     space_name=hacker_name,
        #     reputation=self.get_space_faction_code(),
        #     position=hacker_position,
        #     relation=self.HACKABLE_SOLAR_CLASS.PANEL_RELATION,
        #     success_loadout=hacker_name,
        # )

#         space_zone = f'''
# [Zone]
# nickname = {hacker_name}_help_zone
# pos = {hacker_position[0]}, {hacker_position[1]}, {hacker_position[2]}
# shape = SPHERE
# size = 50
# spacedust = gf_hacker_help
# spacedust_maxparticles = 1
#         '''

        return DIVIDER.join([space_panel])

    def get_sattelites(self):
        return super().get_sattelites() + [self.get_hacker_panel()]

    def get_hacker_loadout(self):
        loadout = Loadout(loadout_nickname=self.get_hacker_name())
        base_key = self.get_key_name()
        loadout.add_cargo(base_key)
        return loadout

    def get_loadouts(self):
        return [self.get_hacker_loadout()]


class HackableStation(Hackable):
    AUDIO_PREFIX = SpaceVoice.STATION
    KEY_COLLECT_FX = nn.FX_GOT_KEY_STATION
    RU_FIRST_DESCRIPTION = mineable_info.HACKABLE_STATION
    RU_TYPE = MS('Заблокированный модуль станции', 'Locked station module')


class HackableSolarPlant(Hackable):
    AUDIO_PREFIX = SpaceVoice.SOLAR_PLANT
    KEY_COLLECT_FX = nn.FX_GOT_KEY_STATION
    RU_FIRST_DESCRIPTION = mineable_info.HACKABLE_SOLAR_PLANT
    RU_TYPE = MS('Заблокированный солнечный генератор', 'Locked solar plant')


class HackableBattleship(Hackable):
    AUDIO_PREFIX = SpaceVoice.BATTLESHIP
    KEY_COLLECT_FX = nn.FX_GOT_KEY_BATTLESHIP
    RU_FIRST_DESCRIPTION = mineable_info.BATTLESHIP_HACKABLE
    RU_TYPE = MS('Заблокированный линкор', 'Locked battleship')


class HackableLuxury(Hackable):
    AUDIO_PREFIX = SpaceVoice.LINER
    KEY_COLLECT_FX = nn.FX_GOT_KEY_BATTLESHIP
    RU_FIRST_DESCRIPTION = mineable_info.HACKABLE_LUXURY
    RU_TYPE = MS('Заблокированный лайнер', 'Locked liner')


class LockedBattleship(Station):
    AUDIO_PREFIX = SpaceVoice.BATTLESHIP
    LOCKED_DOCK = True
    ROTATE_RANDOM = True
    RANDOM_ROBOT = True
    DEFENCE_LEVEL = None
    BASE_PROPS = meta.LockedBattleship()
    KEY_COLLECT_FX = nn.FX_GOT_KEY_BATTLESHIP
    RU_FIRST_DESCRIPTION = mineable_info.BATTLESHIP_LOCKED
    FORCE_FACTION = faction.Unknown
    RU_TYPE = MS('Заминированный линкор', 'Battleship, locked by mines')


class LockedLuxury(Station):
    AUDIO_PREFIX = SpaceVoice.LINER
    LOCKED_DOCK = True
    ROTATE_RANDOM = True
    RANDOM_ROBOT = True
    DEFENCE_LEVEL = None
    BASE_PROPS = meta.LockedBattleship()
    KEY_COLLECT_FX = nn.FX_GOT_KEY_BATTLESHIP
    RU_FIRST_DESCRIPTION = mineable_info.LUXURY_LOCKED
    FORCE_FACTION = faction.Unknown
    EQUIP_SET = None
    SELL_AMMO = False
    RU_TYPE = MS('Заминированный лайнер', 'Liner, locked by mines')


class PatrolObjective(SystemObject):
    PATROL_ALIAS = None

    TRACKS_PATROL_HEADING = '[Path]'
    TRACKS_PATROL_NAME = 'name = {name}, {index}'
    TRACKS_PATROL_ITEM = 'pos = {pos}'

    def __init__(self, system, population_kind, index, positions):
        self.system = system
        self.population_kind = population_kind
        self.index = index
        self.positions = positions
        self.raw_paths = []

    def get_population_kind(self):
        return self.population_kind

    def get_tracks_request_content(self):
        items = [
            self.TRACKS_PATROL_HEADING,
            self.TRACKS_PATROL_NAME.format(name=self.PATROL_ALIAS, index=self.index),
        ]

        for pos_item in self.positions:
            items.append(
                self.TRACKS_PATROL_ITEM.format(pos='{0}, {1}, {2}'.format(*pos_item))
            )

        return SINGLE_DIVIDER.join(items)

    def add_raw_path(self, tracks_raw_zone):
        self.raw_paths.append(tracks_raw_zone)

    def get_path_label(self):
        return '{0}{1}'.format(self.PATROL_ALIAS, self.index)

    def get_zone_params(self):
        raise NotImplementedError

    def get_system_content(self):
        system_content = []
        for path in self.raw_paths:
            lines = ['[Zone]'] + path.raw_lines
            lines.append(self.get_zone_params())
            zone_item = SINGLE_DIVIDER.join(lines)
            system_content.append(zone_item)

        return DIVIDER.join(system_content)


class PolicePatrol(PatrolObjective):
    PATROL_ALIAS = 'police'

    ZONE_PARAMS = '''toughness = 1
density = 1
repop_time = 90
max_battle_size = 3
pop_type = lane_patrol
relief_time = 30
usage = patrol
mission_eligible = true
density_restriction = 1, patroller
density_restriction = 1, police_patroller
density_restriction = 1, pirate_patroller
density_restriction = 4, lawfuls
density_restriction = 4, unlawfuls
encounter = {police_encounter}, 1, 0.330000
faction = {police_faction}, 1.000000'''

    def get_zone_params(self):
        lawful_population = self.get_lawful_population_class()
        return self.ZONE_PARAMS.format(
            police_encounter=lawful_population.get_police_encounter(),
            police_faction=lawful_population.get_police_faction().get_code(),
        )


class HuntersPatrol(PatrolObjective):
    PATROL_ALIAS = 'bounty_hunter'

    ZONE_PARAMS = '''toughness = 4
density = 3
repop_time = 90
max_battle_size = 4
pop_type = field_patrol
relief_time = 30
usage = patrol
mission_eligible = true
density_restriction = 1, patroller
density_restriction = 1, police_patroller
density_restriction = 1, pirate_patroller
density_restriction = 4, lawfuls
density_restriction = 4, unlawfuls
encounter = {bh_encounter}, 1, 0.330000
faction = {bh_faction}, 1.000000'''

    def get_zone_params(self):
        lawful_population = self.get_lawful_population_class()
        return self.ZONE_PARAMS.format(
            bh_encounter=lawful_population.get_bounty_hunter_encounter(),
            bh_faction=lawful_population.get_bounty_hunter_faction().get_code(),
        )


class PiratePatrol(PatrolObjective):
    PATROL_ALIAS = 'pirate'

    ZONE_PARAMS = '''toughness = 1
density = 1
repop_time = 90
max_battle_size = 3
pop_type = attack_patrol
relief_time = 30
attack_ids = 10
tradelane_attack = 10
mission_eligible = true
density_restriction = 1, patroller
density_restriction = 1, police_patroller
density_restriction = 1, pirate_patroller
density_restriction = 4, lawfuls
density_restriction = 4, unlawfuls
encounter = {attack_tlr_encounter}, 1, 0.330000
faction = {pirate_faction}, 1.000000'''

    def get_zone_params(self):
        unlawful_population = self.get_unlawful_population_class()
        return self.ZONE_PARAMS.format(
            attack_tlr_encounter=unlawful_population.get_tlr_attackers_encounter(),
            pirate_faction=unlawful_population.get_tlr_attackers_faction().get_code(),
        )


class Tradelane:
    TLR_NAME_ID = 238151
    TLR_INFO_ID = 238150
    ARCHETYPE = 'Trade_Lane_Ring'
    MIDDLE_RING_LOADOUT = 'trade_lane_ring_main'
    LAST_RING_LOADOUT = MIDDLE_RING_LOADOUT
    START_RING_LOADOUT = MIDDLE_RING_LOADOUT
    TLR_Y_OFFSET = 0
    TLR_Y_SYSTEM_OFFSET = False

    RING_TEMPLATE = '''[Object]
nickname = {ring_nickname}
ids_name = {ids_name}
ids_info = {ids_info}
pos = {pos}
rotate = {rotate}
archetype = {archetype}
behavior = NOTHING
reputation = {faction}
loadout = {loadout}
pilot = pilot_solar_hard
{extra}
'''
    PREV_RING_TEMPLATE = 'prev_ring = {prev_ring}'
    NEXT_RING_TEMPLATE = 'next_ring = {next_ring}'
    RING_SPACE_NAME_TEMPLATE = 'tradelane_space_name = {ids_name}'

    def __init__(self, trade_connection, tracks_raw_tradelane, tradelane_index):
        self.trade_connection = trade_connection
        self.tracks_raw_tradelane = tracks_raw_tradelane
        self.tradelane_index = tradelane_index
        if not self.tracks_raw_tradelane.is_object():
            raise Exception('object is not tradelane')

    def get_ring_nickname(self):
        return '{system_name}_F_Trade_Lane_Ring_{letter}0{index}'.format(
            system_name=self.trade_connection.system.NAME.upper(),
            letter=self.trade_connection.TRADELANE_LETTER,
            index=self.tradelane_index,
        )

    def get_y_offset(self):
        if self.TLR_Y_SYSTEM_OFFSET:
            return self.trade_connection.get_obj_from().get_position()[1]

        return self.TLR_Y_OFFSET

    def get_tradelane_pos(self):
        tlr_pos = self.tracks_raw_tradelane.lines[POS_KEY]

        return tlr_pos[0], tlr_pos[1] + self.get_y_offset(), tlr_pos[2]

    def get_tradelane_rotate(self):
        return self.tracks_raw_tradelane.lines[ROT_KEY]

    def get_system_object(self):
        template_params = {
            'ids_name': self.TLR_NAME_ID,
            'ids_info': self.TLR_INFO_ID,
            'ring_nickname': self.get_ring_nickname(),
            'pos': '{0}, {1}, {2}'.format(*self.get_tradelane_pos()),
            'rotate': '{0}, {1}, {2}'.format(*self.get_tradelane_rotate()),
            'faction': self.trade_connection.get_space_faction_code(),
            'archetype': self.ARCHETYPE,
        }

        prev_ring = self.trade_connection.get_prev_ring(self.tradelane_index)
        next_ring = self.trade_connection.get_next_ring(self.tradelane_index)

        extra = []
        if prev_ring:
            extra.append(self.PREV_RING_TEMPLATE.format(prev_ring=prev_ring.get_ring_nickname()))
        if next_ring:
            extra.append(self.NEXT_RING_TEMPLATE.format(next_ring=next_ring.get_ring_nickname()))

        if not prev_ring:
            template_params['loadout'] = self.START_RING_LOADOUT
            extra.append(self.RING_SPACE_NAME_TEMPLATE.format(
                ids_name=self.trade_connection.get_obj_from().get_tradelane_ids_name()))
        elif not next_ring:
            template_params['loadout'] = self.LAST_RING_LOADOUT
            extra.append(self.RING_SPACE_NAME_TEMPLATE.format(
                ids_name=self.trade_connection.get_obj_to().get_tradelane_ids_name()))
        else:
            template_params['loadout'] = self.MIDDLE_RING_LOADOUT

        template_params['extra'] = SINGLE_DIVIDER.join(extra)

        return self.RING_TEMPLATE.format(**template_params)


class TradeConnection(SystemObject):
    OBJ_FROM = None
    OBJ_TO = None
    SIDE_FROM = None
    SIDE_TO = None
    TRADELANE_LETTER = None
    HUNTER_DEFENCE_REL = None
    ATTACKED_BY = []

    TRADELANE_CLASS = Tradelane
    POLICE_PATROL = True
    TLR_OUTER_ZONE = True

    OBJ_FROM_EXTRA_DRIFT = 0
    OBJ_FROM_EXTRA_DRIFT_ALT_AXIS = 0
    OBJ_FROM_TLR_FORCE_OFFSET = None
    OBJ_TO_EXTRA_DRIFT = 0
    OBJ_TO_EXTRA_DRIFT_ALT_AXIS = 0
    OBJ_TO_TLR_FORCE_OFFSET = None

    HUNTER_PATROL_OFFSET = 10000
    HUNTER_PATROL_DRIFT = 3000

    TRADELANE_ZONE_SIZE = 2500
    TLR_DISTANCE = 7000

    TRACKS_TLR_TEMPLATE = '''[TradeLane]
number = 1
count = 1
distance = {tlr_distance}

first = {first_tlr_props}
last = {last_tlr_props}

zone = {tlr_zone_size}, {tlr_zone_index}
'''
    ZONE_TEMPLATE = '''[zone]
nickname = Zone_{system_name}_tlr_{tlr_letter}
pos = {pos}
rotate = {rotate}
shape = BOX
size = {size}'''

    def __init__(self, system):
        self.system = system
        if not self.TRADELANE_LETTER:
            raise Exception('Tradelane should have a letter')
        self.last_tradelane_index = 1
        self.tradelanes = []
        self.tracks_raw_outer_zone = None
        self.police_patrol = None
        self.bounty_hunter_patrol = None
        self.attacker_patrols = []

    def init_patrols(self):
        self.police_patrol = self.get_police_patrol()
        if self.police_patrol:
            self.system.add_patrol(self.police_patrol)
        self.bounty_hunter_patrol = self.get_bounty_hunter_patrol()
        if self.bounty_hunter_patrol:
            self.system.add_patrol(self.bounty_hunter_patrol)
        for attacker_base in self.ATTACKED_BY:
            attacker_patrol = self.get_pirate_attacker_patrol(attacker_base)
            self.attacker_patrols.append(attacker_patrol)
            self.system.add_patrol(attacker_patrol)

    def get_destination_objects(self):
        if not self.OBJ_FROM and not self.OBJ_TO:
            raise Exception('OBJ_FROM and OBJ_TO is required')

        if not issubclass(self.OBJ_FROM, SystemObject):
            raise Exception('OBJ_FROM %s is not SystemObject' % self.OBJ_FROM)

        if not issubclass(self.OBJ_TO, SystemObject):
            raise Exception('OBJ_TO %s is not SystemObject' % self.OBJ_TO)

        return (self.system.get_system_object_instance(self.OBJ_FROM), self.system.get_system_object_instance(self.OBJ_TO))

    def get_obj_from(self):
        return self.system.get_system_object_instance(self.OBJ_FROM)

    def get_obj_to(self):
        return self.system.get_system_object_instance(self.OBJ_TO)

    def get_attacker_objects(self):
        return [self.system.get_system_object_instance(att) for att in self.ATTACKED_BY]

    def get_edge_objects(self):
        return list(self.get_destination_objects()) + self.get_attacker_objects()

    def get_sides(self):
        if not self.SIDE_FROM or not self.SIDE_TO:
            raise Exception('SIDE_FROM and SIDE_TO is required')

        if self.SIDE_FROM not in DIRECTIONS:
            raise Exception('SIDE_FROM %s isnt correct direction' % self.SIDE_FROM)

        if self.SIDE_TO not in DIRECTIONS:
            raise Exception('SIDE_TO %s isnt correct direction' % self.SIDE_TO)

        return (self.SIDE_FROM, self.SIDE_TO)

    def get_side_tradelanes_props(self):
        obj_from, obj_to = self.get_destination_objects()
        side_from, side_to = self.get_sides()

        start_tradelane_props = obj_from.get_tradelane_props(side_from, self.OBJ_FROM_EXTRA_DRIFT, self.OBJ_FROM_EXTRA_DRIFT_ALT_AXIS, force_offset=self.OBJ_FROM_TLR_FORCE_OFFSET)
        end_tradelane_props = obj_to.get_tradelane_props(side_to, self.OBJ_TO_EXTRA_DRIFT, self.OBJ_TO_EXTRA_DRIFT_ALT_AXIS, force_offset=self.OBJ_TO_TLR_FORCE_OFFSET)

        return start_tradelane_props, end_tradelane_props

    def get_tracks_request_content(self, zone_index=1):
        start_tradelane_props, end_tradelane_props = self.get_side_tradelanes_props()
        return self.TRACKS_TLR_TEMPLATE.format(
            first_tlr_props='{0}, {1}, {2}, {3}'.format(*start_tradelane_props),
            last_tlr_props='{0}, {1}, {2}, {3}'.format(*end_tradelane_props),
            tlr_zone_size=self.TRADELANE_ZONE_SIZE,
            tlr_zone_index=zone_index,
            tlr_distance=self.TLR_DISTANCE,
        )

    def add_tradelane(self, tracks_raw_tradelane):
        self.tradelanes.append(self.TRADELANE_CLASS(self, tracks_raw_tradelane, self.last_tradelane_index))
        self.last_tradelane_index += 1

    def set_tradelane_zone(self, tracks_raw_tlr_zone):
        self.tracks_raw_outer_zone = tracks_raw_tlr_zone

    def get_prev_ring(self, index):
        prev_index = index - 1
        if prev_index < 1:
            return None

        for tlr in self.tradelanes:
            if tlr.tradelane_index == prev_index:
                return tlr

        return None

    def get_next_ring(self, index):
        next_index = index + 1

        for tlr in self.tradelanes:
            if tlr.tradelane_index == next_index:
                return tlr

        return None

    def get_tradelane_zone(self):
        if not self.system.have_population() or not self.TLR_OUTER_ZONE:
            return ''

        lawful_population = self.get_lawful_population_class()

        obj_from, obj_to = self.get_destination_objects()

        if base_from := obj_from.get_base():
            base_from.add_faction(lawful_population.MAIN_TRADERS)
        if base_to := obj_to.get_base():
            base_to.add_faction(lawful_population.MAIN_TRADERS)

        return SINGLE_DIVIDER.join([
            self.ZONE_TEMPLATE.format(
                system_name=self.system.NAME.upper(),
                tlr_letter=self.TRADELANE_LETTER,
                pos='{0}, {1}, {2}'.format(*self.tracks_raw_outer_zone.lines[POS_KEY]),
                rotate='{0}, {1}, {2}'.format(*self.tracks_raw_outer_zone.lines[ROT_KEY]),
                size='{0}, {1}, {2}'.format(*self.tracks_raw_outer_zone.lines[SIZE_KEY]),
            ),
            lawful_population.get_tradelane_arriaval_traders_params(),
        ])

    def get_system_content(self):
        system_content = []
        for tlr in self.tradelanes:
            system_content.append(tlr.get_system_object())

        if self.tracks_raw_outer_zone:
            system_content.append(self.get_tradelane_zone())

        return DIVIDER.join(system_content)

    def get_police_patrol(self):
        if not self.POLICE_PATROL:
            return
        obj_from, obj_to = self.get_destination_objects()
        obj_from_pos = self.system.get_object_position(obj_from)
        obj_to_pos = self.system.get_object_position(obj_to)

        patrol_faction = self.get_lawful_population_class().get_police_faction()
        if base_from := obj_from.get_base():
            base_from.add_faction(patrol_faction)
        if base_to := obj_to.get_base():
            base_to.add_faction(patrol_faction)

        return PolicePatrol(
            system=self.system,
            population_kind=self.get_population_kind(),
            index=self.system.get_next_police_patrol_id(),
            positions=[
                (obj_from_pos[0], 0, obj_from_pos[2]),
                (obj_to_pos[0], 0, obj_to_pos[2]),
            ]
        )

    def get_bounty_hunter_patrol(self):
        patrol_rel = self.HUNTER_DEFENCE_REL
        if patrol_rel is None:
            return

        obj_from, obj_to = self.get_destination_objects()
        obj_from_pos = self.system.get_object_position(obj_from)
        obj_to_pos = self.system.get_object_position(obj_to)

        patrol_faction = self.get_lawful_population_class().get_bounty_hunter_faction()
        if base_from := obj_from.get_base():
            base_from.add_faction(patrol_faction)
        if base_to := obj_to.get_base():
            base_to.add_faction(patrol_faction)

        obj_from_pos2_x = obj_from_pos[0]
        obj_from_pos2_z = obj_from_pos[2]
        obj_to_pos2_x = obj_to_pos[0]
        obj_to_pos2_z = obj_to_pos[2]

        if patrol_rel == LEFT:
            obj_from_pos2_x -= self.HUNTER_PATROL_OFFSET
            obj_from_pos2_z += self.HUNTER_PATROL_DRIFT
            obj_to_pos2_x -= self.HUNTER_PATROL_OFFSET
            obj_to_pos2_z -= self.HUNTER_PATROL_DRIFT

        if patrol_rel == RIGHT:
            obj_from_pos2_x += self.HUNTER_PATROL_OFFSET
            obj_from_pos2_z += self.HUNTER_PATROL_DRIFT
            obj_to_pos2_x += self.HUNTER_PATROL_OFFSET
            obj_to_pos2_z -= self.HUNTER_PATROL_DRIFT

        if patrol_rel == TOP:
            obj_from_pos2_x += self.HUNTER_PATROL_DRIFT
            obj_from_pos2_z -= self.HUNTER_PATROL_OFFSET
            obj_to_pos2_x -= self.HUNTER_PATROL_DRIFT
            obj_to_pos2_z -= self.HUNTER_PATROL_OFFSET

        if patrol_rel == BOTTOM:
            obj_from_pos2_x += self.HUNTER_PATROL_DRIFT
            obj_from_pos2_z += self.HUNTER_PATROL_OFFSET
            obj_to_pos2_x -= self.HUNTER_PATROL_DRIFT
            obj_to_pos2_z += self.HUNTER_PATROL_OFFSET

        return HuntersPatrol(
            system=self.system,
            population_kind=self.get_population_kind(),
            index=self.system.get_next_bounty_hunter_patrol_id(),
            positions=[
                (obj_from_pos[0], 0, obj_from_pos[2]),
                (obj_from_pos2_x, 0, obj_from_pos2_z),
                (obj_to_pos2_x, 0, obj_to_pos2_z),
                (obj_to_pos[0], 0, obj_to_pos[2]),
            ]
        )

    def get_pirate_attacker_patrol(self, attacker_base):
        tlrs_len = len(self.tradelanes)

        if tlrs_len <= TLR_SMALL_SIZE_RINGS_COUNT:
            first_tradelane_index = 1
        else:
            first_tradelane_index = randint(1, tlrs_len-2)

        lane1_pos = self.tradelanes[first_tradelane_index].get_tradelane_pos()
        lane2_pos = self.tradelanes[first_tradelane_index+1].get_tradelane_pos()
        attacker_base_pos = self.system.get_object_position(attacker_base)

        attacker_base_instance = self.system.get_static_by_class(attacker_base)
        attacker_base_instance.get_base().add_faction(
            self.get_unlawful_population_class().get_tlr_attackers_faction()
        )

        return PiratePatrol(
            system=self.system,
            population_kind=self.get_population_kind(),
            index=self.system.get_next_pirate_patrol_id(),
            positions=[
                (attacker_base_pos[0], 0, attacker_base_pos[2]),
                (lane1_pos[0], 0, lane1_pos[2]),
                (lane2_pos[0], 0, lane2_pos[2]),
                (attacker_base_pos[0], 0, attacker_base_pos[2]),
            ]
        )


class VerticalTradelane(Tradelane):
    ARCHETYPE = 'Trade_Lane_Ring_Vertical'


class VerticalTradeConnection(TradeConnection):
    TRADELANE_CLASS = VerticalTradelane


class LargeTradelane(Tradelane):
    # ARCHETYPE = 'TLR_CORSAIR'
    MIDDLE_RING_LOADOUT = 'large_co_tradelane_loadout'
    LAST_RING_LOADOUT = 'large_co_tradelane_loadout_end'
    START_RING_LOADOUT = 'large_co_tradelane_loadout_start'
    TLR_Y_OFFSET = 500


class LargeTradeConnection(TradeConnection):
    TLR_DISTANCE = 12000
    TRADELANE_CLASS = LargeTradelane
    POLICE_PATROL = False  # Temporary


class AnomalyTradelane(Tradelane):
    ARCHETYPE = 'Trade_Lane_Ring_Anomaly'
    MIDDLE_RING_LOADOUT = 'anomaly_tradelane_loadout'
    LAST_RING_LOADOUT = MIDDLE_RING_LOADOUT
    START_RING_LOADOUT = MIDDLE_RING_LOADOUT
    TLR_Y_SYSTEM_OFFSET = True


class DysonAnomalyTradelane(Tradelane):
    ARCHETYPE = 'Trade_Lane_Ring_Anomaly_Dyson'
    MIDDLE_RING_LOADOUT = 'anomaly_tradelane_loadout'
    LAST_RING_LOADOUT = MIDDLE_RING_LOADOUT
    START_RING_LOADOUT = MIDDLE_RING_LOADOUT
    TLR_Y_SYSTEM_OFFSET = True


class AnomalyTradeConnection(TradeConnection):
    TLR_DISTANCE = 12000
    TRADELANE_CLASS = AnomalyTradelane
    POLICE_PATROL = False


class AnomalySlowTradelane(Tradelane):
    ARCHETYPE = 'Trade_Lane_Ring_Anomaly_Slow'
    MIDDLE_RING_LOADOUT = 'anomaly_tradelane_loadout'
    LAST_RING_LOADOUT = MIDDLE_RING_LOADOUT
    START_RING_LOADOUT = MIDDLE_RING_LOADOUT
    TLR_Y_SYSTEM_OFFSET = True


class AnomalySlowTradeConnection(TradeConnection):
    TLR_DISTANCE = 7000
    TRADELANE_CLASS = AnomalySlowTradelane
    POLICE_PATROL = False


class DysonAnomalyTradeConnection(TradeConnection):
    TLR_DISTANCE = 12000
    TRADELANE_CLASS = DysonAnomalyTradelane
    POLICE_PATROL = False


class DysonAnomalySlowTradelane(Tradelane):
    ARCHETYPE = 'Trade_Lane_Ring_Anomaly_Dyson_Slow'
    MIDDLE_RING_LOADOUT = 'anomaly_tradelane_loadout'
    LAST_RING_LOADOUT = MIDDLE_RING_LOADOUT
    START_RING_LOADOUT = MIDDLE_RING_LOADOUT
    TLR_Y_SYSTEM_OFFSET = True


class DysonAnomalySlowTradeConnection(TradeConnection):
    TLR_DISTANCE = 7000
    TRADELANE_CLASS = DysonAnomalySlowTradelane
    POLICE_PATROL = False


class DestroyedTradelane(Tradelane):
    ARCHETYPE = 'Trade_Lane_Ring_Damage_A'
    TRADELANE_POSITION_DRIFT = 0
    RING_TEMPLATE = '''[Object]
nickname = {ring_nickname}
ids_name = 260920
ids_info = 66170
pos = {pos}
rotate = {rotate}
archetype = {archetype}
'''

    def get_ring_nickname(self):
        return '{system_name}_broken_Trade_Lane_Ring_{letter}0{index}'.format(
            system_name=self.trade_connection.system.NAME.upper(),
            letter=self.trade_connection.TRADELANE_LETTER,
            index=self.tradelane_index,
        )

    def get_tradelane_pos(self):
        return self.tracks_raw_tradelane.lines[POS_KEY]

    def get_system_object(self):
        pos = list(self.tracks_raw_tradelane.lines[POS_KEY])
        if self.TRADELANE_POSITION_DRIFT > 0:
            pos[0] += random.randint(0, self.TRADELANE_POSITION_DRIFT)
            pos[1] += random.randint(0, self.TRADELANE_POSITION_DRIFT)
            pos[2] += random.randint(0, self.TRADELANE_POSITION_DRIFT)

        template_params = {
            'ring_nickname': self.get_ring_nickname(),
            'pos': '{0}, {1}, {2}'.format(*pos),
            'rotate': '{0}, {1}, {2}'.format(*self.tracks_raw_tradelane.lines[ROT_KEY]),
            'archetype': self.ARCHETYPE,
        }
        return self.RING_TEMPLATE.format(**template_params)


class BrokenTradeConnection(TradeConnection):
    TRADELANE_CLASS = DestroyedTradelane
    POLICE_PATROL = False
    TLR_OUTER_ZONE = False


class ParticleTradelane(DestroyedTradelane):
    ARCHETYPE = 'm10_buoy'
    TRADELANE_POSITION_DRIFT = 50


class ParticleTradeConnection(TradeConnection):
    TRADELANE_CLASS = ParticleTradelane
    POLICE_PATROL = False
    TLR_OUTER_ZONE = False
    SIDE_FROM = LEFT
    SIDE_TO = RIGHT
    TLR_DISTANCE = 800
    REL_DRIFT = 0
    REL_APPEND = 0
    MIN_REL_IGNORE = True


class NavBuoyTradelane(Tradelane):
    BUOY_ARCHETYPE = 'nav_buoy_non_targetable'

    RING_TEMPLATE = '''[Object]
nickname = {ring_nickname}
pos = {pos}
rotate = {rotate}
archetype = {archetype}
visit = 128
'''

    def get_ring_nickname(self):
        return '{system_name}_buoy_{letter}0{index}'.format(
            system_name=self.trade_connection.system.NAME.upper(),
            letter=self.trade_connection.TRADELANE_LETTER,
            index=self.tradelane_index,
        )
    #
    # def get_tradelane_pos(self):
    #     return self.tracks_raw_tradelane.lines[POS_KEY]

    def get_system_object(self):
        template_params = {
            'ring_nickname': self.get_ring_nickname(),
            'pos': '{0}, {1}, {2}'.format(*self.get_tradelane_pos()),
            'rotate': '{0}, {1}, {2}'.format(*self.tracks_raw_tradelane.lines[ROT_KEY]),
            'archetype': self.BUOY_ARCHETYPE,
        }
        return self.RING_TEMPLATE.format(**template_params)


class AnomalyBuoy(NavBuoyTradelane):
    TLR_Y_SYSTEM_OFFSET = True
    BUOY_ARCHETYPE = 'nav_buoy'


class BuoyTradeConnection(TradeConnection):
    TRADELANE_CLASS = NavBuoyTradelane
    POLICE_PATROL = True
    TLR_OUTER_ZONE = False

    TLR_DISTANCE = 2000


class AnomalyBuoyTradeConnection(TradeConnection):
    TRADELANE_CLASS = AnomalyBuoy
    POLICE_PATROL = False
    TLR_OUTER_ZONE = False

    TLR_DISTANCE = 5000


class AbandonedBuoyTradeConnection(BuoyTradeConnection):
    POLICE_PATROL = False


class StoragePoint(StaticObject):
    ALIAS = 'storage'
    ARCHETYPES = []
    ORIENTS = []
    ORIENT_DRIFT = 3
    ROTATE_MIN = -360
    ROTATE_MAX = 360
    RADIUS = 3000

    def has_appearance(self):
        return True

    def get_inspace_nickname(self):
        return '{system_name}_storage{index:02d}'.format(system_name=self.system.NAME, index=self.INDEX)

    def get_single_rotate(self):
        return random.randint(self.ROTATE_MIN, self.ROTATE_MAX)

    def get_system_content(self):
        space_objects = []
        root_name = self.get_inspace_nickname()
        root_pos = self.get_position()

        i = 1
        for orient in self.ORIENTS:
            storage_archetype = random.choice(self.ARCHETYPES)
            orient += random.randint(-self.ORIENT_DRIFT, self.ORIENT_DRIFT)

            storage_pos = relocate_point([self.RADIUS, 0, 0], rotate_y=orient)

            storage_pos = [
                root_pos[0] + storage_pos[0],
                root_pos[1] + storage_pos[1],
                root_pos[2] + storage_pos[2]
            ]

            space_objects.append(f'''[Object]
nickname = {root_name}_storage{i:02d}
pos = {storage_pos[0]:0.3f}, {storage_pos[1]:0.3f}, {storage_pos[2]:0.3f} 
rotate = 0, {-self.get_single_rotate()}, 0
archetype = {storage_archetype.ARCHETYPE}
loadout = {storage_archetype.LOADOUT}
reputation = {self.get_space_faction_code()}
ids_name = 261161
behavior = NOTHING''')

            i += 1

        return DIVIDER.join(space_objects)


class SmugglerStoragePoint(StoragePoint):
    ARCHETYPES = [diversion.StorageSmuggler]
    ORIENTS = diversion.ORIENT_HEXAGON


class MetroMiningOne(StaticObject):
    ALIAS = 'metro'
    AST_TYPE = None
    ASTEROID_ARCHETYPE_TEMPLATE = '{ast}_xxxlarge_asteroid3'
    ASTEROID_LOADOUT_TEMPLATE = '{ast}_ast_a03_lock1'
    DRILLER_ARCHETYPE = 'space_co_mining_module_driller'
    DRILLER_LOADOUT = 'co_mining_module_driller'
    DRILLER_OFFSET = [-490, -400, -550]
    DRILLER_ROTATE = [-30, -120, 0]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.AST_TYPE not in AST_TYPES:
            raise Exception(f'Object {self} have invalid AST_TYPE. Actual value: {self.AST_TYPE}')

    def has_appearance(self):
        return True

    def get_inspace_nickname(self):
        return '{system_name}_metro{index:02d}'.format(system_name=self.system.NAME, index=self.INDEX)

    def get_main_rotate(self):
        return self.get_rotate()[1]

    def get_system_content(self):
        space_objects = []
        root_name = self.get_inspace_nickname()
        root_pos = self.get_position()
        root_rotate = self.get_main_rotate()

        driller_pos = relocate_point(self.DRILLER_OFFSET, rotate_y=-root_rotate)
        driller_pos = [
            root_pos[0] + driller_pos[0],
            root_pos[1] + driller_pos[1],
            root_pos[2] + driller_pos[2]
        ]

        driller_rotate = self.DRILLER_ROTATE.copy()
        driller_rotate[1] += root_rotate

        # ASTEROID
        space_objects.append(f'''[Object]
nickname = {root_name}_asteroid
pos = {root_pos[0]:0.3f}, {root_pos[1]:0.3f}, {root_pos[2]:0.3f} 
rotate = 0, {root_rotate}, 0
archetype = {self.ASTEROID_ARCHETYPE_TEMPLATE.format(ast=self.AST_TYPE)}
loadout = {self.ASTEROID_LOADOUT_TEMPLATE.format(ast=self.AST_TYPE)}''')

        # DRILLER
        space_objects.append(f'''[Object]
nickname = {root_name}_driller
pos = {driller_pos[0]:0.3f}, {driller_pos[1]:0.3f}, {driller_pos[2]:0.3f} 
rotate = {driller_rotate[0]:0.3f}, {driller_rotate[1]:0.3f}, {driller_rotate[2]:0.3f}
archetype = {self.DRILLER_ARCHETYPE}
loadout = {self.DRILLER_LOADOUT}
ids_name = 261161
ids_info = 1
reputation = {self.get_space_faction_code()}
behavior = NOTHING
''')

        return DIVIDER.join(space_objects)


class MetroMiningTwo(MetroMiningOne):
    ASTEROID_ARCHETYPE_TEMPLATE = '{ast}_xxxlarge_asteroid4'
    ASTEROID_LOADOUT_TEMPLATE = '{ast}_ast_a04_lock1'
    DRILLER_OFFSET = [315, -235, -10]
    DRILLER_ROTATE = [-20, 120, 0]


class BackgroundComplexObject(StaticObject):
    WORKSPACE_TEMPLATE_NAME = None
    ARCHETYPE_CHANGE_FROM = None
    ARCHETYPE_CHANGE_TO = None
    ROTATE = 0

    def has_appearance(self):
        return True

    def get_inspace_nickname(self):
        return '{system_name}_bgcmx_{index:02d}'.format(system_name=self.system.NAME, index=self.INDEX)

    def get_template_initial_data(self):
        if self.WORKSPACE_TEMPLATE_NAME is None:
            raise Exception(f'Object {self} have no workspace template')
        return ObjectTemplateLoader.get_template(self.WORKSPACE_TEMPLATE_NAME)

    def get_system_content(self):
        archetype_changes = []
        if self.ARCHETYPE_CHANGE_TO:

            if self.ARCHETYPE_CHANGE_FROM is None:
                raise Exception(f'Object {self} have no configured archetype changes')

            archetype_changes.append(
                [self.ARCHETYPE_CHANGE_FROM, self.ARCHETYPE_CHANGE_TO]
            )

        the_base = SpaceObjectTemplate(
            template=self.get_template_initial_data(),
            space_object_name=self.WORKSPACE_TEMPLATE_NAME,  # should be same inside
        )
        return the_base.get_instance(
            new_space_object_name=self.get_inspace_nickname(),
            archetype_changes=archetype_changes,
            move_to=self.get_position(),
            rotate_core=self.ROTATE
        )


class BackgroundTunnelOmega13(BackgroundComplexObject):
    ALIAS = 'tunnel'
    WORKSPACE_TEMPLATE_NAME = 'om13ast'
    ARCHETYPE_CHANGE_FROM = 'om15'  # it's initially om15 asteroid kind


class DangeonMainDeathZone(BackgroundComplexObject):
    ALIAS = 'death'
    WORKSPACE_TEMPLATE_NAME = 'arch_death'
    # ARCHETYPE_CHANGE_FROM = 'om15'  # do nothing


class DangeonRtcDeathZone(BackgroundComplexObject):
    ALIAS = 'death'
    WORKSPACE_TEMPLATE_NAME = 'rtc_death'
    # ARCHETYPE_CHANGE_FROM = 'om15'  # do nothing


class CustomerEncounterZone(SystemObject):
    ALIAS = 'npc'
    SHIPS = None
    ENCOUNTERS = None
    TOUGHNESS = 20
    # DENSITY = 3
    # REPOP_TIME = 25
    # MAX_BATTLE_SIZE = 4
    # RELIEF_TIME = 35
    DENSITY = 3
    MAX_BATTLE_SIZE = 4
    REPOP_TIME = 25
    RELIEF_TIME = 35

    def get_inspace_nickname(self):
        return '{system_name}_enc_{alias}_{index}'.format(system_name=self.system.NAME, alias=self.ALIAS, index=self.INDEX)

    def get_encounters(self):
        return self.ENCOUNTERS

    def get_ships(self):
        ships = []
        for enc in self.ENCOUNTERS:
            ships += enc.get_ships()
        return ships

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.ENCOUNTERS is None or len(self.ENCOUNTERS) == 0:
            raise Exception(f'Encounter {self} have no encounters')

        if self.get_faction() is None:
            raise Exception(f'Encounter {self} have no faction')

        self.encounters = []
        enc_name = self.get_inspace_nickname()
        i = 1

        for enc in self.ENCOUNTERS:
            for ship in enc.get_ships():
                if ship.is_dynamic():
                    ship.npc.set_name(f'custom_enc_{self.system.NAME}_{ship.name}')
                    ship.npc.change_have_npc_class(False)  # force remove from universe

            self.encounters.append(
                encounter.DynamicEncounter(
                    self.system,
                    f'{enc_name}_{i}',
                    enc.get_ships(),
                    encounter.JOB_DEFEND,
                    chance=enc.get_chance(),
                )
            )

            i += 1

    def get_defined_encounters(self):
        return self.encounters

    def get_system_content(self):
        pos = self.get_position()
        rot = self.get_rotate()
        shape = self.get_shape()
        size = self.get_size()

        content = [f'''[zone]
nickname = Zone_{self.get_inspace_nickname()}_enc
pos = {pos[0]:0.2f}, {pos[1]:0.2f}, {pos[2]:0.2f}
rotate = {rot[0]:0.2f}, {rot[1]:0.2f}, {rot[2]:0.2f}
shape = {shape}
size = {','.join([str(s) for s in size])}
toughness = {self.TOUGHNESS}
density = {self.DENSITY}
repop_time = {self.REPOP_TIME}
max_battle_size = {self.MAX_BATTLE_SIZE}
relief_time = {self.RELIEF_TIME}
''']

        for enc in self.encounters:
            content.append(
                f'encounter = {enc.get_nickname()}, 1, {enc.get_chance()}'
            )
            content.append(
                f'faction = {self.get_faction_code()}, 1'
            )
        return SINGLE_DIVIDER.join(content)


class HelpPlayback(StaticObject):
    ALIAS = 'help'
    ARCHETYPE = 'dangeon_infocard'
    PLAYBACK_ARCHETYPE = 'help_playback'
    PLAYBACK_OFFSET = (0, 100, 0)
    SOUND = None
    PLAYBACK_FACTION = faction.Nomad

    def has_appearance(self):
        return True

    def get_system_content(self):
        content = []

        if self.SOUND is None:
            raise Exception(f'Help file {self} have no sound')

        if self.SOUND not in AutoSoundFX.MEMBERS:
            raise Exception('Unknown sound')

        full_alias = self.get_full_alias()

        pos = self.system.template.get_item_pos(full_alias)
        rot = self.system.template.get_item_rotate(full_alias)

        playback_pos = [
            pos[0] + self.PLAYBACK_OFFSET[0],
            pos[1] + self.PLAYBACK_OFFSET[1],
            pos[2] + self.PLAYBACK_OFFSET[2],
        ]
        playback_rot = [180, 0, 0]

        content.append(
            self.ARCHETYPE_TEMPLATE.format(
                nickname=f'{self.system.NAME}_help_{self.ALIAS}_{self.INDEX}',
                archetype=self.ARCHETYPE,
                pos='{}, {}, {}'.format(*pos),
                rotate='{}, {}, {}'.format(*rot),
            )
        )

        content.append(
            self.ARCHETYPE_TEMPLATE.format(
                nickname=f'{self.system.NAME}_help_{self.ALIAS}_{self.INDEX}_playback',
                archetype=self.PLAYBACK_ARCHETYPE,
                pos='{}, {}, {}'.format(*playback_pos),
                rotate='{}, {}, {}'.format(*playback_rot),
            )
        )

        loadout = f'infocard_playback_{self.SOUND}'
        content.append(f'loadout = {loadout}')
        content.append(f'visit = 0')
        content.append(f'reputation = {self.PLAYBACK_FACTION.get_code()}')
        content.append(f'behavior = NOTHING')
        content.append(f'pilot = pilot_solar_ultimate')

        return DIVIDER.join(content)
