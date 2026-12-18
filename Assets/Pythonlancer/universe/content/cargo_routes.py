"""Authored cargo contract. This creates content; it never edits generated files."""
from dataclasses import dataclass, replace


BREMEN_TEMPLATE = '''[Route]
nickname = rh_bremen_delivery
revision = 1
cargo_type = 239520
work_type = 239526
employer = tr_grp_rh
base = rh_biz_01_base
vehicle = ge_transport_player
capacity = 2
reward = 10000
title = 238472
description = 238473
step = 0, bismarck
step = 1, bremen
'''

ROUTE_TEMPLATE = '''[Route]
nickname = rh_supply_route
revision = 1
cargo_type = 239521
work_type = 239529
employer = tr_grp_rh
base = rh_biz_01_base
vehicle = ge_train_test_player
trailer = tc_wagons_04
capacity = 8
reward = 80000
title = 238441
description = 238442
step = 0, bismarck
step = 1, bielefeld
step = 1, leipzig
step = 1, matilda
step = 0, matilda
step = 1, mannheim
'''

MATILDA_TEMPLATE = '''[Route]
nickname = om15_matilda_delivery
revision = 1
cargo_type = 239521
work_type = 239529
employer = tr_grp_rh
base = rh_biz_01_base
vehicle = ge_train_test_player
trailer = tc_wagons_04
capacity = 8
reward = 20000
title = 238475
description = 238476
step = 0, bismarck
step = 1, matilda
step = 0, matilda
step = 1, bielefeld
'''

EBERBACH_TEMPLATE = '''[Route]
nickname = sig13_eberbach_delivery
revision = 1
cargo_type = 239522
work_type = 239529
retired = 1
employer = tr_grp_rh
base = rh_biz_01_base
vehicle = ge_transport_player
capacity = 2
reward = 30000
title = 238477
description = 238478
step = 0, bismarck
step = 1, eberbach
step = 0, eberbach
step = 1, freeport
'''

WADERN_TEMPLATE = '''[Route]
nickname = rh_wadern_delivery
revision = 1
cargo_type = 239525
work_type = 239529
employer = tr_grp_rh
base = rh_biz_01_base
vehicle = ge_transport_player
capacity = 2
reward = 15000
title = 238481
description = 238482
step = 0, bismarck
step = 1, wadern
step = 0, wadern
step = 1, bremen
'''

MARPINGEN_TEMPLATE = '''[Route]
nickname = rh_marpingen_delivery
revision = 1
cargo_type = 239525
work_type = 239530
employer = tr_grp_rh
base = rh_biz_01_base
vehicle = ge_transport_player
capacity = 2
reward = 18000
title = 238484
description = 238485
step = 0, bismarck
step = 1, marpingen
step = 0, marpingen
step = 1, muenster
'''

TUEBINGEN_TEMPLATE = '''[Route]
nickname = rh_tuebingen_delivery
revision = 1
cargo_type = 239523
work_type = 239529
employer = tr_grp_rh
base = rh_biz_01_base
vehicle = ge_train_test_player
trailer = tc_wagons_04
capacity = 8
reward = 45000
title = 239464
description = 239465
step = 0, bismarck
step = 1, tuebingen
step = 0, tuebingen
step = 1, baden
'''

LOT_TEMPLATE = '''[Lot]
commodity = {commodity}
source = {source}
destination = {destination}
boxes = {boxes}
units = {units}
mass = {mass}
'''

DEFAULT_INTAKE = '''intake_hint = 239450
intake = 150, 0, 100
finish = 150, 0, 0
lift = 0, 60, 0
half = 18, 12, 24'''

MINER_INTAKE = '''intake_hint = 239451
hardpoint = HpDockMountB
intake = 0, 0, 35
finish = 0, 0, -18
lift = 0, 20, 0
half = 12, 8, 15'''

GAS_MINER_INTAKE = '''intake_hint = 239452
half = 25, 6, 19'''

FOUNDRY_INTAKE = '''intake_hint = 239453
half = 14, 14, 10'''

SOLAR_INTAKE = '''intake_hint = 239468
service_animation = Sc_solar_fold, Sc_solar_unfold
half = 13, 13, 10'''

PORT_TEMPLATE = '''[Port]
nickname = {nickname}
system = {system}{via}
object = {object}
name = {name}{voice_name}
position = {position}
{berth_hardpoint}
berth = {berth}
berth_rotation = {berth_rotation}
berth_range = 80
berth_angle = 20
berth_speed = 5
dispatch = -180, 0, -100
source_spacing = 35
{intake}
bay_spacing = 36
intake_yaw = 90
align_seconds = 1.2
travel_seconds = {travel_seconds}
lift_seconds = {lift_seconds}
{source_hardpoints}
{terminal_slots}
'''

def coordinates(point):
    return ', '.join(str(value) for value in point)


@dataclass(frozen=True)
class Port:
    nickname: str
    system: str
    object: str
    name: int
    position: tuple
    berth: tuple = (-280, 0, 80)
    source_hardpoints: tuple = ()
    terminal_slots: tuple = ()
    travel_seconds: float = 5
    lift_seconds: float = 1.5
    intake: str = DEFAULT_INTAKE
    berth_hardpoint: str = ''
    berth_rotation: tuple = (0, 0, 0)
    via: tuple = ()
    voice_name: str = ''

    def get_context(self):
        hardpoint = ''
        if self.berth_hardpoint:
            hardpoint = f'berth_hardpoint = {self.berth_hardpoint}'

        return dict(nickname=self.nickname, system=self.system, object=self.object,
                    via=''.join(f'\nvia = {system}' for system in self.via),
                    voice_name=f'\nvoice_name = {self.voice_name}' if self.voice_name else '',
                    name=self.name, position=coordinates(self.position), berth=coordinates(self.berth),
                    berth_hardpoint=hardpoint, berth_rotation=coordinates(self.berth_rotation),
                    intake=self.intake,
                    source_hardpoints='\n'.join(f'source_hardpoint = {hp}' for hp in self.source_hardpoints),
                    terminal_slots='\n'.join('terminal_slot = ' + ', '.join(slot) for slot in self.terminal_slots),
                    travel_seconds=self.travel_seconds, lift_seconds=self.lift_seconds)

    def get_content(self):
        return PORT_TEMPLATE.format(**self.get_context())


@dataclass(frozen=True)
class Lot:
    commodity: str
    source: str
    destination: str
    boxes: int
    units: int = 1000
    mass: int = 100

    def get_content(self):
        return LOT_TEMPLATE.format(**vars(self))


MATILDA = Port('matilda', 'om15', 'om15_66', 238465, (19000, 0, 15000),
               berth=(0, -260, 0), source_hardpoints=tuple(f'HpCargoA{i:02}' for i in range(1, 9)))


class TerminalRoute:
    def terminal(self, terminals, base_name, nickname, name_id, terminal_index=0):
        base = terminals['bases'][base_name]
        if not base['terminals']:
            raise ValueError(f'{base_name} has no generated trade terminal')
        # Both sides of the depot have six lanes. Keep the two starter loads
        # next to each other on the same side.
        slots = []
        for side, offset in (('In', 0), ('Out', 6)):
            for index in range(1, 7):
                receive = f'HpReceive{index + offset:02}'
                slots.append((f'HpCargo{side}{7 - index:02}', receive + '_bottom', receive + '_hidden'))
        point = base['terminals'][terminal_index]
        return Port(nickname, base['system'], point['nickname'], name_id, tuple(point['position']),
                    voice_name=base.get('voice_name', ''),
                    terminal_slots=tuple(slots), travel_seconds=2.5, lift_seconds=2.5)

    def foundry(self, nickname, object_name, name_id, position, system='rh_biz', mounts=('HpCargo01', 'HpCargo05')):
        return Port(nickname, system, object_name, name_id, position,
                    intake=FOUNDRY_INTAKE, source_hardpoints=mounts,
                    terminal_slots=(
                        ('HpFoundry01', 'HpFoundry01_inside', 'HpFoundry01_hidden'),
                        ('HpFoundry02', 'HpFoundry02_inside', 'HpFoundry02_hidden'),
                    ),
                    travel_seconds=1.1, lift_seconds=2.2)

    def solar_plant(self, nickname, system, object_name, name_id, position, mounts):
        return Port(nickname, system, object_name, name_id, position,
                    intake=SOLAR_INTAKE, source_hardpoints=mounts,
                    terminal_slots=(('HpFreight01', 'HpFreight01_inside', 'HpFreight01_hidden'),),
                    travel_seconds=1.5, lift_seconds=1.5)

    def gas_miner(self, nickname, system, object_name, name_id, position, mounts):
        slots = []
        for index in range(1, 5):
            entry = f'HpFreight{index:02}'
            slots.append((entry, entry + '_inside', entry + '_hidden'))

        return Port(nickname, system, object_name, name_id, position,
                    intake=GAS_MINER_INTAKE, source_hardpoints=mounts, terminal_slots=tuple(slots),
                    travel_seconds=2, lift_seconds=4)

    def bismarck(self, terminals, berth=(0, 0, 0)):
        terminal = self.terminal(terminals, 'rh_biz_01_base', 'bismarck', 238462)
        return replace(terminal, berth_hardpoint='HpDockPointA02', berth=berth, berth_rotation=(0, 90, 0))

    def get_content(self):
        return '\n'.join([self.TEMPLATE] + [lot.get_content() for lot in self.LOTS] +
                         [port.get_content() for port in self.ports])


class BremenDelivery(TerminalRoute):
    TEMPLATE = BREMEN_TEMPLATE
    LOTS = (
        Lot('comm_basic_water', 'bismarck', 'bremen', 1),
        Lot('comm_basic_consumer', 'bismarck', 'bremen', 1),
    )

    def __init__(self, terminals):
        self.ports = (
            # Keep the loaner clear of the train during the exchange.
            self.bismarck(terminals, berth=(0, 60, 0)),
            self.terminal(terminals, 'rh_biz_02_base', 'bremen', 238474),
        )


class RheinlandSupplyRoute(TerminalRoute):
    TEMPLATE = ROUTE_TEMPLATE
    LOTS = (
        Lot('comm_basic_consumer', 'bismarck', 'bielefeld', 1),
        Lot('comm_basic_water', 'bismarck', 'bielefeld', 1),
        Lot('comm_munitions', 'bismarck', 'bielefeld', 1),
        Lot('comm_basic_consumer', 'bismarck', 'leipzig', 2),
        Lot('comm_basic_consumer', 'bismarck', 'matilda', 1),
        Lot('comm_basic_water', 'bismarck', 'leipzig', 1),
        Lot('comm_basic_weapons', 'bismarck', 'leipzig', 1),
        Lot('comm_roid_niobium', 'matilda', 'mannheim', 8),
    )

    def __init__(self, terminals):
        bismarck = self.bismarck(terminals)
        # Old saves store alternating sides by slot number.
        slots = bismarck.terminal_slots
        old_order = tuple(slot for pair in zip(slots[:6], slots[6:]) for slot in pair)
        self.ports = (
            replace(bismarck, terminal_slots=old_order),
            self.terminal(terminals, 'om15_02_base', 'bielefeld', 238463),
            self.terminal(terminals, 'om15_01_base', 'leipzig', 238464),
            replace(MATILDA, intake=MINER_INTAKE),
            self.terminal(terminals, 'rh_stut_04_base', 'mannheim', 238466),
        )


class MatildaDelivery(TerminalRoute):
    TEMPLATE = MATILDA_TEMPLATE
    LOTS = (
        Lot('comm_basic_consumer', 'bismarck', 'matilda', 1),
        Lot('comm_roid_niobium', 'matilda', 'bielefeld', 2),
    )

    def __init__(self, terminals):
        self.ports = (
            self.bismarck(terminals),
            replace(MATILDA, intake=MINER_INTAKE),
            self.terminal(terminals, 'om15_02_base', 'bielefeld', 238463),
        )


class EberbachDelivery(TerminalRoute):
    TEMPLATE = EBERBACH_TEMPLATE
    LOTS = (
        Lot('comm_basic_consumer', 'bismarck', 'eberbach', 1),
        Lot('comm_gas_balloons', 'eberbach', 'freeport', 2),
    )

    def __init__(self, terminals):
        eberbach = self.gas_miner('eberbach', 'sig13', 'sig13_52', 238479, (42000, 0, 25000),
                                  ('HpCargo01', 'HpCargo02'))
        self.ports = (
            self.bismarck(terminals, berth=(0, 60, 0)),
            replace(eberbach, via=('sig8', 'rh_ber')),
            self.terminal(terminals, 'sig13_05_base', 'freeport', 238480),
        )


class WadernDelivery(TerminalRoute):
    TEMPLATE = WADERN_TEMPLATE
    LOTS = (
        Lot('comm_basic_water', 'bismarck', 'wadern', 2),
        Lot('comm_scrap_metal', 'wadern', 'bremen', 2),
    )

    def __init__(self, terminals):
        wadern = self.foundry('wadern', 'rh_biz_51', 238483, (5000, 0, 40000))
        self.ports = (
            self.bismarck(terminals, berth=(0, 60, 0)),
            wadern,
            self.terminal(terminals, 'rh_biz_02_base', 'bremen', 238474),
        )


class TuebingenDelivery(TerminalRoute):
    TEMPLATE = TUEBINGEN_TEMPLATE
    LOTS = (
        Lot('comm_solarplant_parts', 'bismarck', 'tuebingen', 3),
        Lot('comm_power_solar', 'tuebingen', 'baden', 3),
    )

    def __init__(self, terminals, commodities):
        site = commodities['sites']['rh_stut_61']
        plant = self.solar_plant('tuebingen', 'rh_stut', 'rh_stut_61', 239466, tuple(site['position']),
                                 ('HpCargo01', 'HpCargo02', 'HpCargo03'))
        self.ports = (
            self.bismarck(terminals),
            replace(plant, via=('om15',)),
            self.terminal(terminals, 'rh_stut_06_base', 'baden', 239467),
        )

        parts, cells = self.LOTS
        bismarck = commodities['markets']['rh_biz_01_base']
        baden = commodities['markets']['rh_stut_06_base']
        if parts.commodity not in bismarck['supply'] or parts.commodity not in site['imports']:
            raise ValueError('Tuebingen needs solar plant components from Bismarck')
        if cells.commodity not in baden['demand']:
            raise ValueError('Baden-Baden does not buy charged power cells')
        if cells.commodity not in site['exports']:
            raise ValueError('Tuebingen does not supply charged power cells')


class MarpingenDelivery(TerminalRoute):
    TEMPLATE = MARPINGEN_TEMPLATE
    LOTS = (
        Lot('comm_smelter_parts', 'bismarck', 'marpingen', 1),
        Lot('comm_basic_consumer', 'bismarck', 'marpingen', 1),
        Lot('comm_glass', 'marpingen', 'muenster', 1),
        Lot('comm_alloy_basic', 'marpingen', 'muenster', 1),
    )

    def __init__(self, terminals, commodities):
        site = commodities['sites']['rh_biz_52']
        marpingen = self.foundry('marpingen', 'rh_biz_52', 238486, tuple(site['position']))
        self.ports = (
            self.bismarck(terminals, berth=(0, 60, 0)),
            marpingen,
            self.terminal(terminals, 'rh_biz_04_base', 'muenster', 238487),
        )

        bismarck = commodities['markets']['rh_biz_01_base']
        muenster = commodities['markets']['rh_biz_04_base']
        for lot in self.LOTS:
            if lot.source == 'bismarck':
                if lot.commodity not in bismarck['supply'] or lot.commodity not in site['imports']:
                    raise ValueError(f'Marpingen cannot receive {lot.commodity} from Bismarck')
            elif lot.commodity not in muenster['demand']:
                raise ValueError(f'Muenster does not buy {lot.commodity}')

        pods = [site['pods'][hp] for hp in marpingen.source_hardpoints]
        if pods != [lot.commodity for lot in self.LOTS if lot.source == 'marpingen']:
            raise ValueError('Marpingen drum cargo does not match the delivery to Muenster')
