import sys
# RU dispatcher-only export, independent of full universe generation.
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "compile_dispatchers_audio":
    sys.dont_write_bytecode = True
    from tools.dispatcher_files import main as dispatcher_files_main
    dispatcher_files_main(sys.argv[2:])
    raise SystemExit(0)
# BEGIN RPG CUTSCENE DISPATCH
# Keep RPG authoring independent of LancerCore/story startup and voice services.
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "rpg":
    sys.dont_write_bytecode = True
    from tools.rpg_voices import main as rpg_cutscenes_main
    rpg_cutscenes_main(sys.argv[2:])
    raise SystemExit(0)
# END RPG CUTSCENE DISPATCH
import pathlib

from text.dividers import SINGLE_DIVIDER

from core import get_core

from files.writer import FileWriter
from tools.voice_output import output_path

from managers.script import ScriptManager

from story.actors import Default

from managers.jinja_manager import JinjaTemplateManager

from story.cutscenes.meta import LipSyncManager
from story import math

from universe.audio import infocard

from universe.audio.manager import PilotManager
from universe.audio import pilot, pilot_en
from universe.audio import nnvoice
from universe.audio import nnvoice_eng
from universe.audio import dispatcher, dispatcher_en

from universe.content import mineable

from tools.crc import crc32_hex_from_str
from tools import merge_image
from tools import data_folder
from tools import utf_xml
from tools import elevenlabs
from tools import audio_folder
from tools.audio_pilot import TempPilot, VanillaPilot

from story import actors

from tools.system_template import SystemTemplateLoader

from templates.solar import hacker_panel
from templates.dockable import megacannon
from templates.dockable import scient


def draw_base():
    new_name = None
    move_to = None
    rotate_core = 0
    workspace = '18'

    # base_class = m13.RockfordGenerator
    # new_name = 'or_hq_vienna_entry'
    # move_to = (13900, 0, 32400)
    #
    # base_class = trading.XenosOutpostPanels
    # new_name = 'xenos_control01'
    # move_to = (-2000, 0, -10000)
    #
    # base_class = order_shipyard.OrderShipyard
    # new_name = 'or_hq_shipyard_01'
    # move_to = (-20000, 0, 0)

    # base_class = terraforming.TerraformingRotate
    # new_name = 'communicator'
    # move_to = (-47988, -1000, -20578)

    move_to = (10000, -2000, -25000)

    # base_class = nomad_asf_hq.AsfHQ
    # rotate_core = 45

    base_class = megacannon.HeavyBarrelWithPlanet

    the_base = base_class()
    content = the_base.get_instance(new_space_object_name=new_name, move_to=move_to, rotate_core=rotate_core)
    # the_base = SpaceObjectTemplate(
    #     template=ObjectTemplateLoader.get_template('om13ast'),
    #     space_object_name='om13ast',
    # )
    # content = the_base.get_instance(move_to=(2000, 0, 8000), rotate_core=0)

    data_folder.DataFolder().sync_to_test_workspace(content, workspace_index=workspace)


def draw_base_for_hardpoints():
    new_name = None
    move_to = None
    workspace = '0'

    # base_class = m13.RockfordGenerator
    # new_name = 'or_hq_vienna_entry'
    # move_to = (13900, 0, 32400)

    base_class = scient.ScientRootComponents
    # new_name = 'or_hq_vienna_entry'
    the_base = base_class()

    the_base.get_instance(new_space_object_name=new_name, move_to=move_to)
    the_base.parse_segments()
    # print(the_base.get_segments_as_hardpoints_xml())
    print(the_base.get_segments_as_loadout(warning=True))
    # print(the_base.get_instance_from_segments())


def generate_hacker_panels():
    hacker_panel.HackerPanelManager().write_content()


def compile_audio():

    audio_folder.AudioFolder.compile_xml_to_utf(russian=True)
    print('done')


def compile_pilots_ini():
    PilotManager().compile_pilots_ini()


def compile_pilots_audio():
    PilotManager().compile_pilots_audio()


def generate_pilot_story():
    from tools.voice_api import VOICE_BACKEND

    if len(sys.argv) != 3:
        raise ValueError('Specify one pilot folder, e.g. python single.py generate_pilot_story pilot01')

    folder = sys.argv[2]
    for pilot_class in pilot.ShipVoice.subclasses + pilot_en.EnglishShipVoice.subclasses:
        if pilot_class.FOLDER != folder:
            continue

        # Сюжетные реплики не зависят от баз, систем и товаров.
        voice = pilot_class(core=None)
        lines = voice.get_story_lines()
        if not lines:
            raise ValueError(f'No story lines for {folder}')
        if VOICE_BACKEND == 'steos' and not voice.STEOS_ID:
            raise ValueError(f'No Steos voice for {folder}. Use VoiceStudio.')

        TempPilot.prepare_temp_folders(voice)
        TempPilot.fill_audio(voice, skip=True, lines=lines)
        TempPilot.fill_files_for_xml(voice, russian=voice.SOURCE_LANG == 'ru', lines=lines)
        return

    raise ValueError(f'Unknown pilot folder {folder}')


def test_hacker_colors():
    x = hacker_panel.HackerPanelManager()

    x1 = x.get_random_hacker_panel()
    x2 = x1.get_space_content('sphere_depot_02_hacker', 'rh_grp', (-960, 17, 7000), hacker_panel.REL_TOP, 'sphere_success')
    print(x2)
    pass


def dump_system():
    system_template = SystemTemplateLoader.get_template('sphere')
    points = system_template.dump_points()
    for point in points:
        print(point)


def dump_story_system():
    current_path = pathlib.Path().resolve()
    path = current_path.parent.parent / 'DATA' / 'UNIVERSE' / 'SPECIAL' / 'SPHERE'
    system_template = SystemTemplateLoader.get_template('sphere_dev', source_path=path)
    points = system_template.dump_points()
    for point in points:
        print(f"'{point}',")


def build_image():
    merge_image.build_image()


def get_frames():
    results = merge_image.get_frames()
    for item in results:
        print(item)


def get_frames_ints():
    results = merge_image.get_frames_ints()
    for item in results:
        print(item)


def test_story():
    jinja = JinjaTemplateManager()
    tpl = 'missions/m01/m01a.ini'

    x = jinja.get_result(tpl, {})
    FileWriter.write('missions/m01a.ini', x)
    print('done')


def generate_script():
    manager = ScriptManager()

    meta = manager.get_actors_meta()

    manager.generate_script()
    # FileWriter.write('mission9.html', mission9.Mission9().get_story_script())
    # FileWriter.write('mission10.html', mission10.Mission10().get_story_script())
    # FileWriter.write('mission11.html', mission11.Mission11().get_story_script())
    # FileWriter.write('mission12.html', mission12.Mission12().get_story_script())
    # FileWriter.write('mission13.html', mission13.Mission13().get_story_script())
    # print(content)


# def parse_voices():
#     lines = []
#     for item in CONTENT.splitlines():
#         if item.startswith('msg'):
#             parts = item.split(' = ')
#             lines.append(parts[1])
#             print(f"'{parts[1]}',")



def test_voices():
    '''how to convert voice from vanilla to RAW
    1. Ensure voice is parsed by audio_pilot.VanillaPilot
    2. Run in debug mode
    3. Watch prop is exist in props.props
    4. Run props.convert_prop('VOICE_NAME')
    '''

    props = VanillaPilot.parse_vanilla_voice_props()


    return


def test_steos():
    # import httpx
    # from settings import STEOS_API_KEY
    #
    # url = f"https://public.api.voice.steos.io/api/v1/steos-voice-controller/available-voices/{STEOS_API_KEY}"
    # response = httpx.get(url)
    #
    # for voice in response.json():
    #     print(voice)
    #
    #
    # return
    # SteosVoice.prepare_temp_path()


    ### DISPATCHER

    core = get_core()

    # the_pilot = dispatcher_en.EngMaleDispatcher(core=core)
    # the_pilot = pilot.PirateThree(core=core)
    # the_pilot = pilot_en.EngLegalOne(core=core)
    #
    # TempPilot.prepare_temp_folders(the_pilot)
    # TempPilot.fill_audio(the_pilot, skip=True)
    #
    # TempPilot.fill_files_for_xml(the_pilot, russian=False)
    # TempPilot.build_voice_xml(the_pilot)
    #

    # return



    ### PILOTS


    #
    # PilotManager().prepare_pilots_audio()
    #
    # return

    # the_pilot = nnvoice_eng.NNVoiceEng(core)
    the_pilot = nnvoice.NNVoice(core)

    TempPilot.prepare_temp_folders(the_pilot)
    TempPilot.fill_audio(the_pilot, skip=True)
    #
    # TempPilot.fill_files_for_xml(the_pilot)
    # TempPilot.build_voice_xml(the_pilot)



    # the_pilot = nnvoice.NNVoice()
    #
    # TempPilot.prepare_temp_folders(the_pilot)
    # TempPilot.fill_audio(the_pilot, skip=True)
    #
    # TempPilot.fill_files_for_xml(the_pilot)
    # TempPilot.build_voice_xml(the_pilot)



    return

    lines = pilot.get_number_lines()

    # for line in lines:
    #     SteosVoice.generate_temp_sound(
    #         actor=line.get_actor(steos_id=pilot.STEOS_ID),
    #         text=line.get_temp_text(),
    #         name=line.get_code(),
    #     )
    #     sleep(0.2)
    #
    # return

    for line in lines:
        line.process_temp()
    



    return


def test_interaction():
    i = input('Wait for you action').strip().lower()
    if i == 's':
        print('saved!')
    elif i == 'x':
        print('ignored')
    else:
        print('unknown action')

    i = input('Next action').strip().lower()


def test_elevenlabs():
    result = elevenlabs.ElevenLabs.get_line('Это Рэйнланд, омега один слеш один. Я направляюсь к станции Потсдам. Скоро буду.')
    import pdb;pdb.set_trace()


class MySupriseField(mineable.DefaultField):
    BOX_SIZE = 1800
    DENSITY_MULTIPLER = 3
    DRIFT_X = 0.8
    DRIFT_Y = 1
    DRIFT_Z = 0.8
    EMPTY_CHANCE = 0
    # ROTATE_X_MIN = -180
    # ROTATE_X_MAX = 180
    # ROTATE_Y_MIN = -180
    # ROTATE_Y_MAX = 180
    # ROTATE_Z_MIN = -180
    # ROTATE_Z_MAX = 180


class MyField(mineable.StaticObjectField):
    ALIAS = 'bh_hazard_field'
    INDEX = 1
    STATIC_ARCHETYPES = [
        'bh_hazard',
    ]
    FIELD_CLASS = MySupriseField
    REWARDS_GROUP_CLASS = mineable.DefaultSupriseRewardsGroup
    ULTRA_REWARD = False


def generate_field():
    core = get_core()
    the_sys = core.universe.universe_root.get_all_system_by_name('bh')

    field = MyField(system=the_sys)
    content = field.get_system_content()
    print(content)


def generate_points():
    points = {
        'kernel2_ast1_in': '-7870, -538, -7906',
        'kernel2_ast1_wall1': '-7215, -167, -7573',
        'kernel2_ast1_wall2': '-6523, 276, -7479',
        'kernel2_ast1_end': '-6494, 115, -6336',
        'kernel2_ast2_in': '-4879, -235, -3877',
        'kernel2_ast2_mid1': '-3504, -246, -3033',
        'kernel2_ast2_end': '-2189, 70, -3062',
        'kernel2_ast3_in': '155, 62, -3307',
        'kernel2_ast3_mid1': '1490, -235, -3543',
        'kernel2_ast3_exit': '2968, -198, -2996',
        'kernel2_ast4_in': '3895, 527, -1377',
        'kernel2_ast4_split': '4903, 699, -683',
        'kernel2_ast4_mid1': '5770, 942, -1275',
        'kernel2_ast4_exit': '6710, 806, -1666',
        'kernel2_ast5_in': '8758, 511, -2579',
        'kernel2_ast5_wall1': '9376, 494, -2650',
        'kernel2_ast5_core': '9838, 446, -3017',
        'kernel2_ast5_wall2': '10265, 275, -3544',
        'kernel2_ast5_exit': '10614, 125, -3856',
    }

    data = []

    for name, pos in points.items():
        data.append(
            f'''[Object]
nickname = {name}
pos = {pos}
rotate = 0, 0, 0
archetype = nav_buoy
'''
        )

    names_list = [f"'{name}'," for name in points.keys()]
    names_combined = SINGLE_DIVIDER.join(names_list)

    targets_list = [
        f"NNObj(self, O.GOTO, target='{name}', reach_range=500),"
        for name in points.keys()
    ]
    targets_combined = SINGLE_DIVIDER.join(targets_list)

    nav_list = [
        f"{{{{ nn_{name}.reach() }}}}"
        for name in points.keys()
    ]
    nav_combined = SINGLE_DIVIDER.join(nav_list)


    data_combined = SINGLE_DIVIDER.join(data)

    print(nav_combined)


def generate_story_voices():
    script_manager = ScriptManager()
    # import pdb;pdb.set_trace()

    indexes = range(1, 13+1)
    # indexes = [11]
    russian = False
    default_actor = None
    skip_errors = False

    for i in indexes:
        msn = script_manager.get_mission_by_index(i)
        voices = msn.get_voices() if russian else msn.get_en_voices()
        for voice in voices:
            audio_folder.AudioFolder.compile_story_voice_to_xml(voice, russian=russian, default_actor=default_actor,
                                                                skip_errors=skip_errors)



def generate_cutscene_voices():
    script_manager = ScriptManager()
    # import pdb;pdb.set_trace()

    indexes = range(1, 14+1)
    indexes = [1]
    alias = 'offer'
    # alias = None
    russian = False
    default_actor = 'Default'

    for i in indexes:
        print(i)
        msn = script_manager.get_mission_by_index(i)
        for cutscene in msn.get_cutscenes():
            if alias is not None and alias != cutscene.ALIAS:
                continue

            print(cutscene.ALIAS)

            audio_folder.AudioFolder.generate_cutscene_sounds(
                cutscene, russian=russian, default_actor=default_actor,
            )


def meta():
    tpl_manager = JinjaTemplateManager()
    script_manager = ScriptManager()
    meta_manager = LipSyncManager(tpl_manager=tpl_manager)

    msn = script_manager.get_mission_by_index(7)

    # meta_manager.edit_cutscene(msn, 'check_artifact')
    meta_manager.edit_sound_from_scene(msn, 'check_artifact', 80)

    print('meta done')


def scene():
    russian = True

    tpl_manager = JinjaTemplateManager()
    script_manager = ScriptManager()

    # mission_index = 99
    # scene_name = 'debug'

    mission_index = 6
    scene_name = 'briefing'



    msn = script_manager.get_mission_by_index(mission_index)
    cutscene = msn.get_cutscene_by_code(scene_name)
    cutscene.get_thorn(tpl_manager, russian).sync_content()
    if decision := cutscene.get_decision_thorn(tpl_manager, russian, skip=True):
        decision.sync_content()
    #
    # if accept := cutscene.get_accept_thorn(tpl_manager, russian, skip=True):
    #     accept.sync_content()

    return

    indexes = [9]
    # indexes = range(9, 14+1)

    for i in indexes:  # range(9, 12+1):
        msn = script_manager.get_mission_by_index(i)
        for cutscene in msn.get_cutscenes():
            print(cutscene.ALIAS)

            cutscene.get_thorn(tpl_manager, russian).sync_content()
            if decision := cutscene.get_decision_thorn(tpl_manager, russian, skip=True):
                decision.sync_content()

            if accept := cutscene.get_accept_thorn(tpl_manager, russian, skip=True):
                accept.sync_content()

    print('scene done')

HELP_LINES = {
#     1: 'Erzog I presume? Tell me why you killed Falan Orbiplanax. Are you the high priest of the Cult of Agba+a?',
#     1: 'Прогружаю отчёт Дом Кавашей. Константы конвертированы в земные. '
#        '«Мы доб+ыли вещество из кор+ы звезды. Предел прочности — 10 миллиардов циклов давления в ядре Кел-Т+ариса. '
#        'Стабильность требует поле в сто миллиардов глоссов — как у пробудившегося магнетара. '
#        'Это не материал — это замороженное пространство-время. '
#        'Мы называем его "Семя Творения"».',
#
#     2: 'Прогружаю отчёт Дом Кавашей. Константы конвертированы в земные. '
#        '«Кварки заперты в нуклонах навечно — если не применить энергию звезды. '
#        'Мы высвободили "цветной заряд". '
#        'Оружие превращает вражескую материю в странную кварковую кашу, локально меняя законы физики».',
#
#     3: 'Прогружаю отчёт Дом Кавашей. Константы конвертированы в земные. '
#        '«Гравитация звезды изгибает свет в кольцо. '
#        'Это природный телескоп в прошлое. Мы научились читать "эхо вероятностей" — свет событий, '
#        'которые могли бы случиться, но не случились. Это не пророчество. Это картография упущенных реальностей».',

    4: 'Прогружаю отчёт Дом Кавашей. Константы конвертированы в земные. '
       '«99 процентов энергии коллапса уносят нейтрино — частицы-призраки, проходящие сквозь материю. '
       'Мы созд+али коммуникационную сеть на нейтринном сопряжении: сигнал приходит мгновенно в любую точку все-ленной. '
       'Теперь мы передаём через неё не только данные, но и энергию. Щиты бесполезны перед нейтринным лучом».',
    #
    # 5: 'Прогружаю отчёт Дом Кавашей. Константы конвертированы в земные. '
    #    '«Нейтронная звезда — не труп. Это компьютер, считающий фундаментальные константы. '
    #    'Мы объединили всё: ядерную пасту как корпус, странную материю как процессор, нейтрино как шину. '
    #    'Омега-Адаптер нарушает закон сохранения массы/энергии. Мы покидаем этот цикл реальности. '
    #    'Оставляем ключ тому, кто поймёт: важнее материи — её потенциал».',
}





class KingHigh(actors.King):
    STEOS_ID = 218
    STEOS_PITCH = 3
    STEOS_SPEED = 1.7


def sound_direct():
    # items = HELP_LINES.items()
    #
    russian = True
    source = infocard.INFO_2_RU
    actor = actors.Neuralnet

    #
    # russian = False
    # source = infocard.INFO_2_EN
    # actor = actors.Neuralnet


    data_root = data_folder.DataFolder()
    lang_code = 'ru' if russian else 'en'
    output_folder = FileWriter.get_subfolder(f'help_{lang_code}')

    for key, line in source.items():
        # file_name = f"{index:03d}.mp3"
        file_name = output_path(f"{key}.wav").name
        # line = line.replace(',,', ',')

        source_target = output_folder / file_name
        if not source_target.exists():
            audio_folder.AudioFolder.generate_simple_sound(source_target, actor, line, russian=russian)

            if russian:
                data_root.move_ru_gen_audio(source_target, file_name)
            else:
                data_root.move_en_gen_audio(source_target, file_name)

            print(file_name)

    # text = 'Проклятие!'
    # index = 2004
    # actor = actors.Neuralnet
    # audio_folder.AudioFolder.generate_simple_sound(output_folder / f"{index}.mp3", actor, text)


def mass_decode():
    utf_xml.UTF_XML.mass_decode_utf()


def mass_upgrade1():
    subfolder_filename = 'lod0-112.vms.xml'
    old_outside_material = 'om15_xxlarge'
    old_inside_material = 'om15_inside'
    old_wall_material = 'mat_o15_a'

    original_asteroid_name = 'om15'
    new_asteroid_name = 'tau37'

    new_outside_material = f'{new_asteroid_name}_xxlarge'
    new_inside_material = f'{new_asteroid_name}_inside'
    new_wall_material = f'{new_asteroid_name}_wall'

    old_mat1 = crc32_hex_from_str(old_outside_material)
    old_mat2 = crc32_hex_from_str(old_inside_material)
    old_mat3 = crc32_hex_from_str(old_wall_material)

    new_mat1 = crc32_hex_from_str(new_outside_material)
    new_mat2 = crc32_hex_from_str(new_inside_material)
    new_mat3 = crc32_hex_from_str(new_wall_material)

    subfile_changed_strings = [
        [old_mat1, new_mat1],
        [old_mat2, new_mat2],
        [old_mat3, new_mat3],
        [f'0x0{old_mat1[2:].upper()}', new_mat1],
        [f'0x0{old_mat2[2:].upper()}', new_mat2],
        [f'0x0{old_mat3[2:].upper()}', new_mat3],
        [f'0x{old_mat1[2:].upper()}', new_mat1],
        [f'0x{old_mat2[2:].upper()}', new_mat2],
        [f'0x{old_mat3[2:].upper()}', new_mat3],
    ]

    # print(subfile_changed_strings)
    # x = subfile_changed_strings
    # import pdb;pdb.set_trace()


    main_file_upgrades = [
        [
            f'UTFXML filename="{original_asteroid_name}',
            f'UTFXML filename="{new_asteroid_name}'
        ],
        [
            '.lod0-112.vms include="',
            f'_{new_asteroid_name}_edition.lod0-112.vms include="'
        ],
        [
            '.lod0-112.vms,',
            f'_{new_asteroid_name}_edition.lod0-112.vms,'
        ],

    ]

    sur_filename_upgrades = [
        [
            original_asteroid_name,
            new_asteroid_name
        ]
    ]

    utf_xml.XML_UTF.mass_encode_updated_xml(
        subfolder_filename,
        subfile_changed_strings,
        main_file_upgrades,
        sur_filename_upgrades,
    )


def mass_upgrade_rock():
    subfolder_filename = 'lod0-212.vms.xml'

    old_material1 = crc32_hex_from_str('detailmap_planet_frag')
    old_material2 = crc32_hex_from_str('detailmap_ast_rock02')

    original_asteroid_name = 'rock'
    new_asteroid_name = 'li_cal'

    new_material1 = crc32_hex_from_str(f'detailmap_{new_asteroid_name}_side')

    subfile_changed_strings = [
        [f'0x{old_material1[2:].upper()}', new_material1],
        [f'0x{old_material2[2:].upper()}', new_material1],
        [f'0x0{old_material1[2:].upper()}', new_material1],
        [f'0x0{old_material2[2:].upper()}', new_material1],
    ]

    vmeshs = ['lod0-112', 'lod0-212', 'lod1-112', 'lod1-212']

    main_file_upgrades = [
        [
            f'UTFXML filename="{original_asteroid_name}',
            f'UTFXML filename="{new_asteroid_name}'
        ],
        [
            '.3db',
            f'_{new_asteroid_name}.3db'
        ]
    ]

    for vmesh in vmeshs:
        main_file_upgrades.extend([
            [
                f'.{vmesh}.vms include="',
                f'_{new_asteroid_name}_edition.{vmesh}.vms include="'
            ],
            [
                f'.{vmesh}.vms,',
                f'_{new_asteroid_name}_edition.{vmesh}.vms,'
            ],
        ])
        subfile_changed_strings.append(
            [
                f'.{vmesh}.vms,',
                f'_{new_asteroid_name}_edition.{vmesh}.vms,'
            ]
        )

    sur_filename_upgrades = [
        [
            original_asteroid_name,
            new_asteroid_name
        ]
    ]

    utf_xml.XML_UTF.mass_encode_updated_xml(
        subfolder_filename,
        subfile_changed_strings,
        main_file_upgrades,
        sur_filename_upgrades,
    )


def mass_upgrade():

    start = None
    max = 20

    ids_map = [
        11,
        12,
        13,

        21,
        22,
        23,

        31,
        32,
        33,

        41,
        42,
        43,

        51,
        52,
        53,

        # 15,
        # 16,
        # 17,
        #
        # 25,
        # 26,
        # 27,
        #
        # 35,
        # 36,
        # 37,
        #
        # 45,
        # 46,
        # 47,
        #
        # 55,
        # 56,
        # 57,
    ]

    i = start

    for item in ids_map:
        new_i = item

        root1 = 'empmissile'

        main_file_upgrades = [
            [
                f'{root1}{i:02d}' if i else root1,
                f'{root1}{new_i:02d}'
            ],
        ]

        utf_xml.XML_UTF.mass_encode_updated_xml(
            '',
            [],
            main_file_upgrades,
            [],
        )

        i = new_i


def dump_bases():
    core = get_core()

    for base in core.universe.bases_list:
        print(f'#{base.get_ru_name().get_ru()}\n{base.get_name()} = MS(RU.{base.get_name()}, EN.{base.get_name()})\n')
    #
    # for base in core.universe.bases_list:
    #     print(f'# {base.get_ru_name().get_ru()}\n{base.get_name()} = ""\n')




def dbg():
    point = [-132, 0, 65]
    rotated = math.relocate_point(point, 180)
    print(rotated)




# Вывод: Hex: 0xff34a21f



ACTIONS = {
    'generate_hacker_panels': generate_hacker_panels,
    'compile_audio': compile_audio,
    'test_hacker_colors': test_hacker_colors,
    'draw_base': draw_base,
    'draw_base_for_hardpoints': draw_base_for_hardpoints,
    'build_image': build_image,
    'get_frames': get_frames,
    'get_frames_ints': get_frames_ints,
    'test_story': test_story,
    'generate_script': generate_script,
    'test_voices': test_voices,
    'test_steos': test_steos,
    'test_interaction': test_interaction,
    'test_elevenlabs': test_elevenlabs,
    'dump_system': dump_system,
    'dump_story_system': dump_story_system,
    'compile_pilots_ini': compile_pilots_ini,
    'compile_pilots_audio': compile_pilots_audio,
    'generate_pilot_story': generate_pilot_story,
    'generate_story_voices': generate_story_voices,
    'generate_cutscene_voices': generate_cutscene_voices,
    'generate_field': generate_field,
    'generate_points': generate_points,
    'meta': meta,
    'scene': scene,
    'sound_direct': sound_direct,
    'mass_decode': mass_decode,
    'mass_upgrade': mass_upgrade,
    'dump_bases': dump_bases,
    'dbg': dbg,
}


def single(action):
    action_function = ACTIONS.get(action, None)
    if action_function is None:
        raise Exception(f'Unknown action {action}')

    action_function()

try:
    action = sys.argv[1]
except IndexError:
    raise Exception('Action argument is required')

single(action)
