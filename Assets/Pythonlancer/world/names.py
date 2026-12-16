FACTION_RH = 1
FACTION_LI = 2
FACTION_BR = 3
FACTION_KU = 4
FACTION_CO = 5

ALL_FACTIONS = [
    FACTION_RH,
    FACTION_LI,
    FACTION_BR,
    FACTION_KU,
    FACTION_CO,
]

# GUNS

LIGHTGUN = 'light'
HEAVYGUN = 'heavy'
CIVGUN = 'civilian'
PIRATEGUN = 'pirate'
HUNTERGUN = 'hunter'
SHIELDGUN = 'shield'

# MISSILE

MAIN_MISSILE = 'missile_main'
FAST_MISSILE = 'missile_fast'
MAIN_SUPER_MISSILE = 'missile_main_super'
SHIELD_MISSILE = 'missile_shield'
CD_MISSILE = 'missile_cd'
TORPEDO_MISSILE = 'missile_torp'
MINE_CIV = 'mine_civ'
MINE_PROF = 'mine_prof'
MINE_MIL = 'mine_mil'
CM = 'cm'
REPAIR = 'ge_s_repair'
BATTERY = 'ge_s_battery'
CLOAK = 'cloak'

DEBUG_CLASSES = [1, 2, 3, 4, 5, 6]
DEBUG_CLASSES_SHIELDGUN = [1, 3, 4]

WEAPON_RH = 1
WEAPON_LI = 2
WEAPON_BR = 3
WEAPON_KU = 4
WEAPON_BW = 5

EQUIP_RH = 'rh'
EQUIP_LI = 'li'
EQUIP_BR = 'br'
EQUIP_KU = 'ku'
EQUIP_BW = 'bw'

# MISC EQUIP TYPES

GEN_MAIN = 20
GEN_CIV = 21
GEN_PIRATE = 22

RH_MAIN = 1
RH_CIV = 2
RH_PIRATE = 3

LI_MAIN = 4
LI_CIV = 5
LI_PIRATE = 6

BR_MAIN = 7
BR_CIV = 8
BR_PIRATE = 9

KU_MAIN = 10
KU_CIV = 11
KU_PIRATE = 12

CO_ORDER = 13
CO_CORSAIR = 14
CO_OUTCAST = 15

TYPE_PER_GEN_TYPE = {
    EQUIP_RH: {
        GEN_MAIN: RH_MAIN,
        GEN_CIV: RH_CIV,
        GEN_PIRATE: RH_PIRATE,
    },

    EQUIP_LI: {
        GEN_MAIN: LI_MAIN,
        GEN_CIV: LI_CIV,
        GEN_PIRATE: LI_PIRATE,
    },

    EQUIP_BR: {
        GEN_MAIN: BR_MAIN,
        GEN_CIV: BR_CIV,
        GEN_PIRATE: BR_PIRATE,
    },

    EQUIP_KU: {
        GEN_MAIN: KU_MAIN,
        GEN_CIV: KU_CIV,
        GEN_PIRATE: KU_PIRATE,
    },

    EQUIP_BW: {
        GEN_MAIN: CO_ORDER,
        GEN_CIV: CO_OUTCAST,
        GEN_PIRATE: CO_CORSAIR,
    }

}

# COMMODITY

DEFAULT = 'default'
BASIC = 'basic'
ROID = 'roid'
ALLOY = 'alloy'
PRODUCT = 'product'
LUXURY = 'luxury'
CONTRABAND = 'contraband'

TERRAFORM_MINERALS = 'terraform_minerals'
TERRAFORM_GASES = 'terraform_gases'
LASER_BEAM_PARS = 'laserbeam_parts'

BASIC_WATER = 'water'
BASIC_OXYGEN = 'oxygen'
BASIC_FOOD = 'food'
BASIC_CONSUMER = 'consumer'
BASIC_MEDS = 'meds'
BASIC_WEAPONS = 'weapons'
BASIC_TOXIC = 'toxic'

METAL = 'metal'
POWER_SOLAR_EMPTY = 'power_solar_empty'
POWER_SOLAR = 'power_solar'
ALLOY_BASIC = 'alloy'
GAS_BALLOONS = 'gas_balloons'
WATER_EXTRA = 'water_extra'
GAS_FUEL = 'gas_fuel'

DIAMONDS = 'diamonds'
LUXURY_DIAMONDS = 'luxury_diamonds'
NIOBIUM = 'niobium'
PROD_MACHINES = 'prod_machines'
STATION_PANELS = 'station_panels'
ALLOY_HEAVY = 'alloy_heavy'
ROID_MINER_PARTS = 'roid_miner_parts'
SMELTER_PARTS = 'smelter_parts'
SHIP_HULL_PANELS = 'ship_hull_panels'

BERILIUM = 'berilium'
NICOLLUM = 'nicollum'
LUXURY_GOODS = 'luxury_goods'
TLR_PARTS = 'tlr_parts'
ENGINE_PARTS = 'engine_parts'
JUMPGATE_PARTS = 'jumpgate_parts'
ALLOY_TEMPERATURE = 'alloy_temperature'
MINING_EQUIPMENT = 'mining_equipment'
POLYMERS = 'polymers'

URANIUM = 'uranium'
PLUMBUM = 'plumbum'
REACTORS = 'reactors'
MOX_FUEL = 'mox_fuel'
AMMUNITION = 'ammunition'
LUXURY_FOOD = 'luxury_food'
ALLOY_RADIATION = 'alloy_radiation'
GREENHOUSE_PARTS = 'greenhouse_parts'
DEFENCE_SYSTEMS = 'defence_systems'

GOLD = 'gold'
SILVER = 'silver'
ELECTRONICS = 'electronics'
LUXURY_GOLD = 'luxury_gold'
OPTICAL_CHIPS = 'optical_chips'
ALLOY_CONDUCTOR = 'alloy_conductor'
GAS_MINER_PARTS = 'gas_miner_parts'
SOLAR_PLANT_PARTS = 'solar_plant_parts'
RESEARCH_EQUIP = 'research_equip'

MED_KITS = 'med_kits'
TEXTILES = 'textiles'
DEAD_CELLS = 'dead_cells'
MECH_RETURN = 'mech_return'
ORGANICS = 'organics'
HOT_PARTS = 'hot_parts'
E_SCRAP = 'e_scrap'
INERT = 'inert'
FILTERS = 'filters'
SAMPLES = 'samples'
PUMPS = 'pumps'
DRIVES = 'drives'
LIGHT_ALLOY = 'light_alloy'
BAUXITE = 'bauxite'
IRON = 'iron'
QUARTZ = 'quartz'
COPPER = 'copper'
PLATINUM = 'platinum'
RARE_EARTH = 'rare_earth'
TITANIUM = 'titanium'
PHOSPHATES = 'phosphates'
CABINS = 'cabins'
WIRE = 'wire'
CERAMICS = 'ceramics'
CATALYSTS = 'catalysts'
REAGENTS = 'reagents'
LUBRICANTS = 'lubricants'
COOLANT = 'coolant'
CARBON = 'carbon'
SENSORS = 'sensors'
WAFERS = 'wafers'
GLASS = 'glass'

DEFAULT_COMMS = [
    BASIC_WATER,
    BASIC_OXYGEN,
    BASIC_FOOD,
    BASIC_CONSUMER,
    BASIC_MEDS,
    BASIC_WEAPONS,
    BASIC_TOXIC,

    METAL,
    POWER_SOLAR_EMPTY,
    POWER_SOLAR,
    ALLOY_BASIC,
    GAS_BALLOONS,
    WATER_EXTRA,
    GAS_FUEL,
]

DEFAULT_PRODS = [
    BASIC_WATER,
    BASIC_OXYGEN,
    BASIC_FOOD,
    BASIC_CONSUMER,
    BASIC_MEDS,
    BASIC_WEAPONS,
    BASIC_TOXIC,

    METAL,
    ALLOY_BASIC,
    GAS_FUEL,
]

RH_COMMS = [
    DIAMONDS,
    LUXURY_DIAMONDS,
    NIOBIUM,
    PROD_MACHINES,
    STATION_PANELS,
    ALLOY_HEAVY,
    ROID_MINER_PARTS,
    SMELTER_PARTS,
    SHIP_HULL_PANELS,
]

LI_COMMS = [
    BERILIUM,
    NICOLLUM,
    LUXURY_GOODS,
    TLR_PARTS,
    ENGINE_PARTS,
    JUMPGATE_PARTS,
    ALLOY_TEMPERATURE,
    MINING_EQUIPMENT,
    POLYMERS,
]

BR_COMMS = [
    URANIUM,
    PLUMBUM,
    REACTORS,
    MOX_FUEL,
    AMMUNITION,
    LUXURY_FOOD,
    ALLOY_RADIATION,
    GREENHOUSE_PARTS,
    DEFENCE_SYSTEMS,
]

KU_COMMS = [
    GOLD,
    SILVER,
    ELECTRONICS,
    LUXURY_GOLD,
    OPTICAL_CHIPS,
    ALLOY_CONDUCTOR,
    GAS_MINER_PARTS,
    SOLAR_PLANT_PARTS,
    RESEARCH_EQUIP,
]

RH_COMMS_PRODS = [
    DIAMONDS,
    NIOBIUM,
    STATION_PANELS,
    ALLOY_HEAVY,
    ROID_MINER_PARTS,
    SMELTER_PARTS,
    SHIP_HULL_PANELS,
] + DEFAULT_PRODS

LI_COMMS_PRODS = [
    BERILIUM,
    NICOLLUM,
    TLR_PARTS,
    ENGINE_PARTS,
    JUMPGATE_PARTS,
    ALLOY_TEMPERATURE,
    MINING_EQUIPMENT,
    POLYMERS,
] + DEFAULT_PRODS

BR_COMMS_PRODS = [
    URANIUM,
    PLUMBUM,
    REACTORS,
    MOX_FUEL,
    AMMUNITION,
    ALLOY_RADIATION,
    GREENHOUSE_PARTS,
    DEFENCE_SYSTEMS,
] + DEFAULT_PRODS

KU_COMMS_PRODS = [
    GOLD,
    SILVER,
    ELECTRONICS,
    OPTICAL_CHIPS,
    ALLOY_CONDUCTOR,
    GAS_MINER_PARTS,
    SOLAR_PLANT_PARTS,
    RESEARCH_EQUIP,
] + DEFAULT_PRODS

GLOBAL_COMMS = RH_COMMS + LI_COMMS + BR_COMMS + KU_COMMS


def roid(item):
    return f'comm_roid_{item}'