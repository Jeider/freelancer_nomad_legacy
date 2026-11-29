"""m06_mount: полная постановка из master; точки в m06_mount.blend."""
from story.cutscenes.scene import Scene
from story.cutscenes.content import (
    Character, LookAtCamera, MAIN, Male, NeckIkEvent, RotateAxisEvent, MoveFastEvent, MoveEvent
)
from story.cutscenes.anim import (
    Male,
)
from story import actors



class M06MountScene(Scene):
    DUMP_FILE = 'm06_mount'
    SCENE_AMBIENT = [0, 0, 0]

    def action(self):
        main_group = self.get_group(MAIN)

        # Персонажи, камеры, реквизит и звук.
        trent = Character(root=self, actor=actors.Trent, name='Char_trent', light_group=0,
            init_point='Char_trent', rotate_from_quat=True, appearance='trent', actor_name='Player')
        alaric = Character(root=self, actor=actors.Alaric, name='Char_alaric', light_group=0,
            init_point='Char_alaric', rotate_from_quat=True, use_ambient=True, appearance='alaric',
            actor_name='Alaric')
        cam_start = LookAtCamera(root=self, name='cam_start', fov=20, look_duration=30)
        cam_trent = LookAtCamera(root=self, name='cam_trent', fov=20, look_duration=1)
        cam_alaric = LookAtCamera(root=self, name='cam_alaric', fov=20, look_duration=1)
        cam_final = LookAtCamera(root=self, name='cam_final', fov=26, look_duration=111)

        # Исходные точки взгляда.

        # Вход: таймеры движения идут независимо от первых реплик.
        entrance_group = self.clone_group('entrance', original=MAIN)
        cam_start.set(group='entrance')
        cam_start.move_cam(group='entrance', index=2, duration=8, smooth=True)
        cam_start.move_focus(group='entrance', index=2, duration=8, smooth=True)
        trent.motion(group='entrance', anim=Male.Sc_MLBODY_WLKG_000LV_XA_01, duration=6, time_scale=0.75,
            start_time=0.73, loop=True)
        alaric.motion(group='entrance', anim=Male.Sc_MLBODY_WLKG_000LV_XA_01, duration=8.5, time_scale=0.75, loop=True)
        entrance_group.append_time(2)
        NeckIkEvent(root=self, group='entrance', char_name=trent.name,
            target_name=self.get_automarker_name('trent_head_ik'), target_type='ROOT', target_part='',
            up='NEG_Y_AXIS', front='Z_AXIS', duration=25, transition_duration=2)
        entrance_group.append_time(4)
        trent.motion(group='entrance', anim=Male.Sc_MLBODY_WALK_STND_TRNS_000LV_XA_02, duration=4, time_scale=0.75,
            trans_time=0.1)
        entrance_group.append_time(2)
        RotateAxisEvent(root=self, group='entrance', object_name=trent.name, angle=-10, axis='Y_AXIS', duration=1,
            smooth=True)
        entrance_group.append_time(0.5)
        alaric.motion(group='entrance', anim=Male.Sc_MLBODY_STND_TURN_270LV_XA_04, duration=5)
        entrance_group.append_time(0.5)
        al_ik_time = entrance_group.get_time()


        MoveFastEvent(root=self, group='entrance', object_name=self.get_automarker_name('alaric_head_ik'),
                      target_name=trent.name, target_type='PART', target_part='Body_Head', time_delay=-0.1)

        al_ik = NeckIkEvent(root=self, group='entrance', char_name=alaric.name,
                            target_name=self.get_automarker_name('alaric_head_ik'), target_type='ROOT',
                            target_part='', up='NEG_Y_AXIS', front='Z_AXIS', duration=25, transition_duration=2)



        RotateAxisEvent(root=self, group='entrance', object_name=alaric.name, angle=35, axis='Y_AXIS', duration=1,
            smooth=True)
        entrance_group.append_time(1.5)
        main_group.append_time(2)

        # m06_mount 10: Trent.
        # У тебя редкий талант постоянно влипать в неприятности, Аларик.
        trent.facial(group=MAIN, index=10, auto_lip=True)

        # m06_mount 20: Alaric.
        # Ты о чем?
        alaric.facial(group=MAIN, index=20, auto_lip=True)

        # m06_mount 30: Trent.
        # О том что с нами будет происходить в ближайшем будущем.
        trent.facial(group=MAIN, index=30, auto_lip=True)

        # m06_mount 40: Alaric.
        # Ты про нашу миссию?
        # Дождаться конца входа, если первые реплики оказались короче.
        main_group.append_time(max(0, entrance_group.get_time() - main_group.get_time()))
        cam_alaric.set(group=MAIN)
        alaric.facial(group=MAIN, index=40, auto_lip=True)

        # m06_mount 50: Trent.
        # Про нашу СУИЦИДАЛЬНУЮ миссию.
        cam_trent.set(group=MAIN)
        trent.facial(group=MAIN, index=50, auto_lip=True)

        # m06_mount 60: Alaric.
        # Зато какие выгоды в случае успеха! К тому же ты мог бы отказаться.
        cam_alaric.set(group=MAIN)
        alaric.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_GESTR_THMBSUP_000LV_XA_02, duration=6, time_scale=0.6)
        alaric.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_GEST_HNDS_WAIT_000LV_XA_02, duration=6, time_scale=0.8,
            trans_time=0.5, time_delay=2.5)
        alaric.facial(group=MAIN, index=60, auto_lip=True)

        # m06_mount 70: Trent.
        # Боюсь, если бы я отказался, то уже летал бы в космосе без скафандра.
        cam_trent.set(group=MAIN)
        trent.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_FSTHIPB_HSEC_RLEASE_000LV_XA_01, duration=6,
            time_scale=0.6)
        trent.facial(group=MAIN, index=70, auto_lip=True)

        # m06_mount 80: Alaric.
        # Трент, раз уж мы подписались, надо выполнять. Давай, Трент, полетели. Обещаю, в следующий раз
        # заказчика будешь выбирать ты.
        cam_alaric.set(group=MAIN)
        alaric.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_HOLD_HEAD_RLEASE_000LV_XA_01, duration=6,
            time_scale=0.8, start_time=0.4)
        alaric.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_FSTHIPB_HSEC_RLEASE_000LV_XA_01, duration=6,
            time_scale=0.8, time_delay=2)
        alaric.facial(group=MAIN, index=80, auto_lip=True)
        # Поздние motion: отсчёт назад от конца facial; часы MAIN не сдвигаются.
        alaric.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_FSTHIPB_RLEASE_000LV_XA_01, duration=6, time_scale=0.8, time_delay=-2.5)
        alaric.motion(group=MAIN, anim=Male.Sc_MLHEAD_BASEPOSE_000LV_02_01, duration=2, trans_time=1.5, time_delay=-0.8)


        al_ik.set_duration(al_ik_time-main_group.get_time()-1)

        # m06_mount 90: Trent.
        # Если он будет, этот следующий раз.
        departure_start = main_group.get_time()
        cam_final.set(group=MAIN)
        trent.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_FSTHIPB_RLEASE_000LV_XA_01, duration=6, time_scale=0.8)


        cam_final.move_cam(group=MAIN, index=2, duration=6, smooth=True)
        alaric.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_WALK_TRNS_180LV_XA_02, duration=5, time_scale=0.8,
            trans_time=1, time_delay=1)
        MoveEvent(root=self, group=MAIN, object_name=self.get_automarker_name('alaric_head_ik'),
                      target_name=self.get_automarker_name('head_alaric_out2'), target_type='ROOT', target_part='', time_delay=0.5, duration=2.5)
        trent.motion(group=MAIN, anim=Male.Sc_MLBODY_STND_WALK_TRNS_270LV_XA_02, duration=5, time_scale=0.8,
            trans_time=1, time_delay=2)
        trent.facial(group=MAIN, index=90, auto_lip=True)
        # Сохранить время финального движения при короткой последней реплике.
        main_group.append_time(max(0, departure_start + 6 - main_group.get_time()))
