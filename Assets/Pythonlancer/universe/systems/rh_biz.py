from fx.space import Dust, JumpholeEffect
from fx.sound import Ambience
import fx.neuralnet as nn

from managers.tools import query as Q
from world.names import *
from universe.content import meta

from universe import markets

from universe.content.member import Member
from universe.content.system_object import TOP, BOTTOM, LEFT, RIGHT
from universe.content import main_objects
from universe.content import zones
from universe.content import asteroid_definition
from universe.content import interior
from universe.content import dealers
from universe.audio.space_voice import SpaceVoice
from universe import faction
from universe.content import mineable
from templates.solar import asteroid
from templates.solar import debris_box
from templates.nebula import rh_biz_nebula
from templates.nebula import exclusion

from templates.dockable import pirate
from templates.dockable import astbase
from templates.dockable import constanta
from templates.dockable import shipyards
from templates.dockable import alg
from templates.dockable import research
from templates.dockable import rheinland_military

from text.strings import MultiString as MS


class BizmarkMember(Member):
    FACTION = faction.RheinlandMain
    INTERIOR_BG1 = interior.INTERIOR_RH_BIZMARK
    WEAPON_FACTION = WEAPON_RH
    EQUIP_FACTION = EQUIP_RH


class BizmarkStaticText(BizmarkMember, main_objects.RawText):
    SPACE_CONTENT = '''[SystemInfo]
name = rh_biz
space_color = 10, 6, 0
local_faction = rh_grp
space_farclip = 75000

[TexturePanels]
file = universe\\heavens\\shapes.ini

[Dust]
spacedust = Dust

[SpaceLayer]
; Far veils: huge, faint, world-anchored -- air and parallax between the ship and the sky.
shapes = solar\\nebula\\generic_shapes.ini
shape = generic_exterior1
shape = generic_exterior2
shape = generic_exterior3
shape = generic_exterior4
color = 150, 110, 80
color_b = 90, 60, 40
alpha = 0.08
size = 800, 1800
near_distance = 8000
far_distance = 40000
density = 1.2
clump_size = 15000
clump_coverage = 0.5
forward = 2
spin = 0.5
count = 40

[SpaceLayer]
; Mid wisps: closer and smaller, they stream past when flying.
shapes = solar\\nebula\\generic_shapes.ini
shape = generic_cloud1
shape = generic_cloud2
shape = generic_cloud3
shape = generic_cloud4
color = 170, 130, 100
alpha = 0.08
size = 120, 300
near_distance = 1000
far_distance = 7000
density = 1
clump_size = 3500
clump_coverage = 0.5
spin = 1.5
count = 50

[SpaceLayer]
; Near stars: soft points between the ship and the star sphere, a faint parallax when flying.
shapes = solar\\stararch.ini
shape = glow2
color = 255, 230, 200
color_b = 255, 245, 230
alpha = 0.5
size = 30, 90
near_distance = 15000
far_distance = 45000
density = 0.6
clump_size = 30000
clump_coverage = 0.3
blend = additive
lit = 0
spin = 0
count = 300

[Music]
space = music_rh_space
danger = music_rh_danger
battle = music_rh_battle

[Ambient]
color = 10, 6, 0

[LightSource]
nickname = Bizmark_Sys_Light
pos = 0, 0, 0
color = 200, 200, 255
range = 200000
type = DIRECTIONAL
atten_curve = DYNAMIC_DIRECTION

[zone]
nickname = zone_rh_biz_system_status
pos = 0, 0, 0
shape = SPHERE
size = 100000
property_flags = 512 ;lava - MILITARY
;property_flags = 256 ;ice - TRADING
;property_flags = 2048 ;crystal - GASMINING

[Background]
complex_stars = solar\\stars_mod\\new_generic.cmp
nebulae = solar\\stars_mod\\rh_biz_nebula.cmp
basic_stars = solar\\stars_mod\\new_generic.cmp
'''


class BizmarkAsteroidDefinition(asteroid_definition.CaliforniaBeriliumAsteroidDefinition):
    ABSTRACT = True
    NAME = None
    DYNAST = True
    BELT = True
    BILLBOARDS = True


class BizmarkAsteroidZone1(BizmarkMember, zones.AsteroidZone):
    INDEX = 1
    ASTEROID_DEFINITION_CLASS = BizmarkAsteroidDefinition


class BizmarkAsteroidZone2(BizmarkMember, zones.AsteroidZone):
    INDEX = 2
    ASTEROID_DEFINITION_CLASS = BizmarkAsteroidDefinition


class BizmarkDebrisZone1(BizmarkMember, zones.DebrisZone):
    INDEX = 1
    ASTEROID_DEFINITION_CLASS = asteroid_definition.DebrisDefinition


class BizmarkDebrisZone2(BizmarkMember, zones.DebrisZone):
    INDEX = 2
    ASTEROID_DEFINITION_CLASS = asteroid_definition.DebrisDefinition


class BizmarkDebrisZone3(BizmarkMember, zones.DebrisZone):
    INDEX = 3
    ASTEROID_DEFINITION_CLASS = asteroid_definition.DebrisDefinition


class BizmarkDebrisZone4(BizmarkMember, zones.DebrisZone):
    INDEX = 4
    ASTEROID_DEFINITION_CLASS = asteroid_definition.DebrisDefinition


class BizmarkTopLeftNebula(BizmarkMember, zones.NebulaZone):
    INDEX = 1
    CONTENT_TEMPLATE = rh_biz_nebula.BizmarkBrownNebulaTemplate
    SPACEDUST = Dust.ATTRACT
    SPACEDUST_MAXPARTICLES = 40
    MUSIC = Ambience.NEBULA_DMATTER


class BizmarkTopRightNebula(BizmarkMember, zones.NebulaZone):
    INDEX = 2
    CONTENT_TEMPLATE = rh_biz_nebula.BizmarkBrownNebulaTemplate
    SPACEDUST = Dust.ATTRACT
    SPACEDUST_MAXPARTICLES = 40
    MUSIC = Ambience.NEBULA_DMATTER


class Bizmark8Sun(BizmarkMember, main_objects.Sun):
    STAR = 'Ku01_sun'
    LOADOUT = 'large_blue_sun_fx'


class BizmarkSigma8Jumpgate(BizmarkMember, main_objects.Jumpgate):
    INDEX = 1
    REL = TOP
    TARGET_SYSTEM_NAME = 'sig8'


class BizmarkMunchenJumpgate(BizmarkMember, main_objects.Jumpgate):
    INDEX = 2
    REL = LEFT
    TARGET_SYSTEM_NAME = 'rh_mnh'


class BizmarkOmega15Jumpgate(BizmarkMember, main_objects.Jumpgate):
    INDEX = 3
    REL = BOTTOM
    TARGET_SYSTEM_NAME = 'om15'


BROWN_EXCLUSION_PARAMS = {
    'zone_shell': exclusion.EDGE_EXCLUSION,
    'shell_scalar': 1.1,
    'max_alpha': 0.5,
    'exclusion_tint': '150, 80, 40',
    'fog_far': 7000,
}


class BizmarkSigma8Jumphole(BizmarkMember, main_objects.Jumphole):
    REL = TOP

    TARGET_SYSTEM_NAME = 'sig8'

    LOADOUT = JumpholeEffect.LIGHT

    NEBULA_EXCLUSION_ZONE_SIZE = 2500
    EXCLUSION_PARAMS = BROWN_EXCLUSION_PARAMS
    NEBULA_ZONES = [BizmarkTopLeftNebula]


class BizmarkDockRing(BizmarkMember, main_objects.LargePlanetDockring):
    BASE_INDEX = 1
    REL = RIGHT
    INTERIOR_CLASS = interior.CustomFullSplitRoomInterior
    DEALERS = dealers.RheinlandPlanetDealers
    SHIP_SET = markets.ShipSet('ge_fighter2', 'ge_fighter3', 'bw_freighter')
    RU_NAME = MS('Планета Бисмарк', 'Planet Bismarck')

    BASE_PROPS = meta.LargePlanet(
        objectives=[
            meta.ProduceBest(LUXURY_DIAMONDS),
            meta.ProduceBest(SMELTER_PARTS),
            meta.ProduceCheap(OPTICAL_CHIPS),
            meta.ProduceCheap(RESEARCH_EQUIP),
            meta.ProduceNormal(SOLAR_PLANT_PARTS),
            meta.ProduceBad(DEFENCE_SYSTEMS),
            meta.Consume(DEAD_CELLS),
            meta.Consume(GLASS),
            meta.Consume(WAFERS),
        ]
    )


class BizmarkTrading(BizmarkMember, main_objects.TradingBase):
    BASE_INDEX = 2
    REL = RIGHT
    SPACE_OBJECT_TEMPLATE = shipyards.HeavyBarrelShipyard

    INTERIOR_CLASS = interior.OutpostShipdealerInterior
    DEALERS = dealers.RheinlandCivilianDealers
    SHIP_SET = markets.ShipSet('rh_freighter')
    RU_NAME = MS('Станция Бремен', "Bremen Station")

    BASE_PROPS = meta.LargeTradingBase(
        objectives=[
            meta.HaveGreenhouse(),
            meta.ProduceCheap(FILTERS),
            meta.Consume(ORGANICS),
            meta.Consume(PUMPS),
            meta.Consume(TEXTILES),
        ]
    )


class BizmarkBattleship(BizmarkMember, main_objects.RheinlandBattleship):
    BASE_INDEX = 3
    REL = LEFT

    INTERIOR_CLASS = interior.BattleshipInterior
    INTERIOR_EXTRA_ROOMS = ['''
;mission 02 special room
[Room]
nickname = Deck2
file = Universe\\SYSTEMS_MOD\\RH_BIZMARK\\Room\\rh_biz_03_deck2.ini
    ''']
    DEALERS = dealers.RheinlandMilitaryDealers
    SHIP_SET = markets.ShipSet('bw_fighter')
    RU_NAME = MS('Линкор Шарнхорст', "Battleship Scharnhorst")

    BASE_PROPS = meta.Battleship(
        objectives=[
            meta.ProduceNormal(HOT_PARTS),
        ]
    )


class BizmarkResearch(BizmarkMember, main_objects.ResearchStation):
    ALIAS = 'research'
    INDEX = 1
    BASE_INDEX = 4
    REL = RIGHT
    SPACE_OBJECT_TEMPLATE = research.RheinlandResearch
    RU_NAME = MS('Исследовательская станция Мюнстер', 'Münster Research Station')

    INTERIOR_CLASS = interior.StationBshbarInterior
    DEALERS = dealers.RheinlandCivilianDealers

    BASE_PROPS = meta.Research(
        objectives=[
            meta.ProduceNormal(MED_KITS),
            meta.ProduceNormal(SENSORS),
            meta.ProduceCheap(E_SCRAP),
        ]
    )


class BizmarkMilitary(BizmarkMember, main_objects.Station):
    ALIAS = 'military'
    BASE_INDEX = 5
    REL = BOTTOM
    SPACE_OBJECT_TEMPLATE = rheinland_military.RheinlandMilitary

    RU_NAME = MS('Станция Кёльн', 'Station Köln')

    LOCKED_DOCK = True
    KEY_COLLECT_FX = nn.FX_GOT_KEY_STATION

    INTERIOR_CLASS = interior.StationInterior
    DEALERS = dealers.RheinlandMilitaryDealers

    BASE_PROPS = meta.MediumStation(
        objectives=[
            meta.SupportBattleships(),
            meta.ConsumeHeavyMunitions(),
        ]
    )
    CALC_STORE = False


class BizmarkShipyard(BizmarkMember, main_objects.Shipyard):
    BASE_INDEX = 6
    REL = TOP
    REL_DRIFT = 1000
    SPACE_OBJECT_TEMPLATE = constanta.Constanta
    RU_NAME = MS('Верфь Киль', "Kiel Shipyard")

    INTERIOR_CLASS = interior.StationInterior
    DEALERS = dealers.RheinlandCivilianDealers

    BASE_PROPS = meta.Shipyard(
        objectives=[
            meta.ProduceCheap(MECH_RETURN),
        ]
    )


class BizmarkRefinery(BizmarkMember, main_objects.Refinery):
    BASE_INDEX = 7
    REL = BOTTOM
    SPACE_OBJECT_TEMPLATE = alg.AlgBaseBerlin
    RU_NAME = MS('Станция Дортмунд', 'Dortmund Station')

    INTERIOR_CLASS = interior.StationInterior
    DEALERS = dealers.RheinlandCivilianDealers

    ASTEROID_ZONES = [
        BizmarkDebrisZone4,
    ]

    BASE_PROPS = meta.Refinery(
        objectives=[
            meta.ProduceNormal(GLASS),
            meta.ProduceBest(CERAMICS),
            meta.Consume(CARBON),
            meta.Consume(IRON),
        ]
    )


class BizmarkTopPirate(BizmarkMember, main_objects.PirateStation):
    BASE_INDEX = 8
    INDEX = 1
    REL = TOP
    SPACE_OBJECT_TEMPLATE = pirate.PirateBaseCalifornia
    FACTION = faction.RheinlandPirate

    RU_NAME = MS('База Майнц', "Mainz Base")

    INTERIOR_CLASS = interior.PirateOutpostInterior
    DEALERS = dealers.RheinlandPirateDealers


class BizmarkRightPirate(BizmarkMember, main_objects.PirateAsteroid):
    BASE_INDEX = 9
    INDEX = 2
    REL = RIGHT
    SPACE_OBJECT_TEMPLATE = astbase.BizmarkAsteroidBase
    FACTION = faction.Hessians

    RU_NAME = MS('База Саарбрюкен', "Saarbrücken Base")

    INTERIOR_CLASS = interior.PirateOutpostInterior
    DEALERS = dealers.RheinlandPirateDealers
    ASTEROID_ZONES = [
        BizmarkAsteroidZone1,
    ]


class BizmarkBaseDebrisManufactoring(main_objects.DebrisManufactoring):
    ALIAS = 'deb'
    ROTATE_RANDOM = True
    ARCHETYPE = 'mplatform_cargo'
    LOADOUT = 'mplatform_rh_debris'
    CARGO_MARKET = 'rh_biz_07_base'
    INTERIOR_CLASS = interior.EquipDeckInterior
    DEFENCE_LEVEL = None
    LOCKED_DOCK = True

    INTERIOR_BG1 = interior.INTERIOR_RH_BIZMARK
    AST_EXCLUSION_ZONE_SIZE = 2000
    AST_EXCLUSION_ZONE_PARAMS = {
        'spacedust': Dust.RADIOACTIVE_RED,
        'spacedust_maxparticles': 200,
    }


class BizmarkAbandonedAstBase1(BizmarkMember, main_objects.AbandonedAsteroid):
    ALIAS = 'ast'
    INDEX = 2
    BASE_INDEX = 61
    ROTATE_RANDOM = True
    ARCHETYPE = 'li_cal_base_medium02'
    INTERIOR_CLASS = interior.EquipDeckInterior
    DEFENCE_LEVEL = None
    LOCKED_DOCK = True

    RU_NAME = MS('База Эссен', "Essen Base")

    INTERIOR_BG1 = interior.INTERIOR_RH_BIZMARK
    AST_EXCLUSION_ZONE_SIZE = 3500
    ASTEROID_ZONES = [
        BizmarkAsteroidZone2,
    ]
    AST_EXCLUSION_ZONE_PARAMS = {
        'spacedust': Dust.ASTEROID,
        'spacedust_maxparticles': 200,
    }
    MISC_EQUIP_TYPE = RH_PIRATE
    WEAPON_FACTION = WEAPON_RH
    EQUIP_SET = markets.EquipSet(
        Q.Gun('rh_junkergun', eq_classes=markets.SECRET2),
        Q.Engine(None, eq_classes=markets.SECRET2),
    )


class BizmarkDebrisFactory1(BizmarkMember, BizmarkBaseDebrisManufactoring):
    INDEX = 1
    BASE_INDEX = 51
    CARGO_EXPORTS = [METAL]
    CARGO_IMPORTS = [BASIC_WATER]
    ASTEROID_ZONES = [
        BizmarkDebrisZone1,
    ]
    AST_EXCLUSION_ZONE_SIZE = 3500
    RU_NAME = MS('База Вадерн', 'Wadern Base')
    MISC_EQUIP_TYPE = RH_MAIN
    EQUIP_SET = markets.EquipSet(
        Q.Thruster(RH_CIV, eq_classes=markets.SECRET3),
        Q.Power(RH_PIRATE, eq_classes=markets.SECRET2),
    )


class BizmarkDebrisFactory2(BizmarkMember, BizmarkBaseDebrisManufactoring):
    INDEX = 2
    BASE_INDEX = 52
    CARGO_EXPORTS = [GLASS, ALLOY_BASIC]
    CARGO_IMPORTS = [SMELTER_PARTS, BASIC_CONSUMER, QUARTZ, METAL]
    ASTEROID_ZONES = [
        BizmarkDebrisZone2,
    ]
    AST_EXCLUSION_ZONE_SIZE = 3500
    RU_NAME = MS('База Марпинген', "Marpingen Base")
    MISC_EQUIP_TYPE = RH_MAIN
    EQUIP_SET = markets.EquipSet(
        Q.Thruster(RH_CIV, eq_classes=markets.SECRET2),
        Q.Power(RH_PIRATE, eq_classes=markets.SECRET3),
    )


class BizmarkDebrisFactory3(BizmarkMember, BizmarkBaseDebrisManufactoring):
    INDEX = 3
    BASE_INDEX = 53
    CARGO_EXPORTS = [CERAMICS, ALLOY_TEMPERATURE]
    CARGO_IMPORTS = [QUARTZ, CARBON, COOLANT]
    ASTEROID_ZONES = [
        BizmarkDebrisZone3,
    ]
    AST_EXCLUSION_ZONE_SIZE = 3500
    RU_NAME = MS('База Гернсхайм', 'Gersheim Base')
    MISC_EQUIP_TYPE = RH_MAIN
    EQUIP_SET = markets.EquipSet(
        Q.Thruster(RH_PIRATE, eq_classes=markets.SECRET2),
        Q.Power(RH_MAIN, eq_classes=markets.SECRET2),
    )


class BizmarkPirateAsteroidReward(BizmarkMember, mineable.AsteroidRewardsGroupUltra):
    NAME = 'rh_biz_rock'
    SOLAR = asteroid.AsteroidCalifornia
    REWARD_ITEM = roid(BERILIUM)
    ULTRA_REWARD_BASES = [
        BizmarkAbandonedAstBase1,
    ]


class BizmarkDebrisBoxReward(BizmarkMember, mineable.DefaultDebrisBoxRewardsGroup):
    NAME = 'rh_biz_debrisbox'
    SOLAR = debris_box.DebrisBox
    REWARD_ITEM = 'comm_scrap_metal'
    ULTRA_REWARD_BASES = [
        BizmarkDebrisFactory1,
        BizmarkDebrisFactory2,
        BizmarkDebrisFactory3,
    ]


class BizmarkPirateAsteroids(BizmarkMember, mineable.AsteroidStaticField):
    INDEX = 1
    FIELD_CLASS = mineable.BackgroundAsteroidsField
    REWARDS_GROUP_CLASS = BizmarkPirateAsteroidReward


class BizmarkAbandonedAsteroids1(BizmarkMember, mineable.AsteroidRewardField):
    INDEX = 2
    FIELD_CLASS = mineable.MineableAsteroidField
    REWARDS_GROUP_CLASS = BizmarkPirateAsteroidReward
    MEDIUM_REWARD_CHANCE = 0.25
    ULTRA_REWARD = True
    ULTRA_BASE = BizmarkAbandonedAstBase1


class BizmarkBaseDebrisBoxRewardField(mineable.DebrisBoxRewardField):
    FIELD_CLASS = mineable.MineableDebrixBoxField
    REWARDS_GROUP_CLASS = BizmarkDebrisBoxReward
    MEDIUM_REWARD_CHANCE = 0.5
    HIGH_REWARD_CHANCE = 0.25
    ULTRA_REWARD = True


class BizmarkDebrisBoxField1(BizmarkMember, BizmarkBaseDebrisBoxRewardField):
    INDEX = 1
    ULTRA_BASE = BizmarkDebrisFactory1


class BizmarkDebrisBoxField2(BizmarkMember, BizmarkBaseDebrisBoxRewardField):
    INDEX = 2
    ULTRA_BASE = BizmarkDebrisFactory2


class BizmarkDebrisBoxField3(BizmarkMember, BizmarkBaseDebrisBoxRewardField):
    INDEX = 3
    ULTRA_BASE = BizmarkDebrisFactory3


class BizmarkPlanet1(BizmarkMember, main_objects.Planet):
    ARCHETYPE = 'planet_earthsnwcld_3000'
    SPHERE_RADIUS = 3000
    RELATED_DOCK_RING = BizmarkDockRing


class BizmarkPlanet2(BizmarkMember, main_objects.Planet):
    INDEX = 2
    ARCHETYPE = 'planet_desored_2000'
    SPHERE_RADIUS = 2000
    RU_NAME = MS('Планета Саксония', "Planet Sachsen")


class BizmarkPlanet3(BizmarkMember, main_objects.Planet):
    INDEX = 3
    ARCHETYPE = 'planet_ice_purple_5000'
    SPHERE_RADIUS = 5000
    RU_NAME = MS('Планета Померания', 'Planet Pommern')


class BizmarkPlanet4(BizmarkMember, main_objects.Planet):
    INDEX = 4
    ARCHETYPE = 'planet_gasgrncld_3000'
    SPHERE_RADIUS = 3000
    RING = True
    RING_ZONE_ALIAS = 'ring'
    RING_ZONE_INDEX = 1
    RING_FILE_NAME = 'bizmark'
    RU_NAME = MS('Планета Лейденшафт', 'Planet Leidenschaft')


class BizmarkConnPlanet1(BizmarkMember, main_objects.TradeConnection):
    OBJ_FROM = BizmarkDockRing
    OBJ_TO = BizmarkSigma8Jumpgate
    SIDE_FROM = BOTTOM
    SIDE_TO = TOP
    TRADELANE_LETTER = 'A'
    HUNTER_DEFENCE_REL = TOP
    ATTACKED_BY = [
        BizmarkRightPirate,
    ]


class BizmarkConnPlanet2(BizmarkMember, main_objects.TradeConnection):
    OBJ_FROM = BizmarkDockRing
    OBJ_TO = BizmarkTrading
    SIDE_FROM = RIGHT
    SIDE_TO = LEFT
    TRADELANE_LETTER = 'B'


class BizmarkConnPlanet3(BizmarkMember, main_objects.TradeConnection):
    OBJ_FROM = BizmarkDockRing
    OBJ_TO = BizmarkBattleship
    OBJ_FROM_TLR_FORCE_OFFSET = (38000, 0, -7000)
    SIDE_FROM = TOP
    SIDE_TO = BOTTOM
    TRADELANE_LETTER = 'C'
    HUNTER_DEFENCE_REL = RIGHT
    ATTACKED_BY = [
        BizmarkRightPirate,
    ]


class BizmarkConnPlanet4(BizmarkMember, main_objects.TradeConnection):
    OBJ_FROM = BizmarkDockRing
    OBJ_TO = BizmarkResearch
    SIDE_FROM = TOP
    SIDE_TO = BOTTOM
    TRADELANE_LETTER = 'D'
    HUNTER_DEFENCE_REL = RIGHT
    ATTACKED_BY = [
        BizmarkRightPirate,
    ]


class BizmarkConnTrading1(BizmarkMember, main_objects.TradeConnection):
    OBJ_FROM = BizmarkTrading
    OBJ_TO = BizmarkMunchenJumpgate
    SIDE_FROM = RIGHT
    SIDE_TO = LEFT
    TRADELANE_LETTER = 'E'
    HUNTER_DEFENCE_REL = TOP
    ATTACKED_BY = [
        BizmarkTopPirate,
    ]


class BizmarkConnBattleship1(BizmarkMember, main_objects.TradeConnection):
    OBJ_FROM = BizmarkBattleship
    OBJ_TO = BizmarkOmega15Jumpgate
    SIDE_FROM = TOP
    SIDE_TO = BOTTOM
    TRADELANE_LETTER = 'F'
    HUNTER_DEFENCE_REL = RIGHT


class BizmarkConnBattleship2(BizmarkMember, main_objects.TradeConnection):
    OBJ_FROM = BizmarkBattleship
    OBJ_TO = BizmarkResearch
    SIDE_FROM = LEFT
    SIDE_TO = RIGHT
    TRADELANE_LETTER = 'G'
    HUNTER_DEFENCE_REL = TOP
    ATTACKED_BY = [
        BizmarkRightPirate,
    ]


class BizmarkConnShipyard1(BizmarkMember, main_objects.TradeConnection):
    OBJ_FROM = BizmarkShipyard
    OBJ_TO = BizmarkMunchenJumpgate
    SIDE_FROM = BOTTOM
    SIDE_TO = TOP
    TRADELANE_LETTER = 'H'
    HUNTER_DEFENCE_REL = LEFT
    ATTACKED_BY = [
        BizmarkTopPirate,
    ]


class BizmarkConnShipyard2(BizmarkMember, main_objects.TradeConnection):
    OBJ_FROM = BizmarkShipyard
    OBJ_TO = BizmarkRefinery
    SIDE_FROM = TOP
    SIDE_TO = BOTTOM
    TRADELANE_LETTER = 'I'
    HUNTER_DEFENCE_REL = LEFT


class BizmarkConnShipyard3(BizmarkMember, main_objects.TradeConnection):
    OBJ_FROM = BizmarkShipyard
    OBJ_TO = BizmarkBattleship
    SIDE_FROM = LEFT
    SIDE_TO = RIGHT
    TRADELANE_LETTER = 'J'
