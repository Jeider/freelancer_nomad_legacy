from world.names import *
from world.equipment import Equipment
from world.weapon import Weapon


MODEL_NAME = '{kind} {model}'

MARK_NAMES = {
    1: 'Typ A',
    2: 'Typ B',
    3: 'Typ C',
    4: 'Typ D',
    5: 'Typ E',
}

SHIP_SHORT = {
    Equipment.SHIPCLASS_FIGHTER: 'LM',
    Equipment.SHIPCLASS_ELITE: 'CM',
    Equipment.SHIPCLASS_FREIGHTER: 'FR',
}

SHIP_CLASS = {
    Equipment.SHIPCLASS_FIGHTER: 'Lekkie myśliwce',
    Equipment.SHIPCLASS_ELITE: 'Ciężkie myśliwce',
    Equipment.SHIPCLASS_FREIGHTER: 'Frachtowce',
}

RESTRICTIONS = {
    Equipment.SHIPCLASS_FIGHTER: 'Tylko do lekkich myśliwców.',
    Equipment.SHIPCLASS_ELITE: 'Tylko do ciężkich myśliwców.',
    Equipment.SHIPCLASS_FREIGHTER: 'Tylko do frachtowców i statków CSV.',
}

EFFICIENCY = {
    Weapon.EQUIP_MAIN: 'Klasa wojskowa',
    Weapon.EQUIP_PIRATE: 'Klasa profesjonalna',
    Weapon.EQUIP_CIV: 'Klasa cywilna',
}

ENGINE_SHORT = 'Siln.'
ENGINE_FULL = 'Silnik'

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
    FACTION_RH: 'Nadrenia · Dwukrotnie większy ciąg boczny i wsteczny, ale prędkość z dopalaczem niższa o 10%.',
    FACTION_LI: 'Liberty · Prędkość przelotowa wyższa o 5%, ale dłuższe ładowanie napędu przelotowego.',
    FACTION_BR: 'Bretonia · Prędkość zwykłego lotu wyższa o 10%, ale najniższa prędkość lotu w bok i wstecz.',
    FACTION_KU: 'Kusari · Prędkość z dopalaczem wyższa o 10%, ale maksymalna prędkość zwykłego lotu niższa o 5%.',
    FACTION_CO: 'Światy Pogranicza · Napęd przelotowy ładuje się o 2 sekundy szybciej, ale w obu trybach lotu zużywa o 10% więcej energii.',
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
    FACTION_RH: 'Nadrenia · Pojemność energetyczna większa o 10%.',
    FACTION_LI: 'Liberty · Zapas energii dopalacza większy o 50%.',
    FACTION_BR: 'Bretonia · Pojemność i szybkość ładowania większe o 5%, ale zapas energii dopalacza mniejszy o jedną trzecią.',
    FACTION_KU: 'Kusari · Energia odnawia się o 10% szybciej.',
    FACTION_CO: 'Światy Pogranicza · Energia dopalacza odnawia się o 33% szybciej.',
}

SHIELD_SHORT = 'Osłona'
SHIELD_FULL = 'Osłona'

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
    FACTION_RH: 'Nadrenia · Pojemność osłony większa o 10%, ale regeneracja zużywa o 10% więcej energii.',
    FACTION_LI: 'Liberty · Regeneracja zużywa o 25% mniej energii.',
    FACTION_BR: 'Bretonia · Osłona włącza się ponownie o 2 sekundy wcześniej.',
    FACTION_KU: 'Kusari · Regeneracja szybsza o 10%, ale stały pobór energii wyższy o 25%.',
    FACTION_CO: 'Światy Pogranicza · Stały pobór energii niższy o 40%, ale pojemność i szybkość regeneracji mniejsze o 10%.',
}

THRUSTER_NAMES = {
    RH_MAIN: 'Dopalacz Zwei',
    RH_CIV: 'Dopalacz Null',
    RH_PIRATE: 'Dopalacz Eins',
    LI_MAIN: 'Dopalacz Gamma',
    LI_CIV: 'Dopalacz Alfa',
    LI_PIRATE: 'Dopalacz Beta',
    BR_MAIN: 'Zaawansowany dopalacz',
    BR_CIV: 'Standardowy dopalacz',
    BR_PIRATE: 'Ulepszony dopalacz',
    KU_MAIN: 'Dopalacz typu C',
    KU_CIV: 'Dopalacz typu A',
    KU_PIRATE: 'Dopalacz typu B',
    CO_ORDER: 'Elitarny dopalacz',
    CO_CORSAIR: 'Ciężki dopalacz',
    CO_OUTCAST: 'Przeciążony dopalacz',
}

THRUSTER_FEATURES = {
    FACTION_RH: 'Nadrenia · Większa prędkość kosztem wyższego poboru energii.',
    FACTION_LI: 'Liberty · O 50% lepsza ochrona przed wybuchami rakiet, min i innej amunicji.',
    FACTION_BR: 'Bretonia · Niższa prędkość, ale znacznie niższe zużycie energii.',
    FACTION_KU: 'Kusari · Nieco niższe zużycie energii.',
    FACTION_CO: 'Światy Pogranicza · Wysoka prędkość, ale znacznie większy pobór energii.',
}

ARMOR_NAMES = {
    RH_MAIN: 'Pancerz Vanguard',
    RH_CIV: 'Pancerz Revenge',
    RH_PIRATE: 'Pancerz Condor',
    LI_MAIN: 'Pancerz Express',
    LI_CIV: 'Pancerz Ceradin',
    LI_PIRATE: 'Pancerz Point Black',
    BR_MAIN: 'Pancerz Rabintex',
    BR_CIV: 'Pancerz Integris',
    BR_PIRATE: 'Pancerz Protect-Tex',
    KU_MAIN: 'Pancerz Aramid',
    KU_CIV: 'Pancerz Granite',
    KU_PIRATE: 'Pancerz Corundum',
    CO_ORDER: 'Pancerz Marsa',
    CO_CORSAIR: 'Pancerz płytowy',
    CO_OUTCAST: 'Pancerz kevlarowy',
}

ARMOR_FEATURES = {
    FACTION_RH: 'Nadrenia · Umiarkowanie wzmacnia kadłub i zajmuje niewiele miejsca w ładowni.',
    FACTION_LI: 'Liberty · Dobry kompromis między ochroną kadłuba a zajmowanym miejscem.',
    FACTION_BR: 'Bretonia · Znacznie wzmacnia kadłub, ale zajmuje dużo miejsca w ładowni.',
    FACTION_KU: 'Kusari · Najsłabiej wzmacnia kadłub, ale zajmuje najmniej miejsca.',
    FACTION_CO: 'Światy Pogranicza · Najsilniej wzmacnia kadłub, ale zajmuje znaczną część ładowni.',
}

ENGINE_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Lekkie myśliwce najszybciej wchodzą w tryb przelotowy.',
    Equipment.SHIPCLASS_ELITE: 'Ciężkie myśliwce szybciej poruszają się w bok i wstecz.',
    Equipment.SHIPCLASS_FREIGHTER: 'Frachtowce zyskują 5% prędkości przelotowej, ale ładowanie trwa o 1 sekundę dłużej.',
}

SHIELD_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Osłony lekkich myśliwców lepiej chronią przed ostrzałem stacji i dużych okrętów.',
    Equipment.SHIPCLASS_ELITE: None,
    Equipment.SHIPCLASS_FREIGHTER: 'Osłony frachtowców zapewniają 75% ochrony przed wszystkimi działami przeciwosłonowymi.',
}

ENGINE_WARNING = 'Bez silnika statek nie wystartuje!'
ENGINE_HINT = 'Naciśnij Z, aby wyłączyć silnik i czasowo wstrzymać pobór energii.'
POWER_WARNING = 'Bez generatora statek nie wystartuje!'
SHIELD_HINT = 'W pełni naładowana osłona zużywa mniej energii niż wyłączona lub ładująca się osłona.'
THRUSTER_HINT = 'Prędkość z dopalaczem zależy od silnika. Silniki z Nadrenii ją obniżają, a silniki z Kusari podnoszą.'
ARMOR_HINT = 'Pancerz zwiększa skuteczność nanobotów.'
SPEED = 'Prędkość: {speed}'
VOLUME = 'Miejsce w ładowni: {volume}'

GUNS = {
    'dtr_lightgun': ('Żmija rogata', 'Lekkie działo (Rebelianci Dietricha)'),
    'dtr_heavygun': ('Pocałunek ognia', 'Ciężkie działo (Rebelianci Dietricha)'),
    'dtr_shieldgun': ('Goedendag', 'Działo przeciwosłonowe (Rebelianci Dietricha)'),
    'rh_lightgun': ('Grzechotnik', 'Lekkie działo (Nadrenia)'),
    'rh_heavygun': ('Klątwa płomieni', 'Ciężkie działo (Nadrenia)'),
    'rh_civgun': ('Gwiezdny promień', 'Działo cywilne (Nadrenia)'),
    'rh_huntergun': ('Ukryte ostrze', 'Działo łowców nagród (Nadrenia)'),
    'rh_pirategun': ('Zaskroniec', 'Działo pirackie (Nadrenia)'),
    'rh_hessiangun': ('Czerwona błyskawica', 'Działo (Hesowie)'),
    'rh_junkergun': ('Sęp', 'Działo (Złomiarze)'),
    'rh_shieldgun': ('Oślepiacz', 'Działo przeciwosłonowe (Nadrenia)'),
    'li_lightgun': ('Zemsta', 'Lekkie działo (Liberty)'),
    'li_heavygun': ('Młot magmy', 'Ciężkie działo (Liberty)'),
    'li_civgun': ('Sprawiedliwość', 'Działo cywilne (Liberty)'),
    'li_huntergun': ('Winchester', 'Działo łowców nagród (Liberty)'),
    'li_pirategun': ('Azrael', 'Działo pirackie (Liberty)'),
    'li_roguegun': ('Vassago', 'Działo (Banici z Liberty)'),
    'li_starlinegun': ('Rewolwerowiec', 'Działo (Banda Starline)'),
    'li_shieldgun': ('Ostrze lawy', 'Działo przeciwosłonowe (Liberty)'),
    'br_lightgun': ('Rozpuszczalnik', 'Lekkie działo (Bretonia)'),
    'br_heavygun': ('Podniebna szyna', 'Ciężkie działo (Bretonia)'),
    'br_civgun': ('Punkt zapłonu', 'Działo cywilne (Bretonia)'),
    'br_huntergun': ('Rozpruwacz', 'Działo łowców nagród (Bretonia)'),
    'br_pirategun': ('Skorpion', 'Działo pirackie (Bretonia)'),
    'br_xenosgun': ('Tarantula', 'Działo (Xenos)'),
    'br_iragun': ('Złodziej materii', 'Działo (Irlandzcy separatyści)'),
    'br_shieldgun': ('Słoneczna szyna', 'Działo przeciwosłonowe (Bretonia)'),
    'ku_lightgun': ('Grom', 'Lekkie działo (Kusari)'),
    'ku_heavygun': ('Dezynfektor', 'Ciężkie działo (Kusari)'),
    'ku_civgun': ('Helios', 'Działo cywilne (Kusari)'),
    'ku_huntergun': ('Furia', 'Działo łowców nagród (Kusari)'),
    'ku_pirategun': ('Tantō', 'Działo pirackie (Kusari)'),
    'ku_shinobigun': ('Ninjatō', 'Działo (Shinobi)'),
    'ku_dragongun': ('Wakizashi', 'Działo (Krwawe Smoki)'),
    'ku_shieldgun': ('Osłabiacz', 'Działo przeciwosłonowe (Kusari)'),
    'or_lightgun': ('Cerber', 'Lekkie działo (Zakon)'),
    'or_heavygun': ('Onyks', 'Ciężkie działo (Zakon)'),
    'bw_corsairgun': ('Salamanka', 'Działo (Korsarze)'),
    'bw_shieldgun': ('Rapier', 'Działo przeciwosłonowe (Światy Pogranicza)'),
    'bw_outcastgun': ('Żmij', 'Działo (Wygnańcy)'),
    'bw_civgun': ('Angelito', 'Działo cywilne (Światy Pogranicza)'),
    'bw_pirategun': ('Dragon', 'Działo pirackie (Światy Pogranicza)'),
    'asf_lightgun': ('Diament', 'Ciężkie działo (ASF)'),
    'asf_heavygun': ('Diament', 'Ciężkie działo (ASF)'),
}

GUN_RATES = {
    Weapon.REFIRE_RATE_10: 'Maksymalna szybkostrzelność, minimalne obrażenia na strzał.',
    Weapon.REFIRE_RATE_8: 'Wysoka szybkostrzelność, małe obrażenia na strzał.',
    Weapon.REFIRE_RATE_6: 'Zwiększona szybkostrzelność, nieco mniejsze obrażenia na strzał.',
    Weapon.REFIRE_RATE_4: 'Umiarkowana szybkostrzelność i średnie obrażenia na strzał.',
    Weapon.REFIRE_RATE_3: 'Większe obrażenia na strzał, nieco niższa szybkostrzelność.',
    Weapon.REFIRE_RATE_2: 'Duże obrażenia na strzał, niska szybkostrzelność.',
    Weapon.REFIRE_RATE_1: 'Maksymalne obrażenia na strzał, minimalna szybkostrzelność.',
}

GUN_FEATURES = {
    FACTION_RH: 'Nadrenia · Zwiększony zasięg.',
    FACTION_LI: 'Liberty · Lepsza odporność na wybuchy rakiet, min i innej amunicji.',
    FACTION_BR: 'Bretonia · Obudowa mocniejsza o 50%.',
    FACTION_KU: 'Kusari · O 10% więcej obrażeń osłon.',
    FACTION_CO: 'Światy Pogranicza · Zużycie energii niższe o 10%.',
}

GAS_HINT = 'Skutecznie skrapla obłoki gazu.'
SHIELD_GUN_HINT = 'Zadaje duże obrażenia osłonom, ale nie uszkadza kadłuba.'

LAUNCHERS = {
    MAIN_MISSILE: {
        FACTION_RH: ('Niszczyciel', 'Standardowa wyrzutnia rakiet (Nadrenia)'),
        FACTION_LI: ('Oszczep', 'Standardowa wyrzutnia rakiet (Liberty)'),
        FACTION_BR: ('Moździerz', 'Standardowa wyrzutnia rakiet (Bretonia)'),
        FACTION_KU: ('Katapulta', 'Standardowa wyrzutnia rakiet (Kusari)'),
        FACTION_CO: ('Lotka', 'Standardowa wyrzutnia rakiet (Światy Pogranicza)'),
    },
    FAST_MISSILE: {
        FACTION_RH: ('Łowca', 'Wyrzutnia szybkich rakiet (Nadrenia)'),
        FACTION_LI: ('Tropiciel', 'Wyrzutnia szybkich rakiet (Liberty)'),
        FACTION_BR: ('Organki', 'Wyrzutnia szybkich rakiet (Bretonia)'),
        FACTION_KU: ('Balista', 'Wyrzutnia szybkich rakiet (Kusari)'),
        FACTION_CO: ('Ognisty łowca', 'Wyrzutnia szybkich rakiet (Światy Pogranicza)'),
    },
    MAIN_SUPER_MISSILE: {
        FACTION_RH: ('Pogromca', 'Legendarna wyrzutnia rakiet (Nadrenia)'),
        FACTION_LI: ('Tomahawk', 'Legendarna wyrzutnia rakiet (Liberty)'),
        FACTION_BR: ('Bombarda', 'Legendarna wyrzutnia rakiet (Bretonia)'),
        FACTION_KU: ('Trebusz', 'Legendarna wyrzutnia rakiet (Kusari)'),
        FACTION_CO: ('Lansjer', 'Legendarna wyrzutnia rakiet (Światy Pogranicza)'),
    },
    SHIELD_MISSILE: {
        FACTION_RH: ('Paralizator', 'Wyrzutnia rakiet przeciwosłonowych (Nadrenia)'),
        FACTION_LI: ('Maverick', 'Wyrzutnia rakiet przeciwosłonowych (Liberty)'),
        FACTION_BR: ('Kolubryna', 'Wyrzutnia rakiet przeciwosłonowych (Bretonia)'),
        FACTION_KU: ('Kusza', 'Wyrzutnia rakiet przeciwosłonowych (Kusari)'),
        FACTION_CO: ('Nocny łowca', 'Wyrzutnia rakiet przeciwosłonowych (Światy Pogranicza)'),
    },
    CD_MISSILE: {
        FACTION_RH: ('Osa', 'Zakłócacz napędu przelotowego (Nadrenia)'),
        FACTION_LI: ('Żądło', 'Zakłócacz napędu przelotowego (Liberty)'),
        FACTION_BR: ('Falkonet', 'Zakłócacz napędu przelotowego (Bretonia)'),
        FACTION_KU: ('Harpun', 'Zakłócacz napędu przelotowego (Kusari)'),
        FACTION_CO: ('Szerszeń', 'Zakłócacz napędu przelotowego (Światy Pogranicza)'),
    },
    TORPEDO_MISSILE: {
        FACTION_RH: ('Dewastator', 'Wyrzutnia torped (Nadrenia)'),
        FACTION_LI: ('Zabójca gwiazd', 'Wyrzutnia torped (Liberty)'),
        FACTION_BR: ('Bazyliszek', 'Wyrzutnia torped (Bretonia)'),
        FACTION_KU: ('Onager', 'Wyrzutnia torped (Kusari)'),
        FACTION_CO: ('Zabójca słońc', 'Wyrzutnia torped (Światy Pogranicza)'),
    },
    MINE_CIV: {
        FACTION_RH: ('Świder', 'Stawiacz min (Nadrenia)'),
        FACTION_LI: ('Przecinak', 'Stawiacz min (Liberty)'),
        FACTION_BR: ('Dron', 'Stawiacz min (Bretonia)'),
        FACTION_KU: ('Poszukiwacz', 'Stawiacz min (Kusari)'),
        FACTION_CO: ('Pułapka na myszy', 'Stawiacz min (Światy Pogranicza)'),
    },
    MINE_PROF: {
        FACTION_RH: ('Wiertacz', 'Stawiacz min (Nadrenia)'),
        FACTION_LI: ('Brzytwa', 'Stawiacz min (Liberty)'),
        FACTION_BR: ('Wielowirnikowiec', 'Stawiacz min (Bretonia)'),
        FACTION_KU: ('Pies łańcuchowy', 'Stawiacz min (Kusari)'),
        FACTION_CO: ('Łapka na muchy', 'Stawiacz min (Światy Pogranicza)'),
    },
    MINE_MIL: {
        FACTION_RH: ('Krzykacz', 'Stawiacz min (Nadrenia)'),
        FACTION_LI: ('Rozpruwacz', 'Stawiacz min (Liberty)'),
        FACTION_BR: ('Dedal', 'Stawiacz min (Bretonia)'),
        FACTION_KU: ('Drapieżnik', 'Stawiacz min (Kusari)'),
        FACTION_CO: ('Potrzask', 'Stawiacz min (Światy Pogranicza)'),
    },
}

LAUNCHER_KINDS = {
    MAIN_MISSILE: 'Rakieta',
    FAST_MISSILE: 'Rakieta',
    MAIN_SUPER_MISSILE: 'Rakieta',
    SHIELD_MISSILE: 'Rakieta',
    CD_MISSILE: 'Zakłócacz',
    TORPEDO_MISSILE: 'Torpeda',
    MINE_CIV: 'Mina',
    MINE_PROF: 'Mina',
    MINE_MIL: 'Mina',
}

LAUNCHER_INFO = {
    MAIN_MISSILE: 'Rakieta o zrównoważonej prędkości i sile rażenia.',
    FAST_MISSILE: 'Szybsza rakieta zadająca mniejsze obrażenia.',
    MAIN_SUPER_MISSILE: 'Legendarna rakieta o wzmocnionych premiach frakcji.',
    SHIELD_MISSILE: 'Lekka rakieta do wyłączania osłon wroga.',
    CD_MISSILE: 'Lekka rakieta przechwytująca pociski i wyłączająca napędy przelotowe wroga. Zakłócacz można zamontować tylko na myśliwcach.',
    TORPEDO_MISSILE: 'Torpeda zadaje duże obrażenia kadłubowi, ale jest mało zwrotna. Tylko dla ciężkich myśliwców.',
    MINE_CIV: 'Mina cywilna do obrony przed piratami.',
    MINE_PROF: 'Profesjonalna mina bojowa do blokowania drogi przeciwnikowi.',
    MINE_MIL: 'Ciężka mina dla regularnych sił zbrojnych.',
}

LAUNCHER_FEATURES = {
    FACTION_RH: 'Nadrenia · Zapas amunicji większy o jedną trzecią.',
    FACTION_LI: 'Liberty · Promień wybuchu większy o 20%.',
    FACTION_BR: 'Bretonia · Większe obrażenia.',
    FACTION_KU: 'Kusari · Przeładowanie szybsze o jedną trzecią.',
    FACTION_CO: 'Światy Pogranicza · 25% szans na zadanie dodatkowych 40% obrażeń.',
}

EXPLOSION_INFO = (
    'Rakiety, miny i torpedy są szczególnie skuteczne przy pozyskiwaniu surowców z asteroid i kosmicznego złomu. '
    'Zadają dodatkowe obrażenia słabym punktom dużych okrętów i wrażliwym podzespołom stacji. '
    'Są mniej skuteczne przeciwko podzespołom myśliwców i innych małych statków.'
)
AMMO_NAME = 'Amunicja'
AMMO_FULL = 'Amunicja do wyrzutni {name}'
AMMO_LIMIT = 'Zapas amunicji: {limit}'
AMMO_REQUIRED = '*Wymaga amunicji typu {name}.'
AMMO_USE = 'Amunicja wymagana do obsługi urządzenia {name}.'

COUNTERMEASURES = {
    1: ('Wabik', 'Podstawowa wyrzutnia wabików'),
    2: ('Zmodyfikowany wabik', 'Zmodyfikowana wyrzutnia wabików'),
    3: ('Ulepszony wabik', 'Ulepszona wyrzutnia wabików'),
    4: ('Zaawansowany wabik', 'Zaawansowana wyrzutnia wabików'),
    5: ('Elitarny wabik', 'Elitarna wyrzutnia wabików'),
}

COUNTERMEASURE_INFO = 'Odciąga nadlatujące rakiety. Użyj w razie alarmu rakietowego.'

SUPPLIES = {
    (REPAIR, 1): ('Nanoboty', 'Zestaw nanobotów', 'Nanoboty do szybkiej naprawy kadłuba.'),
    (BATTERY, 1): ('Baterie osłony', 'Zestaw baterii osłony', 'W nagłych wypadkach baterie pozwalają przywrócić osłonę bez czekania na jej regenerację.'),
}

DEVICES = {
    'cloak_msn6': ('Kamuflaż (jednorazowy)', 'Jednorazowy moduł maskujący', 'Urządzenia można użyć tylko raz. Wyłącz je dopiero na sygnał sojuszników.'),
}

CLOAK_INFO_1 = 'Zapewnia statkowi długotrwałą niewidzialność.'
CLOAK_INFO_2 = 'Montaż wyłącznie w gnieździe wyrzutni wabików.'
CLOAK_INFO_3 = 'Aby przełączyć kamuflaż, użyj drugiego skrótu polecenia „Promień ściągający (wszystko) / Kamuflaż”. Skrót musi zawierać klawisz Ctrl.'
