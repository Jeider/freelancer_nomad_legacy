"""Pythonlancer source for the optional point magnet on native tractor equipment.

Offsets are measured in HpTractorSource's local axes (forward is normally -Z).
force is maximum acceleration in m/s^2, independent of target mass. mode selects
attract/repel; max_mass can restrict heavy targets separately. No cargo is consumed.
"""
from dataclasses import dataclass, fields
import math
import re


@dataclass(frozen=True)
class MagnetConfig:
    force: float = 0
    mode: str = 'attract'
    offset: tuple[float, float, float] = (0, 0, -300)
    range: float = 0
    break_range: float = 0
    softening: float = 50
    falloff: float = 0
    damping: float = 2
    angular_damping: float = 1
    max_speed: float = 150
    max_mass: float = 0
    dead_zone: float = 1
    power_usage: float = 0
    effect: str = 'none'
    effect_scale: float = 1
    effect_interval: float = .25

    def lines(self):
        if self.mode not in ('attract', 'repel'):
            raise ValueError('magnet_mode must be attract or repel')
        if len(self.offset) != 3 or any(not math.isfinite(v) or abs(v) > 100000 for v in self.offset):
            raise ValueError('magnet_offset requires three finite local coordinates')
        if not re.fullmatch(r'[A-Za-z0-9_]+', self.effect):
            raise ValueError('magnet_effect must be an effect nickname or none')
        limits = dict(force=(0, 10000), range=(0, 100000), break_range=(0, 100000),
                      softening=(.01, 100000), falloff=(0, 4), damping=(0, 40),
                      angular_damping=(0, 40), max_speed=(0, 10000), max_mass=(0, 1e12),
                      dead_zone=(0, 100000), power_usage=(0, 1e9), effect_scale=(.01, 100),
                      effect_interval=(.05, 60))
        for key, (low, high) in limits.items():
            value = getattr(self, key)
            if not math.isfinite(value) or not low <= value <= high:
                raise ValueError(f'magnet_{key} must be finite and within {low}..{high}')
        result = []
        for field in fields(self):
            value = getattr(self, field.name)
            if field.name == 'offset':
                value = ', '.join(format(n, 'g') for n in value)
            elif isinstance(value, (int, float)):
                value = format(value, 'g')
            result.append(f'magnet_{field.name} = {value}')
        return result


# qsave.fl already equips tractor01. Other tractors keep their existing behavior.
TRACTOR_BEAMS = {
    'tractor01': MagnetConfig(force=200, offset=(0, 0, -300), effect='lapa_flash'),
}


def configure_tractors(data: bytes, configs=None) -> bytes:
    """Replace only managed keys in named tractors; preserve every other byte."""
    configs = TRACTOR_BEAMS if configs is None else configs
    if data.startswith(b'BINI'):
        raise ValueError('Expected editable text misc_equip.ini')
    text = data.decode('latin1')
    newline = '\r\n' if b'\r\n' in data else '\n'
    sections = list(re.finditer(r'(?m)^[ \t]*\[([^]\r\n]+)\][^\r\n]*(?:\r?\n|$)', text))
    keys = '|'.join('magnet_' + field.name for field in fields(MagnetConfig))
    managed = re.compile(r'(?mi)^[ \t]*(?:' + keys + r')[ \t]*=[^\r\n]*(?:\r?\n|$)')
    seen = set()
    edits = []
    for index, section in enumerate(sections):
        if section[1].strip().lower() not in ('tractor', 'tractorbeam'):
            continue
        end = sections[index+1].start() if index+1 < len(sections) else len(text)
        block = text[section.start():end]
        nickname = re.search(r'(?mi)^[ \t]*nickname[ \t]*=[ \t]*([^;\r\n]+)', block)
        name = nickname[1].strip().lower() if nickname else None
        if name not in configs:
            continue
        if name in seen:
            raise ValueError('Duplicate tractor nickname: '+name)
        seen.add(name)
        block = managed.sub('', block)
        nickname_line = re.search(r'(?mi)^[ \t]*nickname[ \t]*=[^\r\n]*(?:\r?\n|$)', block)
        insert = nickname_line.end()
        prefix = '' if block[:insert].endswith(('\r', '\n')) else newline
        block = block[:insert] + prefix + newline.join(configs[name].lines()) + newline + block[insert:]
        edits.append((section.start(), end, block))
    missing = set(configs)-seen
    if missing:
        raise ValueError('Missing tractors: '+', '.join(sorted(missing)))
    for start, end, block in reversed(edits):
        text = text[:start] + block + text[end:]
    return text.encode('latin1')
