"""m07_offer: текущий сценарий; изменения отмечены REVIEW; точки в m07_offer.blend."""
from story.cutscenes.scene import Scene
from story.cutscenes.content import (
    Character, ConnectHardpointEvent, EyeIkEvent, LookAtCamera, MAIN, Male, MotionEvent, MoveEvent, NeckIkEvent, Prop, RotateAxisEvent,
)
from story.cutscenes.anim import (
    Male,
)
from story import actors


class PropCigarette2Prop(Prop):
    COMPOUND_TEMPLATE_NAME = 'cigarette_2'

class CharPrisoner2bActor(actors.Actor):
    NAME = 'prisoner2b'
    TYPE = 'male'
    CUTSCENE_APPEARANCE = 'm06_asf_prisoner02b'

class CharPrisoner3bActor(actors.Actor):
    NAME = 'prisoner3b'
    TYPE = 'male'
    CUTSCENE_APPEARANCE = 'm06_asf_prisoner03b'

class CharPrisoner4bActor(actors.Actor):
    NAME = 'prisoner4b'
    TYPE = 'male'
    CUTSCENE_APPEARANCE = 'm06_asf_prisoner04b'

class CharTrentBaseActor(actors.Actor):
    NAME = 'trent_base'
    TYPE = 'male'
    CUTSCENE_APPEARANCE = 'trent'


class M07OfferScene(Scene):
    DUMP_FILE = 'm07_offer'
    SCENE_AMBIENT = [0, 0, 0]

    def action(self):
        main_group = self.get_group(MAIN)

        # REVIEW M07: в части m06_freeport реплика 60 удалена, её смысл включён в 50.
        # Убраны отдельный повтор жеста Дельты и повтор фоновой анимации курильщика
        # из удалённого окна 60; оставшиеся движения и реквизит сохранены.
        # Старые 90/100 заменены текущими 80/90: предупреждение, затем прощание.
        # Для 80 нужен текущий m06_freeport_0080_delta1.wav из Assets/AUDIO_CUTSCENE_RU.
        # В разговоре с барменом используются текущие тексты 60–100 по порядку;
        # 110 остаётся в отдельной сцене offer_accept. Проверить при подключении.
        from story.scripts.main.mission6 import Msn6Freeport
        m06_freeport_props = Msn6Freeport(self.props.mission)

        # Персонажи, камеры, реквизит и звук.
        bartender_fixture = Character(root=self, actor=actors.BartenderFixture, name='Char_bartender_Fixture',
            light_group=0, init_point='Char_bartender_Fixture', rotate_from_quat=True,
            appearance='li_bartender_1', actor_name='bartender', floor_height=-110.0)
        prop_cigarette_2 = PropCigarette2Prop(root=self, name='prop_cigarette_2', light_group=0,
            init_point='prop_cigarette_2', rotate_from_quat=True, use_ambient=True)
        delta = Character(root=self, actor=actors.DeltaOne, name='Char_delta', light_group=0,
            init_point='Char_delta', rotate_from_quat=True, appearance='m06_asf_prisoner01b',
            actor_name='Prisoner1b')
        prisoner2b = Character(root=self, actor=CharPrisoner2bActor, name='Char_prisoner2b', light_group=0,
            init_point='Char_prisoner2b', rotate_from_quat=True, appearance='m06_asf_prisoner02b',
            actor_name='Prisoner2b')
        prisoner3b = Character(root=self, actor=CharPrisoner3bActor, name='Char_prisoner3b', light_group=0,
            init_point='Char_prisoner3b', rotate_from_quat=True, appearance='m06_asf_prisoner03b',
            actor_name='Prisoner3b')
        prisoner4b = Character(root=self, actor=CharPrisoner4bActor, name='Char_prisoner4b', light_group=0,
            init_point='Char_prisoner4b', rotate_from_quat=True, appearance='m06_asf_prisoner04b',
            actor_name='Prisoner4b')
        trent_base = Character(root=self, actor=CharTrentBaseActor, name='Char_trent_base', light_group=0,
            init_point='Char_trent_base', rotate_from_quat=True, appearance='trent', actor_name='Player',
            floor_height=-1000)
        trent = Character(root=self, actor=actors.Trent, name='Char_trent', light_group=0,
            init_point='Char_trent', rotate_from_quat=True, appearance='trent_original',
            actor_name='TrentOriginal')
        barman = Character(root=self, actor=actors.CorsairBarman, name='Char_barman', light_group=0,
            init_point='Char_barman', rotate_from_quat=True, appearance='m07_bartender',
            actor_name='m6_bartender', floor_height=-110.0)
        cam_start = LookAtCamera(root=self, name='cam_start', fov=20, look_duration=70)
        cam_delta_sit_trent_sit_down = LookAtCamera(root=self, name='cam_delta_sit_trent_sit_down', fov=16,
            look_duration=70)
        cam_delta_sit = LookAtCamera(root=self, name='cam_delta_sit', fov=15, look_duration=70)
        cam_trent_sit = LookAtCamera(root=self, name='cam_trent_sit', fov=15, look_duration=70)
        cam_delta_explaining = LookAtCamera(root=self, name='cam_delta_explaining', fov=15, look_duration=70)
        cam_delta_warning = LookAtCamera(root=self, name='cam_delta_warning', fov=15, look_duration=100)
        cam_trent_standup = LookAtCamera(root=self, name='cam_trent_standup', fov=15, look_duration=150)
        cam_barman = LookAtCamera(root=self, name='cam_barman', fov=15, look_duration=150)
        cam_second_start = LookAtCamera(root=self, name='cam_second_start', fov=15, look_duration=150)
        cam_trent_deal = LookAtCamera(root=self, name='cam_trent_deal', fov=15, look_duration=70)

        # Исходные точки взгляда.

        # Вход: таймеры движения идут независимо от первых реплик.
        MoveEvent(root=self, group=MAIN, object_name=bartender_fixture.name,
            target_name=self.get_automarker_name(self.OFFSCREEN_POINT_NAME), duration=0, smooth=False,
            adjust_pos=True, adjust_orient=True)
        MoveEvent(root=self, group=MAIN, object_name=trent_base.name,
            target_name=self.get_automarker_name(self.OFFSCREEN_POINT_NAME), duration=0, smooth=False,
            adjust_pos=True, adjust_orient=True)
        delta.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRB_IDLE_000LV_XA_05, duration=4, loop=True)
        MotionEvent(root=self, group=MAIN, object_name=prisoner2b.name, anim=Male.Sc_MLBODY_CHRB_IDLE_000LV_XA_05,
            duration=25, loop=True)
        MotionEvent(root=self, group=MAIN, object_name=prisoner3b.name, anim=Male.Sc_MLBODY_CHRB_IDLE_000LV_XA_05,
            duration=25, loop=True)
        MotionEvent(root=self, group=MAIN, object_name=prisoner4b.name, anim=Male.Sc_MLBODY_CHRB_IDLE_000LV_XA_05,
            duration=25, loop=True)
        trent.motion(group=MAIN, anim=Male.Sc_MLBODY_WLKG_000LV_XA_01, duration=10, loop=True)
        cam_start.set(group=MAIN)
        cam_start.move_cam(group=MAIN, index=2, duration=7, smooth=True)
        NeckIkEvent(root=self, group=MAIN, char_name=trent.name, target_name=delta.name, target_type='PART',
            target_part='Body_Head', up='NEG_Y_AXIS', front='Z_AXIS', duration=25, transition_duration=3)
        NeckIkEvent(root=self, group=MAIN, char_name=delta.name, target_name=trent.name, target_type='PART',
            target_part='Body_Head', up='NEG_Y_AXIS', front='Z_AXIS', duration=25, transition_duration=2)
        main_group.append_time(0.01)
        MotionEvent(root=self, group=MAIN, object_name=trent_base.name, anim=Male.Sc_MLBODY_STND_IDLE_000LV_xa_04,
            duration=1, time_scale=0.8, trans_time=1)
        main_group.append_time(1.99)
        MotionEvent(root=self, group=MAIN, object_name=prisoner3b.name,
            anim=Male.Sc_MLBODY_CHRB_TWSTU_CCL_LESS_000LV_A_14, duration=21, start_time=7, trans_time=1)
        RotateAxisEvent(root=self, group=MAIN, object_name=trent.name, angle=28, axis='Y_AXIS', duration=4,
            smooth=True)
        cam_start.move_focus(group=MAIN, index=2, duration=5, smooth=True)
        main_group.append_time(2)
        MotionEvent(root=self, group=MAIN, object_name=prisoner2b.name,
            anim=Male.Sc_MLBODY_CHRF_TWSTS_LOOK_090LV_XA_02, duration=21, time_scale=0.6, trans_time=1)
        delta.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRB_CHRF_TRNS_000LV_XA_02, duration=15, time_scale=0.6,
            trans_time=1)
        main_group.append_time(1)
        NeckIkEvent(root=self, group=MAIN, char_name=prisoner4b.name, target_name=trent.name, target_type='PART',
            target_part='Body_Head', up='NEG_Y_AXIS', front='Z_AXIS', duration=5, transition_duration=3)
        main_group.append_time(5)

        # m06_freeport 10: DeltaOne.
        # REVIEW: исходная 10 (DeltaOne) → текущая 10 (DeltaOne); текст из VOICE_LINES.
        # Мистер Трент, мы благодарим вас за вашу работу. Мы виноваты в том, что вы попали в неприятности. И
        # мы постараемся исправить ситуацию.
        MotionEvent(root=self, group=MAIN, object_name=prisoner2b.name,
            anim=Male.Sc_MLBODY_CHRF_TWSTS_FROM_090LV_XA_02, duration=21, time_scale=0.6, trans_time=1)
        MoveEvent(root=self, group=MAIN, object_name=trent.name,
            target_name=self.get_automarker_name('point_trent_sit_down'), duration=0, smooth=False,
            adjust_pos=True, adjust_orient=True)
        cam_delta_sit_trent_sit_down.set(group=MAIN)
        MotionEvent(root=self, group=MAIN, object_name=prisoner4b.name,
            anim=Male.Sc_MLBODY_CHRF_TAP_RHND_000LV_A_02, duration=17, time_scale=0.3, trans_time=1, loop=True)
        trent.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_SITCR_TRNS_180DN_XA_06, duration=15, time_delay=0.01)
        cam_delta_sit_trent_sit_down.move_cam(group=MAIN, index=2, duration=13, smooth=True, time_delay=1)
        cam_delta_sit_trent_sit_down.move_focus(group=MAIN, index=2, duration=13, smooth=True, time_delay=1)
        delta.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRF_CHRB_TRNS_000LV_XA_02, duration=15, time_scale=0.5,
            trans_time=1, time_delay=5)
        delta.facial(group=MAIN, index=10, auto_lip=True, extra_delay=0, props=m06_freeport_props)
        # Поздние motion: отсчёт назад от конца facial; часы MAIN не сдвигаются.
        delta.motion(group=MAIN, anim=Male.Sc_MLHEAD_BASEPOSE_000LV_02_01, duration=4.444, time_scale=0.9,
            trans_time=1, time_delay=-0.4)
        main_group.append_time(0.2)

        # m06_freeport 20: Trent.
        # Это все хорошо, конечно, но что мне, собственно, делать сейчас?
        cam_trent_sit.set(group=MAIN)
        trent.facial(group=MAIN, index=20, auto_lip=True, extra_delay=0, props=m06_freeport_props)

        # m06_freeport 30: DeltaOne.
        # REVIEW: исходная 30 (DeltaOne) → текущая 30 (DeltaOne); текст из VOICE_LINES.
        # Ведите себя тихо, пока можете выполнять контрактны на местных базах, но ни в коем случае не
        # возвращайтесь в легальные системы.
        cam_delta_explaining.set(group=MAIN)
        cam_delta_explaining.move_cam(group=MAIN, index=2, duration=20, smooth=True)
        delta.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRF_TALK_HNSTBL_000LV_A_34, duration=20, time_scale=0.8,
            trans_time=1)
        trent.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRB_IDLE_MED_000LV_XA_07, duration=62, time_scale=0.6,
            loop=True)
        MotionEvent(root=self, group=MAIN, object_name=prisoner4b.name,
            anim=Male.Sc_MLBODY_CHRF_IDLE_BIG_000LV_XA_06, duration=10, time_scale=0.6, start_time=2, loop=True)
        ConnectHardpointEvent(root=self, group=MAIN, target_name=prop_cigarette_2.name,
            parent_name=prisoner4b.name, duration=50, target_hardpoint='hprightconnect_cigarette',
            parent_hardpoint='hprightconnect')
        EyeIkEvent(root=self, group=MAIN, char_name=delta.name, target_name=trent.name, target_type='PART',
            target_part='Body_Head', up='NEG_Y_AXIS', front='Z_AXIS', duration=72, transition_duration=2)
        NeckIkEvent(root=self, group=MAIN, char_name=delta.name, target_name=trent.name, target_type='PART',
            target_part='Body_Head', up='NEG_Y_AXIS', front='Z_AXIS', duration=72, transition_duration=4)
        MotionEvent(root=self, group=MAIN, object_name=prisoner4b.name,
            anim=Male.Sc_MLBODY_CHRF_TAP_RHND_000LV_A_02, duration=5, time_scale=0.4, trans_time=1, loop=True, time_delay=10)
        delta.facial(group=MAIN, index=30, auto_lip=True, extra_delay=0, props=m06_freeport_props)
        # Поздние motion: отсчёт назад от конца facial; часы MAIN не сдвигаются.
        delta.motion(group=MAIN, anim=Male.Sc_MLHEAD_BASEPOSE_000LV_02_01, duration=1, time_scale=0.9,
            trans_time=0.5, time_delay=-1)

        # m06_freeport 40: DeltaOne.
        # REVIEW: исходная 40 (DeltaOne) → текущая 40 (DeltaOne); текст из VOICE_LINES.
        # А я пока постараюсь наладить связь со штабом СБА и выработать дальнейший план действий.
        MotionEvent(root=self, group=MAIN, object_name=prisoner4b.name,
            anim=Male.Sc_MLBODY_CHRF_GRABR_CHIN_RLEASE_000LV_XA_02, duration=5, time_scale=0.5, trans_time=1, time_delay=4)
        delta.facial(group=MAIN, index=40, auto_lip=True, extra_delay=0, props=m06_freeport_props)
        # Поздние motion: отсчёт назад от конца facial; часы MAIN не сдвигаются.
        delta.motion(group=MAIN, anim=Male.Sc_MLHEAD_BASEPOSE_000LV_02_01, duration=1, time_scale=0.9,
            trans_time=0.5, time_delay=-1)

        # m06_freeport 50: DeltaOne.
        # REVIEW: исходная 50 (DeltaOne) → текущая 50 (DeltaOne); текст из VOICE_LINES.
        # В благодарность за вашу работу я сейчас переведу вам пять тысяч кредитов. Обещанное вознаграждение
        # за миссию так же остается за вами и будет выплачено позже.
        MotionEvent(root=self, group=MAIN, object_name=prisoner4b.name,
            anim=Male.Sc_MLBODY_CHRF_CHIN_HOLDR_000LV_XA_03, duration=5, time_scale=0.5, trans_time=0.5,
            loop=True)
        delta.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRF_IDLE_000LV_XA_06, duration=15, trans_time=3, loop=True, time_delay=1)
        MotionEvent(root=self, group=MAIN, object_name=prisoner4b.name,
            anim=Male.Sc_MLBODY_CHRF_HOLD_CHIN_RLEASE_000LV_XA_03, duration=5, time_scale=0.5, trans_time=0.5, time_delay=5)
        cam_delta_explaining.move_cam(group=MAIN, index=3, duration=15, smooth=True, time_delay=6)
        delta.facial(group=MAIN, index=50, auto_lip=True, extra_delay=0, props=m06_freeport_props)

        # m06_freeport 70: Trent.
        # А как же компенсация за моральный ущерб?
        cam_trent_sit.set(group=MAIN)
        trent.facial(group=MAIN, index=70, auto_lip=True, extra_delay=0, props=m06_freeport_props)

        # m06_freeport 80: DeltaOne.
        # REVIEW: исходная 90 (DeltaOne) → текущая 80 (DeltaOne); текст из VOICE_LINES.
        # Будьте реалистом, мистер Трент. Сейчас больше стоит вопрос вашей жизни, а не лишних денег.
        cam_delta_warning.set(group=MAIN)
        delta.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRF_IDLE_000LV_XA_06, duration=15, loop=True)
        delta.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRF_CONV_RHNDUP_TRNS_000LV_XA_02, duration=2,
            time_scale=0.75, trans_time=0.25, time_delay=1)
        delta.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRF_CONV_RHND_CASL_000LV_XA_04, duration=3.7,
            time_scale=0.75, trans_time=0.25, loop=True, time_delay=3)
        delta.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRF_CONV_RHNDDN_TRNS_000LV_XA_02, duration=3,
            time_scale=0.5, trans_time=1, time_delay=6)
        cam_delta_warning.move_cam(group=MAIN, index=2, duration=5, smooth=True, time_delay=10)
        delta.facial(group=MAIN, index=80, auto_lip=True, extra_delay=0, props=m06_freeport_props)

        # m06_freeport 90: DeltaOne.
        # REVIEW: исходная 100 (DeltaOne) → текущая 90 (DeltaOne); текст из VOICE_LINES.
        # Так что... как только появятся новости, мы с вами свяжемся.
        # Связанное движение и реквизит сохраняют общий таймер через конец facial.
        action_start = main_group.get_time()
        delta.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRF_CHRB_TRNS_000LV_XA_02, duration=15, time_scale=0.5,
            trans_time=1, time_delay=0.5)
        barman.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_IDLE_BART_000LV_XA_10, duration=12, time_scale=0.8,
            start_time=1, loop=True, time_delay=3.5)
        trent.motion(group=MAIN, anim=Male.Sc_MLBODY_CHRB_WALK_TRNS_090LV_XA_10, duration=15, trans_time=1, time_delay=4.5)
        cam_trent_standup.move_cam(group=MAIN, index=2, duration=10, smooth=True, time_delay=5.5)
        cam_trent_standup.move_focus(group=MAIN, index=2, duration=10, smooth=True, time_delay=5.5)
        RotateAxisEvent(root=self, group=MAIN, object_name=trent.name, angle=-97, axis='Y_AXIS', duration=5,
            smooth=True, time_delay=7.5)
        trent.motion(group=MAIN, anim=Male.Sc_MLBODY_WLKG_000LV_XA_01, duration=5.2, loop=True, time_delay=9.65)
        NeckIkEvent(root=self, group=MAIN, char_name=trent.name,
            target_name=self.get_automarker_name('head_barman_near'), target_type='ROOT', target_part='',
            up='NEG_Y_AXIS', front='Z_AXIS', duration=100, transition_duration=1, time_delay=13.5)
        trent.motion(group=MAIN, anim=Male.Sc_MLBODY_WALK_STND_TRNS_000LV_XA_02, duration=4, time_delay=14.85)
        shot_group = self.clone_group('shots_99', original=MAIN)
        shot_group.append_time(8.5)
        cam_trent_standup.set(group='shots_99')
        delta.facial(group=MAIN, index=90, auto_lip=True, extra_delay=0, props=m06_freeport_props)
        main_group.append_time(4.5)
        main_group.append_time(max(0, action_start + 15.5 - main_group.get_time()))

        # m07_offer 10: CorsairBarman.
        # Чего налить?
        # Фоновый выход Дельты и сопровождающих; камеры разговора остаются у facial.
        background_exit_start = main_group.get_time()
        background_exit_group = self.clone_group('background_exit', original=MAIN)
        MotionEvent(root=self, group='background_exit', object_name=prisoner2b.name,
            anim=Male.Sc_MLBODY_CHRB_WALK_TRNS_090LV_XA_10, duration=15, time_scale=0.7, trans_time=1)
        background_exit_group.append_time(2)
        MotionEvent(root=self, group='background_exit', object_name=prisoner3b.name,
            anim=Male.Sc_MLBODY_CHRB_WALK_TRNS_270LV_XA_10, duration=15, time_scale=0.7, trans_time=1)
        background_exit_group.append_time(4)
        MoveEvent(root=self, group='background_exit', object_name=prisoner2b.name,
            target_name=self.get_automarker_name(self.OFFSCREEN_POINT_NAME), duration=0, smooth=False,
            adjust_pos=True, adjust_orient=True)
        MoveEvent(root=self, group='background_exit', object_name=prisoner3b.name,
            target_name=self.get_automarker_name(self.OFFSCREEN_POINT_NAME), duration=0, smooth=False,
            adjust_pos=True, adjust_orient=True)
        MoveEvent(root=self, group='background_exit', object_name=prisoner4b.name,
            target_name=self.get_automarker_name(self.OFFSCREEN_POINT_NAME), duration=0, smooth=False,
            adjust_pos=True, adjust_orient=True)
        background_exit_group.append_time(2)
        MoveEvent(root=self, group='background_exit', object_name=delta.name,
            target_name=self.get_automarker_name('point_delta_walkout'), duration=0.001, smooth=False,
            adjust_pos=True, adjust_orient=True)
        background_exit_group.append_time(2.5)
        delta.motion(group='background_exit', anim=Male.Sc_MLBODY_WLKG_000LV_XA_01, duration=55, loop=True)
        cam_second_start.set(group=MAIN)
        cam_second_start.move_cam(group=MAIN, index=2, duration=5, smooth=True)
        cam_second_start.move_focus(group=MAIN, index=2, duration=5, smooth=True)
        NeckIkEvent(root=self, group=MAIN, char_name=barman.name, target_name=trent.name, target_type='PART',
            target_part='Body_Head', up='NEG_Y_AXIS', front='Z_AXIS', duration=55, transition_duration=2)
        barman.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_IDLE_000LV_xa_04, duration=100, time_scale=0.8,
            trans_time=1, loop=True)
        barman.facial(group=MAIN, index=10, auto_lip=True, extra_delay=0)

        # m07_offer 20: Trent.
        # Дельца какого-нибудь, желательно с хорошей оплатой.
        trent.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_FSTHIPB_HSEC_RLEASE_000LV_XA_01, duration=15,
            time_scale=0.6, trans_time=1, time_delay=0.5)
        trent.facial(group=MAIN, index=20, auto_lip=True, extra_delay=0)

        # m07_offer 30: CorsairBarman.
        # Да у нас тут вроде и в своих фрилансерах недостатка нет, понимаете же в какой системе находитесь.
        cam_barman.set(group=MAIN)
        barman.facial(group=MAIN, index=30, auto_lip=True, extra_delay=0)

        # m07_offer 40: Trent.
        # А я… скидку хорошую сделаю! Выручай дружище, я совсем на мели.
        cam_trent_deal.set(group=MAIN)
        trent.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_FSTHIPB_RLEASE_000LV_XA_01, duration=15, time_scale=0.6,
            trans_time=1, time_delay=1.5)
        trent.facial(group=MAIN, index=40, auto_lip=True, extra_delay=0)

        # m07_offer 50: CorsairBarman.
        # Окей, мистер...
        cam_second_start.set(group=MAIN)
        barman.facial(group=MAIN, index=50, auto_lip=True, extra_delay=0)

        # m07_offer 60: Trent.
        # REVIEW: исходная 60 (Trent) → текущая 60 (Trent); текст из VOICE_LINES.
        # Трент
        trent.facial(group=MAIN, index=60, auto_lip=True, extra_delay=0)

        # m07_offer 70: CorsairBarman.
        # REVIEW: исходная 70 (CorsairBarman) → текущая 70 (CorsairBarman); текст из VOICE_LINES.
        # Окей, мистер Трент. Будет для вас дельце.
        cam_barman.set(group=MAIN)
        barman.facial(group=MAIN, index=70, auto_lip=True, extra_delay=0)

        # m07_offer 80: CorsairBarman.
        # REVIEW: исходная 80 (CorsairBarman) → текущая 80 (CorsairBarman); текст из VOICE_LINES.
        # К нам тут гастролеры пожаловали из Либерти. Называют себя бандой Старлайна.
        barman.facial(group=MAIN, index=80, auto_lip=True, extra_delay=0)

        # m07_offer 90: CorsairBarman.
        # REVIEW: исходная 90 (CorsairBarman) → текущая 90 (CorsairBarman); текст из VOICE_LINES.
        # Найдите их и убейте Билла Айронсайда - их лидера. Координаты их предположительного местонахождения я
        # вам скину.
        barman.facial(group=MAIN, index=90, auto_lip=True, extra_delay=0)

        # m07_offer 100: CorsairBarman.
        # REVIEW: исходная 100 (CorsairBarman) → текущая 100 (CorsairBarman); текст из VOICE_LINES.
        # Но учтите, гонорар будет ниже, чем обычно...
        barman.facial(group=MAIN, index=100, auto_lip=True, extra_delay=0)
        main_group.append_time(max(0, background_exit_group.get_time() - main_group.get_time()))
