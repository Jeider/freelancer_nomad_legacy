from world.names import *
from world.equipment import Equipment
from world.weapon import Weapon


MODEL_NAME = '{model} {kind}'

MARK_NAMES = {
    1: 'A típusú',
    2: 'B típusú',
    3: 'C típusú',
    4: 'D típusú',
    5: 'E típusú',
}

SHIP_SHORT = {
    Equipment.SHIPCLASS_FIGHTER: 'KV',
    Equipment.SHIPCLASS_ELITE: 'NV',
    Equipment.SHIPCLASS_FREIGHTER: 'TSZ',
}

SHIP_CLASS = {
    Equipment.SHIPCLASS_FIGHTER: 'Könnyű vadászgépek',
    Equipment.SHIPCLASS_ELITE: 'Nehéz vadászgépek',
    Equipment.SHIPCLASS_FREIGHTER: 'Teherszállítók',
}

RESTRICTIONS = {
    Equipment.SHIPCLASS_FIGHTER: 'Csak könnyű vadászgépre szerelhető.',
    Equipment.SHIPCLASS_ELITE: 'Csak nehéz vadászgépre szerelhető.',
    Equipment.SHIPCLASS_FREIGHTER: 'Csak teherszállítóra és CSV-re szerelhető.',
}

EFFICIENCY = {
    Weapon.EQUIP_MAIN: 'Katonai',
    Weapon.EQUIP_PIRATE: 'Hivatásos',
    Weapon.EQUIP_CIV: 'Polgári',
}

ENGINE_SHORT = 'Hajt.'
ENGINE_FULL = 'Hajtómű'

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
    FACTION_RH: 'Rheinland · Kétszeres oldalirányú és hátrameneti tolóerő, de utánégetővel 10%-kal kisebb sebesség.',
    FACTION_LI: 'Liberty · Az utazósebesség 5%-kal nagyobb, de az utazóhajtómű lassabban töltődik fel.',
    FACTION_BR: 'Bretonia · Normál repüléskor 10%-kal nagyobb a sebesség. Oldalirányban és hátramenetben ez a leglassabb hajtómű.',
    FACTION_KU: 'Kusari · Utánégetővel 10%-kal gyorsabb, normál repüléskor viszont 5%-kal kisebb a végsebesség.',
    FACTION_CO: 'Határvidék · Az utazóhajtómű 2 másodperccel gyorsabban töltődik fel, de normál és utazó üzemmódban is 10%-kal több energiát fogyaszt.',
}

POWER_SHORT = 'Gen.'
POWER_FULL = 'Generátor'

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
    FACTION_RH: 'Rheinland · 10%-kal nagyobb energiatároló kapacitás.',
    FACTION_LI: 'Liberty · 50%-kal nagyobb energiatartalék az utánégető számára.',
    FACTION_BR: 'Bretonia · 5%-kal nagyobb kapacitás és töltési teljesítmény, de az utánégetőnek harmadával kevesebb energia jut.',
    FACTION_KU: 'Kusari · Az energia 10%-kal gyorsabban töltődik újra.',
    FACTION_CO: 'Határvidék · Az utánégető energiatartaléka 33%-kal gyorsabban töltődik újra.',
}

SHIELD_SHORT = 'Pajzs'
SHIELD_FULL = 'Pajzsgenerátor'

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
    FACTION_RH: 'Rheinland · 10%-kal nagyobb pajzskapacitás, de az újratöltés 10%-kal több energiát igényel.',
    FACTION_LI: 'Liberty · A pajzs újratöltése 25%-kal kevesebb energiát igényel.',
    FACTION_BR: 'Bretonia · A pajzs 2 másodperccel hamarabb lép újra működésbe.',
    FACTION_KU: 'Kusari · 10%-kal gyorsabb újratöltés, de 25%-kal nagyobb állandó energiafogyasztás.',
    FACTION_CO: 'Határvidék · 40%-kal kisebb állandó energiafogyasztás, de 10%-kal kisebb kapacitás és 10%-kal lassabb újratöltés.',
}

THRUSTER_NAMES = {
    RH_MAIN: 'Kettes utánégető',
    RH_CIV: 'Nullás utánégető',
    RH_PIRATE: 'Egyes utánégető',
    LI_MAIN: 'Gamma utánégető',
    LI_CIV: 'Alfa utánégető',
    LI_PIRATE: 'Béta utánégető',
    BR_MAIN: 'Korszerű utánégető',
    BR_CIV: 'Szabványos utánégető',
    BR_PIRATE: 'Továbbfejlesztett utánégető',
    KU_MAIN: 'C típusú utánégető',
    KU_CIV: 'A típusú utánégető',
    KU_PIRATE: 'B típusú utánégető',
    CO_ORDER: 'Elit utánégető',
    CO_CORSAIR: 'Nehéz utánégető',
    CO_OUTCAST: 'Túlterhelt utánégető',
}

THRUSTER_FEATURES = {
    FACTION_RH: 'Rheinland · Nagyobb sebesség nagyobb energiafogyasztás mellett.',
    FACTION_LI: 'Liberty · 50%-kal jobb védelem a rakéták, aknák és más lövedékek robbanása ellen.',
    FACTION_BR: 'Bretonia · Kisebb sebesség, de jóval alacsonyabb energiafogyasztás.',
    FACTION_KU: 'Kusari · Kissé alacsonyabb energiafogyasztás.',
    FACTION_CO: 'Határvidék · Nagy sebesség jóval nagyobb energiafogyasztás mellett.',
}

ARMOR_NAMES = {
    RH_MAIN: 'Vanguard páncélzat',
    RH_CIV: 'Revenge páncélzat',
    RH_PIRATE: 'Condor páncélzat',
    LI_MAIN: 'Express páncélzat',
    LI_CIV: 'Ceradin páncélzat',
    LI_PIRATE: 'Point Black páncélzat',
    BR_MAIN: 'Rabintex páncélzat',
    BR_CIV: 'Integris páncélzat',
    BR_PIRATE: 'Protect-Tex páncélzat',
    KU_MAIN: 'Aramid páncélzat',
    KU_CIV: 'Granite páncélzat',
    KU_PIRATE: 'Corundum páncélzat',
    CO_ORDER: 'Mars páncélzat',
    CO_CORSAIR: 'Lemezpáncélzat',
    CO_OUTCAST: 'Kevlárpáncélzat',
}

ARMOR_FEATURES = {
    FACTION_RH: 'Rheinland · Mérsékelt védelem kis helyigénnyel.',
    FACTION_LI: 'Liberty · Kiegyensúlyozott védelem és helyigény.',
    FACTION_BR: 'Bretonia · Erős védelem, de sok helyet foglal a raktérben.',
    FACTION_KU: 'Kusari · Ez erősíti meg legkevésbé a hajótestet, de ez foglalja a legkevesebb helyet.',
    FACTION_CO: 'Határvidék · A legerősebb védelem nagy helyigénnyel.',
}

ENGINE_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'A könnyű vadászgépek váltanak a leggyorsabban utazó üzemmódba.',
    Equipment.SHIPCLASS_ELITE: 'A nehéz vadászgépek oldalirányban és hátramenetben gyorsabbak.',
    Equipment.SHIPCLASS_FREIGHTER: 'A teherszállítók utazósebessége 5%-kal nagyobb, de az utazóhajtómű feltöltése 1 másodperccel tovább tart.',
}

SHIELD_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'A könnyű vadászgépek pajzsa jobban véd az állomások és a hadihajók tüze ellen.',
    Equipment.SHIPCLASS_ELITE: None,
    Equipment.SHIPCLASS_FREIGHTER: 'A teherszállítók pajzsa 75%-os védelmet nyújt minden pajzstörő fegyver ellen.',
}

ENGINE_WARNING = 'Hajtómű nélkül a hajó nem szállhat fel!'
ENGINE_HINT = 'A Z billentyűvel leállíthatod a hajtóművet. Kikapcsolt állapotban nem fogyaszt energiát.'
POWER_WARNING = 'Generátor nélkül a hajó nem szállhat fel!'
SHIELD_HINT = 'A teljesen feltöltött pajzs kevesebb energiát fogyaszt, mint a leállt vagy éppen töltődő pajzs.'
THRUSTER_HINT = 'Az utánégetővel elérhető sebesség a hajtóműtől is függ. A rheinlandi hajtóművek csökkentik, a kusari hajtóművek növelik.'
ARMOR_HINT = 'A páncélzat növeli a nanorobotok hatékonyságát.'
SPEED = 'Sebesség: {speed}'
VOLUME = 'Raktér: {volume}'

GUNS = {
    'dtr_lightgun': ('Hornviper', 'Könnyű ágyú (Dietrich lázadói)'),
    'dtr_heavygun': ('Firekiss', 'Nehézágyú (Dietrich lázadói)'),
    'dtr_shieldgun': ('Goedendag', 'Pajzstörő ágyú (Dietrich lázadói)'),
    'rh_lightgun': ('Rattlesnake', 'Könnyű ágyú (Rheinland)'),
    'rh_heavygun': ('Flamecurse', 'Nehézágyú (Rheinland)'),
    'rh_civgun': ('Starbeam', 'Polgári ágyú (Rheinland)'),
    'rh_huntergun': ('Stealthblade', 'Fejvadászágyú (Rheinland)'),
    'rh_pirategun': ('Natter', 'Kalózágyú (Rheinland)'),
    'rh_hessiangun': ('Roter Blitz', 'Ágyú (Hesseniek)'),
    'rh_junkergun': ('Vulture', 'Ágyú (Roncsvadászok)'),
    'rh_shieldgun': ('Dazzler', 'Pajzstörő ágyú (Rheinland)'),
    'li_lightgun': ('Vengeance', 'Könnyű ágyú (Liberty)'),
    'li_heavygun': ('Magma Hammer', 'Nehézágyú (Liberty)'),
    'li_civgun': ('Justice', 'Polgári ágyú (Liberty)'),
    'li_huntergun': ('Winchester', 'Fejvadászágyú (Liberty)'),
    'li_pirategun': ('Azrael', 'Kalózágyú (Liberty)'),
    'li_roguegun': ('Vassago', 'Ágyú (Liberty banditái)'),
    'li_starlinegun': ('Gunslinger', 'Ágyú (Starline banda)'),
    'li_shieldgun': ('Lavablade', 'Pajzstörő ágyú (Liberty)'),
    'br_lightgun': ('Dissolver', 'Könnyű ágyú (Bretonia)'),
    'br_heavygun': ('Skyrail', 'Nehézágyú (Bretonia)'),
    'br_civgun': ('Flashpoint', 'Polgári ágyú (Bretonia)'),
    'br_huntergun': ('Ripper', 'Fejvadászágyú (Bretonia)'),
    'br_pirategun': ('Scorpion', 'Kalózágyú (Bretonia)'),
    'br_xenosgun': ('Tarantula', 'Ágyú (Xenók)'),
    'br_iragun': ('Matterthief', 'Ágyú (Ír szakadárok)'),
    'br_shieldgun': ('Sunrail', 'Pajzstörő ágyú (Bretonia)'),
    'ku_lightgun': ('Skyblast', 'Könnyű ágyú (Kusari)'),
    'ku_heavygun': ('Disinfector', 'Nehézágyú (Kusari)'),
    'ku_civgun': ('Helios', 'Polgári ágyú (Kusari)'),
    'ku_huntergun': ('Fury', 'Fejvadászágyú (Kusari)'),
    'ku_pirategun': ('Tanto', 'Kalózágyú (Kusari)'),
    'ku_shinobigun': ('Ninjato', 'Ágyú (Sinobik)'),
    'ku_dragongun': ('Wakizashi', 'Ágyú (Vérsárkányok)'),
    'ku_shieldgun': ('Debilitator', 'Pajzstörő ágyú (Kusari)'),
    'or_lightgun': ('Cerberus', 'Könnyű ágyú (Rend)'),
    'or_heavygun': ('Onyx', 'Nehézágyú (Rend)'),
    'bw_corsairgun': ('Salamanca', 'Ágyú (Kalózok)'),
    'bw_shieldgun': ('Rapier', 'Pajzstörő ágyú (Határvidék)'),
    'bw_outcastgun': ('Wyrm', 'Ágyú (Száműzöttek)'),
    'bw_civgun': ('Angelito', 'Polgári ágyú (Határvidék)'),
    'bw_pirategun': ('Dragoon', 'Kalózágyú (Határvidék)'),
    'asf_lightgun': ('Diamondback', 'Nehézágyú (ASF)'),
    'asf_heavygun': ('Diamondback', 'Nehézágyú (ASF)'),
}

GUN_RATES = {
    Weapon.REFIRE_RATE_10: 'Maximális tűzgyorsaság, minimális sebzés lövésenként.',
    Weapon.REFIRE_RATE_8: 'Nagy tűzgyorsaság, kis sebzés lövésenként.',
    Weapon.REFIRE_RATE_6: 'Fokozott tűzgyorsaság, kissé csökkentett sebzés lövésenként.',
    Weapon.REFIRE_RATE_4: 'Közepes tűzgyorsaság és közepes sebzés lövésenként.',
    Weapon.REFIRE_RATE_3: 'Nagyobb sebzés lövésenként, kisebb tűzgyorsaság mellett.',
    Weapon.REFIRE_RATE_2: 'Nagy sebzés lövésenként, alacsony tűzgyorsaság mellett.',
    Weapon.REFIRE_RATE_1: 'Maximális sebzés lövésenként, minimális tűzgyorsaság mellett.',
}

GUN_FEATURES = {
    FACTION_RH: 'Rheinland · Nagyobb hatótávolság.',
    FACTION_LI: 'Liberty · Jobb védelem a rakéták, aknák és más lövedékek robbanása ellen.',
    FACTION_BR: 'Bretonia · 50%-kal erősebb burkolat.',
    FACTION_KU: 'Kusari · 10%-kal nagyobb sebzés a pajzsok ellen.',
    FACTION_CO: 'Határvidék · 10%-kal alacsonyabb energiafogyasztás.',
}

GAS_HINT = 'Különösen hatékony a gázfelhők cseppfolyósításában.'
SHIELD_GUN_HINT = 'Súlyosan károsítja a pajzsot, de a hajótestet nem sebzi.'

LAUNCHERS = {
    MAIN_MISSILE: {
        FACTION_RH: ('Destroyer', 'Rakétavető (Rheinland)'),
        FACTION_LI: ('Javelin', 'Rakétavető (Liberty)'),
        FACTION_BR: ('Mortar', 'Rakétavető (Bretonia)'),
        FACTION_KU: ('Catapult', 'Rakétavető (Kusari)'),
        FACTION_CO: ('Dart', 'Rakétavető (Határvidék)'),
    },
    FAST_MISSILE: {
        FACTION_RH: ('Hunter', 'Gyorsrakéta-vető (Rheinland)'),
        FACTION_LI: ('Stalker', 'Gyorsrakéta-vető (Liberty)'),
        FACTION_BR: ('Ribauldequin', 'Gyorsrakéta-vető (Bretonia)'),
        FACTION_KU: ('Ballista', 'Gyorsrakéta-vető (Kusari)'),
        FACTION_CO: ('FireStalker', 'Gyorsrakéta-vető (Határvidék)'),
    },
    MAIN_SUPER_MISSILE: {
        FACTION_RH: ('Supressor', 'Legendás rakétavető (Rheinland)'),
        FACTION_LI: ('Tomahawk', 'Legendás rakétavető (Liberty)'),
        FACTION_BR: ('Bombard', 'Legendás rakétavető (Bretonia)'),
        FACTION_KU: ('Trebuchet', 'Legendás rakétavető (Kusari)'),
        FACTION_CO: ('Lancer', 'Legendás rakétavető (Határvidék)'),
    },
    SHIELD_MISSILE: {
        FACTION_RH: ('Paralyzer', 'Pajzstörő rakétavető (Rheinland)'),
        FACTION_LI: ('Maverick', 'Pajzstörő rakétavető (Liberty)'),
        FACTION_BR: ('Culverine', 'Pajzstörő rakétavető (Bretonia)'),
        FACTION_KU: ('Arbalet', 'Pajzstörő rakétavető (Kusari)'),
        FACTION_CO: ('NightStalker', 'Pajzstörő rakétavető (Határvidék)'),
    },
    CD_MISSILE: {
        FACTION_RH: ('Wasp', 'Utazóhajtómű-zavaró (Rheinland)'),
        FACTION_LI: ('Stinger', 'Utazóhajtómű-zavaró (Liberty)'),
        FACTION_BR: ('Falconet', 'Utazóhajtómű-zavaró (Bretonia)'),
        FACTION_KU: ('Harpoon', 'Utazóhajtómű-zavaró (Kusari)'),
        FACTION_CO: ('Hornet', 'Utazóhajtómű-zavaró (Határvidék)'),
    },
    TORPEDO_MISSILE: {
        FACTION_RH: ('Devastator', 'Torpedóvető (Rheinland)'),
        FACTION_LI: ('Starkiller', 'Torpedóvető (Liberty)'),
        FACTION_BR: ('Basilisk', 'Torpedóvető (Bretonia)'),
        FACTION_KU: ('Onager', 'Torpedóvető (Kusari)'),
        FACTION_CO: ('Sunslayer', 'Torpedóvető (Határvidék)'),
    },
    MINE_CIV: {
        FACTION_RH: ('Screw', 'Aknatelepítő (Rheinland)'),
        FACTION_LI: ('Cutter', 'Aknatelepítő (Liberty)'),
        FACTION_BR: ('Drone', 'Aknatelepítő (Bretonia)'),
        FACTION_KU: ('Seeker', 'Aknatelepítő (Kusari)'),
        FACTION_CO: ('Mousetrap', 'Aknatelepítő (Határvidék)'),
    },
    MINE_PROF: {
        FACTION_RH: ('Driller', 'Aknatelepítő (Rheinland)'),
        FACTION_LI: ('Razor', 'Aknatelepítő (Liberty)'),
        FACTION_BR: ('Multicopter', 'Aknatelepítő (Bretonia)'),
        FACTION_KU: ('Chained dog', 'Aknatelepítő (Kusari)'),
        FACTION_CO: ('Swatter', 'Aknatelepítő (Határvidék)'),
    },
    MINE_MIL: {
        FACTION_RH: ('Screamer', 'Aknatelepítő (Rheinland)'),
        FACTION_LI: ('Ripper', 'Aknatelepítő (Liberty)'),
        FACTION_BR: ('Dedal', 'Aknatelepítő (Bretonia)'),
        FACTION_KU: ('Predator', 'Aknatelepítő (Kusari)'),
        FACTION_CO: ('Beartrap', 'Aknatelepítő (Határvidék)'),
    },
}

LAUNCHER_KINDS = {
    MAIN_MISSILE: 'Rakéta',
    FAST_MISSILE: 'Rakéta',
    MAIN_SUPER_MISSILE: 'Rakéta',
    SHIELD_MISSILE: 'Rakéta',
    CD_MISSILE: 'Zavarórakéta',
    TORPEDO_MISSILE: 'Torpedó',
    MINE_CIV: 'Akna',
    MINE_PROF: 'Akna',
    MINE_MIL: 'Akna',
}

LAUNCHER_INFO = {
    MAIN_MISSILE: 'Kiegyensúlyozott rakéta közepes sebességgel és robbanóerővel.',
    FAST_MISSILE: 'Ez a rakéta gyorsabban repül, de kisebb sebzést okoz.',
    MAIN_SUPER_MISSILE: 'Legendás rakéta megnövelt frakcióbónuszokkal.',
    SHIELD_MISSILE: 'Könnyű rakéta az ellenséges pajzsok kiiktatására.',
    CD_MISSILE: 'Ez a könnyű rakéta elfogja az ellenséges rakétákat és megzavarja az utazóhajtóművet. Csak vadászgépeken használható.',
    TORPEDO_MISSILE: 'Súlyosan károsítja a hajótestet, de nehezen fordul. Torpedót csak nehéz vadászgépek hordozhatnak.',
    MINE_CIV: 'Polgári akna kalóztámadások elhárítására.',
    MINE_PROF: 'Hivatásos pilótáknak szánt akna az ellenség útjának lezárására.',
    MINE_MIL: 'Nehézakna a reguláris haderő számára.',
}

LAUNCHER_FEATURES = {
    FACTION_RH: 'Rheinland · Harmadával több lőszer.',
    FACTION_LI: 'Liberty · 20%-kal nagyobb robbanási sugár.',
    FACTION_BR: 'Bretonia · Nagyobb sebzés.',
    FACTION_KU: 'Kusari · Harmadával gyorsabb újratöltés.',
    FACTION_CO: 'Határvidék · 25% esély 40%-os többletsebzésre.',
}

EXPLOSION_INFO = (
    'A rakéták, aknák és torpedók különösen hatékonyak az aszteroidák és űrroncsok kitermelésekor. '
    'Többletsebzést okoznak a nagy hadihajók gyenge pontjain és az állomások sérülékeny részein. '
    'A vadászgépek és más kis hajók alkatrészei ellen kevésbé hatékonyak.'
)
AMMO_NAME = 'Lőszer'
AMMO_FULL = 'Lőszer — {name}'
AMMO_LIMIT = 'Lőszerkészlet: {limit}'
AMMO_REQUIRED = '*Szükséges lőszertípus: {name}.'
AMMO_USE = 'Ehhez szükséges: {name}.'

COUNTERMEASURES = {
    1: ('Csalitöltet', 'Egyszerű csalivető'),
    2: ('Mód. csalitöltet', 'Módosított csalivető'),
    3: ('Továbbf. csalitöltet', 'Továbbfejlesztett csalivető'),
    4: ('Korszerű csalitöltet', 'Korszerű csalivető'),
    5: ('Elit csalitöltet', 'Elit csalivető'),
}

COUNTERMEASURE_INFO = 'Eltéríti a közeledő rakétákat. Rakétariasztáskor használd.'

SUPPLIES = {
    (REPAIR, 1): ('Nanorobotok', 'Nanorobotcsomag', 'A nanorobotok gyorsan helyreállítják a hajótestet.'),
    (BATTERY, 1): ('Pajzsakkumulátorok', 'Pajzsakkumulátor-csomag', 'Vészhelyzetben azonnal feltölti a pajzsot, így nem kell megvárnod a regenerálódást.'),
}

DEVICES = {
    'cloak_msn6': ('Álcázóberendezés (egyszeri)', 'Egyszer használatos álcázóberendezés', 'Csak egyszer használható. Az álcázást csak a szövetségeseid jelére kapcsold ki.'),
}

CLOAK_INFO_1 = 'Hosszabb időre láthatatlanná teszi a hajódat.'
CLOAK_INFO_2 = 'Csak a csalivető helyére szerelhető fel.'
CLOAK_INFO_3 = 'Az álcázás kapcsolásához használd a „Vonósugár (mind) / Álcázás” parancs másodlagos billentyűkombinációját. A kombinációnak tartalmaznia kell a Ctrl billentyűt.'
