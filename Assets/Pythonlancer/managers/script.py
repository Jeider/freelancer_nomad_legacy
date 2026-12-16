from files.writer import FileWriter

from story.scripts.main import *
from story.scripts.epilogue import *
from story.script import StoryMission, ScriptIndex

from tools.data_folder import DataFolder

from text.dividers import DIVIDER, SINGLE_DIVIDER

SCRIPT_SUBFOLDER = 'script'

SUBTITLES_TEMPLATE = '''<?xml version="1.0" encoding="UTF-8"?>

<Subtitles{language}>

{subtitles}

</Subtitles>
'''


class ScriptManager(object):

    def __init__(self, ids=None, core=None):
        self.core = core

        self.missing_subtitles = []
        self.script_missions_db = {}
        self.script_missions_list = []

        for mission in StoryMission.subclasses:
            msn = mission(ids=ids)
            self.script_missions_db[msn.MISSION_INDEX] = msn
            self.script_missions_list.append(msn)

        if self.core and self.core.write:
            self.write_script_sounds(build_folder=self.core.build_folder, russian=self.core.russian)


    def get_mission_by_index(self, index):
        if index not in self.script_missions_db:
            raise Exception('unknown mission index %d' % index)

        return self.script_missions_db[index]

    def get_missions(self):
        return self.script_missions_list

    def generate_script(self):
        index_filename = ScriptIndex.get_index_filename()
        index_content = ScriptIndex.get_index_content(self.script_missions_list)
        FileWriter.write_to_subfolder(SCRIPT_SUBFOLDER, index_filename, index_content)
        for mission in self.script_missions_list:
            FileWriter.write_to_subfolder(
                SCRIPT_SUBFOLDER, mission.get_root_file_link(), mission.get_story_script()
            )
            for actor in mission.actors:
                FileWriter.write_to_subfolder(
                    SCRIPT_SUBFOLDER, mission.get_actor_file_link(actor), mission.get_story_script(actor)
                )

    def get_localized_subtitles(self, sounds):
        from text.equipment.i18n import LANGUAGES
        from text.i18n import load_language

        self.missing_subtitles.clear()
        for language in LANGUAGES:
            translations = load_language(language, 'subtitles')
            subtitles = []
            for sound, root in sounds:
                text = translations.get(sound.name) or ''
                if not text.strip():
                    text = sound.line.get_subtitle_text(russian=False) or ''
                    fallback = 'en'
                    if not text.strip():
                        text = sound.line.get_subtitle_text(russian=True)
                        fallback = 'ru'
                    self.missing_subtitles.append(f'{language} | subtitles | {sound.name} | {fallback}')
                subtitles.append(sound.get_subtitle_content(root=root, translation=text))
            content = SUBTITLES_TEMPLATE.format(
                language=f' language="{language}"',
                subtitles=SINGLE_DIVIDER.join(subtitles)
            )
            yield language, content.encode('utf-8')

    def write_script_sounds(self, build_folder, russian):
        data_folder = DataFolder(build_to_folder=build_folder)
        cutscene_sounds_ini_ru = []
        cutscene_sounds_ini_en = []
        subtitles_ru = []
        subtitles_en = []
        subtitle_sounds = []
        ru_voice_ini = []
        en_voice_ini = []
        for mission in self.script_missions_list:
            for scene in mission.get_cutscenes():
                for sound in scene.get_sounds():
                    cutscene_sounds_ini_ru.append(sound.get_cutscene_ini())
                    cutscene_sounds_ini_en.append(sound.get_cutscene_ini(russian=False))
                    if mission.SYNC_SUBS:
                        subtitle_sounds.append((sound, ''))
                        subtitles_ru.append(sound.get_subtitle_content(russian=True))
                        subtitles_en.append(sound.get_subtitle_content(russian=False))

            if not mission.SYNC_SPACE:
                raise Exception('SYNC_SPACE obsolete')

            ru_space_voices = mission.get_voices()
            en_space_voices = mission.get_en_voices()

            if mission.SYNC_SUBS:
                for voice in ru_space_voices:
                    for sound in voice.get_sounds():
                        root = mission.get_voice_root_for_sound(sound, suffix='')
                        subtitle_sounds.append((sound, root))
                        subtitles_ru.append(sound.get_subtitle_content(russian=True, root=root))
                for voice in en_space_voices:
                    for sound in voice.get_sounds():
                        #if sound.use_in_cinematic():
                        subtitles_en.append(sound.get_subtitle_content(
                            russian=False,
                            root=mission.get_voice_root_for_sound(sound, suffix='')  # suffix obsolete
                        ))

            for voice in ru_space_voices:
                ru_voice_ini.append(voice.get_ini())

            for voice in en_space_voices:
                en_voice_ini.append(voice.get_ini())

        data_folder.sync_audio_ini(
            f'voices_echo_ru',
            DIVIDER.join(ru_voice_ini)
        )

        data_folder.sync_audio_ini(
            f'voices_echo_en',
            DIVIDER.join(en_voice_ini)
        )

        data_folder.sync_audio_ini(
            'story_sounds_gen_ru',
            DIVIDER.join(cutscene_sounds_ini_ru)
        )

        data_folder.sync_audio_ini(
            'story_sounds_gen_en',
            DIVIDER.join(cutscene_sounds_ini_en)
        )

        data_folder.sync_subtitles(
            SUBTITLES_TEMPLATE.format(language='', subtitles=SINGLE_DIVIDER.join(subtitles_ru)),
            name='subtitles_ru.xml',
        )
        data_folder.sync_subtitles(
            SUBTITLES_TEMPLATE.format(language='', subtitles=SINGLE_DIVIDER.join(subtitles_en)),
            name='subtitles_en.xml',
        )

        for language, content in self.get_localized_subtitles(subtitle_sounds):
            data_folder.sync_localization(language, 'subtitles', content)

    def get_actors_meta(self):
        actors_lines = {}


        for mission in self.script_missions_list:
            for scene in mission.get_cutscenes():
                for line in scene.get_lines():
                    name = line.actor.NAME
                    if name not in actors_lines:
                        actors_lines[name] = []

                    actors_lines[name].append(line)

            ru_space_voices = mission.get_voices()

            for voice in ru_space_voices:
                for sound in voice.get_sounds():
                    name = sound.line.actor.NAME
                    if name not in actors_lines:
                        actors_lines[name] = []

                    actors_lines[name].append(sound.line)

        return actors_lines

