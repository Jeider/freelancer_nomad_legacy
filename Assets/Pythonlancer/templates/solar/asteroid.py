import random

from text.dividers import DIVIDER
from templates.solar.base_solar import MineableSolar


FUSE_TEMPLATE = '''[fuse]
name = {fuse_main_name}{index:02d}
lifetime = 0.100000
death_fuse = true

[destroy_hp_attachment]
at_t = 0.0
hardpoint = HpFX{index:02d}
fate = debris

[destroy_group]
at_t = 0.000000
group_name = ast{index:02d}_lod1
fate = disappear
'''


COLLISION_TEMPLATE = '''[CollisionGroup]
obj = ast{index:02d}_lod1
separable = true
child_impulse = 1.000000
parent_impulse = 60.000000
debris_type = debris_vanish
fuse = {fuse_name}{index:02d}, 0.000000, 1
explosion_resistance = 0.0001
hit_pts = 10000
root_health_proxy = false
'''

HARDPOINT_NAME_TEMPLATE = 'HpFX{index:02d}'

FUSE_MAIN = 'xast_dmg_ast'


INIT_ITEMS_TEMPLATE = 'equip = {exploder_normal}, {hp}'
INIT_ITEMS_ULTRA_TEMPLATE = 'equip = {exploder_ultra}, {hp}'


class AsteroidSolar(MineableSolar):
    ALIAS = 'asteroid'
    CHUNKS = 10

    DEFAULT_ARCHETYPE = None
    ARCHETYPE_REWARD_MEDIUM = None
    ARCHETYPE_REWARD_HIGH = None
    ARCHETYPE_REWARD_ULTRA = None

    EXPLODER_NORMAL = None
    EXPLODER_ULTRA = None

    def __init__(self):
        self.collis = []
        self.fuses = []
        self.hardpoints = []
        for i in range(1, self.CHUNKS+1):
            self.collis.append(COLLISION_TEMPLATE.format(fuse_name=FUSE_MAIN, index=i))
            self.fuses.append(FUSE_TEMPLATE.format(fuse_main_name=FUSE_MAIN, index=i))
            self.hardpoints.append(HARDPOINT_NAME_TEMPLATE.format(index=i))
        self.init_loadout_items = [
            INIT_ITEMS_TEMPLATE.format(exploder_normal=self.EXPLODER_NORMAL,
                                       hp=hp) for hp in self.hardpoints
        ]
        self.init_loadout_items_ultra = [
            INIT_ITEMS_ULTRA_TEMPLATE.format(exploder_ultra=self.EXPLODER_ULTRA,
                                             hp=hp) for hp in self.hardpoints
        ]

    def get_collisions_string(self):
        return DIVIDER.join(self.collis)

    def get_fuses_string(self):
        return DIVIDER.join(self.fuses)

    def get_hardpoints(self):
        return self.hardpoints

    def get_init_loadout_items(self):
        return self.init_loadout_items

    def get_init_loadout_items_ultra(self):
        return self.init_loadout_items_ultra



class AsteroidOmega15(AsteroidSolar, MineableSolar):
    DEFAULT_ARCHETYPE = 'om15_mineast_super'
    ARCHETYPE_REWARD_MEDIUM = 'om15_mineast_super_medium'
    ARCHETYPE_REWARD_HIGH = 'om15_mineast_super_high'
    ARCHETYPE_REWARD_ULTRA = 'om15_mineast_super_ultra'

    EXPLODER_NORMAL = 'attached_om15_xast_exploder'
    EXPLODER_ULTRA = 'attached_om15_xast_exploder_ultra'

    STATIC_ARCHETYPES = []

    def get_default_archetype(self):
        return self.DEFAULT_ARCHETYPE

    def get_medium_reward_archetype(self):
        return self.DEFAULT_ARCHETYPE # TEMP
        # return self.ARCHETYPE_REWARD_MEDIUM

    def get_high_reward_archetype(self):
        return self.DEFAULT_ARCHETYPE # TEMP
        # return self.ARCHETYPE_REWARD_HIGH

    def get_ultra_reward_archetype(self):
        return self.ARCHETYPE_REWARD_ULTRA

    def get_random_static_archetype(self):
        if len(self.STATIC_ARCHETYPES) == 0:
            raise Exception(f'{self} have no defined static archetypes')
        return random.choice(self.STATIC_ARCHETYPES)


class AsteroidTekagi(AsteroidOmega15):
    DEFAULT_ARCHETYPE = 'ku_tgk_mineast_super'
    ARCHETYPE_REWARD_ULTRA = 'ku_tgk_mineast_super_ultra'

    EXPLODER_NORMAL = 'attached_ku_tgk_xast_exploder'
    EXPLODER_ULTRA = 'attached_ku_tgk_xast_exploder_ultra'

    STATIC_ARCHETYPES = [
        'ku_tgk_static_large_ast01',
        'ku_tgk_static_large_ast02',
        'ku_tgk_static_large_ast03',
        'ku_tgk_static_large_ast04',
    ]


class AsteroidTau37(AsteroidOmega15):
    DEFAULT_ARCHETYPE = 'tau37_mineast_super'
    ARCHETYPE_REWARD_ULTRA = 'tau37_mineast_super_ultra'

    EXPLODER_NORMAL = 'attached_tau37_xast_exploder'
    EXPLODER_ULTRA = 'attached_tau37_xast_exploder_ultra'

    STATIC_ARCHETYPES = [
        'tau37_static_large_ast01',
        'tau37_static_large_ast02',
        'tau37_static_large_ast03',
        'tau37_static_large_ast04',
    ]


class AsteroidCalifornia(AsteroidOmega15):
    DEFAULT_ARCHETYPE = 'li_cal_mineast_super'
    ARCHETYPE_REWARD_ULTRA = 'li_cal_mineast_super_ultra'

    EXPLODER_NORMAL = 'attached_li_cal_xast_exploder'
    EXPLODER_ULTRA = 'attached_li_cal_xast_exploder_ultra'

    STATIC_ARCHETYPES = [
        'li_cal_static_large_ast01',
        'li_cal_static_large_ast02',
        'li_cal_static_large_ast03',
        'li_cal_static_large_ast04',
    ]


class AsteroidCuracao(AsteroidOmega15):
    DEFAULT_ARCHETYPE = 'co_cur_mineast_super'
    ARCHETYPE_REWARD_ULTRA = 'co_cur_mineast_super_ultra'

    EXPLODER_NORMAL = 'attached_co_cur_xast_exploder'
    EXPLODER_ULTRA = 'attached_co_cur_xast_exploder_ultra'

    STATIC_ARCHETYPES = [
        'co_cur_static_large_ast01',
        'co_cur_static_large_ast02',
        'co_cur_static_large_ast03',
        'co_cur_static_large_ast04',
    ]


class AsteroidTau29(AsteroidOmega15):
    DEFAULT_ARCHETYPE = 'tau29_mineast_super'
    ARCHETYPE_REWARD_ULTRA = 'tau29_mineast_super_ultra'

    EXPLODER_NORMAL = 'attached_tau29_xast_exploder'
    EXPLODER_ULTRA = 'attached_tau29_xast_exploder_ultra'

    STATIC_ARCHETYPES = [
        'tau29_static_large_ast01',
        'tau29_static_large_ast02',
        'tau29_static_large_ast03',
        'tau29_static_large_ast04',
    ]


class AsteroidNomadGreen(AsteroidOmega15):
    DEFAULT_ARCHETYPE = 'green_mineast_super'
    ARCHETYPE_REWARD_ULTRA = 'green_mineast_super_ultra'

    EXPLODER_NORMAL = 'attached_green_xast_exploder'
    EXPLODER_ULTRA = 'attached_green_xast_exploder_ultra'

    STATIC_ARCHETYPES = [
        'green_static_large_ast01',
        'green_static_large_ast02',
        'green_static_large_ast03',
        'green_static_large_ast04',
    ]


class AsteroidLava(AsteroidOmega15):
    DEFAULT_ARCHETYPE = 'lava_mineast_super'
    ARCHETYPE_REWARD_ULTRA = 'lava_mineast_super_ultra'

    EXPLODER_NORMAL = 'attached_lava_xast_exploder'
    EXPLODER_ULTRA = 'attached_lava_xast_exploder_ultra'
    #
    # STATIC_ARCHETYPES = [
    #     'tau29_static_large_ast01',
    #     'tau29_static_large_ast02',
    #     'tau29_static_large_ast03',
    #     'tau29_static_large_ast04',
    # ]


class AsteroidIceNormal(AsteroidOmega15):
    CHUNKS = 6
    DEFAULT_ARCHETYPE = 'icecrystal_mineast_super'
    ARCHETYPE_REWARD_ULTRA = 'icecrystal_mineast_super_ultra'

    EXPLODER_NORMAL = 'attached_icecrystal_xast_exploder'
    EXPLODER_ULTRA = 'attached_icecrystal_xast_exploder_ultra'

    #
    # STATIC_ARCHETYPES = [
    #     'tau29_static_large_ast01',
    #     'tau29_static_large_ast02',
    #     'tau29_static_large_ast03',
    #     'tau29_static_large_ast04',
    # ]



class AsteroidIceInsane(AsteroidOmega15):
    CHUNKS = 12

    DEFAULT_ARCHETYPE = 'ice_asteroid_insane'
    ARCHETYPE_REWARD_ULTRA = 'ice_asteroid_insane_ultra'

    EXPLODER_NORMAL = 'attached_icecrystal_xast_exploder'
    EXPLODER_ULTRA = 'attached_icecrystal_xast_exploder_ultra'
