"""Parking UI assets exported after room generation; all DATA writes belong to DataFolder."""
import re

ICON = 'Interface/Baseside/parking_p.3db'
NAVBAR = 'Interface/Baseside/navbar.ini'


def plan(project, read):
    mapping = rb'(?im)^IDS_HOTSPOT_SHIPPARK\s*=\s*Interface\\Baseside\\parking_p\.3db\s*$'
    if len(re.findall(mapping, read(NAVBAR))) != 1:
        raise ValueError('Expected exactly one parking NavBar mapping')
    return {ICON: (project/'assets/parking/parking_p.3db').read_bytes()}
