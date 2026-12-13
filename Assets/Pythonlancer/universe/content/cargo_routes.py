"""Authored cargo contract. This creates content; it never edits generated files."""
from dataclasses import dataclass, replace


BREMEN_TEMPLATE = '''[Route]
nickname = rh_bremen_delivery
revision = 1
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
step = 0, matilda
step = 1, mannheim
'''

MATILDA_TEMPLATE = '''[Route]
nickname = om15_matilda_delivery
revision = 1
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

LOT_TEMPLATE = '''[Lot]
commodity = {commodity}
source = {source}
destination = {destination}
boxes = {boxes}
units = {units}
mass = {mass}
'''

DEFAULT_INTAKE = '''intake = 150, 0, 100
finish = 150, 0, 0
lift = 0, 60, 0
half = 18, 12, 24'''

MINER_INTAKE = '''hardpoint = HpDockMountB
intake = 0, 0, 35
finish = 0, 0, -18
lift = 0, 20, 0
half = 12, 8, 15'''

GAS_MINER_INTAKE = '''half = 25, 6, 19'''

PORT_TEMPLATE = '''[Port]
nickname = {nickname}
system = {system}{via}
object = {object}
name = {name}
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

    def get_context(self):
        hardpoint = ''
        if self.berth_hardpoint:
            hardpoint = f'berth_hardpoint = {self.berth_hardpoint}'

        return dict(nickname=self.nickname, system=self.system, object=self.object,
                    via=''.join(f'\nvia = {system}' for system in self.via),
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
    def terminal(self, terminals, base_name, nickname, name_id):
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
        point = base['terminals'][0]
        return Port(nickname, base['system'], point['nickname'], name_id, tuple(point['position']),
                    terminal_slots=tuple(slots), travel_seconds=2.5, lift_seconds=2.5)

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
        Lot('comm_basic_consumer', 'bismarck', 'leipzig', 3),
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
            MATILDA,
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
        slots = []
        for index in range(1, 5):
            entry = f'HpFreight{index:02}'
            slots.append((entry, entry + '_inside', entry + '_hidden'))

        eberbach = Port('eberbach', 'sig13', 'sig13_52', 238479, (42000, 0, 25000),
                        via=('sig8', 'rh_ber'), intake=GAS_MINER_INTAKE,
                        source_hardpoints=('HpCargo01', 'HpCargo02'), terminal_slots=tuple(slots),
                        travel_seconds=2, lift_seconds=4)
        self.ports = (
            self.bismarck(terminals, berth=(0, 60, 0)),
            eberbach,
            self.terminal(terminals, 'sig13_05_base', 'freeport', 238480),
        )
