from world.names import *
from text.content import info_commodity as ru_info
from text.infocards import InfocardBuilder
from text.strings import MultiString as MS


POD_RAWMATS = 'rawmats'
POD_HIGHTECH = 'hightech'
POD_FOODS = 'foods'
POD_CONSUMER = 'consumer'
POD_MEDICAL = 'medical'
POD_MUNITIONS = 'munitions'
POD_CONTRABAND = 'contraband'
POD_REFINEDMATS = 'refinedmats'
POD_INDUSTRIAL = 'industrial'
POD_TRANSPARTS = 'transparts'
POD_MACHINES = 'machines'
POD_ELECTRONICS = 'electronics'

ICON_DIAMONDS = 'commod_diamonds'
ICON_ROID = 'crudemats'
ICON_REFINEDMATS = 'refinedmats'
ICON_BATTERY = 'equipicon_shieldbatteries'
ICON_METAL = 'commod_metals'
ICON_HFUEL = 'commod_hfuels'
ICON_INDUSTRIAL = 'industrial'
ICON_HULLPANELS = 'commod_hullpanels'
ICON_TLRPARTS = 'commod_tradelaneparts'
ICON_ENGINECOMP = 'commod_enginecomponents'
ICON_MUNITIONS = 'munitions'
ICON_GREATFOOD = 'commod_luxuryfoods'
ICON_ELECTRONICS = 'electronics'
ICON_WATERROID = 'commod_waterice'
ICON_CHEMICAL = 'commod_chemicals'
ICON_FOOD = 'commod_foodrations'
ICON_CONSUMER = 'commod_consumergoods'
ICON_DRUGS = 'commod_drugs'
ICON_LIGHTARMS = 'commod_lightarms'
ICON_TOXIC = 'commod_toxicwaste'
ICON_FERTILIZER = 'commod_fertilizer'
ICON_MACHINES = 'commod_machines'
ICON_CREDITS = 'commod_credits'
ICON_ARTIFACTS = 'commod_legalartifacts'
ICON_BACTERIA = 'commod_nomadbacteria'
ICON_CHIP = 'commod_opticalchips'
ICON_OPTRONICS = 'commod_optronics'

EQUIP_TEMPLATE = '''[Commodity]
nickname = {nickname}
ids_name = {ids_name}
ids_info = {ids_info}
units_per_container = {units_per_container}
pod_appearance = cargopod_{pod}
loot_appearance = lootcrate_{pod}
decay_per_second = {decay_per_second}
volume = 1
hit_pts = 200
'''

GOOD_TEMPLATE = '''[Good]
nickname = {nickname}
msg_id_prefix = {msg_id_prefix}
equipment = {nickname}
category = commodity
price = {price}
combinable = true
good_sell_price = {good_sell_price}
bad_buy_price = {bad_buy_price}
bad_sell_price = {bad_sell_price}
good_buy_price = {good_buy_price}
shop_archetype = Equipment\\models\\commodities\\nn_icons\\cwire_refinedmats_2.3db
item_icon = Equipment\\models\\commodities\\nn_icons\\{icon}.3db
jump_dist = 4
'''


class Commodity:
    ALIAS = None
    RU_NAME = None
    RU_NAME_REL1 = None
    RU_NAME_REL2 = None
    RU_NAME_REL3 = None
    RU_INFO = MS('', '')
    NICKNAME = None
    POD = None
    ICON = None

    IS_DEFAULT = False
    IS_BASIC = False
    IS_ROID = False
    IS_ALLOY = False
    IS_PRODUCT = False
    IS_LUXURY = False
    IS_CONTRABAND = False

    DEFAULT_PRICE = 100
    PRICE_BEST_RATE = 0.85
    PRICE_CHEAP_RATE = 0.95
    PRICE_NORMAL_RATE = 1.05
    PRICE_BAD_RATE = 1.15
    PRICE_STEP_RATE = 0.14
    PRICE_STEP_DECAY = 0.88
    FREIGHT_HOP_CAP = 6
    PRICE_MAX_RATIO = 2.6
    GOOD_BUY_RATE = 1.000
    GOOD_SELL_RATE = 1.500

    PRICE_VARIANCE_PERCENT = 2

    UNITS_PER_CONTAINER = 30
    DECAY_PER_SECOND = 0

    BASE_COMMODITY = True

    subclasses = []

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.subclasses.append(cls)

    def __init__(self, ids):
        self.ids = ids

        self.ids_name = ids.new_name(self.get_ru_name_clean())
        if self.RU_INFO.get_ru() == '':
            raise Exception(f'Commodity {self} have no info')
        self.ids_info = ids.new_info(
            MS(
                InfocardBuilder.build_equip_infocard(
                    self.get_ru_name_clean().get_ru(),
                    self.get_ru_info()
                ),
                InfocardBuilder.build_equip_infocard(
                    self.get_ru_name_clean().get_en(),
                    self.get_en_info()
                )
            )
        )

        self.depot_names = {}

    def add_depot_name(self, depot_archetype, ids_name):
        self.depot_names[depot_archetype] = ids_name

    def get_depot_name(self, depot_archetype):
        return self.depot_names[depot_archetype]

    def get_market_level(self):
        return self.MARKET_DEFAULT_LEVEL

    def get_nickname(self):
        return self.NICKNAME

    def get_ru_name(self):
        return self.RU_NAME

    def get_ru_name_clean(self):
        return MS(
            self.RU_NAME.get_ru().replace('+', ''),
            self.RU_NAME.get_en()
        )

    def get_ru_name_std(self):
        return self.RU_NAME.lower().replace('+', '')

    def get_ru_name_rel1(self):
        return self.RU_NAME_REL1.lower().replace('+', '') if self.RU_NAME_REL1 else self.RU_NAME.get_ru().lower().replace('+', '')

    def get_ru_name_rel2(self):
        return self.RU_NAME_REL2.lower().replace('+', '')

    def get_ru_name_rel3(self):
        return self.RU_NAME_REL3.lower().replace('+', '')

    def get_en_name_rel1(self):
        return self.RU_NAME.get_en().lower()

    def get_en_name_rel2(self):
        return self.RU_NAME.get_en().lower()

    def get_en_name_rel3(self):
        return self.RU_NAME.get_en().lower()

    def get_name_rel1(self):
        return MS(self.get_ru_name_rel1(), self.get_en_name_rel1())

    def get_ru_info(self):
        return [self.RU_INFO.get_ru()]

    def get_en_info(self):
        return [self.RU_INFO.get_en()]

    def courier_class(self):
        explicit = getattr(self, 'COURIER_CLASS', None)
        if explicit:
            return explicit
        if self.IS_BASIC:
            return 'basic'
        if self.IS_DEFAULT:
            return 'default'
        if self.IS_ROID:
            return 'roid'
        if self.IS_ALLOY:
            return 'alloy'
        if self.IS_PRODUCT:
            return 'product'
        if self.IS_LUXURY:
            return 'luxury'
        return 'default'

    def get_default_price(self):
        return self.DEFAULT_PRICE

    def get_best_price(self):
        return int(round(self.get_default_price() * self.PRICE_BEST_RATE))

    def get_cheap_price(self):
        return int(round(self.get_default_price() * self.PRICE_CHEAP_RATE))

    def get_normal_price(self):
        return int(round(self.get_default_price() * self.PRICE_NORMAL_RATE))

    def get_bad_price(self):
        return int(round(self.get_default_price() * self.PRICE_BAD_RATE))

    def get_price_step(self, depth):
        step = self.get_default_price() * self.PRICE_STEP_RATE
        for _ in range(1, depth):
            step *= self.PRICE_STEP_DECAY
        return step

    def get_consume_price(self, produce_price, depth):
        price = produce_price
        hops = depth if depth < self.FREIGHT_HOP_CAP else self.FREIGHT_HOP_CAP
        for i in range(1, hops + 1):
            price += self.get_price_step(i)
        ceiling = self.get_best_price() * self.PRICE_MAX_RATIO
        if price > ceiling:
            price = ceiling
        if price < produce_price:
            price = produce_price
        return int(round(price))

    def get_ids_name(self):
        return self.ids_name.id

    def get_ids_info(self):
        return self.ids_info.id

    def get_pod(self):
        return self.POD

    def get_units_per_container(self):
        return self.UNITS_PER_CONTAINER

    def get_decay_per_second(self):
        return self.DECAY_PER_SECOND

    def get_equip(self):
        return EQUIP_TEMPLATE.format(
            nickname=self.get_nickname(),
            ids_name=self.get_ids_name(),
            ids_info=self.get_ids_info(),
            pod=self.get_pod(),
            units_per_container=self.get_units_per_container(),
            decay_per_second=self.get_decay_per_second(),
        )

    def get_msg_id_prefix(self):
        return f'gcs_gen_commodity_{self.get_nickname()}'

    def get_good_sell_price(self):
        return f'{self.GOOD_SELL_RATE:.3f}'

    def get_bad_buy_price(self):
        return f'{self.GOOD_SELL_RATE:.3f}'

    def get_bad_sell_price(self):
        return f'{self.GOOD_BUY_RATE:.3f}'

    def get_good_buy_price(self):
        return f'{self.GOOD_BUY_RATE:.3f}'

    def get_good(self):
        return GOOD_TEMPLATE.format(
            nickname=self.get_nickname(),
            msg_id_prefix=self.get_msg_id_prefix(),
            price=self.get_default_price(),
            good_sell_price=self.get_good_sell_price(),
            bad_buy_price=self.get_bad_buy_price(),
            bad_sell_price=self.get_bad_sell_price(),
            good_buy_price=self.get_good_buy_price(),
            icon=self.ICON,
        )


class BasicCommodity:
    DEFAULT_PRICE = 30
    PRICE_STEP_RATE = 0.18
    PRICE_STEP_DECAY = 0.88
    FREIGHT_HOP_CAP = 6
    PRICE_MAX_RATIO = 2.4
    GOOD_BUY_RATE = 1.000
    GOOD_SELL_RATE = 1.450
    IS_BASIC = True
    PRICE_VARIANCE_PERCENT = 25


class DefaultCommodity:
    DEFAULT_PRICE = 45
    PRICE_STEP_RATE = 0.16
    PRICE_STEP_DECAY = 0.88
    FREIGHT_HOP_CAP = 6
    PRICE_MAX_RATIO = 2.6
    GOOD_BUY_RATE = 1.000
    GOOD_SELL_RATE = 1.500
    IS_DEFAULT = True
    PRICE_VARIANCE_PERCENT = 10


class Roid:
    DEFAULT_PRICE = 200
    PRICE_BEST_RATE = 0.75
    PRICE_CHEAP_RATE = 0.90
    PRICE_NORMAL_RATE = 1.05
    PRICE_BAD_RATE = 1.20
    PRICE_STEP_RATE = 0.20
    PRICE_STEP_DECAY = 0.90
    FREIGHT_HOP_CAP = 8
    PRICE_MAX_RATIO = 3.2
    GOOD_BUY_RATE = 1.050
    GOOD_SELL_RATE = 1.800
    IS_ROID = True
    PRICE_VARIANCE_PERCENT = 8


class Alloy:
    DEFAULT_PRICE = 110
    PRICE_STEP_RATE = 0.14
    PRICE_STEP_DECAY = 0.88
    FREIGHT_HOP_CAP = 6
    PRICE_MAX_RATIO = 2.6
    GOOD_BUY_RATE = 1.000
    GOOD_SELL_RATE = 1.350
    IS_ALLOY = True
    PRICE_VARIANCE_PERCENT = 7


class Product:
    DEFAULT_PRICE = 180
    PRICE_STEP_RATE = 0.14
    PRICE_STEP_DECAY = 0.88
    FREIGHT_HOP_CAP = 7
    PRICE_MAX_RATIO = 2.8
    GOOD_BUY_RATE = 1.050
    GOOD_SELL_RATE = 1.350
    IS_PRODUCT = True
    PRICE_VARIANCE_PERCENT = 5


class Luxury:
    DEFAULT_PRICE = 260
    PRICE_BEST_RATE = 0.90
    PRICE_CHEAP_RATE = 1.00
    PRICE_NORMAL_RATE = 1.10
    PRICE_BAD_RATE = 1.20
    PRICE_STEP_RATE = 0.22
    PRICE_STEP_DECAY = 0.90
    FREIGHT_HOP_CAP = 8
    PRICE_MAX_RATIO = 3.6
    GOOD_BUY_RATE = 1.150
    GOOD_SELL_RATE = 1.900
    IS_LUXURY = True
    PRICE_VARIANCE_PERCENT = 3


class Contraband:
    DEFAULT_PRICE = 360
    PRICE_BEST_RATE = 0.85
    PRICE_CHEAP_RATE = 1.00
    PRICE_NORMAL_RATE = 1.15
    PRICE_BAD_RATE = 1.30
    PRICE_STEP_RATE = 0.24
    PRICE_STEP_DECAY = 0.90
    FREIGHT_HOP_CAP = 8
    PRICE_MAX_RATIO = 4.2
    GOOD_BUY_RATE = 1.200
    GOOD_SELL_RATE = 2.100
    IS_CONTRABAND = True
    PRICE_VARIANCE_PERCENT = 15


class TerraformMinerals(Product, Commodity):
    ALIAS = TERRAFORM_MINERALS
    RU_NAME = MS('Минер+альные удобр+ения', 'Fertilisers')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'минеральных удобрений'
    RU_NAME_REL3 = 'минеральных удобрениях'
    NICKNAME = 'comm_terraform_minerals'
    POD = POD_FOODS
    ICON = ICON_FERTILIZER
    RU_INFO = ru_info.TERRAFORM_MINERALS


class TerraformGases(Product, Commodity):
    ALIAS = TERRAFORM_GASES
    RU_NAME = MS('Терраформ+ирующие г+азы', 'Terraforming gases')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'терраформирующих газов'
    RU_NAME_REL3 = 'терраформирующих газах'
    NICKNAME = 'comm_terraform_gases'
    POD = POD_FOODS
    ICON = ICON_CHEMICAL
    BASE_COMMODITY = False
    RU_INFO = ru_info.TERRAFORM_GASES


class LaserBeamParts(Product, Commodity):
    ALIAS = LASER_BEAM_PARS
    RU_NAME = MS('Компон+енты излуч+ателя', 'Laser beam parts')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'компонентов излучателя'
    RU_NAME_REL3 = 'компонентах излучателя'
    NICKNAME = 'comm_laserbeam_components'
    POD = POD_MACHINES
    ICON = ICON_MACHINES
    BASE_COMMODITY = False
    RU_INFO = ru_info.LASERBEAM_COMPONENTS


class BasicWater(BasicCommodity, Commodity):
    ALIAS = BASIC_WATER
    RU_NAME = MS('Вода', 'Water')
    RU_NAME_REL1 = 'В+оду'
    RU_NAME_REL2 = 'воды'
    RU_NAME_REL3 = 'воде'
    NICKNAME = 'comm_basic_water'
    POD = POD_RAWMATS
    ICON = ICON_WATERROID
    RU_INFO = ru_info.WATER


class BasicOxygen(BasicCommodity, Commodity):
    ALIAS = BASIC_OXYGEN
    RU_NAME = MS('Кислор+од', 'Oxygen')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'кислорода'
    RU_NAME_REL3 = 'кислороде'
    NICKNAME = 'comm_basic_oxygen'
    POD = POD_HIGHTECH
    ICON = ICON_CHEMICAL
    RU_INFO = ru_info.OXYGEN


class BasicFood(BasicCommodity, Commodity):
    ALIAS = BASIC_FOOD
    RU_NAME = MS('Синтетическая пища', 'Synthetic food')
    RU_NAME_REL1 = 'Синтет+ическую пищу'
    RU_NAME_REL2 = 'синтетической пищи'
    RU_NAME_REL3 = 'синтетической пище'
    NICKNAME = 'comm_basic_food'
    POD = POD_FOODS
    ICON = ICON_FOOD
    RU_INFO = ru_info.SYNTS_FOOD


class BasicConsumer(BasicCommodity, Commodity):
    ALIAS = BASIC_CONSUMER
    RU_NAME = MS('Ширпотр+еб', 'Consumer goods')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'ширпотреба'
    RU_NAME_REL3 = 'ширпотребе'
    NICKNAME = 'comm_basic_consumer'
    POD = POD_CONSUMER
    ICON = ICON_CONSUMER
    RU_INFO = ru_info.CONSUMER_GOODS


class BasicMeds(BasicCommodity, Commodity):
    ALIAS = BASIC_MEDS
    RU_NAME = MS('Медпрепар+аты', 'Medicines')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'медпрепаратов'
    RU_NAME_REL3 = 'медпрепаратах'
    NICKNAME = 'comm_basic_meds'
    POD = POD_MEDICAL
    ICON = ICON_DRUGS
    RU_INFO = ru_info.MEDS


class BasicWeapons(BasicCommodity, Commodity):
    ALIAS = BASIC_WEAPONS
    RU_NAME = MS('Стрелк+овое оружие', 'Light arms')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'стрелкового оружия'
    RU_NAME_REL3 = 'стрелковом оружии'
    NICKNAME = 'comm_basic_weapons'
    POD = POD_MUNITIONS
    ICON = ICON_LIGHTARMS
    RU_INFO = ru_info.LIGHT_ARMS


class BasicToxic(BasicCommodity, Commodity):
    ALIAS = BASIC_TOXIC
    RU_NAME = MS('Токс+ичные отх+оды', 'Toxic waste')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'токсичных отходов'
    RU_NAME_REL3 = 'токсичных отходах'
    NICKNAME = 'comm_basic_toxic'
    POD = POD_CONTRABAND
    ICON = ICON_TOXIC
    RU_INFO = ru_info.TOXIC


class Metal(DefaultCommodity, Commodity):
    ALIAS = METAL
    RU_NAME = MS('Металлол+ом', 'Scrap metal')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'металлолома'
    RU_NAME_REL3 = 'металлоломе'
    NICKNAME = 'comm_scrap_metal'
    POD = POD_REFINEDMATS
    ICON = ICON_REFINEDMATS
    RU_INFO = ru_info.METAL


class PowerSolarEmpty(DefaultCommodity, Commodity):
    ALIAS = POWER_SOLAR_EMPTY
    RU_NAME = MS('Разр+яженные генер+аторы', 'Empty power cells')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'разряженных генераторов'
    RU_NAME_REL3 = 'разряженных генераторах'
    NICKNAME = 'comm_power_solar_empty'
    POD = POD_HIGHTECH
    ICON = ICON_BATTERY
    RU_INFO = ru_info.POWER_SOLAR_EMPTY


class PowerSolar(DefaultCommodity, Commodity):
    ALIAS = POWER_SOLAR
    RU_NAME = MS('Зар+яженные генер+аторы', 'Charged power cells')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'заряженных генераторов'
    RU_NAME_REL3 = 'заряженных генераторах'
    NICKNAME = 'comm_power_solar'
    POD = POD_HIGHTECH
    ICON = ICON_BATTERY
    RU_INFO = ru_info.POWER_SOLAR


class AlloyBasic(DefaultCommodity, Commodity):
    ALIAS = ALLOY_BASIC
    RU_NAME = MS('Прост+ой сплав', 'Basic alloy')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'простого сплава'
    RU_NAME_REL3 = 'простом сплаве'
    NICKNAME = 'comm_alloy_basic'
    POD = POD_INDUSTRIAL
    ICON = ICON_METAL
    RU_INFO = ru_info.ALLOY_BASIC


class GasBalloons(DefaultCommodity, Commodity):
    ALIAS = GAS_BALLOONS
    RU_NAME = MS('Сж+иженный газ', 'Liquified gas')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'газовых баллонов'
    RU_NAME_REL3 = 'газовых баллонах'
    NICKNAME = 'comm_gas_balloons'
    POD = POD_TRANSPARTS
    ICON = ICON_HFUEL
    RU_INFO = ru_info.GAS_LIQUID


class GasFuel(DefaultCommodity, Commodity):
    ALIAS = GAS_FUEL
    RU_NAME = MS('Г+азовое топливо', 'Gas fuel')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'газового топлива'
    RU_NAME_REL3 = 'газовом топливе'
    NICKNAME = 'comm_gas_fuel'
    POD = POD_TRANSPARTS
    ICON = ICON_HFUEL
    RU_INFO = ru_info.GAS_FUEL


class ShipHullPanels(Product, Commodity):
    ALIAS = SHIP_HULL_PANELS
    RU_NAME = MS('Пан+ели обш+ивки корабл+я', 'Ship hull panels')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'панелей обшивки корабля'
    RU_NAME_REL3 = 'панелях обшивки корабля'
    NICKNAME = 'comm_shiphull_panels'
    POD = POD_REFINEDMATS
    ICON = ICON_HULLPANELS
    RU_INFO = ru_info.SHIP_PANELS


class Diamonds(Roid, Commodity):
    ALIAS = DIAMONDS
    RU_NAME = MS('Алм+азы', 'Diamonds')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'алмазов'
    RU_NAME_REL3 = 'алмазах'
    NICKNAME = 'comm_roid_diamonds'
    POD = POD_RAWMATS
    ICON = ICON_DIAMONDS
    RU_INFO = ru_info.DIAMONDS


class LuxuryDiamonds(Luxury, Commodity):
    ALIAS = LUXURY_DIAMONDS
    RU_NAME = MS('Алм+азные украш+ения', 'Luxury diamonds')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'алмазных украшений'
    RU_NAME_REL3 = 'алмазных украшениях'
    NICKNAME = 'comm_luxury_diamonds'
    POD = POD_CONSUMER
    ICON = ICON_DIAMONDS
    RU_INFO = ru_info.DIAMONDS


class Niobium(Roid, Commodity):
    ALIAS = NIOBIUM
    RU_NAME = MS('Ни+обий', 'Niobium')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'ниобия'
    RU_NAME_REL3 = 'ниобии'
    NICKNAME = 'comm_roid_niobium'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.NIOBIUM


class ProdMachines(Product, Commodity):
    ALIAS = PROD_MACHINES
    RU_NAME = MS('Пром+ышленные станк+и', 'Production machines')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'промышленных станков'
    RU_NAME_REL3 = 'промышленных станках'
    NICKNAME = 'comm_prod_machines'
    POD = POD_MACHINES
    ICON = ICON_INDUSTRIAL
    RU_INFO = ru_info.PROD_MACHINES


class StationPanels(Product, Commodity):
    ALIAS = STATION_PANELS
    RU_NAME = MS('Пан+ели обш+ивки ст+анций', "Station hull panels")
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'панелей обшивки станций'
    RU_NAME_REL3 = 'панелях обшивки станций'
    NICKNAME = 'comm_station_panels'
    POD = POD_REFINEDMATS
    ICON = ICON_HULLPANELS
    RU_INFO = ru_info.STATION_PANELS


class AlloyHeavy(Alloy, Commodity):
    ALIAS = ALLOY_HEAVY
    RU_NAME = MS('Суперспл+ав', 'Heavy alloy')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'суперсплава'
    RU_NAME_REL3 = 'суперсплаве'
    NICKNAME = 'comm_alloy_heavy'
    POD = POD_INDUSTRIAL
    ICON = ICON_METAL
    RU_INFO = ru_info.ALLOY_HEAVY


class RoidMinerParts(Product, Commodity):
    ALIAS = ROID_MINER_PARTS
    RU_NAME = MS('Дет+али рудок+опа', 'Roid miner parts')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'деталей рудокопа'
    RU_NAME_REL3 = 'деталях рудокопа'
    NICKNAME = 'comm_roidminer_parts'
    POD = POD_MACHINES
    ICON = ICON_INDUSTRIAL
    RU_INFO = ru_info.ROID_MINER_PARTS


class SmelterParts(Product, Commodity):
    ALIAS = SMELTER_PARTS
    RU_NAME = MS('Дет+али плав+ильной устан+овки', "Smelter parts")
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'деталей плавильной установки'
    RU_NAME_REL3 = 'деталях плавильной установки'
    NICKNAME = 'comm_smelter_parts'
    POD = POD_MACHINES
    ICON = ICON_INDUSTRIAL
    RU_INFO = ru_info.SMELTER_PARTS


class WaterExtra(Luxury, Commodity):
    ALIAS = WATER_EXTRA
    RU_NAME = MS('Минер+альная вода', 'Luxury mineral water')
    RU_NAME_REL1 = 'Минер+альную воду'
    RU_NAME_REL2 = 'минеральной воды'
    RU_NAME_REL3 = 'минеральной воде'
    NICKNAME = 'comm_water_extra'
    COURIER_CLASS = 'water_extra'
    PRICE_STEP_RATE = 0.18
    PRICE_STEP_DECAY = 0.88
    PRICE_MAX_RATIO = 2.4
    POD = POD_RAWMATS
    ICON = ICON_WATERROID
    RU_INFO = ru_info.WATER_EXTRA


class Berilium(Roid, Commodity):
    ALIAS = BERILIUM
    RU_NAME = MS('Бер+иллий', 'Berilium')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'бериллия'
    RU_NAME_REL3 = 'бериллии'
    NICKNAME = 'comm_roid_berilium'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.BERILIUM


class Nicollum(Roid, Commodity):
    ALIAS = NICOLLUM
    RU_NAME = MS('Н+икель', 'Nicollum')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'никеля'
    RU_NAME_REL3 = 'никеле'
    NICKNAME = 'comm_roid_nicollum'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.NICOLLUM


class LuxuryGoods(Luxury, Commodity):
    ALIAS = LUXURY_GOODS
    RU_NAME = MS('Роск+ошные товары', 'Luxury goods')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'роскошных товаров'
    RU_NAME_REL3 = 'роскошных товарах'
    NICKNAME = 'comm_luxury_consumer'
    POD = POD_CONSUMER
    ICON = ICON_CONSUMER
    RU_INFO = ru_info.LUXURY_GOODS


class TLRParts(Product, Commodity):
    ALIAS = TLR_PARTS
    RU_NAME = MS('Дет+али торг+овых пут+ей', 'Trade lane parts')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'деталей торговых путей'
    RU_NAME_REL3 = 'деталях торговых путей'
    NICKNAME = 'comm_tlr_parts'
    POD = POD_REFINEDMATS
    ICON = ICON_TLRPARTS
    RU_INFO = ru_info.TLR_PARTS


class EngineParts(Product, Commodity):
    ALIAS = ENGINE_PARTS
    RU_NAME = MS('Компон+енты дв+игателей', 'Engine parts')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'компонентов двигателей'
    RU_NAME_REL3 = 'компонентах двигателей'
    NICKNAME = 'comm_engine_components'
    POD = POD_TRANSPARTS
    ICON = ICON_ENGINECOMP
    RU_INFO = ru_info.ENGINE_COMPONENTS


class JumpGateParts(Product, Commodity):
    ALIAS = JUMPGATE_PARTS
    RU_NAME = MS('Дет+али гипервр+ат', 'Jumpgate parts')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'деталей гиперврат'
    RU_NAME_REL3 = 'деталях гиперврат'
    NICKNAME = 'comm_jumpgate_parts'
    POD = POD_REFINEDMATS
    ICON = ICON_TLRPARTS
    RU_INFO = ru_info.JG_COMPONENTS


class AlloyTemperature(Alloy, Commodity):
    ALIAS = ALLOY_TEMPERATURE
    RU_NAME = MS('Высокотемперат+урный сплав', 'High-temperature alloy')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'высокотемпературного сплава'
    RU_NAME_REL3 = 'высокотемпературном сплаве'
    NICKNAME = 'comm_alloy_temperature'
    POD = POD_INDUSTRIAL
    ICON = ICON_METAL
    RU_INFO = ru_info.ALLOY_TEMPERATURE


class MiningEquipment(Product, Commodity):
    ALIAS = MINING_EQUIPMENT
    RU_NAME = MS('Г+орное обор+удование', 'Mining equipment')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'горного оборудования'
    RU_NAME_REL3 = 'горном оборудовании'
    NICKNAME = 'comm_mining_equip'
    POD = POD_MACHINES
    ICON = ICON_INDUSTRIAL
    RU_INFO = ru_info.MINING_EQUIP


class Polymers(Product, Commodity):
    ALIAS = POLYMERS
    RU_NAME = MS('Полим+еры', 'Polymers')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'полимеров'
    RU_NAME_REL3 = 'полимерах'
    NICKNAME = 'comm_polymers'
    POD = POD_HIGHTECH
    ICON = ICON_CHEMICAL
    RU_INFO = ru_info.POLYMERS


class Uranium(Roid, Commodity):
    ALIAS = URANIUM
    RU_NAME = MS('Уран', "Uranium")
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'урана'
    RU_NAME_REL3 = 'уране'
    NICKNAME = 'comm_roid_uranium'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.URANIUM


class Plumbum(Roid, Commodity):
    ALIAS = PLUMBUM
    RU_NAME = MS('Свин+ец', 'Plumbum')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'свинца'
    RU_NAME_REL3 = 'свинце'
    NICKNAME = 'comm_roid_plumbum'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.PLUMBUM


class Reactors(Product, Commodity):
    ALIAS = REACTORS
    RU_NAME = MS('Компон+енты ре+актора', "Reactor components")
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'компонентов реактора'
    RU_NAME_REL3 = 'компонентах реактора'
    NICKNAME = 'comm_reactors'
    POD = POD_HIGHTECH
    ICON = ICON_BATTERY
    RU_INFO = ru_info.REACTORS


class MOXFuel(Product, Commodity):
    ALIAS = MOX_FUEL
    RU_NAME = MS('Реакт+ивное топливо', 'MOX Fuel')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'реактивного топлива'
    RU_NAME_REL3 = 'реактивном топливе'
    NICKNAME = 'comm_mox_fuel'
    POD = POD_HIGHTECH
    ICON = ICON_CHEMICAL
    RU_INFO = ru_info.MOX_FUEL


class Ammunition(Product, Commodity):
    ALIAS = AMMUNITION
    RU_NAME = MS('Тяжелые снаряды', 'Heavy munitions')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'тяжелых снарядов'
    RU_NAME_REL3 = 'тяжелых снарядах'
    NICKNAME = 'comm_munitions'
    POD = POD_MUNITIONS
    ICON = ICON_MUNITIONS
    RU_INFO = ru_info.MUNITIONS


class LuxuryFood(Luxury, Commodity):
    ALIAS = LUXURY_FOOD
    RU_NAME = MS('Роск+ошная пища', 'Luxury food')
    RU_NAME_REL1 = 'роск+ошную пищу'
    RU_NAME_REL2 = 'роскошной пищи'
    RU_NAME_REL3 = 'роскошной пище'
    NICKNAME = 'comm_luxury_food'
    POD = POD_FOODS
    ICON = ICON_GREATFOOD
    RU_INFO = ru_info.LUXURY_FOOD


class AlloyRadiation(Alloy, Commodity):
    ALIAS = ALLOY_RADIATION
    RU_NAME = MS('Противорадиаци+онный сплав', 'Anti-radiation alloy')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'противорадиационного сплава'
    RU_NAME_REL3 = 'противорадиационном сплаве'
    NICKNAME = 'comm_alloy_radiation'
    POD = POD_INDUSTRIAL
    ICON = ICON_METAL
    RU_INFO = ru_info.ALLOY_RADIATION


class GreenhouseParts(Product, Commodity):
    ALIAS = GREENHOUSE_PARTS
    RU_NAME = MS('Обор+удование оранжер+еи', "Greenhouse parts")
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'оборудования оранжереи'
    RU_NAME_REL3 = 'оборудовании оранжереи'
    NICKNAME = 'comm_greenhouse_parts'
    POD = POD_MACHINES
    ICON = ICON_REFINEDMATS
    RU_INFO = ru_info.GREENHOUSE_PARTS


class DefenceSystems(Product, Commodity):
    ALIAS = DEFENCE_SYSTEMS
    RU_NAME = MS('Защ+итные сист+емы', "Defence systems")
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'защитных систем'
    RU_NAME_REL3 = 'защитных системах'
    NICKNAME = 'comm_defence_systems'
    POD = POD_MUNITIONS
    ICON = ICON_MUNITIONS
    RU_INFO = ru_info.DEFENCE_SYSTEMS


class Gold(Roid, Commodity):
    ALIAS = GOLD
    RU_NAME = MS('З+олото', "Gold")
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'золота'
    RU_NAME_REL3 = 'золоте'
    NICKNAME = 'comm_roid_gold'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.GOLD


class Silver(Roid, Commodity):
    ALIAS = SILVER
    RU_NAME = MS('Серебр+о', 'Silver')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'серебра'
    RU_NAME_REL3 = 'серебре'
    NICKNAME = 'comm_roid_silver'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.SILVER


class Electronics(Product, Commodity):
    ALIAS = ELECTRONICS
    RU_NAME = MS('Электр+оника', 'Electronics')
    RU_NAME_REL1 = 'Электронику'
    RU_NAME_REL2 = 'электроники'
    RU_NAME_REL3 = 'электронике'
    NICKNAME = 'comm_electronics'
    POD = POD_ELECTRONICS
    ICON = ICON_ELECTRONICS
    RU_INFO = ru_info.ELECTRONICS


class LuxuryGold(Luxury, Commodity):
    ALIAS = LUXURY_GOLD
    RU_NAME = MS('Украш+ения', 'Luxury gold')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'украшений'
    RU_NAME_REL3 = 'украшенях'
    NICKNAME = 'comm_luxury_gold'
    POD = POD_CONSUMER
    ICON = ICON_METAL
    RU_INFO = ru_info.LUXURY_GOLD


class OpticalChips(Product, Commodity):
    ALIAS = OPTICAL_CHIPS
    RU_NAME = MS('Опт+ические чипы', 'Optical chips')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'оптических чипов'
    RU_NAME_REL3 = 'оптических чипах'
    NICKNAME = 'comm_optical_chips'
    POD = POD_ELECTRONICS
    ICON = ICON_CHIP
    RU_INFO = ru_info.OPTICAL_CHIPS


class AlloyConductor(Alloy, Commodity):
    ALIAS = ALLOY_CONDUCTOR
    RU_NAME = MS('Сверхпровод+ящий сплав', 'Conductor alloy')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'сверхпроводящего сплава'
    RU_NAME_REL3 = 'сверхпроводящем сплаве'
    NICKNAME = 'comm_alloy_conductor'
    POD = POD_INDUSTRIAL
    ICON = ICON_METAL
    RU_INFO = ru_info.ALLOY_CONDUCTOR


class GasMinerParts(Product, Commodity):
    ALIAS = GAS_MINER_PARTS
    RU_NAME = MS('Детали для газодоб+ытчика', "Gas Miner Parts")
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'деталей для газодобытчика'
    RU_NAME_REL3 = 'деталях для газодобытчика'
    NICKNAME = 'comm_gasminer_parts'
    POD = POD_MACHINES
    ICON = ICON_INDUSTRIAL
    RU_INFO = ru_info.GASMINER_PARTS


class SolarPlantParts(Product, Commodity):
    ALIAS = SOLAR_PLANT_PARTS
    RU_NAME = MS('Компоненты солн. генер+атора', 'Solar Plant components')
    RU_NAME_REL1 = 'Компоненты солнечного генер+атора'
    RU_NAME_REL2 = 'компонентов солнечного генератора'
    RU_NAME_REL3 = 'компонентах солнечного генератора'
    NICKNAME = 'comm_solarplant_parts'
    POD = POD_MACHINES
    ICON = ICON_INDUSTRIAL
    RU_INFO = ru_info.SOLAR_PLANT_PARTS


class ResearchEquip(Product, Commodity):
    ALIAS = RESEARCH_EQUIP
    RU_NAME = MS('Т+очное оборудование', 'Research equipment')
    # RU_NAME_REL1 = RU_NAME
    RU_NAME_REL2 = 'точного оборудования'
    RU_NAME_REL3 = 'точном оборудовании'
    NICKNAME = 'comm_research_equip'
    POD = POD_HIGHTECH
    ICON = ICON_INDUSTRIAL
    RU_INFO = ru_info.RESEARCH_EQUIP


class DiagnosticKits(Product, Commodity):
    ALIAS = MED_KITS
    RU_NAME = MS('Диагност+ические наб+оры', 'Diagnostic kits')
    RU_NAME_REL2 = 'диагностических наборов'
    RU_NAME_REL3 = 'диагностических наборах'
    NICKNAME = 'comm_med_kits'
    POD = POD_MEDICAL
    ICON = ICON_DRUGS
    RU_INFO = ru_info.MED_KITS
    DEFAULT_PRICE = 145


class TechnicalTextiles(DefaultCommodity, Commodity):
    ALIAS = TEXTILES
    RU_NAME = MS('Техн+ические тк+ани', 'Technical textiles')
    RU_NAME_REL2 = 'технических тканей'
    RU_NAME_REL3 = 'технических тканях'
    NICKNAME = 'comm_textiles'
    POD = POD_CONSUMER
    ICON = ICON_CONSUMER
    RU_INFO = ru_info.TEXTILES
    DEFAULT_PRICE = 60


class WornGenerators(DefaultCommodity, Commodity):
    ALIAS = DEAD_CELLS
    RU_NAME = MS('Изн+ошенные генер+аторы', 'Worn-out generators')
    RU_NAME_REL2 = 'изношенных генераторов'
    RU_NAME_REL3 = 'изношенных генераторах'
    NICKNAME = 'comm_dead_cells'
    POD = POD_MACHINES
    ICON = ICON_BATTERY
    RU_INFO = ru_info.DEAD_CELLS
    DEFAULT_PRICE = 45


class WornMachinery(DefaultCommodity, Commodity):
    ALIAS = MECH_RETURN
    RU_NAME = MS('Изн+ошенные механ+измы', 'Worn machinery')
    RU_NAME_REL2 = 'изношенных механизмов'
    RU_NAME_REL3 = 'изношенных механизмах'
    NICKNAME = 'comm_mech_return'
    POD = POD_MACHINES
    ICON = ICON_MACHINES
    RU_INFO = ru_info.MECH_RETURN
    DEFAULT_PRICE = 45


class OrganicWaste(BasicCommodity, Commodity):
    ALIAS = ORGANICS
    RU_NAME = MS('Орган+ические отх+оды', 'Organic waste')
    RU_NAME_REL2 = 'органических отходов'
    RU_NAME_REL3 = 'органических отходах'
    NICKNAME = 'comm_organics'
    POD = POD_FOODS
    ICON = ICON_FERTILIZER
    RU_INFO = ru_info.ORGANICS
    DEFAULT_PRICE = 30


class RetiredReactorEquipment(DefaultCommodity, Commodity):
    ALIAS = HOT_PARTS
    RU_NAME = MS('Сп+исанное ре+акторное обор+удование', 'Retired reactor equipment')
    RU_NAME_REL2 = 'списанного реакторного оборудования'
    RU_NAME_REL3 = 'списанном реакторном оборудовании'
    NICKNAME = 'comm_hot_parts'
    POD = POD_INDUSTRIAL
    ICON = ICON_TOXIC
    RU_INFO = ru_info.HOT_PARTS
    DEFAULT_PRICE = 45


class ElectronicScrap(DefaultCommodity, Commodity):
    ALIAS = E_SCRAP
    RU_NAME = MS('Электр+онный лом', 'Electronic scrap')
    RU_NAME_REL2 = 'электронного лома'
    RU_NAME_REL3 = 'электронном ломе'
    NICKNAME = 'comm_e_scrap'
    POD = POD_ELECTRONICS
    ICON = ICON_ELECTRONICS
    RU_INFO = ru_info.E_SCRAP
    DEFAULT_PRICE = 45


class InertGases(DefaultCommodity, Commodity):
    ALIAS = INERT
    RU_NAME = MS('Ин+ертные г+азы', 'Inert gases')
    RU_NAME_REL2 = 'инертных газов'
    RU_NAME_REL3 = 'инертных газах'
    NICKNAME = 'comm_inert'
    POD = POD_TRANSPARTS
    ICON = ICON_HFUEL
    RU_INFO = ru_info.INERT
    DEFAULT_PRICE = 80


class ReplacementFilters(DefaultCommodity, Commodity):
    ALIAS = FILTERS
    RU_NAME = MS('См+енные ф+ильтры', 'Replacement filters')
    RU_NAME_REL2 = 'сменных фильтров'
    RU_NAME_REL3 = 'сменных фильтрах'
    NICKNAME = 'comm_filters'
    POD = POD_INDUSTRIAL
    ICON = ICON_INDUSTRIAL
    RU_INFO = ru_info.FILTERS
    DEFAULT_PRICE = 45


class GeologicalSamples(DefaultCommodity, Commodity):
    ALIAS = SAMPLES
    RU_NAME = MS('Геолог+ические образц+ы', 'Geological samples')
    RU_NAME_REL2 = 'геологических образцов'
    RU_NAME_REL3 = 'геологических образцах'
    NICKNAME = 'comm_samples'
    POD = POD_HIGHTECH
    ICON = ICON_ROID
    RU_INFO = ru_info.SAMPLES
    DEFAULT_PRICE = 90


class PumpModules(Product, Commodity):
    ALIAS = PUMPS
    RU_NAME = MS('Нас+осные м+одули', 'Pump modules')
    RU_NAME_REL2 = 'насосных модулей'
    RU_NAME_REL3 = 'насосных модулях'
    NICKNAME = 'comm_pumps'
    POD = POD_MACHINES
    ICON = ICON_MACHINES
    RU_INFO = ru_info.PUMPS
    DEFAULT_PRICE = 160


class PrecisionActuators(Product, Commodity):
    ALIAS = DRIVES
    RU_NAME = MS('Прецизи+онные прив+оды', 'Precision actuators')
    RU_NAME_REL2 = 'прецизионных приводов'
    RU_NAME_REL3 = 'прецизионных приводах'
    NICKNAME = 'comm_drives'
    POD = POD_HIGHTECH
    ICON = ICON_OPTRONICS
    RU_INFO = ru_info.DRIVES
    DEFAULT_PRICE = 180


class LightAlloy(Alloy, Commodity):
    ALIAS = LIGHT_ALLOY
    RU_NAME = MS('Л+ёгкий сплав', 'Light alloy')
    RU_NAME_REL2 = 'лёгкого сплава'
    RU_NAME_REL3 = 'лёгком сплаве'
    NICKNAME = 'comm_light_alloy'
    POD = POD_REFINEDMATS
    ICON = ICON_METAL
    RU_INFO = ru_info.LIGHT_ALLOY
    DEFAULT_PRICE = 110


class Bauxite(Roid, Commodity):
    ALIAS = BAUXITE
    RU_NAME = MS('Бокс+иты', 'Bauxite')
    RU_NAME_REL2 = 'бокситов'
    RU_NAME_REL3 = 'бокситах'
    NICKNAME = 'comm_bauxite'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.BAUXITE
    DEFAULT_PRICE = 55


class IronOre(Roid, Commodity):
    ALIAS = IRON
    RU_NAME = MS('Жел+езная руд+а', 'Iron ore')
    RU_NAME_REL1 = 'железную руду'
    RU_NAME_REL2 = 'железной руды'
    RU_NAME_REL3 = 'железной руде'
    NICKNAME = 'comm_iron'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.IRON
    DEFAULT_PRICE = 45


class SilicaSand(Roid, Commodity):
    ALIAS = QUARTZ
    RU_NAME = MS('Кв+арцевый пес+ок', 'Silica sand')
    RU_NAME_REL2 = 'кварцевого песка'
    RU_NAME_REL3 = 'кварцевом песке'
    NICKNAME = 'comm_quartz'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.QUARTZ
    DEFAULT_PRICE = 45


class CopperOre(Roid, Commodity):
    ALIAS = COPPER
    RU_NAME = MS('М+едная руд+а', 'Copper ore')
    RU_NAME_REL1 = 'медную руду'
    RU_NAME_REL2 = 'медной руды'
    RU_NAME_REL3 = 'медной руде'
    NICKNAME = 'comm_copper'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.COPPER
    DEFAULT_PRICE = 85


class PlatinumConcentrate(Roid, Commodity):
    ALIAS = PLATINUM
    RU_NAME = MS('Плат+иновый концентр+ат', 'Platinum concentrate')
    RU_NAME_REL2 = 'платинового концентрата'
    RU_NAME_REL3 = 'платиновом концентрате'
    NICKNAME = 'comm_platinum'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.PLATINUM
    DEFAULT_PRICE = 200


class RareEarthConcentrate(Roid, Commodity):
    ALIAS = RARE_EARTH
    RU_NAME = MS('Редкозем+ельный концентр+ат', 'Rare earth concentrate')
    RU_NAME_REL2 = 'редкоземельного концентрата'
    RU_NAME_REL3 = 'редкоземельном концентрате'
    NICKNAME = 'comm_rare_earth'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.RARE_EARTH
    DEFAULT_PRICE = 175


class TitaniumConcentrate(Roid, Commodity):
    ALIAS = TITANIUM
    RU_NAME = MS('Тит+ановый концентр+ат', 'Titanium concentrate')
    RU_NAME_REL2 = 'титанового концентрата'
    RU_NAME_REL3 = 'титановом концентрате'
    NICKNAME = 'comm_titanium'
    POD = POD_RAWMATS
    ICON = ICON_ROID
    RU_INFO = ru_info.TITANIUM
    DEFAULT_PRICE = 155


class Phosphates(Roid, Commodity):
    ALIAS = PHOSPHATES
    RU_NAME = MS('Фосф+аты', 'Phosphates')
    RU_NAME_REL2 = 'фосфатов'
    RU_NAME_REL3 = 'фосфатах'
    NICKNAME = 'comm_phosphates'
    POD = POD_RAWMATS
    ICON = ICON_FERTILIZER
    RU_INFO = ru_info.PHOSPHATES
    DEFAULT_PRICE = 55


class HabitationModules(Product, Commodity):
    ALIAS = CABINS
    RU_NAME = MS('Жил+ые м+одули', 'Habitation modules')
    RU_NAME_REL2 = 'жилых модулей'
    RU_NAME_REL3 = 'жилых модулях'
    NICKNAME = 'comm_cabins'
    POD = POD_INDUSTRIAL
    ICON = ICON_HULLPANELS
    RU_INFO = ru_info.CABINS
    DEFAULT_PRICE = 180


class CableReels(Alloy, Commodity):
    ALIAS = WIRE
    RU_NAME = MS('К+абельные б+ухты', 'Cable reels')
    RU_NAME_REL2 = 'кабельных бухт'
    RU_NAME_REL3 = 'кабельных бухтах'
    NICKNAME = 'comm_wire'
    POD = POD_INDUSTRIAL
    ICON = ICON_TLRPARTS
    RU_INFO = ru_info.WIRE
    DEFAULT_PRICE = 95


class IndustrialCeramics(Alloy, Commodity):
    ALIAS = CERAMICS
    RU_NAME = MS('Пром+ышленная кер+амика', 'Industrial ceramics')
    RU_NAME_REL1 = 'промышленную керамику'
    RU_NAME_REL2 = 'промышленной керамики'
    RU_NAME_REL3 = 'промышленной керамике'
    NICKNAME = 'comm_ceramics'
    POD = POD_REFINEDMATS
    ICON = ICON_REFINEDMATS
    RU_INFO = ru_info.CERAMICS
    DEFAULT_PRICE = 105


class Catalysts(Product, Commodity):
    ALIAS = CATALYSTS
    RU_NAME = MS('Катализ+аторы', 'Catalysts')
    RU_NAME_REL2 = 'катализаторов'
    RU_NAME_REL3 = 'катализаторах'
    NICKNAME = 'comm_catalysts'
    POD = POD_HIGHTECH
    ICON = ICON_CHEMICAL
    RU_INFO = ru_info.CATALYSTS
    DEFAULT_PRICE = 180


class IndustrialReagents(DefaultCommodity, Commodity):
    ALIAS = REAGENTS
    RU_NAME = MS('Пром+ышленные реаг+енты', 'Industrial reagents')
    RU_NAME_REL2 = 'промышленных реагентов'
    RU_NAME_REL3 = 'промышленных реагентах'
    NICKNAME = 'comm_reagents'
    POD = POD_TRANSPARTS
    ICON = ICON_CHEMICAL
    RU_INFO = ru_info.REAGENTS
    DEFAULT_PRICE = 75


class IndustrialLubricants(DefaultCommodity, Commodity):
    ALIAS = LUBRICANTS
    RU_NAME = MS('Пром+ышленные см+азки', 'Industrial lubricants')
    RU_NAME_REL2 = 'промышленных смазок'
    RU_NAME_REL3 = 'промышленных смазках'
    NICKNAME = 'comm_lubricants'
    POD = POD_TRANSPARTS
    ICON = ICON_CHEMICAL
    RU_INFO = ru_info.LUBRICANTS
    DEFAULT_PRICE = 45


class Coolant(DefaultCommodity, Commodity):
    ALIAS = COOLANT
    RU_NAME = MS('Теплонос+итель', 'Coolant')
    RU_NAME_REL2 = 'теплоносителя'
    RU_NAME_REL3 = 'теплоносителе'
    NICKNAME = 'comm_coolant'
    POD = POD_TRANSPARTS
    ICON = ICON_CHEMICAL
    RU_INFO = ru_info.COOLANT
    DEFAULT_PRICE = 45


class IndustrialCarbon(DefaultCommodity, Commodity):
    ALIAS = CARBON
    RU_NAME = MS('Техн+ический углер+од', 'Industrial carbon')
    RU_NAME_REL2 = 'технического углерода'
    RU_NAME_REL3 = 'техническом углероде'
    NICKNAME = 'comm_carbon'
    POD = POD_RAWMATS
    ICON = ICON_REFINEDMATS
    RU_INFO = ru_info.CARBON
    DEFAULT_PRICE = 55


class IndustrialSensors(Product, Commodity):
    ALIAS = SENSORS
    RU_NAME = MS('Измер+ительные д+атчики', 'Industrial sensors')
    RU_NAME_REL2 = 'измерительных датчиков'
    RU_NAME_REL3 = 'измерительных датчиках'
    NICKNAME = 'comm_sensors'
    POD = POD_ELECTRONICS
    ICON = ICON_OPTRONICS
    RU_INFO = ru_info.SENSORS
    DEFAULT_PRICE = 155


class SiliconWafers(Product, Commodity):
    ALIAS = WAFERS
    RU_NAME = MS('Кр+емниевые пласт+ины', 'Silicon wafers')
    RU_NAME_REL2 = 'кремниевых пластин'
    RU_NAME_REL3 = 'кремниевых пластинах'
    NICKNAME = 'comm_wafers'
    POD = POD_ELECTRONICS
    ICON = ICON_CHIP
    RU_INFO = ru_info.WAFERS
    DEFAULT_PRICE = 135


class OpticalGlass(Alloy, Commodity):
    ALIAS = GLASS
    RU_NAME = MS('Опт+ическое стекл+о', 'Optical glass')
    RU_NAME_REL2 = 'оптического стекла'
    RU_NAME_REL3 = 'оптическом стекле'
    NICKNAME = 'comm_glass'
    POD = POD_REFINEDMATS
    ICON = ICON_OPTRONICS
    RU_INFO = ru_info.GLASS
    DEFAULT_PRICE = 110
