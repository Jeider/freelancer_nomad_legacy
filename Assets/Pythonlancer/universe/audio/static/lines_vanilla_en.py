from universe.audio.pilot_line import PilotLine as L
from universe.audio import parse_rule as R


# Ключ — FOLDER английского пилота. Текст из субтитров по имени UTF и ID реплики.
LINES = {
    'pilot_f_mil_m01': [
        # Миссия 1
        L('dx_m01_0170_escort_1', 'Affirmative! Ready to engage!', R.RuleDefaultNoProcess),
        L('dx_m01_0261_escort_1', 'Noo...', R.RuleDefaultNoProcess),
        L('dx_m01_0290_escort_1', 'The Order will pay for this. Escort wing: Fire at will.', R.RuleDefaultNoProcess),
        L('dx_m01_0350_escort_1', 'Confirmed. No more enemy contacts.', R.RuleDefaultNoProcess),
        L('dx_m01_1330_lsfalpha1', "This is Alpha 1. Acknowledged. We'll rendezvous at the coordinates. Over.", R.RuleDefaultNoProcess),
        L('dx_m01_1407_lsfalpha1', "Gamma 6, this is LSF Alpha 1. What's your status?", R.RuleDefaultNoProcess),
        L('dx_m01_1409_lsfalpha1', 'Understood.', R.RuleDefaultNoProcess),
        L('dx_m01_1505_lsfalpha1', "Gamma 6, we've got it from here. All units: secure the area.", R.RuleDefaultNoProcess),

        # Миссия 4
        L('dx_m04_0220_lsf_lambda', 'This is Lambda 1 to all fighter groups: move to intercept remaining fighters. Over.', R.RuleDefaultNoProcess),
        L('dx_m04_0310_lambda_4', "We'll provide you cover.", R.RuleDefaultNoProcess),
    ],

    'pilot_f_mil_m02': [
        # Миссия 1
        L('dx_m01_1340_lsfdelta1', "This is Delta 1 Leader. We're on the far side of Pittsburgh. Changing course to your location. Over.", R.RuleDefaultNoProcess),
        L('dx_m01_1450_lsfdelta1', "This is LSF Delta 1. We're making our torpedo run at the station. Over.", R.RuleDefaultNoProcess),
        L('dx_m01_1470_lsfdelta1', 'Torpedoes away!', R.RuleDefaultNoProcess),
        L('dx_m01_1490_lsfdelta1', "Our pleasure, Gamma 6! We couldn't have done it without you.", R.RuleDefaultNoProcess),

        # Миссия 2
        L('dx_m02_1201_fortbush', "This is Fort Bush. We're launching two wings to assist you.", R.RuleDefaultNoProcess),
        L('dx_m02_1202_fortbushwing', 'Fort Bush Wing Alpha here. Engaging enemy!', R.RuleDefaultNoProcess),
        L('dx_m02_1204_fortbushwing', "Don't mention it, Gamma 6.", R.RuleDefaultNoProcess),

        # Миссия 3
        L('dx_m03_0217_navy_patrol', 'Brandon Rowlett, you are under arrest. Cut your engines and stand down!', R.RuleDefaultNoProcess),
        L('dx_m03_0220_navy_patrol', 'All units, fire missiles!', R.RuleDefaultNoProcess),
        L('dx_m03_0224_navy_patrol', 'Civilian ship, this was a classified Navy operation. Do yourself a favour and keep this quiet.', R.RuleDefaultNoProcess),
        L('dx_m03_0225_navy_patrol', "You fool. You're gonna pay for this.", R.RuleDefaultNoProcess),

        # Миссия 4
        L('dx_m04_0880_liberty_cruiser', 'Commander Zane: power down your engines and surrender now.', R.RuleDefaultNoProcess),
        L('dx_m04_0905_liberty_cruiser', "They're making a run for it. All fighter wings: break formation and pursue.", R.RuleDefaultNoProcess),

        # Миссия 7
        L('dx_m07_1230_rheinland_battleship', 'This is the Rheinland Battleship Schiller. Cut your engines and deactivate your weapons system. Prepare to be boarded.', R.RuleDefaultNoProcess),
        L('dx_m07_1260_rheinland_battleship', 'To all ships: we have unidentified targets on an intercept course.', R.RuleDefaultNoProcess),
        L('dx_m07_1270_rheinland_battleship', 'All fighter wings: break and attack!', R.RuleDefaultNoProcess),
        L('dx_m07_1310_rheinland_battleship', 'All hands to emergency stations!', R.RuleDefaultNoProcess),
        L('dx_m07_1330_rheinland_battleship', "Our reactor is hit! We're losing containment! Ahhhhhhh!", R.RuleDefaultNoProcess),

        # Миссия 13
        L('dx_m13_0130_alpha_leader', "This is Alpha Leader, Colonel Zane. Beta and Delta have been holding ground but we're taking steady losses.", R.RuleDefaultNoProcess),
        L('dx_m13_0200_alpha_leader', 'This is Alpha, engaging the enemy.', R.RuleDefaultNoProcess),
        L('dx_m13_0220_alpha_leader', "We're engaging the battleship!", R.RuleDefaultNoProcess),
    ],

    'pilot_f_leg_m01': [
        # Миссия 2
        L('dx_m02_0730_zeta', 'Gamma 6. This is Navy Patrol, Zeta 1. Proceeding to your location. Over.', R.RuleDefaultNoProcess),
        L('dx_m02_0790_zeta', "I'm picking something up on my scanners.", R.RuleDefaultNoProcess),
        L('dx_m02_0810_zeta', 'Gamma 6, this is Patrol Zeta 1. Ready to engage!', R.RuleDefaultNoProcess),
        L('dx_m02_0830_zeta', 'Acknowledged. This is Zeta leader. Engage Rogue fighters.', R.RuleDefaultNoProcess),
        L('dx_m02_0951_zeta', "Don't mention it.", R.RuleDefaultNoProcess),

        # Миссия 7
        L('dx_m07_1290_razor_1', 'Get clear!', R.RuleDefaultNoProcess),
        L('dx_m07_1340_razor_1', "Bull's eye! All units engage! Hit them fast and hit them hard!", R.RuleDefaultNoProcess),
        L('dx_m07_1370_razor_1', 'This is Razor Leader: concentrate your fire on the heavy cruiser.', R.RuleDefaultNoProcess),
        L('dx_m07_1400_razor_1', 'Professor Quintaine, Colonel Kress sent us to help you...', R.RuleDefaultNoProcess),
        L('dx_m07_1420_razor_1', "No time to explain – we're uploading coordinates. Professor, you and the freighter have to fly there as quickly as you can, we'll try to hold off the Rheinland fleet.", R.RuleDefaultNoProcess),
        L('dx_m07_1430_razor_1', 'Quintaine escorts, we could use your help. Engage the Rheinland ships. We have to buy the Professor time to get away!', R.RuleDefaultNoProcess),
        L('dx_m07_1470_razor_1', "They're cloaking!", R.RuleDefaultNoProcess),
        L('dx_m07_1480_razor_1', 'We have them on the run!', R.RuleDefaultNoProcess),
        L('dx_m07_1500_razor_1', 'Excellent! All fighters: disengage and return home.', R.RuleDefaultNoProcess),
        L('dx_m07_1520_razor_1', 'The bartender on Shinkaku contacted us. Kress immediately sent us to find you.', R.RuleDefaultNoProcess),
        L('dx_m07_1530_razor_1', 'Rheinland ships have been spotted in this system for several days now. When we heard that Quintaine was on Shinkaku, we knew he would likely run into trouble.', R.RuleDefaultNoProcess),
        L('dx_m07_1550_razor_1', 'We should be safe now, but we need to keep moving. The jump-hole to Tau-23 is near.', R.RuleDefaultNoProcess),
        L('dx_m07_1570_razor_1', "Yes. Colonel Kress is currently a guest of the Outcasts. He'll be pleased to see you, Professor.", R.RuleDefaultNoProcess),
        L('dx_m07_1580_razor_1', "There's the jump-hole.", R.RuleDefaultNoProcess),
        L('dx_m07_1590_razor_1', "It's not far from here to the base. I'm uploading the coordinates.", R.RuleDefaultNoProcess),
        L('dx_m07_1610_razor_1', "We're in Tau-23. Not too many people know about this system. It's fully within the Barrier. Both BMM and IMG are maintaining bases here since rich deposits of Beryllium and Niobium have been found.", R.RuleDefaultNoProcess),
        L('dx_m07_1630_razor_1', "This is Razor One. We're bringing a visitor to Colonel Kress. We're expected.", R.RuleDefaultNoProcess),
        L('dx_m07_1650_razor_1', 'Professor, land on the base. Kress is awaiting your arrival.', R.RuleDefaultNoProcess),
        L('dx_m07_1660_razor_1', "Colonel Kress asked me to escort you out of this system. What's your destination?", R.RuleDefaultNoProcess),
        L('dx_m07_1680_razor_1', "You're lucky, there's a jump-hole nearby that will get you there in no time.", R.RuleDefaultNoProcess),
        L('dx_m07_1710_razor_1', 'This is where we part ways. This jump-hole leads directly to Kyushu. Best of luck to ya!', R.RuleDefaultNoProcess),

        # Миссия 8
        L('dx_m08_0510_transport', 'We lost two of our men, Sensei, but it was worth it. The cargo pods are full of gold, diamonds and thousands of artefacts.', R.RuleDefaultNoProcess),
        L('dx_m08_0530_transport', "We're taking damage!", R.RuleDefaultNoProcess),
        L('dx_m08_0540_transport', "We're hit! We've lost pressure in one compartment. We cannot take much more damage!", R.RuleDefaultNoProcess),
        L('dx_m08_0550_transport', 'Four hostiles dead ahead, Sensei!', R.RuleDefaultNoProcess),

        # Миссия 9
        L('dx_m09_0420_dragon_2', 'Tekagi will use whatever means he has at his disposal to stop us.', R.RuleDefaultNoProcess),
        L('dx_m09_0440_dragon_2', 'You and Mr Trent should approach from beneath the base. Located there is a large cylindrical stabiliser used to reinforce the structure of the planetoid. The safest approach would be through this opening. We will attempt to occupy his forces and draw them away from the base. That should buy you enough time to break in... hopefully unnoticed.', R.RuleDefaultNoProcess),
        L('dx_m09_0500_dragon_2', 'Dragons, engage!', R.RuleDefaultNoProcess),
        L('dx_m09_0510_dragon_2', 'Damn it! Lieutenant Ozu, make your run.', R.RuleDefaultNoProcess),
        L('dx_m09_0520_dragon_2', "We lost another ship. Ozu, you have to get into the arch now, we can't hold them back!", R.RuleDefaultNoProcess),
        L('dx_m09_0540_dragon_2', "We're being picked off like flies. Ozu, you have to hurry!", R.RuleDefaultNoProcess),
        L('dx_m09_0550_dragon_2', "We can't withstand this firepower much longer. Hurry!", R.RuleDefaultNoProcess),

        # Миссия 10
        L('dx_m10_0340b_bundschuh_a', "Can't keep it together-!", R.RuleDefaultNoProcess),
        L('dx_m10_0350b_bundschuh_b', 'My stabilisers!', R.RuleDefaultNoProcess),
        L('dx_m10_0360b_bundschuh_c', 'Long live–', R.RuleDefaultNoProcess),
        L('dx_m10_0382b_bundschuh_d', "Herr Botzler, the Rheinland battleships are keeping us away from the installation. We can't get a good shot.", R.RuleDefaultNoProcess),
        L('dx_m10_0400b_bundschuh_d', "Can't stay on target–", R.RuleDefaultNoProcess),
        L('dx_m10_0410b_bundschuh_e', "Too many fighters, can't shake–", R.RuleDefaultNoProcess),
    ],

    'pilot_f_leg_f01': [
        # Миссия 1
        L('dx_m01_0450_transport1', 'Roger, Gamma 6, this is the USV Brandt. Pre-launch checks have been completed.', R.RuleDefaultNoProcess),
        L('dx_m01_0455_transport1', 'We heard the news about Schultzky. What happened?', R.RuleDefaultNoProcess),
        L('dx_m01_0490_transport1', 'Check. This is Transport Leader, all ships are in position and we show green status.', R.RuleDefaultNoProcess),
        L('dx_m01_0500_transport1', "Let's hope for the best. Several convoys have come under attack in recent weeks. The Rogue problem has got out of control in this area.", R.RuleDefaultNoProcess),
        L('dx_m01_0520_transport1', 'Activation sequence completed. Lane jump initiated.', R.RuleDefaultNoProcess),
        L('dx_m01_0530_transport1', 'Alert! Trade lane disruption detected!', R.RuleDefaultNoProcess),
        L('dx_m01_0560_transport1', "Transport 2 is down. We've got to get out of here!", R.RuleDefaultNoProcess),
        L('dx_m01_0580_transport1', "Couldn't agree more! The trade lane is back up. Let's– Wait! Radar shows new targets! Gamma 6, we have to make a run for it!", R.RuleDefaultNoProcess),
        L('dx_m01_0660_transport1', "Barely. That was close! Thanks for getting us here in one piece, Gamma 6. We almost didn't make it.", R.RuleDefaultNoProcess),
        L('dx_m01_0680_transport1', "Now it's your turn to reel them in, King. We're gonna unload our cargo. Remember our bargain.", R.RuleDefaultNoProcess),
        L('dx_m01_0682_transport1', 'Understood. Transport Leader out.', R.RuleDefaultNoProcess),

        # Миссия 3
        L('dx_m03_0700_gamma_1', 'Commander Zane, this is Gamma 1 from San Diego.', R.RuleDefaultNoProcess),
        L('dx_m03_0720_gamma_1', 'Acknowledged! Engaging!', R.RuleDefaultNoProcess),
        L('dx_m03_0730_gamma_1', 'Radar is clear!', R.RuleDefaultNoProcess),
        L('dx_m03_0750_gamma_1', 'Acknowledged!', R.RuleDefaultNoProcess),
        L('dx_m03_0860_gamma_1', 'We got here as soon as we could.', R.RuleDefaultNoProcess),

        # Миссия 6
        L('dx_m06_0370_albertson', "It's an ambush!", R.RuleDefaultNoProcess),
        L('dx_m06_0381_albertson', "Perez and Wallace, protect Quintaine. Mr Trent, let's take down the gunship.", R.RuleDefaultNoProcess),
        L('dx_m06_0382_albertson', 'We got one of their fighters.', R.RuleDefaultNoProcess),
        L('dx_m06_0384_albertson', 'The last fighter is down!', R.RuleDefaultNoProcess),
        L('dx_m06_0385_albertson', "That was close! Let's get out of here. Mr Trent, take the lead.", R.RuleDefaultNoProcess),
        L('dx_m06_0610_albertson', 'Quintaine is taking hits!', R.RuleDefaultNoProcess),
        L('dx_m06_0615_albertson', 'They got Perez.', R.RuleDefaultNoProcess),
        L('dx_m06_1260_albertson', "I think we're in luck. The intermittent jump-hole to Leeds is phase-aligned right now. We should be able to take it safely. I'm uploading the coordinates. Mr Trent, you take point.", R.RuleDefaultNoProcess),
        L('dx_m06_1410_albertson', "Great. Let's get out of here.", R.RuleDefaultNoProcess),
        L('dx_m06_1460_albertson', 'Trent, where are you going? We have to get out of here before they get us cornered.', R.RuleDefaultNoProcess),
        L('dx_m06_1470_albertson', "Quintaine, let's lose this jerk. He's got a death wish.", R.RuleDefaultNoProcess),
        L('dx_m06_1480_albertson', "We'll be at Planet Leeds before you know it, Professor.", R.RuleDefaultNoProcess),
        L('dx_m06_1491_albertson', 'Mr Trent, you have the coordinates to Leeds. Take point.', R.RuleDefaultNoProcess),
        L('dx_m06_2000_albertson', "Wallace is down! It's looking grim!", R.RuleDefaultNoProcess),
        L('dx_m06_2010_albertson', 'Target the nearest fighter. We can win this one. We have to.', R.RuleDefaultNoProcess),
        L('dx_m06_2020_albertson', "There's the jump-hole... Damn! Enemy ships jumping in, they've seen us!", R.RuleDefaultNoProcess),
        L('dx_m06_2030_albertson', "That's one down. Don't let them near Quintaine!", R.RuleDefaultNoProcess),
        L('dx_m06_2040_albertson', "Quintaine ship can't take much more damage! Cover the transport!", R.RuleDefaultNoProcess),

        # Миссия 11
        L('dx_m11_0325_lsf', "Colonel Zane, we've been expecting you. Captain Walker is waiting for you inside.", R.RuleDefaultNoProcess),
        L('dx_m11_0480b_lnc2', 'Protect the jump-gate at all cost!', R.RuleDefaultNoProcess),

        # Миссия 13
        L('dx_m13_0132_beta_leader', "Beta Leader here! We're going in.", R.RuleDefaultNoProcess),
        L('dx_m13_0180_beta_leader', 'Colonel Zane. This is Beta Leader. A large Nomad ship just uncloaked in our sector!', R.RuleDefaultNoProcess),
        L('dx_m13_0210_beta_leader', "Understood. We're going in.", R.RuleDefaultNoProcess),
        L('dx_m13_0230_beta_leader', "I can't make out a command centre. What is our primary target?", R.RuleDefaultNoProcess),
    ],

    'pilot_f_ill_m01': [
        # Миссия 8
        L('dx_m08_0260_dragon', "The transport is still docking with Yukawa, Ozu-sensei, but it looked like they were about to leave. I counted multiple heavy weapon platforms and strong fighter protection. It won't be easy.", R.RuleDefaultNoProcess),
        L('dx_m08_0360_dragon', 'Dragon Two, ready!', R.RuleDefaultNoProcess),
    ],

    'pilot_f_ill_m02': [
        # Миссия 4
        L('dx_m04_1070_lanehacker_1', 'Bounty Hunters ships: cease fire! These two are under the protection of the Lane Hackers.', R.RuleDefaultNoProcess),
        L('dx_m04_1090_lanehacker_1', 'You leave us no choice – all ships, open fire!', R.RuleDefaultNoProcess),
        L('dx_m04_1120_lanehacker_1', "We've got to get out of here. Everybody is looking for you. Uploading a waypoint to your Neural Net! Come with us!", R.RuleDefaultNoProcess),
        L('dx_m04_1140_lanehacker_1', 'The enemies of Liberty are our friends.', R.RuleDefaultNoProcess),
        L('dx_m04_1170_lanehacker_1', "We're maintaining a base in the asteroid field nearby. The Navy isn't aware of its existence. It's the only safe place for you right now.", R.RuleDefaultNoProcess),
        L('dx_m04_1180_lanehacker_1', 'This is Delta Wing. We found them. Repeat: we found them.', R.RuleDefaultNoProcess),
    ],
}
