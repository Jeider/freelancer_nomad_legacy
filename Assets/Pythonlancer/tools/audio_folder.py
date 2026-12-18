from tools.utf_xml import XML_UTF, OUT_DIR
from tools.data_folder import DataFolder
from tools.voice_api import VoiceApi
from tools.voice_output import output_path
import pathlib


XML_FOLDERS = [
    # 'echo_m01',
    # 'echo_m01_player',
    # 'echo_m02',
    # 'echo_m02_female',
    # 'echo_m02_player',
    # 'echo_m03',
    # 'echo_m03_female',
    # 'echo_m03_player',
    # 'echo_m04',
    # 'echo_m04_female',
    # 'echo_m04_player',
    # 'echo_m05',
    'echo_m05_female',
    'echo_m05_player',
    # 'echo_m06',
    # 'echo_m06_female',
    # 'echo_m06_player',
    # 'echo_m07',
    # 'echo_m07_female',
    # 'echo_m07_player',
    # 'echo_m08',
    # 'echo_m08_female',
    # 'echo_m08_player',
    # 'echo_m09',
    # 'echo_m09_female',
    # 'echo_m09_player',
    # 'echo_m10',
    # 'echo_m10_female',
    # 'echo_m10_player',
    # 'echo_m11',
    # 'echo_m11_female',
    # 'echo_m11_player',
    # 'echo_m12',
    # 'echo_m12_female',
    # 'echo_m12_player',
    # 'echo_m13',
    # 'echo_m13_female',
    # 'echo_m13_player',
    # "pilot01",
    # "pilot05",
    # "pilot06",
    # "pilot07",
    # "pilot08",
    # "pilot08",
    # "pilot08",
    # "pilot08",
    # "pilot08",
    # "mc_leg_m01",
    # "dispatcher01",
    # "dispatcher02",
    # "dispatcher03",
    # "nnvoice",
]
STORY_XML_TEMPLATE = '{file}.utf.xml'
STORY_UTF_TEMPLATE = '{file}.utf'

INITIAL_AUDIO_CUTSCENE_FOLDER = 'AUDIO_CUTSCENE_RU'
INITIAL_AUDIO_CUTSCENE_FOLDER_EN = 'AUDIO_CUTSCENE_EN'
INITIAL_AUDIO_XML_FOLDER = 'AUDIO_XML_RU'
INITIAL_AUDIO_XML_FOLDER_EN = 'AUDIO_XML_EN'
APPLY_AUDIO_CUTSCENE_FOLDER = 'AUDIO_XML_CUTSCENE_APPLY'
APPLY_AUDIO_XML_FOLDER = 'AUDIO_XML_RU_APPLY'
APPLY_AUDIO_XML_FOLDER_EN = 'AUDIO_XML_EN_APPLY'

STORY_FOLDER_TEMPLATE = '../AUDIO_XML_RU_APPLY/{file}.xml'
STORY_FOLDER_TEMPLATE_EN = '../AUDIO_XML_EN_APPLY/{file}.xml'


class AudioFolder:

    @staticmethod
    def get_initial_xml_audio_path():
        current_path = pathlib.Path().resolve()
        return current_path.parent / INITIAL_AUDIO_XML_FOLDER

    @staticmethod
    def get_initial_xml_audio_path_en():
        current_path = pathlib.Path().resolve()
        return current_path.parent / INITIAL_AUDIO_XML_FOLDER_EN

    @staticmethod
    def get_apply_xml_audio_path():
        current_path = pathlib.Path().resolve()
        return current_path.parent / APPLY_AUDIO_XML_FOLDER

    @staticmethod
    def get_apply_xml_audio_path_en():
        current_path = pathlib.Path().resolve()
        return current_path.parent / APPLY_AUDIO_XML_FOLDER_EN

    @staticmethod
    def get_initial_cutscene_audio_path():
        current_path = pathlib.Path().resolve()
        return current_path.parent / INITIAL_AUDIO_CUTSCENE_FOLDER

    @staticmethod
    def get_initial_cutscene_audio_path_eng():
        current_path = pathlib.Path().resolve()
        return current_path.parent / INITIAL_AUDIO_CUTSCENE_FOLDER_EN

    @staticmethod
    def get_apply_cutscene_audio_path():
        current_path = pathlib.Path().resolve()
        return current_path.parent / APPLY_AUDIO_CUTSCENE_FOLDER

    @classmethod
    def compile_xml_to_utf(cls, russian=True):
        for file in XML_FOLDERS:
            cls.compile_file(file, russian)

    @classmethod
    def compile_file(cls, file, russian=True):
        if not russian:
            file += '_en'
        XML_UTF.run_command(
            STORY_XML_TEMPLATE.format(file=file),

            STORY_FOLDER_TEMPLATE.format(file=file)
            if russian else
            STORY_FOLDER_TEMPLATE_EN.format(file=file),

            OUT_DIR
        )
        out_file_name = STORY_UTF_TEMPLATE.format(file=file)
        new_xml = XML_UTF.get_out_path() / out_file_name

        DataFolder().move_story_audio(
            new_xml,
            out_file_name,
        )

    @classmethod
    def compile_story_voice_to_xml(cls, voice, skip_errors=False, russian=True, default_actor=None):
        # voice.validate_ai_compatibility()

        root_path = cls.get_initial_xml_audio_path() if russian else cls.get_initial_xml_audio_path_en()
        voice_path = root_path / f'{voice.voice_name}'
        voice_path.mkdir(parents=True, exist_ok=True)

        # sounds_path = voice_path / voice.voice_name
        # sounds_path.mkdir(parents=True, exist_ok=True)
        #
        # xml_path = voice_path / f'{voice.voice_name}.utf.xml'
        # if xml_path.exists():
        #     if not skip:
        #         raise Exception(f'Voice {voice.voice_name} is already exist. Remove it if you want to create it again')
        #
        # xml_path.write_text(voice.get_xml(), encoding='utf-8')

        for sound in voice.get_sounds():
            file_destination = output_path(voice_path / f"{sound.name}.mp3")
            alt_file_destination = file_destination.with_suffix('.mp3' if file_destination.suffix == '.wav' else '.wav')
            if file_destination.exists() or alt_file_destination.exists():
                continue

            print(sound.line.get_info())

            try:

                if russian:
                    VoiceApi.generate_ru_voice(file_destination=file_destination, sound=sound, default_actor=default_actor)
                else:
                    VoiceApi.generate_en_voice(file_destination=file_destination, sound=sound, default_actor=default_actor)
            except Exception:
                if not skip_errors:
                    raise
                else:
                    pass


    @classmethod
    def generate_cutscene_sounds(cls, cutscene, russian=True, default_actor=None):
        root_path = cls.get_initial_cutscene_audio_path() if russian else cls.get_initial_cutscene_audio_path_eng()
        sounds_path = root_path / cutscene.get_cutscene_folder()
        sounds_path.mkdir(parents=True, exist_ok=True)

        for sound in cutscene.get_sounds():
            file_destination = output_path(sounds_path / f"{sound.name}.mp3")
            alt_file_destination = file_destination.with_suffix('.mp3' if file_destination.suffix == '.wav' else '.wav')
            if file_destination.exists() or alt_file_destination.exists():
                continue

            if russian:
                VoiceApi.generate_ru_voice(file_destination=file_destination, sound=sound, default_actor=default_actor)
            else:
                VoiceApi.generate_en_voice(file_destination=file_destination, sound=sound, default_actor=default_actor)

    @classmethod
    def generate_simple_sound(cls, file_destination, actor, line, russian=True):
        file_destination = output_path(file_destination)
        alternate = file_destination.with_suffix('.mp3' if file_destination.suffix == '.wav' else '.wav')
        if file_destination.exists() or alternate.exists():
            return

        if russian:
            VoiceApi.generate_ru_voice_simple(file_destination=file_destination, text=line, actor=actor)
        else:
            VoiceApi.generate_en_voice_simple(file_destination=file_destination, text=line, actor=actor)

    @staticmethod
    def chorus2(source, file_destination=None):
        """Apply GoldWave Chorus 2 to an existing voice recording.

        from tools.audio_folder import AudioFolder

        result = AudioFolder.chorus2('results/help_en/nn_solar_gen_success.wav')
        # results/help_en/nn_solar_gen_success_chorus2.wav
        """
        from audio.effects import chorus2_wav

        source = pathlib.Path(source)
        if file_destination is None:
            file_destination = source.with_name(f'{source.stem}_chorus2.wav')
        return chorus2_wav(source, file_destination)
