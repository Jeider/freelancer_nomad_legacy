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
    Equipment.SHIPCLASS_FIGHTER: 'LS',
    Equipment.SHIPCLASS_ELITE: 'TS',
    Equipment.SHIPCLASS_FREIGHTER: 'NL',
}

SHIP_CLASS = {
    Equipment.SHIPCLASS_FIGHTER: 'Lehké stíhačky',
    Equipment.SHIPCLASS_ELITE: 'Těžké stíhačky',
    Equipment.SHIPCLASS_FREIGHTER: 'Nákladní lodě',
}

RESTRICTIONS = {
    Equipment.SHIPCLASS_FIGHTER: 'Pouze pro lehké stíhačky.',
    Equipment.SHIPCLASS_ELITE: 'Pouze pro těžké stíhačky.',
    Equipment.SHIPCLASS_FREIGHTER: 'Pouze pro nákladní lodě a CSV.',
}

EFFICIENCY = {
    Weapon.EQUIP_MAIN: 'Vojenská třída',
    Weapon.EQUIP_PIRATE: 'Profesionální třída',
    Weapon.EQUIP_CIV: 'Civilní třída',
}

ENGINE_SHORT = 'Mot.'
ENGINE_FULL = 'Motor'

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
    FACTION_RH: 'Porýní · Dvojnásobný tah do stran a vzad, ale o 10 % nižší rychlost s přídavným spalováním.',
    FACTION_LI: 'Liberty · O 5 % vyšší cestovní rychlost, ale delší nabíjení cestovního pohonu.',
    FACTION_BR: 'Bretonie · O 10 % vyšší rychlost běžného letu, ale nejnižší rychlost do stran a vzad.',
    FACTION_KU: 'Kusari · O 10 % vyšší rychlost s přídavným spalováním, ale o 5 % nižší maximální rychlost běžného letu.',
    FACTION_CO: 'Pohraniční světy · Cestovní pohon se nabíjí o 2 sekundy rychleji, ale v obou režimech letu spotřebuje o 10 % více energie.',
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
    FACTION_RH: 'Porýní · O 10 % větší kapacita energie.',
    FACTION_LI: 'Liberty · O 50 % větší zásoba energie pro přídavné spalování.',
    FACTION_BR: 'Bretonie · Kapacita a rychlost dobíjení jsou o 5 % vyšší, ale zásoba energie pro přídavné spalování je o třetinu menší.',
    FACTION_KU: 'Kusari · Energie se obnovuje o 10 % rychleji.',
    FACTION_CO: 'Pohraniční světy · Energie pro přídavné spalování se obnovuje o 33 % rychleji.',
}

SHIELD_SHORT = 'Štít'
SHIELD_FULL = 'Štít'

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
    FACTION_RH: 'Porýní · O 10 % vyšší kapacita štítu, ale o 10 % vyšší spotřeba při obnově.',
    FACTION_LI: 'Liberty · Obnova štítu spotřebuje o 25 % méně energie.',
    FACTION_BR: 'Bretonie · Štít se znovu aktivuje o 2 sekundy dříve.',
    FACTION_KU: 'Kusari · Obnova je o 10 % rychlejší, ale stálý odběr energie je o 25 % vyšší.',
    FACTION_CO: 'Pohraniční světy · Stálý odběr energie je o 40 % nižší, kapacita a rychlost obnovy jsou však o 10 % nižší.',
}

THRUSTER_NAMES = {
    RH_MAIN: 'Přídavný pohon Zwei',
    RH_CIV: 'Přídavný pohon Null',
    RH_PIRATE: 'Přídavný pohon Eins',
    LI_MAIN: 'Přídavný pohon Gama',
    LI_CIV: 'Přídavný pohon Alfa',
    LI_PIRATE: 'Přídavný pohon Beta',
    BR_MAIN: 'Pokročilý přídavný pohon',
    BR_CIV: 'Standardní přídavný pohon',
    BR_PIRATE: 'Vylepšený přídavný pohon',
    KU_MAIN: 'Přídavný pohon typu C',
    KU_CIV: 'Přídavný pohon typu A',
    KU_PIRATE: 'Přídavný pohon typu B',
    CO_ORDER: 'Elitní přídavný pohon',
    CO_CORSAIR: 'Těžký přídavný pohon',
    CO_OUTCAST: 'Přetížený přídavný pohon',
}

THRUSTER_FEATURES = {
    FACTION_RH: 'Porýní · Vyšší rychlost za cenu vyšší spotřeby energie.',
    FACTION_LI: 'Liberty · O 50 % lepší ochrana před výbuchy raket, min a další munice.',
    FACTION_BR: 'Bretonie · Nižší rychlost, ale výrazně nižší spotřeba energie.',
    FACTION_KU: 'Kusari · Mírně nižší spotřeba energie.',
    FACTION_CO: 'Pohraniční světy · Vysoká rychlost, ale výrazně vyšší spotřeba energie.',
}

ARMOR_NAMES = {
    RH_MAIN: 'Pancíř Vanguard',
    RH_CIV: 'Pancíř Revenge',
    RH_PIRATE: 'Pancíř Condor',
    LI_MAIN: 'Pancíř Express',
    LI_CIV: 'Pancíř Ceradin',
    LI_PIRATE: 'Pancíř Point Black',
    BR_MAIN: 'Pancíř Rabintex',
    BR_CIV: 'Pancíř Integris',
    BR_PIRATE: 'Pancíř Protect-Tex',
    KU_MAIN: 'Pancíř Aramid',
    KU_CIV: 'Pancíř Granite',
    KU_PIRATE: 'Pancíř Corundum',
    CO_ORDER: 'Martův pancíř',
    CO_CORSAIR: 'Plátový pancíř',
    CO_OUTCAST: 'Kevlarový pancíř',
}

ARMOR_FEATURES = {
    FACTION_RH: 'Porýní · Mírně zpevňuje trup a zabírá málo místa.',
    FACTION_LI: 'Liberty · Vyvážený poměr ochrany trupu a nároků na místo.',
    FACTION_BR: 'Bretonie · Výrazně zpevňuje trup, ale zabírá hodně místa.',
    FACTION_KU: 'Kusari · Nejmenší zpevnění trupu, ale také nejmenší nároky na místo.',
    FACTION_CO: 'Pohraniční světy · Maximální zpevnění trupu za cenu velkého záboru nákladového prostoru.',
}

ENGINE_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Lehké stíhačky přecházejí do cestovního režimu nejrychleji.',
    Equipment.SHIPCLASS_ELITE: 'Těžké stíhačky se pohybují rychleji do stran a vzad.',
    Equipment.SHIPCLASS_FREIGHTER: 'Nákladní lodě mají o 5 % vyšší cestovní rychlost, ale nabíjení trvá o 1 sekundu déle.',
}

SHIELD_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Štíty lehkých stíhaček lépe chrání před palbou stanic a velkých válečných lodí.',
    Equipment.SHIPCLASS_ELITE: None,
    Equipment.SHIPCLASS_FREIGHTER: 'Štíty nákladních lodí poskytují 75% ochranu před všemi protištítovými děly.',
}

ENGINE_WARNING = 'Bez motoru loď nevzlétne!'
ENGINE_HINT = 'Klávesou Z vypnete motor a dočasně zastavíte jeho odběr energie.'
POWER_WARNING = 'Bez generátoru loď nevzlétne!'
SHIELD_HINT = 'Plně nabitý štít spotřebuje méně energie než vypnutý nebo dobíjený štít.'
THRUSTER_HINT = 'Rychlost s přídavným spalováním závisí na motoru. Motory z Porýní ji snižují, motory z Kusari ji zvyšují.'
ARMOR_HINT = 'Pancíř zvyšuje účinnost nanobotů.'
SPEED = 'Rychlost: {speed}'
VOLUME = 'Místo v nákladovém prostoru: {volume}'

GUNS = {
    'dtr_lightgun': ('Zmije rohatá', 'Lehké dělo (Dietrichovi rebelové)'),
    'dtr_heavygun': ('Ohnivý polibek', 'Těžké dělo (Dietrichovi rebelové)'),
    'dtr_shieldgun': ('Goedendag', 'Protištítové dělo (Dietrichovi rebelové)'),
    'rh_lightgun': ('Chřestýš', 'Lehké dělo (Porýní)'),
    'rh_heavygun': ('Prokletí plamenů', 'Těžké dělo (Porýní)'),
    'rh_civgun': ('Hvězdný paprsek', 'Civilní dělo (Porýní)'),
    'rh_huntergun': ('Skrytá čepel', 'Dělo lovců odměn (Porýní)'),
    'rh_pirategun': ('Užovka', 'Pirátské dělo (Porýní)'),
    'rh_hessiangun': ('Rudý blesk', 'Dělo (Hesenci)'),
    'rh_junkergun': ('Sup', 'Dělo (Sběrači šrotu)'),
    'rh_shieldgun': ('Oslnění', 'Protištítové dělo (Porýní)'),
    'li_lightgun': ('Pomsta', 'Lehké dělo (Liberty)'),
    'li_heavygun': ('Magmatické kladivo', 'Těžké dělo (Liberty)'),
    'li_civgun': ('Spravedlnost', 'Civilní dělo (Liberty)'),
    'li_huntergun': ('Winchester', 'Dělo lovců odměn (Liberty)'),
    'li_pirategun': ('Azrael', 'Pirátské dělo (Liberty)'),
    'li_roguegun': ('Vassago', 'Dělo (Bandité z Liberty)'),
    'li_starlinegun': ('Pistolník', 'Dělo (Starlinův gang)'),
    'li_shieldgun': ('Lávová čepel', 'Protištítové dělo (Liberty)'),
    'br_lightgun': ('Rozpouštěč', 'Lehké dělo (Bretonie)'),
    'br_heavygun': ('Nebeská dráha', 'Těžké dělo (Bretonie)'),
    'br_civgun': ('Bod vzplanutí', 'Civilní dělo (Bretonie)'),
    'br_huntergun': ('Rozparovač', 'Dělo lovců odměn (Bretonie)'),
    'br_pirategun': ('Štír', 'Pirátské dělo (Bretonie)'),
    'br_xenosgun': ('Tarantule', 'Dělo (Xenos)'),
    'br_iragun': ('Zloděj hmoty', 'Dělo (Irští separatisté)'),
    'br_shieldgun': ('Sluneční dráha', 'Protištítové dělo (Bretonie)'),
    'ku_lightgun': ('Hrom', 'Lehké dělo (Kusari)'),
    'ku_heavygun': ('Dezinfektor', 'Těžké dělo (Kusari)'),
    'ku_civgun': ('Hélios', 'Civilní dělo (Kusari)'),
    'ku_huntergun': ('Zběsilost', 'Dělo lovců odměn (Kusari)'),
    'ku_pirategun': ('Tantó', 'Pirátské dělo (Kusari)'),
    'ku_shinobigun': ('Nindžató', 'Dělo (Šinobi)'),
    'ku_dragongun': ('Wakizaši', 'Dělo (Krvaví draci)'),
    'ku_shieldgun': ('Oslabovač', 'Protištítové dělo (Kusari)'),
    'or_lightgun': ('Kerberos', 'Lehké dělo (Řád)'),
    'or_heavygun': ('Onyx', 'Těžké dělo (Řád)'),
    'bw_corsairgun': ('Salamanka', 'Dělo (Korzáři)'),
    'bw_shieldgun': ('Rapír', 'Protištítové dělo (Pohraniční světy)'),
    'bw_outcastgun': ('Drak', 'Dělo (Vyhnanci)'),
    'bw_civgun': ('Angelito', 'Civilní dělo (Pohraniční světy)'),
    'bw_pirategun': ('Dragoun', 'Pirátské dělo (Pohraniční světy)'),
    'asf_lightgun': ('Diamant', 'Těžké dělo (ASF)'),
    'asf_heavygun': ('Diamant', 'Těžké dělo (ASF)'),
}

GUN_RATES = {
    Weapon.REFIRE_RATE_10: 'Maximální kadence, minimální poškození na výstřel.',
    Weapon.REFIRE_RATE_8: 'Vysoká kadence, nízké poškození na výstřel.',
    Weapon.REFIRE_RATE_6: 'Zvýšená kadence, mírně nižší poškození na výstřel.',
    Weapon.REFIRE_RATE_4: 'Střední kadence i poškození na výstřel.',
    Weapon.REFIRE_RATE_3: 'Vyšší poškození na výstřel při mírně nižší kadenci.',
    Weapon.REFIRE_RATE_2: 'Vysoké poškození na výstřel při nízké kadenci.',
    Weapon.REFIRE_RATE_1: 'Maximální poškození na výstřel při minimální kadenci.',
}

GUN_FEATURES = {
    FACTION_RH: 'Porýní · Delší dostřel.',
    FACTION_LI: 'Liberty · Lepší odolnost vůči výbuchům raket, min a další munice.',
    FACTION_BR: 'Bretonie · O 50 % pevnější plášť.',
    FACTION_KU: 'Kusari · O 10 % vyšší poškození štítů.',
    FACTION_CO: 'Pohraniční světy · O 10 % nižší spotřeba energie.',
}

GAS_HINT = 'Účinně zkapalňuje oblaka plynu.'
SHIELD_GUN_HINT = 'Silně poškozuje štíty, ale nepoškozuje trup.'

LAUNCHERS = {
    MAIN_MISSILE: {
        FACTION_RH: ('Ničitel', 'Standardní raketomet (Porýní)'),
        FACTION_LI: ('Oštěp', 'Standardní raketomet (Liberty)'),
        FACTION_BR: ('Moždíř', 'Standardní raketomet (Bretonie)'),
        FACTION_KU: ('Katapult', 'Standardní raketomet (Kusari)'),
        FACTION_CO: ('Šipka', 'Standardní raketomet (Pohraniční světy)'),
    },
    FAST_MISSILE: {
        FACTION_RH: ('Lovec', 'Raketomet pro rychlé rakety (Porýní)'),
        FACTION_LI: ('Stopař', 'Raketomet pro rychlé rakety (Liberty)'),
        FACTION_BR: ('Varhany', 'Raketomet pro rychlé rakety (Bretonie)'),
        FACTION_KU: ('Balista', 'Raketomet pro rychlé rakety (Kusari)'),
        FACTION_CO: ('Ohnivý lovec', 'Raketomet pro rychlé rakety (Pohraniční světy)'),
    },
    MAIN_SUPER_MISSILE: {
        FACTION_RH: ('Potlačovač', 'Legendární raketomet (Porýní)'),
        FACTION_LI: ('Tomahawk', 'Legendární raketomet (Liberty)'),
        FACTION_BR: ('Bombarda', 'Legendární raketomet (Bretonie)'),
        FACTION_KU: ('Trebuchet', 'Legendární raketomet (Kusari)'),
        FACTION_CO: ('Kopiník', 'Legendární raketomet (Pohraniční světy)'),
    },
    SHIELD_MISSILE: {
        FACTION_RH: ('Paralyzér', 'Protištítový raketomet (Porýní)'),
        FACTION_LI: ('Samotář', 'Protištítový raketomet (Liberty)'),
        FACTION_BR: ('Kolubrína', 'Protištítový raketomet (Bretonie)'),
        FACTION_KU: ('Kuše', 'Protištítový raketomet (Kusari)'),
        FACTION_CO: ('Noční lovec', 'Protištítový raketomet (Pohraniční světy)'),
    },
    CD_MISSILE: {
        FACTION_RH: ('Vosa', 'Rušička cestovního pohonu (Porýní)'),
        FACTION_LI: ('Žihadlo', 'Rušička cestovního pohonu (Liberty)'),
        FACTION_BR: ('Falkonet', 'Rušička cestovního pohonu (Bretonie)'),
        FACTION_KU: ('Harpuna', 'Rušička cestovního pohonu (Kusari)'),
        FACTION_CO: ('Sršeň', 'Rušička cestovního pohonu (Pohraniční světy)'),
    },
    TORPEDO_MISSILE: {
        FACTION_RH: ('Pustošitel', 'Torpédomet (Porýní)'),
        FACTION_LI: ('Zabiják hvězd', 'Torpédomet (Liberty)'),
        FACTION_BR: ('Bazilišek', 'Torpédomet (Bretonie)'),
        FACTION_KU: ('Onager', 'Torpédomet (Kusari)'),
        FACTION_CO: ('Zabiják sluncí', 'Torpédomet (Pohraniční světy)'),
    },
    MINE_CIV: {
        FACTION_RH: ('Šnek', 'Kladeč min (Porýní)'),
        FACTION_LI: ('Řezák', 'Kladeč min (Liberty)'),
        FACTION_BR: ('Dron', 'Kladeč min (Bretonie)'),
        FACTION_KU: ('Hledač', 'Kladeč min (Kusari)'),
        FACTION_CO: ('Past na myši', 'Kladeč min (Pohraniční světy)'),
    },
    MINE_PROF: {
        FACTION_RH: ('Vrták', 'Kladeč min (Porýní)'),
        FACTION_LI: ('Břitva', 'Kladeč min (Liberty)'),
        FACTION_BR: ('Multikoptéra', 'Kladeč min (Bretonie)'),
        FACTION_KU: ('Pes na řetězu', 'Kladeč min (Kusari)'),
        FACTION_CO: ('Plácačka', 'Kladeč min (Pohraniční světy)'),
    },
    MINE_MIL: {
        FACTION_RH: ('Křikloun', 'Kladeč min (Porýní)'),
        FACTION_LI: ('Rozparovač', 'Kladeč min (Liberty)'),
        FACTION_BR: ('Daidalos', 'Kladeč min (Bretonie)'),
        FACTION_KU: ('Predátor', 'Kladeč min (Kusari)'),
        FACTION_CO: ('Past na medvědy', 'Kladeč min (Pohraniční světy)'),
    },
}

LAUNCHER_KINDS = {
    MAIN_MISSILE: 'Raketa',
    FAST_MISSILE: 'Raketa',
    MAIN_SUPER_MISSILE: 'Raketa',
    SHIELD_MISSILE: 'Raketa',
    CD_MISSILE: 'Rušička',
    TORPEDO_MISSILE: 'Torpédo',
    MINE_CIV: 'Mina',
    MINE_PROF: 'Mina',
    MINE_MIL: 'Mina',
}

LAUNCHER_INFO = {
    MAIN_MISSILE: 'Vyvážená raketa se střední rychlostí a účinkem.',
    FAST_MISSILE: 'Rychlejší raketa s nižším poškozením.',
    MAIN_SUPER_MISSILE: 'Legendární raketa s posílenými bonusy frakce.',
    SHIELD_MISSILE: 'Lehká raketa k vyřazení nepřátelských štítů.',
    CD_MISSILE: 'Lehká raketa zachytí nepřátelské rakety a vyřadí cestovní pohon protivníka. Rušička je určena jen pro stíhačky.',
    TORPEDO_MISSILE: 'Torpédo silně poškozuje trup, ale špatně manévruje. Pouze pro těžké stíhačky.',
    MINE_CIV: 'Civilní mina na obranu před piráty.',
    MINE_PROF: 'Profesionální bojová mina pro vytváření překážek v cestě nepřítele.',
    MINE_MIL: 'Těžká mina pro pravidelné vojenské jednotky.',
}

LAUNCHER_FEATURES = {
    FACTION_RH: 'Porýní · O třetinu větší zásoba munice.',
    FACTION_LI: 'Liberty · O 20 % větší poloměr výbuchu.',
    FACTION_BR: 'Bretonie · Vyšší poškození.',
    FACTION_KU: 'Kusari · O třetinu rychlejší přebíjení.',
    FACTION_CO: 'Pohraniční světy · 25% šance způsobit o 40 % větší poškození.',
}

EXPLOSION_INFO = (
    'Rakety, miny a torpéda jsou zvlášť účinné při těžbě surovin z asteroidů a vesmírného odpadu. '
    'Způsobují vyšší poškození slabých míst velkých lodí a zranitelných součástí stanic. '
    'Proti součástem stíhaček a jiných malých lodí jsou méně účinné.'
)
AMMO_NAME = 'Munice'
AMMO_FULL = 'Munice pro {name}'
AMMO_LIMIT = 'Zásoba munice: {limit}'
AMMO_REQUIRED = '*Vyžaduje munici typu {name}.'
AMMO_USE = 'Nutné pro použití zařízení {name}.'

COUNTERMEASURES = {
    1: ('Návnada', 'Základní vypouštěč návnad'),
    2: ('Upravená návnada', 'Upravený vypouštěč návnad'),
    3: ('Vylepšená návnada', 'Vylepšený vypouštěč návnad'),
    4: ('Pokročilá návnada', 'Pokročilý vypouštěč návnad'),
    5: ('Elitní návnada', 'Elitní vypouštěč návnad'),
}

COUNTERMEASURE_INFO = 'Odvádí přilétající rakety. Použijte při raketovém poplachu.'

SUPPLIES = {
    (REPAIR, 1): ('Nanoboti', 'Sada nanobotů', 'Nanoboti pro rychlou opravu trupu.'),
    (BATTERY, 1): ('Baterie štítu', 'Sada baterií štítu', 'V nouzi baterie obnoví štít bez čekání na regeneraci.'),
}

DEVICES = {
    'cloak_msn6': ('Maskování (jednorázové)', 'Jednorázové maskovací zařízení', 'Zařízení lze použít jen jednou. Vypněte je až na signál spojenců.'),
}

CLOAK_INFO_1 = 'Udrží vaši loď dlouho neviditelnou.'
CLOAK_INFO_2 = 'Lze osadit jen do slotu pro protiopatření.'
CLOAK_INFO_3 = 'Maskování přepnete druhou klávesovou zkratkou pro „Vlečný paprsek (vše) / Maskování“. Zkratka musí obsahovat klávesu Ctrl.'
