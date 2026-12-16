from world.names import *
from world.equipment import Equipment
from world.weapon import Weapon


MODEL_NAME = '{kind} {model}'

MARK_NAMES = {
    1: 'Type A',
    2: 'Type B',
    3: 'Type C',
    4: 'Type D',
    5: 'Type E',
}

SHIP_SHORT = {
    Equipment.SHIPCLASS_FIGHTER: 'CL',
    Equipment.SHIPCLASS_ELITE: 'CH',
    Equipment.SHIPCLASS_FREIGHTER: 'TR',
}

SHIP_CLASS = {
    Equipment.SHIPCLASS_FIGHTER: 'Chasseurs légers',
    Equipment.SHIPCLASS_ELITE: 'Chasseurs lourds',
    Equipment.SHIPCLASS_FREIGHTER: 'Transporteurs',
}

RESTRICTIONS = {
    Equipment.SHIPCLASS_FIGHTER: 'Réservé aux chasseurs légers.',
    Equipment.SHIPCLASS_ELITE: 'Réservé aux chasseurs lourds.',
    Equipment.SHIPCLASS_FREIGHTER: 'Réservé aux transporteurs et aux CSV.',
}

EFFICIENCY = {
    Weapon.EQUIP_MAIN: 'Militaire',
    Weapon.EQUIP_PIRATE: 'Professionnel',
    Weapon.EQUIP_CIV: 'Civil',
}

ENGINE_SHORT = 'Mot.'
ENGINE_FULL = 'Moteur'

ENGINE_NAMES = {
    RH_MAIN: 'Henkel',
    RH_CIV: 'Horch',
    RH_PIRATE: 'Schenker',
    LI_MAIN: 'Continental',
    LI_CIV: 'Willis',
    LI_PIRATE: 'Norton',
    BR_MAIN: 'McRae',
    BR_CIV: 'Oskari',
    BR_PIRATE: 'Whitelink',
    KU_MAIN: 'Nakajima',
    KU_CIV: 'Harima',
    KU_PIRATE: 'Nippon',
    CO_ORDER: 'Cronos',
    CO_CORSAIR: 'Tramon',
    CO_OUTCAST: 'Gispacart',
}

ENGINE_FEATURES = {
    FACTION_RH: 'Rhénanie · Poussée latérale et arrière doublée, mais vitesse en postcombustion réduite de 10 %.',
    FACTION_LI: 'Liberté · Vitesse de croisière accrue de 5 %, mais temps de charge plus long.',
    FACTION_BR: 'Bretonie · Vitesse de vol normal accrue de 10 %, mais vitesses latérale et arrière les plus faibles.',
    FACTION_KU: 'Kusari · Vitesse en postcombustion accrue de 10 %, mais vitesse maximale en vol normal réduite de 5 %.',
    FACTION_CO: 'Mondes frontaliers · La charge de croisière prend 2 secondes de moins, mais la consommation augmente de 10 % en vol normal et en croisière.',
}

POWER_SHORT = 'Gén.'
POWER_FULL = 'Générateur'

POWER_NAMES = {
    RH_MAIN: 'Heisenberg',
    RH_CIV: 'Geiger',
    RH_PIRATE: 'Döpel',
    LI_MAIN: 'Fermi',
    LI_CIV: 'Compton',
    LI_PIRATE: 'Seaborg',
    BR_MAIN: 'Rutherford',
    BR_CIV: 'Soddy',
    BR_PIRATE: 'Chadwick',
    KU_MAIN: 'Genkai',
    KU_CIV: 'Ikata',
    KU_PIRATE: 'Omagawa',
    CO_ORDER: 'Jupiter',
    CO_CORSAIR: 'Trillo',
    CO_OUTCAST: 'Confrentes',
}

POWER_FEATURES = {
    FACTION_RH: 'Rhénanie · Capacité énergétique accrue de 10 %.',
    FACTION_LI: 'Liberté · Réserve d’énergie de postcombustion accrue de 50 %.',
    FACTION_BR: 'Bretonie · Capacité et vitesse de recharge accrues de 5 %, mais réserve de postcombustion réduite d’un tiers.',
    FACTION_KU: 'Kusari · Recharge d’énergie 10 % plus rapide.',
    FACTION_CO: 'Mondes frontaliers · Recharge de la postcombustion 33 % plus rapide.',
}

SHIELD_SHORT = 'Bouclier'
SHIELD_FULL = 'Bouclier'

SHIELD_NAMES = {
    RH_MAIN: 'Bastion',
    RH_CIV: 'Rampart',
    RH_PIRATE: 'Palisade',
    LI_MAIN: 'Protector',
    LI_CIV: 'Sentry',
    LI_PIRATE: 'Sentinel',
    BR_MAIN: 'Brigantine',
    BR_CIV: 'Armet',
    BR_PIRATE: 'Cuisse',
    KU_MAIN: 'Barrier',
    KU_CIV: 'Amulet',
    KU_PIRATE: 'Pourpoint',
    CO_ORDER: 'Champion',
    CO_CORSAIR: 'Doublet',
    CO_OUTCAST: 'Morion',
}

SHIELD_FEATURES = {
    FACTION_RH: 'Rhénanie · Capacité accrue de 10 %, mais régénération 10 % plus énergivore.',
    FACTION_LI: 'Liberté · La régénération consomme 25 % d’énergie en moins.',
    FACTION_BR: 'Bretonie · Le bouclier se réactive 2 secondes plus tôt.',
    FACTION_KU: 'Kusari · Régénération 10 % plus rapide, mais consommation permanente accrue de 25 %.',
    FACTION_CO: 'Mondes frontaliers · Consommation permanente réduite de 40 %, mais capacité et vitesse de régénération réduites de 10 %.',
}

THRUSTER_NAMES = {
    RH_MAIN: 'Propulseur Zwei',
    RH_CIV: 'Propulseur Null',
    RH_PIRATE: 'Propulseur Eins',
    LI_MAIN: 'Propulseur Gamma',
    LI_CIV: 'Propulseur Alpha',
    LI_PIRATE: 'Propulseur Bêta',
    BR_MAIN: 'Propulseur avancé',
    BR_CIV: 'Propulseur standard',
    BR_PIRATE: 'Propulseur amélioré',
    KU_MAIN: 'Propulseur type C',
    KU_CIV: 'Propulseur type A',
    KU_PIRATE: 'Propulseur type B',
    CO_ORDER: 'Propulseur d’élite',
    CO_CORSAIR: 'Propulseur lourd',
    CO_OUTCAST: 'Propulseur surchargé',
}

THRUSTER_FEATURES = {
    FACTION_RH: 'Rhénanie · Vitesse supérieure, mais consommation accrue.',
    FACTION_LI: 'Liberté · Protection accrue de 50 % contre les explosions de missiles, de mines et d’autres munitions.',
    FACTION_BR: 'Bretonie · Vitesse plus faible, mais consommation nettement réduite.',
    FACTION_KU: 'Kusari · Consommation légèrement réduite.',
    FACTION_CO: 'Mondes frontaliers · Vitesse élevée, mais consommation nettement accrue.',
}

ARMOR_NAMES = {
    RH_MAIN: 'Blindage Vanguard',
    RH_CIV: 'Blindage Revenge',
    RH_PIRATE: 'Blindage Condor',
    LI_MAIN: 'Blindage Express',
    LI_CIV: 'Blindage Ceradin',
    LI_PIRATE: 'Blindage Point Black',
    BR_MAIN: 'Blindage Rabintex',
    BR_CIV: 'Blindage Integris',
    BR_PIRATE: 'Blindage Protect-Tex',
    KU_MAIN: 'Blindage Aramid',
    KU_CIV: 'Blindage Granite',
    KU_PIRATE: 'Blindage Corundum',
    CO_ORDER: 'Armure de Mars',
    CO_CORSAIR: 'Armure de plaques',
    CO_OUTCAST: 'Blindage en Kevlar',
}

ARMOR_FEATURES = {
    FACTION_RH: 'Rhénanie · Renforcement modéré de la coque pour un faible encombrement.',
    FACTION_LI: 'Liberté · Bon compromis entre protection de la coque et place occupée en soute.',
    FACTION_BR: 'Bretonie · Excellente protection de la coque, mais encombrement important.',
    FACTION_KU: 'Kusari · Protection de la coque la plus faible, mais encombrement minimal.',
    FACTION_CO: 'Mondes frontaliers · Protection maximale de la coque au prix d’un encombrement important.',
}

ENGINE_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Les chasseurs légers passent en croisière le plus rapidement.',
    Equipment.SHIPCLASS_ELITE: 'Les chasseurs lourds se déplacent plus vite latéralement et en marche arrière.',
    Equipment.SHIPCLASS_FREIGHTER: 'Les transporteurs gagnent 5 % de vitesse en croisière, mais la charge prend 1 seconde de plus.',
}

SHIELD_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Les boucliers des chasseurs légers résistent mieux aux tirs des stations et des vaisseaux de ligne.',
    Equipment.SHIPCLASS_ELITE: None,
    Equipment.SHIPCLASS_FREIGHTER: 'Les boucliers des transporteurs offrent 75 % de protection contre les canons antiboucliers.',
}

ENGINE_WARNING = 'Décollage impossible sans moteur !'
ENGINE_HINT = 'Appuyez sur Z pour couper le moteur et suspendre sa consommation d’énergie.'
POWER_WARNING = 'Décollage impossible sans générateur !'
SHIELD_HINT = 'Un bouclier chargé consomme moins qu’un bouclier désactivé ou en cours de recharge.'
THRUSTER_HINT = 'La postcombustion est moins rapide avec un moteur rhénan et plus rapide avec un moteur de Kusari.'
ARMOR_HINT = 'Le blindage renforce l’efficacité des nanorobots.'
SPEED = 'Vitesse: {speed}'
VOLUME = 'Volume en soute: {volume}'

GUNS = {
    'dtr_lightgun': ('Vipère cornue', 'Canon léger (Rebelles de Dietrich)'),
    'dtr_heavygun': ('Baiser de feu', 'Canon lourd (Rebelles de Dietrich)'),
    'dtr_shieldgun': ('Goedendag', 'Canon antibouclier (Rebelles de Dietrich)'),
    'rh_lightgun': ('Crotale', 'Canon léger (Rhénanie)'),
    'rh_heavygun': ('Malédiction ardente', 'Canon lourd (Rhénanie)'),
    'rh_civgun': ('Rayon stellaire', 'Canon civil (Rhénanie)'),
    'rh_huntergun': ('Lame furtive', 'Canon de chasseur de primes (Rhénanie)'),
    'rh_pirategun': ('Couleuvre', 'Canon pirate (Rhénanie)'),
    'rh_hessiangun': ('Éclair rouge', 'Canon (Hessois)'),
    'rh_junkergun': ('Vautour', 'Canon (Ferrailleurs)'),
    'rh_shieldgun': ('Éblouisseur', 'Canon antibouclier (Rhénanie)'),
    'li_lightgun': ('Vengeance', 'Canon léger (Liberté)'),
    'li_heavygun': ('Marteau de magma', 'Canon lourd (Liberté)'),
    'li_civgun': ('Justice', 'Canon civil (Liberté)'),
    'li_huntergun': ('Winchester', 'Canon de chasseur de primes (Liberté)'),
    'li_pirategun': ('Azraël', 'Canon pirate (Liberté)'),
    'li_roguegun': ('Vassago', 'Canon (Rogues de Liberté)'),
    'li_starlinegun': ('As de la gâchette', 'Canon (Bande de Starline)'),
    'li_shieldgun': ('Lame de lave', 'Canon antibouclier (Liberté)'),
    'br_lightgun': ('Dissolveur', 'Canon léger (Bretonie)'),
    'br_heavygun': ('Rail céleste', 'Canon lourd (Bretonie)'),
    'br_civgun': ('Point éclair', 'Canon civil (Bretonie)'),
    'br_huntergun': ('Éventreur', 'Canon de chasseur de primes (Bretonie)'),
    'br_pirategun': ('Scorpion', 'Canon pirate (Bretonie)'),
    'br_xenosgun': ('Tarentule', 'Canon (Xénos)'),
    'br_iragun': ('Voleur de matière', 'Canon (Séparatistes irlandais)'),
    'br_shieldgun': ('Rail solaire', 'Canon antibouclier (Bretonie)'),
    'ku_lightgun': ('Coup de tonnerre', 'Canon léger (Kusari)'),
    'ku_heavygun': ('Désinfecteur', 'Canon lourd (Kusari)'),
    'ku_civgun': ('Hélios', 'Canon civil (Kusari)'),
    'ku_huntergun': ('Furie', 'Canon de chasseur de primes (Kusari)'),
    'ku_pirategun': ('Tantō', 'Canon pirate (Kusari)'),
    'ku_shinobigun': ('Ninjatō', 'Canon (Shinobi)'),
    'ku_dragongun': ('Wakizashi', 'Canon (Dragons de sang)'),
    'ku_shieldgun': ('Affaiblisseur', 'Canon antibouclier (Kusari)'),
    'or_lightgun': ('Cerbère', 'Canon léger (Ordre)'),
    'or_heavygun': ('Onyx', 'Canon lourd (Ordre)'),
    'bw_corsairgun': ('Salamanque', 'Canon (Corsaires)'),
    'bw_shieldgun': ('Rapière', 'Canon antibouclier (Mondes frontaliers)'),
    'bw_outcastgun': ('Guivre', 'Canon (Parias)'),
    'bw_civgun': ('Angelito', 'Canon civil (Mondes frontaliers)'),
    'bw_pirategun': ('Dragon', 'Canon pirate (Mondes frontaliers)'),
    'asf_lightgun': ('Crotale diamantin', 'Canon lourd (ASF)'),
    'asf_heavygun': ('Crotale diamantin', 'Canon lourd (ASF)'),
}

GUN_RATES = {
    Weapon.REFIRE_RATE_10: 'Cadence maximale, dégâts par tir minimaux.',
    Weapon.REFIRE_RATE_8: 'Cadence élevée, faibles dégâts par tir.',
    Weapon.REFIRE_RATE_6: 'Cadence accrue, dégâts par tir légèrement réduits.',
    Weapon.REFIRE_RATE_4: 'Cadence et dégâts par tir modérés.',
    Weapon.REFIRE_RATE_3: 'Dégâts par tir accrus, cadence légèrement réduite.',
    Weapon.REFIRE_RATE_2: 'Dégâts par tir élevés, cadence faible.',
    Weapon.REFIRE_RATE_1: 'Dégâts par tir maximaux, cadence minimale.',
}

GUN_FEATURES = {
    FACTION_RH: 'Rhénanie · Portée accrue.',
    FACTION_LI: 'Liberté · Meilleure résistance aux explosions de missiles, de mines et d’autres munitions.',
    FACTION_BR: 'Bretonie · Boîtier renforcé de 50 %.',
    FACTION_KU: 'Kusari · Dégâts aux boucliers accrus de 10 %.',
    FACTION_CO: 'Mondes frontaliers · Consommation d’énergie réduite de 10 %.',
}

GAS_HINT = 'Liquéfie efficacement les nuages de gaz.'
SHIELD_GUN_HINT = 'Inflige de lourds dégâts aux boucliers sans endommager la coque.'

LAUNCHERS = {
    MAIN_MISSILE: {
        FACTION_RH: ('Destructeur', 'Lance-missiles standard (Rhénanie)'),
        FACTION_LI: ('Javelot', 'Lance-missiles standard (Liberté)'),
        FACTION_BR: ('Mortier', 'Lance-missiles standard (Bretonie)'),
        FACTION_KU: ('Catapulte', 'Lance-missiles standard (Kusari)'),
        FACTION_CO: ('Dard', 'Lance-missiles standard (Mondes frontaliers)'),
    },
    FAST_MISSILE: {
        FACTION_RH: ('Chasseur', 'Lance-missiles rapides (Rhénanie)'),
        FACTION_LI: ('Traqueur', 'Lance-missiles rapides (Liberté)'),
        FACTION_BR: ('Ribaudequin', 'Lance-missiles rapides (Bretonie)'),
        FACTION_KU: ('Baliste', 'Lance-missiles rapides (Kusari)'),
        FACTION_CO: ('Traqueur de feu', 'Lance-missiles rapides (Mondes frontaliers)'),
    },
    MAIN_SUPER_MISSILE: {
        FACTION_RH: ('Suppresseur', 'Lance-missiles légendaire (Rhénanie)'),
        FACTION_LI: ('Tomahawk', 'Lance-missiles légendaire (Liberté)'),
        FACTION_BR: ('Bombarde', 'Lance-missiles légendaire (Bretonie)'),
        FACTION_KU: ('Trébuchet', 'Lance-missiles légendaire (Kusari)'),
        FACTION_CO: ('Lancier', 'Lance-missiles légendaire (Mondes frontaliers)'),
    },
    SHIELD_MISSILE: {
        FACTION_RH: ('Paralyseur', 'Lance-missiles antiboucliers (Rhénanie)'),
        FACTION_LI: ('Maverick', 'Lance-missiles antiboucliers (Liberté)'),
        FACTION_BR: ('Couleuvrine', 'Lance-missiles antiboucliers (Bretonie)'),
        FACTION_KU: ('Arbalète', 'Lance-missiles antiboucliers (Kusari)'),
        FACTION_CO: ('Traqueur nocturne', 'Lance-missiles antiboucliers (Mondes frontaliers)'),
    },
    CD_MISSILE: {
        FACTION_RH: ('Guêpe', 'Perturbateur de croisière (Rhénanie)'),
        FACTION_LI: ('Aiguillon', 'Perturbateur de croisière (Liberté)'),
        FACTION_BR: ('Fauconneau', 'Perturbateur de croisière (Bretonie)'),
        FACTION_KU: ('Harpon', 'Perturbateur de croisière (Kusari)'),
        FACTION_CO: ('Frelon', 'Perturbateur de croisière (Mondes frontaliers)'),
    },
    TORPEDO_MISSILE: {
        FACTION_RH: ('Dévastateur', 'Lance-torpilles (Rhénanie)'),
        FACTION_LI: ('Tueur d’étoiles', 'Lance-torpilles (Liberté)'),
        FACTION_BR: ('Basilic', 'Lance-torpilles (Bretonie)'),
        FACTION_KU: ('Onagre', 'Lance-torpilles (Kusari)'),
        FACTION_CO: ('Tueur de soleils', 'Lance-torpilles (Mondes frontaliers)'),
    },
    MINE_CIV: {
        FACTION_RH: ('Tarière', 'Mouilleur de mines (Rhénanie)'),
        FACTION_LI: ('Découpeur', 'Mouilleur de mines (Liberté)'),
        FACTION_BR: ('Drone', 'Mouilleur de mines (Bretonie)'),
        FACTION_KU: ('Chercheur', 'Mouilleur de mines (Kusari)'),
        FACTION_CO: ('Souricière', 'Mouilleur de mines (Mondes frontaliers)'),
    },
    MINE_PROF: {
        FACTION_RH: ('Foreur', 'Mouilleur de mines (Rhénanie)'),
        FACTION_LI: ('Rasoir', 'Mouilleur de mines (Liberté)'),
        FACTION_BR: ('Multirotor', 'Mouilleur de mines (Bretonie)'),
        FACTION_KU: ('Chien de garde', 'Mouilleur de mines (Kusari)'),
        FACTION_CO: ('Tapette à mouches', 'Mouilleur de mines (Mondes frontaliers)'),
    },
    MINE_MIL: {
        FACTION_RH: ('Hurleur', 'Mouilleur de mines (Rhénanie)'),
        FACTION_LI: ('Éventreur', 'Mouilleur de mines (Liberté)'),
        FACTION_BR: ('Dédale', 'Mouilleur de mines (Bretonie)'),
        FACTION_KU: ('Prédateur', 'Mouilleur de mines (Kusari)'),
        FACTION_CO: ('Piège à ours', 'Mouilleur de mines (Mondes frontaliers)'),
    },
}

LAUNCHER_KINDS = {
    MAIN_MISSILE: 'Missile',
    FAST_MISSILE: 'Missile',
    MAIN_SUPER_MISSILE: 'Missile',
    SHIELD_MISSILE: 'Missile',
    CD_MISSILE: 'Perturbateur',
    TORPEDO_MISSILE: 'Torpille',
    MINE_CIV: 'Mine',
    MINE_PROF: 'Mine',
    MINE_MIL: 'Mine',
}

LAUNCHER_INFO = {
    MAIN_MISSILE: 'Missile équilibré de vitesse et de puissance moyennes.',
    FAST_MISSILE: 'Ce missile est plus rapide mais inflige moins de dégâts.',
    MAIN_SUPER_MISSILE: 'Missile légendaire aux bonus de faction renforcés.',
    SHIELD_MISSILE: 'Missile léger conçu pour désactiver les boucliers ennemis.',
    CD_MISSILE: 'Ce missile léger intercepte les missiles ennemis et désactive les moteurs de croisière. Seuls les chasseurs peuvent emporter ce perturbateur.',
    TORPEDO_MISSILE: 'Cette torpille peu maniable inflige de lourds dégâts à la coque. Seuls les chasseurs lourds peuvent l’emporter.',
    MINE_CIV: 'Mine civile de défense contre les pirates.',
    MINE_PROF: 'Mine de combat professionnelle pour barrer la route à l’ennemi.',
    MINE_MIL: 'Mine lourde des forces armées régulières.',
}

LAUNCHER_FEATURES = {
    FACTION_RH: 'Rhénanie · Un tiers de munitions en plus.',
    FACTION_LI: 'Liberté · Rayon d’explosion accru de 20 %.',
    FACTION_BR: 'Bretonie · Dégâts accrus.',
    FACTION_KU: 'Kusari · Rechargement accéléré d’un tiers.',
    FACTION_CO: 'Mondes frontaliers · 25 % de chances d’infliger 40 % de dégâts supplémentaires.',
}

EXPLOSION_INFO = (
    'Missiles, mines et torpilles sont particulièrement efficaces pour extraire les ressources des astéroïdes et des débris spatiaux. '
    'Ils infligent des dégâts supplémentaires aux points faibles des vaisseaux de ligne et aux composants vulnérables des stations. '
    'Leur efficacité est moindre contre les composants des chasseurs et autres petits vaisseaux.'
)
AMMO_NAME = 'Munitions'
AMMO_FULL = 'Munitions pour {name}'
AMMO_LIMIT = 'Réserve de munitions : {limit}'
AMMO_REQUIRED = '*Nécessite des munitions de type {name}.'
AMMO_USE = 'Munitions requises pour {name}.'

COUNTERMEASURES = {
    1: ('Leurre', 'Lance-leurres de base'),
    2: ('Leurre modifié', 'Lance-leurres modifié'),
    3: ('Leurre amélioré', 'Lance-leurres amélioré'),
    4: ('Leurre avancé', 'Lance-leurres avancé'),
    5: ('Leurre d’élite', 'Lance-leurres d’élite'),
}

COUNTERMEASURE_INFO = 'Détourne les missiles ennemis. À utiliser en cas d’alerte missile.'

SUPPLIES = {
    (REPAIR, 1): ('Nanorobots', 'Lot de nanorobots', 'Nanorobots de réparation rapide de la coque.'),
    (BATTERY, 1): ('Batteries de bouclier', 'Lot de batteries de bouclier', 'En cas d’urgence, ces batteries rechargent le bouclier sans attendre sa régénération.'),
}

DEVICES = {
    'cloak_msn6': ('Camouflage (jetable)', 'Dispositif de camouflage à usage unique', 'Utilisable une seule fois. Attendez le signal de vos alliés pour le désactiver.'),
}

CLOAK_INFO_1 = 'Rend votre vaisseau invisible pendant une longue période.'
CLOAK_INFO_2 = 'S’installe uniquement à l’emplacement des contre-mesures.'
CLOAK_INFO_3 = 'Activez ou désactivez le camouflage avec le second raccourci de « Rayon tracteur (tout) / Camouflage ». La combinaison doit inclure Ctrl.'
