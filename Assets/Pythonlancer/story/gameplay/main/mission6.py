import random

from universe import sirius as S
from universe.systems import li_mnh, sphere, co_cad
from story.gameplay import ingame_mission
from story.math import euler_to_quat
from story import actors
from text.dividers import SINGLE_DIVIDER, DIVIDER

from story.gameplay import names as N
from story.gameplay import objectives as O
from story.gameplay.tools import (
    Point, Obj, Conn, NNObj, Ship, Solar, Capital, SaveState, DockableBattleshipSolar, StaticJumpgate,
    MultiText, MultiLine, TextDialog, Direct, Trigger, DRY_RUN, DIALOG_YES_NO
)
from story.gameplay.ingame_thorn import IngameThorn, GENERIC_TWO_POINT, GENERIC_MOUNTED_ROTATABLE

from world.npc import NPC, EqMap
from world import ship
from universe import faction

from text.strings import MultiString as MS

NPCSHIPS = '''

[NPCShipArch]
nickname = cloak_checker_shiparch
loadout = cloak_checker_loadout
level = d20
ship_archetype = cloak_checker
pilot = transport_easy
state_graph = TRANSPORT
npc_class = lawful

[NPCShipArch]
nickname = ms6_rh_gunship
loadout = ms6_gunship
level = d25
ship_archetype = rh_gunboat
pilot = cruiser_anticruiser
state_graph = CRUISER
npc_class = lawful, CRUISER, d22

[NPCShipArch]
nickname = ms6_rh_cruiser
loadout = rh_grp_cruiser
level = d25
ship_archetype = rh_cruiser
pilot = cruiser_default
state_graph = CRUISER
npc_class = lawful, CRUISER, d22

[NPCShipArch]
nickname = ms6_or_elite_ship
loadout = ms6_cloak_co_elite2
level = d20
ship_archetype = or_elite
pilot = mod_fighter_version_a
state_graph = FIGHTER
npc_class = unlawful, class_fighter,  d20

[NPCShipArch]
nickname = ms6_osiris
loadout = li_battleship_02_cloak
level = d20
ship_archetype = or_osiris
pilot = li_battleship_02
state_graph = CRUISER
npc_class = lawful, CRUISER

[NPCShipArch]
nickname = ms6_no_fighter
loadout = ms6_no_fighter
level = d10
ship_archetype = no_fighter
pilot = mod_fighter_universe
state_graph = FIGHTER
npc_class = lawful, fighter_ace

'''


class Misson06(ingame_mission.IngameMission):
    JINJA_TEMPLATE = 'missions/m06/m06.ini'
    FOLDER = 'M06'
    FILE = 'm06'
    START_SAVE_ID = 32600
    START_SAVE_RU_NAME = MS('Нью-Йорк, Планета Питтсбург', 'New York, Planet Pittsburgh')
    STATIC_NPCSHIPS = NPCSHIPS
    SCRIPT_INDEX = 6
    DIRECT_SYSTEMS = [S.li_mnh, S.sphere, S.co_cad]
    RTC = ['vendor_msn']
    INIT_OFFER = MultiLine(
        [
            'ЗАДАЧА:',
            'Приостановить рейнландские исследования на режимном объекте.',
            '',
            'СЛОЖНОСТЬ:',
            'Рискованная.',
            '',
            'НАГРАДА:',
            '250 000 кредитов.',
        ],
        [
            'OBJECTIVE:',
            'Stop Rheinland research at a sensitive site.',
            '',
            'DIFFICULTY:',
            'Risky.',
            '',
            'REWARD:',
            '250 000 credits.',
        ]
    ).get_content()

    def get_save_states(self):
        return [
            SaveState(self, 'patrols', MS('Подлёт к Сфере', 'Near The Sphere')),
            SaveState(self, 'first_tunnel', MS('Сфера. После первого шлюза', 'The Sphere. After first airlock')),
            SaveState(self, 'nomad_zone', MS('Сфера. Зона с Номадами', 'The Sphere. Nomad Zone')),
            SaveState(self, 'the_core', MS('Ядро Сферы', "The Sphere's core")),
            SaveState(self, 'lab', MS('Лаборатория', 'Laboratory')),
        ]

    def get_dialogs(self):
        return [
            TextDialog(
                self, 'mount', MS('Установка устройства невидимости', 'Installing the cloaking device'),
                ru_content=MultiText([
                    'Хетчер выдала вам устройство невидимости. Вы должны установить его в зону установки спецоборудования.',

                    'Невозможно взлететь без установленного устройства невидимости.',
                ],
                [
                    'Hatcher has given you a cloaking device. Install it in a special equipment slot on your ship.',

                    'You cannot launch until the cloaking device is installed.',
                ]

                ),
            ),
            TextDialog(
                self, 'stealth', MS('Устройство невидимости', 'Cloaking device'),
                ru_content=MultiText([
                    'Устройство невидимости активировано. Вы ни в коем случае не должны его выключать до определенного момента, '
                    'иначе миссия будет проиграна.',
                ],
                [
                    'Your cloaking device is active. Keep it on until you are told to switch it off. Disabling it too soon '
                    'will cause the mission to fail.',
                ]),
            ),
            TextDialog(
                self, 'patrols', MS('Патрули', 'Patrols'),
                ru_content=MultiText([
                    '<RDL><PUSH/>'
                    
                    '<TEXT>'
                    'Вы входите в зону патрулей, которые могут вас обнаружить. Внимательно следите за передвижением вражеских грузовиков. '
                    'Это единственные корабли, которые могут вас обнаружить. В случае приближения грузовика будет активирована сигнальная система.'
                    '</TEXT><PARA/><PARA/>'
                    
                    '<TEXT>'
                    'Ваш радар поможет вам определить местоположение вражеских грузовиков. Дальность вашего радара будет увеличена. Используйте его, чтобы построить свой маршрут движения.'
                    '</TEXT><PARA/><PARA/>'
                    
                    '<JUST loc="center"/>'
                    '<IMAGE src="infocards/stealth01.jpg" width="70&#37;"/><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    
                    '<TEXT>'
                    'Используйте разные проекции радара, чтобы удобней видеть движения патрулей.'
                    '</TEXT><PARA/><PARA/>'
                    
                    '<JUST loc="center"/>'
                    '<IMAGE src="infocards/stealth02.jpg" width="70&#37;"/><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    
                    '<TEXT>'
                    'Доклад аналитиков про зону с патрулями:'
                    '</TEXT><PARA/><PARA/>'
                    
                    '<TEXT>'
                    'По периметру базы размещены телескопы. Находясь в подпространстве вы все еще можете наносить физические повреждения. Если ударить телескоп, можно '
                    'отвлечь вражеский патруль и тем самым спокойно влететь в Сферу.'
                    '</TEXT><PARA/><PARA/>'
                    
                    '<TEXT>'
                    'Загрузить стратегию в нейросеть?'
                    '</TEXT><PARA/><PARA/>'
                    
                    '<JUST loc="left"/>'
                    '<POP/></RDL>'

                ],[
                    '<RDL><PUSH/>'
                    '<TEXT>You are entering a patrol zone. Watch the enemy freighters closely. They are the only ships that can '
                    'detect you. A warning will sound if one gets too close.</TEXT><PARA/><PARA/>'
                    '<TEXT>Your radar range has been extended. Track the freighters on radar and plan a route around them.</TEXT><PARA/><PARA/>'
                    '<JUST loc="center"/>'
                    '<IMAGE src="infocards/stealth01.jpg" width="70&#37;"/><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    '<TEXT>Switch between radar views to see which way the patrols are moving.</TEXT><PARA/><PARA/>'
                    '<JUST loc="center"/>'
                    '<IMAGE src="infocards/stealth02.jpg" width="70&#37;"/><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    '<TEXT>Intelligence report on the patrol zone</TEXT><PARA/><PARA/>'
                    '<TEXT>Telescopes line the perimeter of the base. Even in subspace, you can still damage objects by ramming '
                    'them. Ram a telescope to draw the patrol away, then slip into the Sphere.</TEXT><PARA/><PARA/>'
                    '<TEXT>Load this strategy into your Neural Net?</TEXT><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    '<POP/></RDL>',
                ]),
                dialog_type=DIALOG_YES_NO,
            ),
            TextDialog(
                self, 'nomad_zone', MS('Зона с номадами', 'Nomad Zone'),
                ru_content=MultiText([
                    'Вам потребуется выключить невидимость, чтобы вступить в схватку. Откройте панель спецоборудования и нажмите на иконку невидимости. Это отключит устройство невидимости.',

                    'Доклад аналитиков про зону с кочевниками:',

                    'Снизу есть отверстие к энергетической комнате. Если сломать генератор, то произойдёт экстренный '
                    'выброс энергии, который сможет уничтожить или хотя бы повредить номадское зерно. Важно: эта энергия может '
                    'повредить в том числе и ваш корабль, вы должны покинуть энергетическую комнату и уклониться от '
                    'энергетического луча.',

                    'Загрузить стратегию в нейросеть?'
                ],[
                    'To engage the enemy, drop your cloak. Open the Special equipment panel and click the cloaking device '
                    'icon.',

                    'Intelligence report on the Nomad zone',

                    'An opening at the bottom leads to the generator room. Destroying the generator will release a burst of '
                    'energy that can damage or even destroy the Nomad Kernel. The beam can also hit your ship. Leave the '
                    'room immediately and steer clear of the beam.',

                    'Load this strategy into your Neural Net?',
                ]),
                dialog_type=DIALOG_YES_NO,
            ),
            TextDialog(
                self, 'the_core', MS('Ядро Сферы', "The Sphere's core"),
                ru_content=MultiText([
                    'Вы приближаетесь к ядру. Данных о количестве рейнландских учёных в ядре нет. '
                    'Вы в любом случае не должны дать никому покинуть ядро, иначе миссия будет проиграна.',

                    'Если вы не справляетесь с миссией, сложность можно переключить на лёгкую через лончер. Тогда цели будут медленнее покидать Сферу, когда вас обнаружат.',

                    'Доклад аналитиков про ядро Сферы:',

                    'В районе ядра расположены небольшие лаборатории, на которых может укрыться Роттерман. Рекомендуется '
                    'заранее взломать и заблокировать их двери. Сенсоры кораблей учёных достаточно слабые, поэтому '
                    'вы можете лететь в стороне от них и оставаться незамеченным. На ближнем аванпосте есть датчики слежения, '
                    'поэтому взломайте его последним: иначе вас сразу обнаружат. После этого немедленно атакуйте '
                    'Роттермана.',

                    'Загрузить стратегию в нейросеть?',
                ],[
                    'You are approaching the core. We do not know how many Rheinland scientists are inside. If anyone '
                    'escapes, the mission will fail.',

                    'If you need more time, set the difficulty to Easy in the launcher. Once you are detected, your targets '
                    'will take longer to leave the Sphere.',

                    'Intelligence report on the core of the Sphere',

                    'Rotterman may take shelter in the small labs around the core. Hack their door controls first to lock '
                    "him out. The scientists' ships have weak sensors, so keep your distance to avoid detection. Hack the "
                    'nearest outpost last. Its tracking sensors will give you away immediately. Then attack Rotterman at '
                    'once.',

                    'Load this strategy into your Neural Net?',
                ]),
                dialog_type=DIALOG_YES_NO,
            ),
            TextDialog(
                self, 'hacking', MS('Взлом', 'Hacking'),
                ru_content=MultiText([
                    '<RDL><PUSH/>'
                    '<TEXT>Чтобы начать взлом вы должны подлететь прямо к взламываемой панели и выбрать кнопку "взломать" в вашем спецоборудовании.</TEXT><PARA/><PARA/>'
                    '<JUST loc="center"/>'
                    '<IMAGE src="infocards/hack01.jpg" width="70&#37;"/><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    '<TEXT>Откроется панель взлома. Нажимайте на кнопки и ищите нужный цвет. Ближний цвет будет назван "максимальным", другие цвета говорят дальность до искомого цвета. '
                    'Используйте полузнок, чтобы определить ближайшие цвета. Выберите режим показа символов в случае, если хотите упростить задачу или у вас проблемы с восприятием цветов.</TEXT><PARA/><PARA/>'
                    '<JUST loc="center"/>'
                    '<IMAGE src="infocards/hack02.jpg" width="70&#37;"/><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    '<TEXT>В случае ошибки панель взлома перезапустится. В случае успеха ключ попадёт в ваш трюм автоматически.</TEXT><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    '<POP/></RDL>'

                ],[
                    '<RDL><PUSH/>'
                    '<TEXT>Approach the panel from the front. Stop within 100 m, point your ship at the panel and select "Hack" '
                    'under Special equipment.</TEXT><PARA/><PARA/>'
                    '<JUST loc="center"/>'
                    '<IMAGE src="infocards/hack01.jpg" width="70&#37;"/><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    '<TEXT>Click a tile and listen for "Maximum". That is the color you need. Other signals tell you how close '
                    'the color is. The longer the bar under a tile, the closer the match. Use the arrows to scroll through '
                    'the colors. Turn on symbols to tell similar colors apart by shape and number.</TEXT><PARA/><PARA/>'
                    '<JUST loc="center"/>'
                    '<IMAGE src="infocards/hack02.jpg" width="70&#37;"/><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    '<TEXT>Click all four tiles of the matching color. Five mistakes reset the panel and change the code. The '
                    'panel closes automatically when the hack is complete.</TEXT><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    '<POP/></RDL>',
                ]),
            ),
            TextDialog(
                self, 'torpedo', MS('Торпеды', 'Torpedoes'),
                ru_content=MultiText([

                    '<RDL><PUSH/>'
                    
                    '<TEXT>'
                    'Вражеские корабли атакуют Миссури тяжёлыми торпедами.'
                    'Вы должны уничтожить эти торпеды своими пушками. Можно также использовать любые ракеты, '
                    'в том числе сбивающие круиз. Торпеды могут сдетонировать о них.'
                    '</TEXT><PARA/><PARA/>'
                    
                    '<TEXT>'
                    'Используйте свой радар, чтобы детектировать торпеды. Они также будут считаться важными целями и выделяться автоматически по кнопке R.'
                    '</TEXT><PARA/><PARA/>'
                    
                    
                    '<JUST loc="center"/>'
                
                    '<IMAGE src="infocards/torp01.jpg" width="70&#37;"/><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    '<POP/></RDL>'

                ],[
                    '<RDL><PUSH/>'
                    '<TEXT>Enemy ships are firing heavy torpedoes at the Missouri. Shoot them down with your guns or intercept '
                    'them with missiles. Even cruise disruptors can detonate a torpedo on impact.</TEXT><PARA/><PARA/>'
                    '<TEXT>Track incoming torpedoes on radar. They count as priority targets, so press R to target them '
                    'automatically.</TEXT><PARA/><PARA/>'
                    '<JUST loc="center"/>'
                    '<IMAGE src="infocards/torp01.jpg" width="70&#37;"/><PARA/><PARA/>'
                    '<JUST loc="left"/>'
                    '<POP/></RDL>',
                ]),
            ),
        ]

    def get_real_objects(self):
        return {
            'vendor_planet': Obj(self, li_mnh.ManhMiningDockring),
        }

    def get_nn_objectives(self):
        return [
            NNObj(self, MS('Встретьтесь с Хетчер в баре планеты Питтсбург', 'Meet Hatcher in the bar on Pittsburgh'), name='00_meet_vendor', target='vendor_planet'),
            NNObj(self, O.LAUNCH, name='00_launch_to_space'),
            NNObj(self, MS('Направляйтесь к Миссури', 'Go to Missouri'), name='01_goto_dread', target='dread_mnh1', towards=True),
            NNObj(self, MS('Подберите указанное устройство', 'Pick up the cloaking device'), name='02_pick_up_cloaking_device'),
            NNObj(self, MS('Установите устройство невидимости и взлетите', 'Install the cloaking device and launch'), name='03_mount_cloaking_device_and_launch'),
            NNObj(self, O.GOTO, name='04_road_to_station', target='04_road_to_station', nag=False),
            NNObj(self, O.GOTO, name='04_road_to_station02', target='04_road_to_station02', nag=False),

            NNObj(self, O.GOTO, name='T_goto_telescope01',
                  target='telescope01', nag=False),
            NNObj(self, MS('Совершите физический удар по телескопу, не выходя из невидимости', 'Ram the telescope without deactivating the cloak'),
                  name='T_hit_telescope01',
                  target='telescope01', nag=False),
            NNObj(self, O.GOTO, name='T_go_to_upper_wp01', target='t_go_to_upper_wp01', nag=False),
            NNObj(self, O.GOTO, name='T_go_to_tunnel_wp01', target='t_go_to_tunnel_wp01', nag=False),

            NNObj(self, MS('Доберитесь до рейнландской станции', 'Reach rheinland station'),
                  name='05_around_station', target='05_around_station', nag=False),
            NNObj(self, MS('Проникните внутрь Сферы', 'Enter into The Sphere'), name='06_enter_the_sphere', target='06_enter_the_sphere', nag=False),

            NNObj(self, MS('Доберитесь до шлюза', 'Reach airlock'), name='07_goto_first_tunnel_enter_point', target='07_goto_first_tunnel_enter_point', nag=False),

            NNObj(self, MS('Пролетите через шлюз', 'Fly through airlock'), name='07_meet_alaric_after_first_tunnel', target='07_meet_alaric_after_first_tunnel', nag=False),

            NNObj(self, MS('Направляйтесь к следующему шлюзу', 'Go to next airlock'), name='08_goto_second_tunnel', target='08_goto_second_tunnel', nag=False),

            NNObj(self, O.GOTO, name='08_goto_second_tunnel_wp01', target='08_goto_second_tunnel_wp01', nag=False),
            NNObj(self, O.GOTO, name='08_goto_second_tunnel_wp02', target='08_goto_second_tunnel_wp02', nag=False),
            NNObj(self, O.GOTO, name='08_goto_second_tunnel_wp03', target='08_goto_second_tunnel_wp03', nag=False),
            NNObj(self, O.GOTO, name='08_goto_second_tunnel_wp04', target='08_goto_second_tunnel_wp04', nag=False),
            NNObj(self, O.GOTO, name='08_goto_second_tunnel_wp05', target='08_goto_second_tunnel_wp05', nag=False),

            NNObj(self, MS('Пролетите через второй шлюз', 'Fly through second airlock'), name='09_enter_the_second_tunnel', target='09_enter_the_second_tunnel', nag=False),
            NNObj(self, MS('Направляйтесь к шлюзу', 'Go to airlock'), name='09_enter_the_second_tunnel_wp01', target='09_enter_the_second_tunnel_wp01', nag=False),
            NNObj(self, MS('Пролетите через шлюз', 'Fly through airlock'), name='09_enter_the_second_tunnel_wp02', target='09_enter_the_second_tunnel_wp02', nag=False),

            NNObj(self, MS('Направляйтесь к следующему шлюзу', 'Go to next airlock'), name='10_goto_third_tunnel', target='10_goto_third_tunnel', nag=False),
            NNObj(self, O.GOTO, name='10_goto_third_tunnel_wp01', target='10_goto_third_tunnel_wp01', nag=False),
            NNObj(self, O.GOTO, name='10_goto_third_tunnel_wp02', target='10_goto_third_tunnel_wp02', nag=False),
            NNObj(self, O.GOTO, name='10_goto_third_tunnel_wp03', target='10_goto_third_tunnel_wp03', nag=False),
            NNObj(self, O.GOTO, name='10_goto_third_tunnel_wp04', target='10_goto_third_tunnel_wp04', nag=False),

            NNObj(self, O.GOTO, name='NZ_goto_bottom_side', target='nz_goto_bottom_side', nag=False),
            NNObj(self, O.GOTO, name='NZ_goto_bottom_box', target='nz_goto_bottom_box', nag=False),
            NNObj(self, MS('Уничтожьте указанный объект', 'Destroy marked object'), name='NZ_destroy_kernel_deactivator',
                  target='sphere_kernel_deactivator', nag=False),
            NNObj(self, MS('Срочно вылетите из текущей локации', 'Leave this area!'), name='NZ_leave_from_bottom_box', target='nz_leave_from_bottom_box', nag=False),
            NNObj(self, MS('Выйдите из зоны поражения лазера', 'Leave laser damage zone!'), name='NZ_go_away_from_lazerburn', target='nz_go_away_from_lazerburn', nag=False),

            NNObj(self, MS('Уничтожьте номадское зерно', 'Destroy nomad kernel'), name='11_destroy_nomad_core',
                  target='sphere_kernel', nag=False),
            NNObj(self, MS('Уничтожьте номадские истребители', "Destroy nomad fighters"), name='12_destroy_nomad_fighters', nag=False),

            NNObj(self, MS('Проникните в ядро Сферы', 'Enter the core'), name='13_goto_sphere_core', target='13_goto_sphere_core', nag=False),

            NNObj(self, MS('Направляйтесь к шлюзу', 'Go to airlock'), name='13_goto_nomad_area_exit', target='13_goto_nomad_area_exit', nag=False),
            NNObj(self, MS('Пролетите через шлюз', 'Fly through airlock'), name='13_enter_the_last_tunnel', target='13_enter_the_last_tunnel', nag=False),
            NNObj(self, MS('Направляйтесь к ядру Сферы', "Go to the Sphere's core"), name='13_fly_to_core', target='13_fly_to_core', nag=False),
            NNObj(self, MS('Направляйтесь к шлюзу', 'Go to airlock'), name='13_goto_the_core_last_tunnel', target='13_goto_the_core_last_tunnel', nag=False),
            NNObj(self, MS('Проникните в ядро Сферы', "Ehter the core"), name='13_enter_the_core', target='13_enter_the_core', nag=False),

            NNObj(self, O.GOTO, name='13_second_way_wp01', target='13_second_way_wp01', nag=False),

            NNObj(self, O.GOTO, name='TC_alt_way_wp01', target='tc_alt_way_wp01', nag=False),
            NNObj(self, O.GOTO, name='TC_alt_way_wp02', target='tc_alt_way_wp02', nag=False),
            NNObj(self, O.GOTO, name='TC_alt_way_wp03', target='tc_alt_way_wp03', nag=False),
            NNObj(self, MS('Взломайте двери базы', 'Hack the door controls'), name='TC_alt_way_destroy_scienthome_control_panel',
                  target='tc_alt_way_destroy_scienthome_control_panel', nag=False),

            NNObj(self, O.GOTO, name='TC_alt_way_wp04', target='tc_alt_way_wp04', nag=False),
            NNObj(self, O.GOTO, name='TC_alt_way_wp05', target='tc_alt_way_wp05', nag=False),
            NNObj(self, O.GOTO, name='TC_alt_way_wp06', target='tc_alt_way_wp06', nag=False),
            NNObj(self, MS('Взломайте двери базы', 'Hack the door controls'), name='TC_alt_way_destroy_outpost_control_panel',
                  target='tc_alt_way_destroy_outpost_control_panel', nag=False),
            NNObj(self, O.GOTO, name='TC_alt_way_wp07', target='tc_alt_way_wp07', nag=False),
            NNObj(self, O.GOTO, name='TC_alt_way_wp08', target='tc_alt_way_wp08', nag=False),

            NNObj(self, MS('Направляйтесь к Роттерману', 'Go to Reithreman'), name='13_goto_reitherman', target='13_goto_reitherman', nag=False),
            NNObj(self, MS('Убейте Роттермана', 'Kill Reitherman'), name='14_kill_reitherman'),
            NNObj(self, MS('Поймайте и убейте ассистента', 'Catch and kill Assistant'), name='15_catch_and_kill_assistant'),
            NNObj(self, MS('Направляйтесь к шлюзу', 'Go to airlock'), name='16_back_to_second_tunnel', target='16_back_to_second_tunnel', nag=False),

            NNObj(self, O.GOTO, name='16_enter_backroad_tunnel', target='16_enter_backroad_tunnel', nag=False),
            NNObj(self, O.GOTO, name='16_leave_the_core_by_backroad_tunnel', target='16_leave_the_core_by_backroad_tunnel', nag=False),
            NNObj(self, O.GOTO, name='16_leave_the_core_by_huge_tunnel', target='16_leave_the_core_by_huge_tunnel', nag=False),
            NNObj(self, O.GOTO, name='16_goto_last_tunnel_wp01', target='16_goto_last_tunnel_wp01', nag=False),
            NNObj(self, MS('Направляйтесь к шлюзу', 'Go to airlock'), name='16_goto_last_tunnel_exit', target='16_goto_last_tunnel_exit', nag=False),
            NNObj(self, MS('Пролетите через шлюз', 'Fly through airlock'), name='16_exit_last_tunel', target='16_exit_last_tunel', nag=False),

            NNObj(self, MS('Направляйтесь к лаборатории', 'Go to laboratory'), name='17_goto_lab', target='sphere_laboratory01'),
            NNObj(self, MS('Уничтожьте генераторы щита лаборатории', "Destroy laboratory shield generators"), name='18_destroy_lab_shield'),
            NNObj(self, MS('Совершите стыковку с лабораторией', 'Dock with laboratory'), name='19_dock_on_lab', target='sphere_laboratory01'),
            NNObj(self, MS('Покиньте Сферу', 'Leave The Sphere'), name='20_back_to_first_tunnel', target='20_back_to_first_tunnel'),

            NNObj(self, O.GOTO, name='20_back_to_exit_wp01', target='20_back_to_exit_wp01'),
            NNObj(self, MS('Направляйтесь к шлюзу', 'Go to airlock'), name='20_back_to_exit_wp02', target='20_back_to_exit_wp02'),
            NNObj(self, MS('Пролетите через шлюз', 'Fly through airlock'), name='20_back_to_exit_airlock01', target='20_back_to_exit_airlock01'),
            NNObj(self, O.GOTO, name='20_back_to_exit_wp03', target='20_back_to_exit_wp03'),

            NNObj(self, MS('Сядьте на Миссури', "Dock with Missouri"), name='21_dock_on_dread',
                  target='dread_escape'),
            NNObj(self, MS('Направляйтесь к месту сражения', 'Fly to the battle zone'), name='22_destroy_torpedoes_look_at',
                  target='22_destroy_torpedoes_look_at'),
            NNObj(self, MS('Уничтожьте торпеды', 'Destroy the incoming torpedoes'), name='22_destroy_torpedoes'),
            NNObj(self, MS('Направляйтесь к гипердыре в Большой Омикрон', 'Go to jumphole to Omicron Major'), name='23_goto_omicron_major_jumphole',
                  target='sphere_to_omicron1B', towards=True),
            NNObj(self, MS('Используйте гипердыру в Большой Омикрон', 'Use jumphole to Omicron Major'), name='24_jump_to_omicron_major',
                  target='sphere_to_omicron1B'),
            NNObj(self, MS('Направляйтесь к фрипорту Тринидат', 'Go to freeport Trinidad'), name='25_goto_tobago_base',
                  target='co_cad_03', towards=True),
            NNObj(self, MS('Сядьте на фрипорт Тринидат', 'Dock with freeport Trinidad'), name='26_dock_on_tobago_base',
                  target='co_cad_03'),
        ]

    def get_static_points(self):
        defined_points = []

        missouri_name = MS('Линкор Миссури', 'Battleship Missouri')

        defined_points.extend([
            DockableBattleshipSolar(
                self, S.li_mnh, 'dread_mnh1', faction='li_grp',
                archetype='l_dreadnought', loadout='li_dreadnought_03',
                ru_name=missouri_name, base='sphere_01_base',
                labels=['friend', 'asf', 'dread']
            ),
            DockableBattleshipSolar(
                self, S.sphere, 'dread_init', faction='li_grp',
                archetype='l_dreadnought', loadout='li_dreadnought_03',
                ru_name=missouri_name, base='sphere_01_base',
                labels=['friend', 'asf', 'dread']
            ),
            DockableBattleshipSolar(
                self, S.sphere, 'dread_escape', faction='li_grp',
                archetype='l_dreadnought', loadout='li_dreadnought_03',
                ru_name=missouri_name, base='sphere_01_base',
                labels=['friend', 'asf', 'dread']
            ),
            DockableBattleshipSolar(
                self, S.sphere, 'dread_defend1', faction='li_grp',
                archetype='l_dreadnought_destroyable', loadout='li_dreadnought_03',
                ru_name=missouri_name, base='sphere_02_base',
                labels=['friend', 'asf', 'dread']
            ),
            Solar(self, S.sphere, 'sphere_laboratory01', faction='li_grp', ru_name=MS('Лаборатория', 'Laboratory'),),
            StaticJumpgate(self, S.sphere, 'sphere_to_omicron1B', ru_name=MS('Гипердыра в Большой Омикрон', 'Jumphole to Omicron Major')),
            Solar(self, S.co_cad, 'co_cad_03', ru_name=MS('Фрипорт Тринидат', 'Freeport Trinidad')),
        ])

        telescopes = [
            'telescope01',
            'telescope02',
            'telescope03',
            'telescope04',
        ]
        tele_sols = []
        for tele in telescopes:
            tele_sol = Solar(
                self, S.sphere, tele,
                ru_name=MS('Телескоп', 'Telescope'),
                archetype='telescope_msn',
                loadout='telescope',
                labels=['telescopes'],
            )
            defined_points.append(tele_sol)
            tele_sols.append(tele_sol)

        self.add_solar_group('TELESCOPE', tele_sols)

        nomad_zone_solars = [
            Solar(
                self, S.sphere, 'sphere_kernel', faction='fc_n_grp',
                archetype='nomad_kernel', loadout='sphere_kernel_light',
                ru_name=MS('Номадское зерно', 'Nomad Kernel'), labels=['nomad', 'enemy']
            ),
            Solar(
                self, S.sphere, 'sphere_kernel_deactivator', faction='fc_n_grp',
                archetype='msn6_nomad_area_generator', loadout='space_arch_generator',
                ru_name=MS('Генератор', "Generator"), labels=['nomad_area_gen'],
            ),
            Solar(
                self, S.sphere, 'sphere_kernel_lazerburner',
                archetype='space_hidden_root', loadout='nomad_sphere_run_laser',
                ru_name=MS('Излучатель', 'Emitter'),
            ),
            Solar(
                self, S.sphere, 'sphere_kernel_bottom_lockeddoor',
                archetype='dyson_locked_door',
                ru_name=MS('Дверь', 'Door'),
            ),
        ]

        defined_points.extend(nomad_zone_solars)
        self.add_solar_group('NOMAD_ZONE', nomad_zone_solars)

        lab_solars = [
            Solar(
                self, S.sphere, 'sphere_laboratory01', faction='rh_grp',
                archetype='space_port_dmg', loadout='lab01_loadout_wo_shield',
                ru_name=MS('Лаборатория', "Laboratory"), base='sphere_99_base'
            ),
            Solar(
                self, S.sphere, 'lab_shield01', faction='rh_grp',
                    archetype='space_shieldgen_destroyable', loadout='lab01_shielgen_turrets',
                ru_name=MS('Генератор щита', 'Shield generator'), labels=['lab_shield'],
            ),
            Solar(
                self, S.sphere, 'lab_shield02', faction='rh_grp',
                archetype='space_shieldgen_destroyable', loadout='lab01_shielgen_turrets',
                ru_name=MS('Генератор щита', 'Shield generator'), labels=['lab_shield'],
            ),
        ]

        defined_points.extend(lab_solars)
        self.add_solar_group('LAB', lab_solars)

        hack = MS('Взлом', 'hack')

        core_solars = [
            Solar(self, S.sphere, 'sphere_depot_01', faction='rh_grp',
                  ru_name=MS('Блокпост', 'Outpost'), archetype='space_police01_front_dock', base='sphere_91_base'),
            Solar(self, S.sphere, 'sphere_depot_02', faction='rh_grp',
                  ru_name=MS('Склад', "Storage"), archetype='space_police01', base='sphere_92_base'),
        ]
        defined_points.extend(core_solars)
        self.add_solar_group('THE_CORE', core_solars)

        sphere_points = [
            '04_road_to_station',
            '04_road_to_station02',
            't_go_to_upper_wp01',
            't_go_to_tunnel_wp01',
            '05_around_station',
            '06_enter_the_sphere',
            '07_goto_first_tunnel_enter_point',
            '07_meet_alaric_after_first_tunnel',
            '08_goto_second_tunnel',
            '08_goto_second_tunnel_wp01',
            '08_goto_second_tunnel_wp02',
            '08_goto_second_tunnel_wp03',
            '08_goto_second_tunnel_wp04',
            '08_goto_second_tunnel_wp05',
            '09_enter_the_second_tunnel',
            '09_enter_the_second_tunnel_wp01',
            '09_enter_the_second_tunnel_wp02',
            '10_goto_third_tunnel',
            '10_goto_third_tunnel_wp01',
            '10_goto_third_tunnel_wp02',
            '10_goto_third_tunnel_wp03',
            '10_goto_third_tunnel_wp04',
            'nz_goto_bottom_side',
            'nz_goto_bottom_box',
            'nz_leave_from_bottom_box',
            'nz_go_away_from_lazerburn',
            '13_goto_sphere_core',
            '13_goto_nomad_area_exit',
            '13_enter_the_last_tunnel',
            '13_fly_to_core',
            '13_goto_the_core_last_tunnel',
            '13_enter_the_core',
            '13_second_way_wp01',
            'tc_alt_way_wp01',
            'tc_alt_way_wp02',
            'tc_alt_way_wp03',
            'tc_alt_way_destroy_scienthome_control_panel',
            'tc_alt_way_wp04',
            'tc_alt_way_wp05',
            'tc_alt_way_wp06',
            'tc_alt_way_destroy_outpost_control_panel',
            'tc_alt_way_wp07',
            'tc_alt_way_wp08',
            '13_goto_reitherman',
            '16_back_to_second_tunnel',
            '16_enter_backroad_tunnel',
            '16_leave_the_core_by_backroad_tunnel',
            '16_leave_the_core_by_huge_tunnel',
            '16_goto_last_tunnel_wp01',
            '16_goto_last_tunnel_exit',
            '16_exit_last_tunel',
            '20_back_to_first_tunnel',
            '20_back_to_exit_wp01',
            '20_back_to_exit_wp02',
            '20_back_to_exit_airlock01',
            '20_back_to_exit_wp03',
            '22_destroy_torpedoes_look_at',
        ]

        for p in sphere_points:
            defined_points.append(
                Point(self, S.sphere, p)
            )

        return defined_points

    def get_capital_ships(self):
        rcr = {
            'npc_ship_arch': 'ms6_rh_cruiser',
            'faction': 'rh_grp',
            'labels': ['rh_cruiser'],
            'ru_name': N.RH_CRUISER,
        }

        caps = []
        out_caps = []

        out_cr_count = 2

        for index in range(1, out_cr_count+1):
            cap = f'patrol_cruiser_{index}'
            the_cap = Capital(self, cap, **rcr)
            caps.append(the_cap)
            out_caps.append(the_cap)

        self.add_capital_group('ENTER_CAP', out_caps)

        torp_gb = {
            'npc_ship_arch': 'ms6_rh_gunship',
            'faction': 'rh_grp',
            'labels': ['torpedo'],
            'ru_name': N.RH_GUNBOAT,
        }

        torp_caps = []

        torp_gb_count = 3

        for index in range(1, torp_gb_count+1):
            cap = f'torpedo_gunboat_{index}'
            the_cap = Capital(self, cap, **torp_gb)
            caps.append(the_cap)
            torp_caps.append(the_cap)

        self.add_capital_group('TORP_GB', torp_caps)

        return caps

    def get_ships(self):
        return [
            Ship(
                self,
                'hatcher',
                hero=True,
                actor=actors.Hatcher,
                labels=[
                    'friend',
                ],
                npc=NPC(
                    faction=faction.LibertyMain,
                    ship=ship.DefenderJuni,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=5),
                    animated_wings=True,
                )
            ),
            Ship(
                self,
                'alaric',
                hero=True,
                actor=actors.Alaric,
                labels=[
                    'friend',
                    'li_bg_fighter',
                    'liberty',
                    'background',
                ],
                npc=NPC(
                    faction=faction.LibertyHunters,
                    ship=ship.Hammerhead,
                    level=NPC.D10,
                    equip_map=EqMap(base_level=5),
                )
            ),
            Ship(
                self,
                'alaric_cloak',
                hero=True,
                jumper=True,
                actor=actors.Alaric,
                labels=[
                    'friend',
                ],
                npc=NPC(
                    faction=faction.LibertyHunters,
                    ship=ship.Hammerhead,
                    level=NPC.D10,
                    equip_map=EqMap(base_level=5),
                    extra_equip=[
                        'equip = cloak_fast, HpCM01, 1',
                    ],
                    # TODO: Disable CMs
                )
            ),
            Ship(
                self,
                'patrol_freighter',
                count=5,
                labels=[
                    'patrol',
                    'cloak_checker',
                ],
                affiliation=faction.RheinlandMain.CODE,
                npc=NPC(
                    faction=faction.RheinlandMain,
                    ship=ship.Humpback,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=4),
                )
            ),
            Ship(
                self,
                'patrol_fighter',
                count=10,
                labels=[
                    'patrol',
                ],
                affiliation=faction.RheinlandMain.CODE,
                npc=NPC(
                    faction=faction.RheinlandMain,
                    ship=ship.Valkyrie,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=4),
                )
            ),
            Ship(
                self,
                'no_fighter',
                count=25,
                radius=0,
                affiliation=faction.Nomad.CODE,
                system_class=S.sphere,
                labels=['enemy', 'nomad'],
                static_npc_shiparch='ms6_no_fighter'
            ),
            Ship(
                self,
                'reitherman',
                actor=actors.Reitherman,
                labels=[
                    'enemy',
                ],
                affiliation=faction.RheinlandMain.CODE,
                npc=NPC(
                    faction=faction.RheinlandCivilians,
                    ship=ship.CSV,
                    level=NPC.D6,
                    equip_map=EqMap(base_level=3),
                )
            ),
            Ship(
                self,
                'runner',
                actor=actors.FinnRunner,
                labels=[
                    'enemy',
                ],
                arrival_obj='sphere_depot_01',
                npc=NPC(
                    faction=faction.RheinlandCivilians,
                    ship=ship.Humpback,
                    level=NPC.D6,
                    equip_map=EqMap(base_level=3),
                    # TODO: Disable CMs
                )
            ),
            Ship(
                self,
                'lab_defend',
                count=2,
                labels=[
                    'lab_ship',
                ],
                system_class=S.sphere,
                slide_x=200,
                affiliation=faction.RheinlandMain.CODE,
                npc=NPC(
                    faction=faction.RheinlandMain,
                    ship=ship.Banshee,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=4),
                )
            ),
            Ship(
                self,
                'lab_reinforcement',
                count=3,
                labels=[
                    'lab_ship',
                ],
                system_class=S.sphere,
                slide_x=200,
                affiliation=faction.RheinlandMain.CODE,
                npc=NPC(
                    faction=faction.RheinlandMain,
                    ship=ship.Banshee,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=4),
                )
            ),
            Ship(
                self,
                'lab_patrol',
                count=2,
                labels=[
                    'lab_patrol',
                ],
                affiliation=faction.RheinlandMain.CODE,
                npc=NPC(
                    faction=faction.RheinlandMain,
                    ship=ship.Banshee,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=4),
                )
            ),
            Ship(
                self,
                'exit_sphere_li_fighter',
                count=5,
                labels=[
                    'li_bg_fighter',
                    'liberty',
                    'background',
                ],
                system_class=S.sphere,
                slide_x=300,
                affiliation=faction.LibertyMain.CODE,
                npc=NPC(
                    faction=faction.LibertyMain,
                    ship=ship.Defender,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=4),
                )
            ),
            Ship(
                self,
                'exit_sphere_rh_fighter',
                count=5,
                labels=[
                    'rh_bg_fighter',
                    'rheinland',
                    'background',
                ],
                system_class=S.sphere,
                slide_x=300,
                affiliation=faction.RheinlandMain.CODE,
                npc=NPC(
                    faction=faction.RheinlandMain,
                    ship=ship.Valkyrie,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=4),
                )
            ),

            Ship(
                self,
                'li_elite',
                count=15,
                labels=[
                    'liberty',
                ],
                affiliation=faction.LibertyMain.CODE,
                npc=NPC(
                    faction=faction.LibertyMain,
                    ship=ship.Defender,
                    level=NPC.D12,
                    equip_map=EqMap(base_level=5),
                )
            ),
            Ship(
                self,
                'li_fighter',
                count=5,
                labels=[
                    'liberty',
                ],
                affiliation=faction.LibertyMain.CODE,
                npc=NPC(
                    faction=faction.LibertyMain,
                    ship=ship.Patriot,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=4),
                )
            ),
            Ship(
                self,
                'rh_elite',
                count=15,
                labels=[
                    'rheinland',
                    'defend_fight_enemy',
                ],
                affiliation=faction.RheinlandMain.CODE,
                npc=NPC(
                    faction=faction.RheinlandMain,
                    ship=ship.Valkyrie,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=4),
                )
            ),
            Ship(
                self,
                'rh_fighter',
                count=5,
                labels=[
                    'rheinland',
                    'defend_fight_enemy',
                ],
                affiliation=faction.RheinlandMain.CODE,
                npc=NPC(
                    faction=faction.RheinlandMain,
                    ship=ship.Banshee,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=4),
                )
            ),
            Ship(
                self,
                'rh_elite_reinforcement',
                count=5,
                labels=[
                    'rheinland',
                ],
                relative_pos=True,
                relative_range=1500,
                affiliation=faction.RheinlandMain.CODE,
                npc=NPC(
                    faction=faction.RheinlandMain,
                    ship=ship.Valkyrie,
                    level=NPC.D8,
                    equip_map=EqMap(base_level=4),
                )
            ),

            Ship(
                self,
                'li_delta',
                count=4,
                labels=[
                    'liberty',
                ],
                relative_pos=True,
                relative_range=2000,
                jumper=False,
                base_name=MS('Дельта', 'Delta'),
                affiliation=faction.LibertyMain.CODE,
                npc=NPC(
                    faction=faction.LibertyMain,
                    ship=ship.Defender,
                    level=NPC.D10,
                    equip_map=EqMap(base_level=5),
                )
            ),

        ]
