from pathlib import Path
import wave

from text.static import CARGO_DISPATCH, CARGO_INTAKE, CARGO_MAGNET_HINT, STATIC_NAMES
from universe.audio.pilot_line import PilotLine
from universe.audio.parse_rule import RuleDefaultNoProcess


class CargoDispatchLine(PilotLine):
    def get_sound(self, attenuation):
        # The Russian dispatcher compiler reads and times the recording itself.
        folder = Path(__file__).resolve().parents[3] / 'PILOTS' / 'dispatcher01' / 'default'
        if not (folder / (self.code + '.wav')).exists() and not (folder / (self.code + '.mp3')).exists():
            return ''
        return super().get_sound(attenuation)

    def get_sound_as_file(self, attenuation, voice):
        folder = Path(__file__).resolve().parents[3] / 'PILOTS' / voice / self.get_subfolder()
        recording = folder / (self.code + '.wav')
        if not recording.exists():
            if recording.with_suffix('.mp3').is_file():
                return super().get_sound_as_file(attenuation, voice)
            return ''

        with wave.open(str(recording), 'rb') as wav:
            seconds = wav.getnframes() / wav.getframerate()

        return f'''[Sound]
msg = {self.code}
duration = {seconds:.6f}
{attenuation}
file = Audio\\MOD_ENG\\{voice}\\{self.code}.wav
Priority = -1'''


# Installations without a base voice use a name from the same IDS as the HUD.
FACILITIES = (238465, 238479, 238483, 238486, 239466)


def dispatch_lines(english):
    lines = []

    for cue, variants in CARGO_DISPATCH.items():
        for number, line in enumerate(variants, start=1):
            code = f'cr_{cue}_{number:02}'
            text = line.ru_name.get_en() if english else line.ru_name.get_ru()
            if '%s0' in text:
                # The destination is a separate, nominative recording in both languages.
                prefix = text.split('%s0')[0].rstrip(' «—,')
                lines.append(CargoDispatchLine(code + '+', prefix, RuleDefaultNoProcess))
            else:
                lines.append(CargoDispatchLine(code + '-', text, RuleDefaultNoProcess))

    hint = CARGO_MAGNET_HINT.ru_name
    text = hint.get_en() if english else hint.get_ru()
    lines.append(CargoDispatchLine('cr_magnet_hint-', text, RuleDefaultNoProcess))

    for line in CARGO_INTAKE:
        text = line.ru_name.get_en() if english else line.ru_name.get_ru()
        lines.append(CargoDispatchLine(f'cr_intake_{line.ids}-', text, RuleDefaultNoProcess))

    for line in STATIC_NAMES:
        if 239600 <= line.ids <= 239619:
            text = line.ru_name.get_en() if english else line.ru_name.get_ru()
            lines.append(CargoDispatchLine(f'cr_career_{line.ids}-', text, RuleDefaultNoProcess))

        if line.ids in FACILITIES:
            text = line.ru_name.get_en() if english else line.ru_name.get_ru()
            lines.append(CargoDispatchLine(f'cr_site_{line.ids}-', text, RuleDefaultNoProcess))

    return lines


def russian_lines(store):
    lines = dispatch_lines(english=False)
    for item in store.get_commodities():
        text = item.get_ru_name_clean().get_ru()
        lines.append(CargoDispatchLine(item.get_msg_id_prefix(), text, RuleDefaultNoProcess))
    return lines


def english_lines():
    # EnglishCommodityVoice already supplies all commodity names.
    return dispatch_lines(english=True)


def english_recordings(voice):
    # English pilot sounds are file-backed. Include their source WAVs in the
    # same audio build as the registry that references them.
    folder = Path(__file__).resolve().parents[3] / 'PILOTS' / voice.FOLDER
    files = {}
    for line in voice.get_dynamic_lines():
        code = line.get_code()
        if not code.startswith(('cr_', 'gcs_gen_commodity_comm_')):
            continue
        recording = folder / line.get_subfolder() / (code + '.wav')
        if recording.is_file():
            files[f'AUDIO/MOD_ENG/{voice.FOLDER}/{recording.name}'] = recording.read_bytes()
    return files
