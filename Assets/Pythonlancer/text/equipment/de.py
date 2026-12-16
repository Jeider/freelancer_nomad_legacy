from world.names import *
from world.equipment import Equipment
from world.weapon import Weapon


MODEL_NAME = '{model} {kind}'

MARK_NAMES = {
    1: 'Typ A',
    2: 'Typ B',
    3: 'Typ C',
    4: 'Typ D',
    5: 'Typ E',
}

SHIP_SHORT = {
    Equipment.SHIPCLASS_FIGHTER: 'LJ',
    Equipment.SHIPCLASS_ELITE: 'SJ',
    Equipment.SHIPCLASS_FREIGHTER: 'FR',
}

SHIP_CLASS = {
    Equipment.SHIPCLASS_FIGHTER: 'Leichte Jäger',
    Equipment.SHIPCLASS_ELITE: 'Schwere Jäger',
    Equipment.SHIPCLASS_FREIGHTER: 'Frachter',
}

RESTRICTIONS = {
    Equipment.SHIPCLASS_FIGHTER: 'Nur für leichte Jäger.',
    Equipment.SHIPCLASS_ELITE: 'Nur für schwere Jäger.',
    Equipment.SHIPCLASS_FREIGHTER: 'Nur für Frachter und CSV.',
}

EFFICIENCY = {
    Weapon.EQUIP_MAIN: 'Militärisch',
    Weapon.EQUIP_PIRATE: 'Professionell',
    Weapon.EQUIP_CIV: 'Zivil',
}

ENGINE_SHORT = 'Antr.'
ENGINE_FULL = 'Antrieb'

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
    FACTION_RH: 'Rheinland · Doppelter Schub seitwärts und rückwärts, aber 10 % weniger Geschwindigkeit mit Nachbrenner.',
    FACTION_LI: 'Liberty · 5 % höhere Reisegeschwindigkeit, aber längere Ladezeit für den Reiseflug.',
    FACTION_BR: 'Bretonia · 10 % schneller im Normalflug, dafür die niedrigste Geschwindigkeit seitwärts und rückwärts.',
    FACTION_KU: 'Kusari · 10 % schneller mit Nachbrenner, aber 5 % weniger Höchstgeschwindigkeit im Normalflug.',
    FACTION_CO: 'Grenzwelten · Der Reiseantrieb lädt 2 Sekunden schneller, verbraucht aber im Normal- und Reiseflug 10 % mehr Energie.',
}

POWER_SHORT = 'Gen.'
POWER_FULL = 'Generator'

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
    FACTION_RH: 'Rheinland · 10 % mehr Energiekapazität.',
    FACTION_LI: 'Liberty · 50 % mehr Energiereserve für den Nachbrenner.',
    FACTION_BR: 'Bretonia · 5 % mehr Kapazität und Ladeleistung, aber ein Drittel weniger Energie für den Nachbrenner.',
    FACTION_KU: 'Kusari · Energie lädt sich 10 % schneller auf.',
    FACTION_CO: 'Grenzwelten · Die Energie für den Nachbrenner lädt sich 33 % schneller auf.',
}

SHIELD_SHORT = 'Schild'
SHIELD_FULL = 'Schild'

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
    FACTION_RH: 'Rheinland · 10 % mehr Schildkapazität, aber 10 % höherer Energiebedarf bei der Regeneration.',
    FACTION_LI: 'Liberty · 25 % weniger Energiebedarf bei der Regeneration.',
    FACTION_BR: 'Bretonia · Der Schild wird 2 Sekunden früher wieder aktiv.',
    FACTION_KU: 'Kusari · 10 % schnellere Regeneration, aber 25 % höherer Dauerverbrauch.',
    FACTION_CO: 'Grenzwelten · 40 % weniger Dauerverbrauch, aber jeweils 10 % weniger Kapazität und Regeneration.',
}

THRUSTER_NAMES = {
    RH_MAIN: 'Nachbrenner Zwei',
    RH_CIV: 'Nachbrenner Null',
    RH_PIRATE: 'Nachbrenner Eins',
    LI_MAIN: 'Nachbrenner Gamma',
    LI_CIV: 'Nachbrenner Alpha',
    LI_PIRATE: 'Nachbrenner Beta',
    BR_MAIN: 'Fortschrittlicher Nachbrenner',
    BR_CIV: 'Standardnachbrenner',
    BR_PIRATE: 'Verbesserter Nachbrenner',
    KU_MAIN: 'Nachbrenner Typ C',
    KU_CIV: 'Nachbrenner Typ A',
    KU_PIRATE: 'Nachbrenner Typ B',
    CO_ORDER: 'Elite-Nachbrenner',
    CO_CORSAIR: 'Schwerer Nachbrenner',
    CO_OUTCAST: 'Überlasteter Nachbrenner',
}

THRUSTER_FEATURES = {
    FACTION_RH: 'Rheinland · Höhere Geschwindigkeit bei höherem Energieverbrauch.',
    FACTION_LI: 'Liberty · 50 % besserer Schutz vor Explosionen von Raketen, Minen und anderer Munition.',
    FACTION_BR: 'Bretonia · Geringere Geschwindigkeit bei deutlich weniger Energieverbrauch.',
    FACTION_KU: 'Kusari · Etwas geringerer Energieverbrauch.',
    FACTION_CO: 'Grenzwelten · Hohe Geschwindigkeit bei deutlich höherem Energieverbrauch.',
}

ARMOR_NAMES = {
    RH_MAIN: 'Vanguard Panzerung',
    RH_CIV: 'Revenge Panzerung',
    RH_PIRATE: 'Condor Panzerung',
    LI_MAIN: 'Express Panzerung',
    LI_CIV: 'Ceradin Panzerung',
    LI_PIRATE: 'Point Black Panzerung',
    BR_MAIN: 'Rabintex Panzerung',
    BR_CIV: 'Integris Panzerung',
    BR_PIRATE: 'Protect-Tex Panzerung',
    KU_MAIN: 'Aramid Panzerung',
    KU_CIV: 'Granite Panzerung',
    KU_PIRATE: 'Corundum Panzerung',
    CO_ORDER: 'Marspanzerung',
    CO_CORSAIR: 'Plattenpanzerung',
    CO_OUTCAST: 'Kevlarpanzerung',
}

ARMOR_FEATURES = {
    FACTION_RH: 'Rheinland · Mäßige Verstärkung der Hülle bei geringem Platzbedarf.',
    FACTION_LI: 'Liberty · Ausgewogenes Verhältnis zwischen Hüllenschutz und Platzbedarf.',
    FACTION_BR: 'Bretonia · Hoher Hüllenschutz, nimmt aber viel Frachtraum ein.',
    FACTION_KU: 'Kusari · Geringster zusätzlicher Hüllenschutz, benötigt aber am wenigsten Frachtraum.',
    FACTION_CO: 'Grenzwelten · Stärkster Hüllenschutz bei hohem Platzbedarf.',
}

ENGINE_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Leichte Jäger wechseln am schnellsten in den Reiseflug.',
    Equipment.SHIPCLASS_ELITE: 'Schwere Jäger fliegen seitwärts und rückwärts schneller.',
    Equipment.SHIPCLASS_FREIGHTER: 'Frachter fliegen im Reiseflug 5 % schneller, benötigen aber 1 Sekunde länger zum Aufladen.',
}

SHIELD_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Schilde leichter Jäger schützen besser vor dem Feuer von Stationen und Großkampfschiffen.',
    Equipment.SHIPCLASS_ELITE: None,
    Equipment.SHIPCLASS_FREIGHTER: 'Frachterschilde bieten 75 % Schutz vor allen Schildbrechern.',
}

ENGINE_WARNING = 'Ohne Antrieb kann das Schiff nicht starten!'
ENGINE_HINT = 'Mit Z schalten Sie den Antrieb aus. Im ausgeschalteten Zustand verbraucht er keine Energie.'
POWER_WARNING = 'Ohne Generator kann das Schiff nicht starten!'
SHIELD_HINT = 'Ein voll geladener Schild verbraucht weniger Energie als ein ausgefallener oder sich aufladender Schild.'
THRUSTER_HINT = 'Der Antrieb beeinflusst die Geschwindigkeit mit Nachbrenner. Mit einem Antrieb aus Rheinland ist sie niedriger, mit einem aus Kusari höher.'
ARMOR_HINT = 'Panzerung erhöht die Wirksamkeit von Nanobots.'
SPEED = 'Geschwindigkeit: {speed}'
VOLUME = 'Frachtraum: {volume}'

GUNS = {
    'dtr_lightgun': ('Hornviper', 'Leichtes Geschütz (Dietrichs Rebellen)'),
    'dtr_heavygun': ('Feuerkuss', 'Schweres Geschütz (Dietrichs Rebellen)'),
    'dtr_shieldgun': ('Goedendag', 'Schildbrecher (Dietrichs Rebellen)'),
    'rh_lightgun': ('Klapperschlange', 'Leichtes Geschütz (Rheinland)'),
    'rh_heavygun': ('Flammenfluch', 'Schweres Geschütz (Rheinland)'),
    'rh_civgun': ('Sternenstrahl', 'Zivilgeschütz (Rheinland)'),
    'rh_huntergun': ('Schattenklinge', 'Kopfgeldjägergeschütz (Rheinland)'),
    'rh_pirategun': ('Natter', 'Piratengeschütz (Rheinland)'),
    'rh_hessiangun': ('Roter Blitz', 'Geschütz (Hessen)'),
    'rh_junkergun': ('Geier', 'Geschütz (Schrottsammler)'),
    'rh_shieldgun': ('Blender', 'Schildbrecher (Rheinland)'),
    'li_lightgun': ('Vergeltung', 'Leichtes Geschütz (Liberty)'),
    'li_heavygun': ('Magmahammer', 'Schweres Geschütz (Liberty)'),
    'li_civgun': ('Gerechtigkeit', 'Zivilgeschütz (Liberty)'),
    'li_huntergun': ('Winchester', 'Kopfgeldjägergeschütz (Liberty)'),
    'li_pirategun': ('Azrael', 'Piratengeschütz (Liberty)'),
    'li_roguegun': ('Vassago', 'Geschütz (Liberty-Schurken)'),
    'li_starlinegun': ('Revolverheld', 'Geschütz (Starline-Bande)'),
    'li_shieldgun': ('Lavaklinge', 'Schildbrecher (Liberty)'),
    'br_lightgun': ('Zersetzer', 'Leichtes Geschütz (Bretonia)'),
    'br_heavygun': ('Himmelsbahn', 'Schweres Geschütz (Bretonia)'),
    'br_civgun': ('Flammpunkt', 'Zivilgeschütz (Bretonia)'),
    'br_huntergun': ('Reißer', 'Kopfgeldjägergeschütz (Bretonia)'),
    'br_pirategun': ('Skorpion', 'Piratengeschütz (Bretonia)'),
    'br_xenosgun': ('Tarantel', 'Geschütz (Xenos)'),
    'br_iragun': ('Materiedieb', 'Geschütz (Irische Separatisten)'),
    'br_shieldgun': ('Sonnenbahn', 'Schildbrecher (Bretonia)'),
    'ku_lightgun': ('Donnerschlag', 'Leichtes Geschütz (Kusari)'),
    'ku_heavygun': ('Desinfektor', 'Schweres Geschütz (Kusari)'),
    'ku_civgun': ('Helios', 'Zivilgeschütz (Kusari)'),
    'ku_huntergun': ('Furie', 'Kopfgeldjägergeschütz (Kusari)'),
    'ku_pirategun': ('Tantō', 'Piratengeschütz (Kusari)'),
    'ku_shinobigun': ('Ninjatō', 'Geschütz (Shinobi)'),
    'ku_dragongun': ('Wakizashi', 'Geschütz (Blutdrachen)'),
    'ku_shieldgun': ('Schwächer', 'Schildbrecher (Kusari)'),
    'or_lightgun': ('Zerberus', 'Leichtes Geschütz (Orden)'),
    'or_heavygun': ('Onyx', 'Schweres Geschütz (Orden)'),
    'bw_corsairgun': ('Salamanca', 'Geschütz (Korsaren)'),
    'bw_shieldgun': ('Rapier', 'Schildbrecher (Grenzwelten)'),
    'bw_outcastgun': ('Lindwurm', 'Geschütz (Ausgestoßene)'),
    'bw_civgun': ('Angelito', 'Zivilgeschütz (Grenzwelten)'),
    'bw_pirategun': ('Dragoner', 'Piratengeschütz (Grenzwelten)'),
    'asf_lightgun': ('Diamantklapperschlange', 'Schweres Geschütz (ASF)'),
    'asf_heavygun': ('Diamantklapperschlange', 'Schweres Geschütz (ASF)'),
}

GUN_RATES = {
    Weapon.REFIRE_RATE_10: 'Maximale Feuerrate, minimaler Schaden pro Schuss.',
    Weapon.REFIRE_RATE_8: 'Hohe Feuerrate, geringer Schaden pro Schuss.',
    Weapon.REFIRE_RATE_6: 'Erhöhte Feuerrate, etwas weniger Schaden pro Schuss.',
    Weapon.REFIRE_RATE_4: 'Mittlere Feuerrate und mittlerer Schaden pro Schuss.',
    Weapon.REFIRE_RATE_3: 'Etwas mehr Schaden pro Schuss bei verringerter Feuerrate.',
    Weapon.REFIRE_RATE_2: 'Hoher Schaden pro Schuss bei niedriger Feuerrate.',
    Weapon.REFIRE_RATE_1: 'Maximaler Schaden pro Schuss bei minimaler Feuerrate.',
}

GUN_FEATURES = {
    FACTION_RH: 'Rheinland · Erhöhte Reichweite.',
    FACTION_LI: 'Liberty · Besserer Schutz vor Explosionen von Raketen, Minen und anderer Munition.',
    FACTION_BR: 'Bretonia · 50 % stabileres Gehäuse.',
    FACTION_KU: 'Kusari · 10 % mehr Schaden an Schilden.',
    FACTION_CO: 'Grenzwelten · 10 % weniger Energieverbrauch.',
}

GAS_HINT = 'Verflüssigt Gaswolken besonders effizient.'
SHIELD_GUN_HINT = 'Verursacht hohen Schildschaden, aber keinen Hüllenschaden.'

LAUNCHERS = {
    MAIN_MISSILE: {
        FACTION_RH: ('Zerstörer', 'Raketenwerfer (Rheinland)'),
        FACTION_LI: ('Wurfspeer', 'Raketenwerfer (Liberty)'),
        FACTION_BR: ('Mörser', 'Raketenwerfer (Bretonia)'),
        FACTION_KU: ('Katapult', 'Raketenwerfer (Kusari)'),
        FACTION_CO: ('Wurfpfeil', 'Raketenwerfer (Grenzwelten)'),
    },
    FAST_MISSILE: {
        FACTION_RH: ('Jäger', 'Schnellraketenwerfer (Rheinland)'),
        FACTION_LI: ('Pirscher', 'Schnellraketenwerfer (Liberty)'),
        FACTION_BR: ('Ribauldequin', 'Schnellraketenwerfer (Bretonia)'),
        FACTION_KU: ('Balliste', 'Schnellraketenwerfer (Kusari)'),
        FACTION_CO: ('Feuerjäger', 'Schnellraketenwerfer (Grenzwelten)'),
    },
    MAIN_SUPER_MISSILE: {
        FACTION_RH: ('Unterdrücker', 'Legendärer Raketenwerfer (Rheinland)'),
        FACTION_LI: ('Tomahawk', 'Legendärer Raketenwerfer (Liberty)'),
        FACTION_BR: ('Bombarde', 'Legendärer Raketenwerfer (Bretonia)'),
        FACTION_KU: ('Trebuchet', 'Legendärer Raketenwerfer (Kusari)'),
        FACTION_CO: ('Lanzenreiter', 'Legendärer Raketenwerfer (Grenzwelten)'),
    },
    SHIELD_MISSILE: {
        FACTION_RH: ('Lähmer', 'Schildbrecherwerfer (Rheinland)'),
        FACTION_LI: ('Maverick', 'Schildbrecherwerfer (Liberty)'),
        FACTION_BR: ('Feldschlange', 'Schildbrecherwerfer (Bretonia)'),
        FACTION_KU: ('Armbrust', 'Schildbrecherwerfer (Kusari)'),
        FACTION_CO: ('Nachtjäger', 'Schildbrecherwerfer (Grenzwelten)'),
    },
    CD_MISSILE: {
        FACTION_RH: ('Wespe', 'Reiseantriebsstörer (Rheinland)'),
        FACTION_LI: ('Stachel', 'Reiseantriebsstörer (Liberty)'),
        FACTION_BR: ('Falkonett', 'Reiseantriebsstörer (Bretonia)'),
        FACTION_KU: ('Harpune', 'Reiseantriebsstörer (Kusari)'),
        FACTION_CO: ('Hornisse', 'Reiseantriebsstörer (Grenzwelten)'),
    },
    TORPEDO_MISSILE: {
        FACTION_RH: ('Verwüster', 'Torpedowerfer (Rheinland)'),
        FACTION_LI: ('Sternentöter', 'Torpedowerfer (Liberty)'),
        FACTION_BR: ('Basilisk', 'Torpedowerfer (Bretonia)'),
        FACTION_KU: ('Onager', 'Torpedowerfer (Kusari)'),
        FACTION_CO: ('Sonnenkiller', 'Torpedowerfer (Grenzwelten)'),
    },
    MINE_CIV: {
        FACTION_RH: ('Schnecke', 'Minenleger (Rheinland)'),
        FACTION_LI: ('Schneider', 'Minenleger (Liberty)'),
        FACTION_BR: ('Drohne', 'Minenleger (Bretonia)'),
        FACTION_KU: ('Sucher', 'Minenleger (Kusari)'),
        FACTION_CO: ('Mausefalle', 'Minenleger (Grenzwelten)'),
    },
    MINE_PROF: {
        FACTION_RH: ('Bohrer', 'Minenleger (Rheinland)'),
        FACTION_LI: ('Rasierklinge', 'Minenleger (Liberty)'),
        FACTION_BR: ('Multikopter', 'Minenleger (Bretonia)'),
        FACTION_KU: ('Kettenhund', 'Minenleger (Kusari)'),
        FACTION_CO: ('Fliegenklatsche', 'Minenleger (Grenzwelten)'),
    },
    MINE_MIL: {
        FACTION_RH: ('Schreihals', 'Minenleger (Rheinland)'),
        FACTION_LI: ('Reißer', 'Minenleger (Liberty)'),
        FACTION_BR: ('Dädalus', 'Minenleger (Bretonia)'),
        FACTION_KU: ('Raubtier', 'Minenleger (Kusari)'),
        FACTION_CO: ('Bärenfalle', 'Minenleger (Grenzwelten)'),
    },
}

LAUNCHER_KINDS = {
    MAIN_MISSILE: 'Rakete',
    FAST_MISSILE: 'Rakete',
    MAIN_SUPER_MISSILE: 'Rakete',
    SHIELD_MISSILE: 'Rakete',
    CD_MISSILE: 'Störgerät',
    TORPEDO_MISSILE: 'Torpedo',
    MINE_CIV: 'Mine',
    MINE_PROF: 'Mine',
    MINE_MIL: 'Mine',
}

LAUNCHER_INFO = {
    MAIN_MISSILE: 'Ausgewogene Rakete mit mittlerer Geschwindigkeit und Sprengkraft.',
    FAST_MISSILE: 'Diese Rakete fliegt schneller, verursacht aber weniger Schaden.',
    MAIN_SUPER_MISSILE: 'Legendäre Rakete mit verstärkten Fraktionsboni.',
    SHIELD_MISSILE: 'Leichte Rakete zum Ausschalten feindlicher Schilde.',
    CD_MISSILE: 'Diese leichte Rakete fängt feindliche Raketen ab und stört den Reiseantrieb. Nur für Jäger.',
    TORPEDO_MISSILE: 'Hoher Hüllenschaden, aber geringe Wendigkeit. Nur schwere Jäger können Torpedos tragen.',
    MINE_CIV: 'Zivilmine zur Abwehr von Piratenangriffen.',
    MINE_PROF: 'Professionelle Kampfmine zum Sperren feindlicher Anflugwege.',
    MINE_MIL: 'Schwere Mine für reguläre Streitkräfte.',
}

LAUNCHER_FEATURES = {
    FACTION_RH: 'Rheinland · Ein Drittel mehr Munition.',
    FACTION_LI: 'Liberty · 20 % größerer Explosionsradius.',
    FACTION_BR: 'Bretonia · Erhöhter Schaden.',
    FACTION_KU: 'Kusari · Ein Drittel schnelleres Nachladen.',
    FACTION_CO: 'Grenzwelten · 25 % Chance auf 40 % zusätzlichen Schaden.',
}

EXPLOSION_INFO = (
    'Raketen, Minen und Torpedos eignen sich besonders für den Rohstoffabbau in Asteroiden und Weltraumschrott. '
    'Sie verursachen zusätzlichen Schaden an Schwachstellen von Großkampfschiffen und empfindlichen Stationskomponenten. '
    'Gegen Komponenten von Jägern und anderen kleinen Schiffen sind sie weniger wirksam.'
)
AMMO_NAME = 'Munition'
AMMO_FULL = 'Munition für {name}'
AMMO_LIMIT = 'Munitionsvorrat: {limit}'
AMMO_REQUIRED = '*Benötigt Munition vom Typ {name}.'
AMMO_USE = 'Für {name} erforderlich.'

COUNTERMEASURES = {
    1: ('Täuschkörper', 'Einfacher Täuschkörperwerfer'),
    2: ('Mod. Täuschkörper', 'Modifizierter Täuschkörperwerfer'),
    3: ('Verb. Täuschkörper', 'Verbesserter Täuschkörperwerfer'),
    4: ('Fortschr. Täuschkörper', 'Fortschrittlicher Täuschkörperwerfer'),
    5: ('Elite-Täuschkörper', 'Elite-Täuschkörperwerfer'),
}

COUNTERMEASURE_INFO = 'Lenkt anfliegende Raketen ab. Bei Raketenalarm einsetzen.'

SUPPLIES = {
    (REPAIR, 1): ('Nanobots', 'Nanobot-Paket', 'Nanobots für schnelle Reparaturen der Hülle.'),
    (BATTERY, 1): ('Schildbatterien', 'Schildbatteriepaket', 'Mit diesen Batterien laden Sie den Schild im Notfall sofort auf, ohne auf die Regeneration zu warten.'),
}

DEVICES = {
    'cloak_msn6': ('Tarnvorrichtung (einmalig)', 'Einweg-Tarnvorrichtung', 'Nur einmal verwendbar. Deaktivieren Sie die Tarnung erst auf das Signal Ihrer Verbündeten.'),
}

CLOAK_INFO_1 = 'Hält Ihr Schiff für längere Zeit unsichtbar.'
CLOAK_INFO_2 = 'Nur am Platz für den Täuschkörperwerfer montierbar.'
CLOAK_INFO_3 = 'Verwenden Sie zum Umschalten der Tarnung die zweite Tastenbelegung für „Traktorstrahl (alle) / Tarnung“. Die Kombination muss Ctrl enthalten.'
