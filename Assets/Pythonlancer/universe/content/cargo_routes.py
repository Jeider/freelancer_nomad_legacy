"""Authored cargo contract. This creates content; it never edits generated files."""
from dataclasses import dataclass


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
shell = cargopod_rawmats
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
travel_seconds = 5
lift_seconds = 1.5
{source_hardpoints}
'''

TERMINAL_TEMPLATE = '''[Object]
nickname = {object}
ids_name = {name}
ids_info = 238152
pos = {position}
rotate = 0, 0, 0
archetype = docking_fixture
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

    def get_context(self):
        return dict(nickname=self.nickname, system=self.system, object=self.object,
                    name=self.name, position=coordinates(self.position), berth=coordinates(self.berth),
                    source_hardpoints='\n'.join(f'source_hardpoint = {hp}' for hp in self.source_hardpoints))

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

    def get_content(self):
        return '\n'.join([ROUTE_TEMPLATE] + [lot.get_content() for lot in self.LOTS] +
                         [port.get_content() for port in self.PORTS])
