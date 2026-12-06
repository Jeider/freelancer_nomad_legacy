"""Authored cargo contract. This creates content; it never edits generated files."""
from dataclasses import dataclass, replace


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

LOT_TEMPLATE = '''[Lot]
commodity = {commodity}
source = {source}
destination = {destination}
boxes = {boxes}
units = {units}
mass = {mass}
'''

PORT_TEMPLATE = '''[Port]
nickname = {nickname}
system = {system}
object = {object}
name = {name}
position = {position}
berth = {berth}
berth_rotation = 0, 0, 0
berth_range = 80
berth_angle = 20
berth_speed = 5
dispatch = -180, 0, -100
source_spacing = 35
intake = 150, 0, 100
finish = 150, 0, 0
lift = 0, 60, 0
half = 18, 12, 24
bay_spacing = 36
intake_yaw = 90
align_seconds = 1.2
travel_seconds = {travel_seconds}
lift_seconds = {lift_seconds}
{source_hardpoints}
{terminal_slots}
'''

TERMINAL_TEMPLATE = '''[Object]
nickname = {object}
ids_name = {name}
ids_info = 238152
pos = {position}
rotate = 0, 0, 0
archetype = depot_terminal
reputation = tr_grp_rh
behavior = NOTHING
visit = 0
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

    def get_context(self):
        return dict(nickname=self.nickname, system=self.system, object=self.object,
                    name=self.name, position=coordinates(self.position), berth=coordinates(self.berth),
                    source_hardpoints='\n'.join(f'source_hardpoint = {hp}' for hp in self.source_hardpoints),
                    terminal_slots='\n'.join('terminal_slot = ' + ', '.join(slot) for slot in self.terminal_slots),
                    travel_seconds=self.travel_seconds, lift_seconds=self.lift_seconds)

    def get_content(self):
        return PORT_TEMPLATE.format(**self.get_context())

    def get_terminal_content(self):
        return TERMINAL_TEMPLATE.format(**self.get_context())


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


BISMARCK = Port('bismarck', 'rh_biz', 'cr_bismarck', 238462, (42000, 950, -10000))
BIELEFELD = Port('bielefeld', 'om15', 'cr_bielefeld', 238463, (28000, 750, 22000))
LEIPZIG = Port('leipzig', 'om15', 'cr_leipzig', 238464, (-7000, 750, 28000))
MATILDA = Port('matilda', 'om15', 'om15_66', 238465, (19000, 0, 15000),
               berth=(0, -260, 0), source_hardpoints=tuple(f'HpCargoA{i:02}' for i in range(1, 9)))
MANNHEIM = Port('mannheim', 'rh_stut', 'cr_mannheim', 238466, (10000, 750, 40000))


class RheinlandSupplyRoute:
    PORTS = (BISMARCK, BIELEFELD, LEIPZIG, MATILDA, MANNHEIM)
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
        bismarck = terminals['bases']['rh_biz_01_base']
        if not bismarck['terminals']:
            raise ValueError('Bismarck has no generated trade terminal')
        terminal = bismarck['terminals'][0]
        # Both sides serve the same purpose. Alternate sides while populating the
        # prototype so eight boxes exercise four lanes on each side.
        slots = (
            ('HpCargoIn06', 'HpReceive01_bottom', 'HpReceive01_hidden'),
            ('HpCargoOut06', 'HpReceive07_bottom', 'HpReceive07_hidden'),
            ('HpCargoIn05', 'HpReceive02_bottom', 'HpReceive02_hidden'),
            ('HpCargoOut05', 'HpReceive08_bottom', 'HpReceive08_hidden'),
            ('HpCargoIn04', 'HpReceive03_bottom', 'HpReceive03_hidden'),
            ('HpCargoOut04', 'HpReceive09_bottom', 'HpReceive09_hidden'),
            ('HpCargoIn03', 'HpReceive04_bottom', 'HpReceive04_hidden'),
            ('HpCargoOut03', 'HpReceive10_bottom', 'HpReceive10_hidden'),
            ('HpCargoIn02', 'HpReceive05_bottom', 'HpReceive05_hidden'),
            ('HpCargoOut02', 'HpReceive11_bottom', 'HpReceive11_hidden'),
            ('HpCargoIn01', 'HpReceive06_bottom', 'HpReceive06_hidden'),
            ('HpCargoOut01', 'HpReceive12_bottom', 'HpReceive12_hidden'),
        )
        self.ports = (
            replace(BISMARCK, system=bismarck['system'], object=terminal['nickname'],
                    terminal_slots=slots, travel_seconds=2.5, lift_seconds=2.5),
            BIELEFELD, LEIPZIG, MATILDA, MANNHEIM,
        )

    def get_content(self):
        return '\n'.join([ROUTE_TEMPLATE] + [lot.get_content() for lot in self.LOTS] +
                         [port.get_content() for port in self.ports])
