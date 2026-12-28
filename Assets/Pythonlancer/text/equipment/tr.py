from world.names import *
from world.equipment import Equipment
from world.weapon import Weapon


MODEL_NAME = '{model} {kind}'

MARK_NAMES = {
    1: 'A tipi',
    2: 'B tipi',
    3: 'C tipi',
    4: 'D tipi',
    5: 'E tipi',
}

SHIP_SHORT = {
    Equipment.SHIPCLASS_FIGHTER: 'HA',
    Equipment.SHIPCLASS_ELITE: 'AA',
    Equipment.SHIPCLASS_FREIGHTER: 'YG',
}

SHIP_CLASS = {
    Equipment.SHIPCLASS_FIGHTER: 'Hafif avcılar',
    Equipment.SHIPCLASS_ELITE: 'Ağır avcılar',
    Equipment.SHIPCLASS_FREIGHTER: 'Yük gemileri',
}

RESTRICTIONS = {
    Equipment.SHIPCLASS_FIGHTER: 'Yalnızca hafif avcılara takılabilir.',
    Equipment.SHIPCLASS_ELITE: 'Yalnızca ağır avcılara takılabilir.',
    Equipment.SHIPCLASS_FREIGHTER: 'Yalnızca yük gemilerine ve CSV tipi gemilere takılabilir.',
}

EFFICIENCY = {
    Weapon.EQUIP_MAIN: 'Askerî',
    Weapon.EQUIP_PIRATE: 'Profesyonel',
    Weapon.EQUIP_CIV: 'Sivil',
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
    FACTION_RH: 'Rheinland · Yanal ve geri itiş iki kat daha güçlüdür. Art yakıcıyla hız %10 azalır.',
    FACTION_LI: 'Liberty · Seyir hızı %5 daha yüksektir. Seyir motoru daha geç devreye girer.',
    FACTION_BR: 'Bretonia · Normal uçuşta hız %10 artar. Yanal ve geri uçuşta en yavaş motordur.',
    FACTION_KU: 'Kusari · Art yakıcıyla hız %10 artar. Normal uçuşta azami hız %5 düşer.',
    FACTION_CO: 'Sınır Dünyaları · Seyir motoru 2 saniye erken devreye girer. Normal uçuşta ve seyirde %10 daha fazla enerji tüketir.',
}

POWER_SHORT = 'Jen.'
POWER_FULL = 'Jeneratör'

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
    FACTION_RH: 'Rheinland · Enerji kapasitesi %10 daha yüksektir.',
    FACTION_LI: 'Liberty · Art yakıcı için ayrılan enerji %50 daha fazladır.',
    FACTION_BR: 'Bretonia · Kapasite ve şarj hızı %5 artar. Art yakıcıya üçte bir oranında daha az enerji ayrılır.',
    FACTION_KU: 'Kusari · Enerji %10 daha hızlı yenilenir.',
    FACTION_CO: 'Sınır Dünyaları · Art yakıcının enerjisi %33 daha hızlı yenilenir.',
}

SHIELD_SHORT = 'Kalkan'
SHIELD_FULL = 'Kalkan jeneratörü'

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
    FACTION_RH: 'Rheinland · Kalkan kapasitesi %10 artar. Yeniden şarj için %10 daha fazla enerji gerekir.',
    FACTION_LI: 'Liberty · Kalkanı yeniden şarj etmek için %25 daha az enerji gerekir.',
    FACTION_BR: 'Bretonia · Kalkan 2 saniye erken devreye girer.',
    FACTION_KU: 'Kusari · Şarj hızı %10, sürekli enerji tüketimi %25 artar.',
    FACTION_CO: 'Sınır Dünyaları · Sürekli enerji tüketimi %40 azalır. Kapasite ve şarj hızı %10 düşer.',
}

THRUSTER_NAMES = {
    RH_MAIN: 'Art yakıcı 2',
    RH_CIV: 'Art yakıcı 0',
    RH_PIRATE: 'Art yakıcı 1',
    LI_MAIN: 'Gama art yakıcı',
    LI_CIV: 'Alfa art yakıcı',
    LI_PIRATE: 'Beta art yakıcı',
    BR_MAIN: 'İleri teknoloji art yakıcı',
    BR_CIV: 'Standart art yakıcı',
    BR_PIRATE: 'Geliştirilmiş art yakıcı',
    KU_MAIN: 'C tipi art yakıcı',
    KU_CIV: 'A tipi art yakıcı',
    KU_PIRATE: 'B tipi art yakıcı',
    CO_ORDER: 'Seçkin art yakıcı',
    CO_CORSAIR: 'Ağır art yakıcı',
    CO_OUTCAST: 'Aşırı yüklü art yakıcı',
}

THRUSTER_FEATURES = {
    FACTION_RH: 'Rheinland · Daha fazla enerji tüketerek daha yüksek hıza ulaşır.',
    FACTION_LI: 'Liberty · Füze, mayın ve diğer mühimmatın patlamalarına karşı %50 daha iyi koruma sağlar.',
    FACTION_BR: 'Bretonia · Daha düşük hızda çok daha az enerji tüketir.',
    FACTION_KU: 'Kusari · Biraz daha az enerji tüketir.',
    FACTION_CO: 'Sınır Dünyaları · Yüksek hız sağlar ancak çok daha fazla enerji tüketir.',
}

ARMOR_NAMES = {
    RH_MAIN: 'Vanguard zırhı',
    RH_CIV: 'Revenge zırhı',
    RH_PIRATE: 'Condor zırhı',
    LI_MAIN: 'Express zırhı',
    LI_CIV: 'Ceradin zırhı',
    LI_PIRATE: 'Point Black zırhı',
    BR_MAIN: 'Rabintex zırhı',
    BR_CIV: 'Integris zırhı',
    BR_PIRATE: 'Protect-Tex zırhı',
    KU_MAIN: 'Aramid zırhı',
    KU_CIV: 'Granite zırhı',
    KU_PIRATE: 'Corundum zırhı',
    CO_ORDER: 'Mars zırhı',
    CO_CORSAIR: 'Plaka zırh',
    CO_OUTCAST: 'Kevlar zırh',
}

ARMOR_FEATURES = {
    FACTION_RH: 'Rheinland · Az yer kaplar ve orta düzeyde koruma sağlar.',
    FACTION_LI: 'Liberty · Koruma ile kapladığı alan arasında iyi bir denge sunar.',
    FACTION_BR: 'Bretonia · Güçlü koruma sağlar ancak ambarda çok yer kaplar.',
    FACTION_KU: 'Kusari · En az yer kaplayan ve gövdeyi en az güçlendiren zırhtır.',
    FACTION_CO: 'Sınır Dünyaları · En güçlü korumayı sağlar ve çok yer kaplar.',
}

ENGINE_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Seyir moduna en hızlı hafif avcılar geçer.',
    Equipment.SHIPCLASS_ELITE: 'Ağır avcılar yanlara ve geriye daha hızlı hareket eder.',
    Equipment.SHIPCLASS_FREIGHTER: 'Yük gemilerinde seyir hızı %5 artar ancak seyir motoru 1 saniye geç devreye girer.',
}

SHIELD_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Hafif avcı kalkanları, istasyonların ve savaş gemilerinin ateşine karşı daha iyi koruma sağlar.',
    Equipment.SHIPCLASS_ELITE: None,
    Equipment.SHIPCLASS_FREIGHTER: 'Yük gemisi kalkanları tüm kalkan kırıcı silahlara karşı %75 koruma sağlar.',
}

ENGINE_WARNING = 'Motor olmadan kalkış yapamazsın!'
ENGINE_HINT = 'Z tuşuyla motoru kapatabilirsin. Kapalı motor enerji tüketmez.'
POWER_WARNING = 'Jeneratör olmadan kalkış yapamazsın!'
SHIELD_HINT = 'Tam dolu kalkan, devre dışı veya şarj olmakta olan bir kalkandan daha az enerji tüketir.'
THRUSTER_HINT = 'Art yakıcıyla ulaşabileceğin hız motora da bağlıdır. Rheinland motorları bu hızı düşürür, Kusari motorları artırır.'
ARMOR_HINT = 'Zırh, nanobotların onarım verimini artırır.'
SPEED = 'Hız: {speed}'
VOLUME = 'Hacim: {volume}'

GUNS = {
    'dtr_lightgun': ('Hornviper', 'Hafif top (Dietrich lázadói)'),
    'dtr_heavygun': ('Firekiss', 'Ağır top (Dietrich lázadói)'),
    'dtr_shieldgun': ('Goedendag', 'Kalkan kırıcı top (Dietrich lázadói)'),
    'rh_lightgun': ('Rattlesnake', 'Hafif top (Rheinland)'),
    'rh_heavygun': ('Flamecurse', 'Ağır top (Rheinland)'),
    'rh_civgun': ('Starbeam', 'Sivil top (Rheinland)'),
    'rh_huntergun': ('Stealthblade', 'Ödül avcısı topu (Rheinland)'),
    'rh_pirategun': ('Natter', 'Korsan topu (Rheinland)'),
    'rh_hessiangun': ('Roter Blitz', 'Top (Hessenliler)'),
    'rh_junkergun': ('Vulture', 'Top (Hurdacılar)'),
    'rh_shieldgun': ('Dazzler', 'Kalkan kırıcı top (Rheinland)'),
    'li_lightgun': ('Vengeance', 'Hafif top (Liberty)'),
    'li_heavygun': ('Magma Hammer', 'Ağır top (Liberty)'),
    'li_civgun': ('Justice', 'Sivil top (Liberty)'),
    'li_huntergun': ('Winchester', 'Ödül avcısı topu (Liberty)'),
    'li_pirategun': ('Azrael', 'Korsan topu (Liberty)'),
    'li_roguegun': ('Vassago', 'Top (Liberty Haydutları)'),
    'li_starlinegun': ('Gunslinger', 'Top (Starline Çetesi)'),
    'li_shieldgun': ('Lavablade', 'Kalkan kırıcı top (Liberty)'),
    'br_lightgun': ('Dissolver', 'Hafif top (Bretonia)'),
    'br_heavygun': ('Skyrail', 'Ağır top (Bretonia)'),
    'br_civgun': ('Flashpoint', 'Sivil top (Bretonia)'),
    'br_huntergun': ('Ripper', 'Ödül avcısı topu (Bretonia)'),
    'br_pirategun': ('Scorpion', 'Korsan topu (Bretonia)'),
    'br_xenosgun': ('Tarantula', 'Top (Xenos)'),
    'br_iragun': ('Matterthief', 'Top (İrlandalı Ayrılıkçılar)'),
    'br_shieldgun': ('Sunrail', 'Kalkan kırıcı top (Bretonia)'),
    'ku_lightgun': ('Skyblast', 'Hafif top (Kusari)'),
    'ku_heavygun': ('Disinfector', 'Ağır top (Kusari)'),
    'ku_civgun': ('Helios', 'Sivil top (Kusari)'),
    'ku_huntergun': ('Fury', 'Ödül avcısı topu (Kusari)'),
    'ku_pirategun': ('Tanto', 'Korsan topu (Kusari)'),
    'ku_shinobigun': ('Ninjato', 'Top (Şinobiler)'),
    'ku_dragongun': ('Wakizashi', 'Top (Kan Ejderleri)'),
    'ku_shieldgun': ('Debilitator', 'Kalkan kırıcı top (Kusari)'),
    'or_lightgun': ('Cerberus', 'Hafif top (Tarikat)'),
    'or_heavygun': ('Onyx', 'Ağır top (Tarikat)'),
    'bw_corsairgun': ('Salamanca', 'Top (Korsanlar)'),
    'bw_shieldgun': ('Rapier', 'Kalkan kırıcı top (Sınır Dünyaları)'),
    'bw_outcastgun': ('Wyrm', 'Top (Sürgünler)'),
    'bw_civgun': ('Angelito', 'Sivil top (Sınır Dünyaları)'),
    'bw_pirategun': ('Dragoon', 'Korsan topu (Sınır Dünyaları)'),
    'asf_lightgun': ('Diamondback', 'Ağır top (ASF)'),
    'asf_heavygun': ('Diamondback', 'Ağır top (ASF)'),
}

GUN_RATES = {
    Weapon.REFIRE_RATE_10: 'En yüksek atış hızı ve atış başına en düşük hasar.',
    Weapon.REFIRE_RATE_8: 'Yüksek atış hızı ve atış başına düşük hasar.',
    Weapon.REFIRE_RATE_6: 'Biraz daha hızlı ateş eder ancak atış başına biraz daha az hasar verir.',
    Weapon.REFIRE_RATE_4: 'Orta düzeyde atış hızı ve hasar.',
    Weapon.REFIRE_RATE_3: 'Biraz daha yavaş ateş eder ancak atış başına daha fazla hasar verir.',
    Weapon.REFIRE_RATE_2: 'Düşük atış hızı ve atış başına yüksek hasar.',
    Weapon.REFIRE_RATE_1: 'En düşük atış hızı ve atış başına en yüksek hasar.',
}

GUN_FEATURES = {
    FACTION_RH: 'Rheinland · Daha uzun menzil.',
    FACTION_LI: 'Liberty · Füze, mayın ve diğer mühimmatın patlamalarına karşı daha iyi koruma.',
    FACTION_BR: 'Bretonia · %50 daha dayanıklı dış kaplama.',
    FACTION_KU: 'Kusari · Kalkanlara karşı %10 daha fazla hasar.',
    FACTION_CO: 'Sınır Dünyaları · %10 daha az enerji tüketimi.',
}

GAS_HINT = 'Gaz bulutlarını sıvılaştırmada özellikle etkilidir.'
SHIELD_GUN_HINT = 'Kalkanlara ağır hasar verir. Gemi gövdesine zarar vermez.'

LAUNCHERS = {
    MAIN_MISSILE: {
        FACTION_RH: ('Destroyer', 'Füze fırlatıcı (Rheinland)'),
        FACTION_LI: ('Javelin', 'Füze fırlatıcı (Liberty)'),
        FACTION_BR: ('Mortar', 'Füze fırlatıcı (Bretonia)'),
        FACTION_KU: ('Catapult', 'Füze fırlatıcı (Kusari)'),
        FACTION_CO: ('Dart', 'Füze fırlatıcı (Sınır Dünyaları)'),
    },
    FAST_MISSILE: {
        FACTION_RH: ('Hunter', 'Hızlı füze fırlatıcı (Rheinland)'),
        FACTION_LI: ('Stalker', 'Hızlı füze fırlatıcı (Liberty)'),
        FACTION_BR: ('Ribauldequin', 'Hızlı füze fırlatıcı (Bretonia)'),
        FACTION_KU: ('Ballista', 'Hızlı füze fırlatıcı (Kusari)'),
        FACTION_CO: ('FireStalker', 'Hızlı füze fırlatıcı (Sınır Dünyaları)'),
    },
    MAIN_SUPER_MISSILE: {
        FACTION_RH: ('Supressor', 'Efsanevi füze fırlatıcı (Rheinland)'),
        FACTION_LI: ('Tomahawk', 'Efsanevi füze fırlatıcı (Liberty)'),
        FACTION_BR: ('Bombard', 'Efsanevi füze fırlatıcı (Bretonia)'),
        FACTION_KU: ('Trebuchet', 'Efsanevi füze fırlatıcı (Kusari)'),
        FACTION_CO: ('Lancer', 'Efsanevi füze fırlatıcı (Sınır Dünyaları)'),
    },
    SHIELD_MISSILE: {
        FACTION_RH: ('Paralyzer', 'Kalkan kırıcı füze fırlatıcı (Rheinland)'),
        FACTION_LI: ('Maverick', 'Kalkan kırıcı füze fırlatıcı (Liberty)'),
        FACTION_BR: ('Culverine', 'Kalkan kırıcı füze fırlatıcı (Bretonia)'),
        FACTION_KU: ('Arbalet', 'Kalkan kırıcı füze fırlatıcı (Kusari)'),
        FACTION_CO: ('NightStalker', 'Kalkan kırıcı füze fırlatıcı (Sınır Dünyaları)'),
    },
    CD_MISSILE: {
        FACTION_RH: ('Wasp', 'Seyir bozucu (Rheinland)'),
        FACTION_LI: ('Stinger', 'Seyir bozucu (Liberty)'),
        FACTION_BR: ('Falconet', 'Seyir bozucu (Bretonia)'),
        FACTION_KU: ('Harpoon', 'Seyir bozucu (Kusari)'),
        FACTION_CO: ('Hornet', 'Seyir bozucu (Sınır Dünyaları)'),
    },
    TORPEDO_MISSILE: {
        FACTION_RH: ('Devastator', 'Torpido fırlatıcı (Rheinland)'),
        FACTION_LI: ('Starkiller', 'Torpido fırlatıcı (Liberty)'),
        FACTION_BR: ('Basilisk', 'Torpido fırlatıcı (Bretonia)'),
        FACTION_KU: ('Onager', 'Torpido fırlatıcı (Kusari)'),
        FACTION_CO: ('Sunslayer', 'Torpido fırlatıcı (Sınır Dünyaları)'),
    },
    MINE_CIV: {
        FACTION_RH: ('Screw', 'Mayın döşeyici (Rheinland)'),
        FACTION_LI: ('Cutter', 'Mayın döşeyici (Liberty)'),
        FACTION_BR: ('Drone', 'Mayın döşeyici (Bretonia)'),
        FACTION_KU: ('Seeker', 'Mayın döşeyici (Kusari)'),
        FACTION_CO: ('Mousetrap', 'Mayın döşeyici (Sınır Dünyaları)'),
    },
    MINE_PROF: {
        FACTION_RH: ('Driller', 'Mayın döşeyici (Rheinland)'),
        FACTION_LI: ('Razor', 'Mayın döşeyici (Liberty)'),
        FACTION_BR: ('Multicopter', 'Mayın döşeyici (Bretonia)'),
        FACTION_KU: ('Chained dog', 'Mayın döşeyici (Kusari)'),
        FACTION_CO: ('Swatter', 'Mayın döşeyici (Sınır Dünyaları)'),
    },
    MINE_MIL: {
        FACTION_RH: ('Screamer', 'Mayın döşeyici (Rheinland)'),
        FACTION_LI: ('Ripper', 'Mayın döşeyici (Liberty)'),
        FACTION_BR: ('Dedal', 'Mayın döşeyici (Bretonia)'),
        FACTION_KU: ('Predator', 'Mayın döşeyici (Kusari)'),
        FACTION_CO: ('Beartrap', 'Mayın döşeyici (Sınır Dünyaları)'),
    },
}

LAUNCHER_KINDS = {
    MAIN_MISSILE: 'Füze',
    FAST_MISSILE: 'Füze',
    MAIN_SUPER_MISSILE: 'Füze',
    SHIELD_MISSILE: 'Füze',
    CD_MISSILE: 'Seyir bozucu füze',
    TORPEDO_MISSILE: 'Torpido',
    MINE_CIV: 'Mayın',
    MINE_PROF: 'Mayın',
    MINE_MIL: 'Mayın',
}

LAUNCHER_INFO = {
    MAIN_MISSILE: 'Orta hızda ve orta patlama gücünde dengeli bir füze.',
    FAST_MISSILE: 'Daha hızlı uçar ancak daha az hasar verir.',
    MAIN_SUPER_MISSILE: 'Bağlı olduğu grubun bonusları güçlendirilmiş efsanevi füze.',
    SHIELD_MISSILE: 'Düşman kalkanlarını devre dışı bırakan hafif füze.',
    CD_MISSILE: 'Düşman füzelerini önler ve seyir motorunu devre dışı bırakır. Bu hafif füzeyi yalnızca avcılar kullanabilir.',
    TORPEDO_MISSILE: 'Gövdeye ağır hasar verir ancak manevra kabiliyeti düşüktür. Yalnızca ağır avcılar torpido taşıyabilir.',
    MINE_CIV: 'Korsan saldırılarını püskürtmek için tasarlanmış sivil mayın.',
    MINE_PROF: 'Profesyonel pilotların düşmanın yolunu kesmek için kullandığı mayın.',
    MINE_MIL: 'Düzenli silahlı kuvvetler için ağır mayın.',
}

LAUNCHER_FEATURES = {
    FACTION_RH: 'Rheinland · Üçte bir oranında daha fazla mühimmat.',
    FACTION_LI: 'Liberty · %20 daha geniş patlama yarıçapı.',
    FACTION_BR: 'Bretonia · Daha yüksek hasar.',
    FACTION_KU: 'Kusari · Üçte bir oranında daha hızlı yeniden yükleme.',
    FACTION_CO: 'Sınır Dünyaları · %25 olasılıkla %40 ek hasar verir.',
}

EXPLOSION_INFO = (
    'Füzeler, mayınlar ve torpidolar asteroitlerden ve uzay enkazından malzeme çıkarmada özellikle etkilidir. '
    'Büyük savaş gemilerinin zayıf noktalarına ve istasyonların hassas bölümlerine ek hasar verirler. '
    'Avcıların ve diğer küçük gemilerin parçalarına karşı daha az etkilidirler.'
)
AMMO_NAME = 'Mühimmat'
AMMO_FULL = 'Mühimmat — {name}'
AMMO_LIMIT = 'Mühimmat kapasitesi: {limit}'
AMMO_REQUIRED = '*Gerekli mühimmat: {name}.'
AMMO_USE = 'Kullanan silah: {name}.'

COUNTERMEASURES = {
    1: ('Yem', 'Basit yem atıcı'),
    2: ('Modifiye yem', 'Modifiye yem atıcı'),
    3: ('Geliştirilmiş yem', 'Geliştirilmiş yem atıcı'),
    4: ('Gelişmiş yem', 'Gelişmiş yem atıcı'),
    5: ('Seçkin yem', 'Seçkin yem atıcı'),
}

COUNTERMEASURE_INFO = 'Gelen füzeleri saptırır. Füze uyarısı aldığında kullan.'

SUPPLIES = {
    (REPAIR, 1): ('Nanobotlar', 'Nanobot paketi', 'Nanobotlar geminin gövdesini hızla onarır.'),
    (BATTERY, 1): ('Kalkan bataryaları', 'Kalkan bataryası paketi', 'Acil durumlarda yenilenmesini beklemeden kalkanı anında doldurur.'),
}

DEVICES = {
    'cloak_msn6': ('Gizlenme cihazı (tek kullanım)', 'Tek kullanımlık gizlenme cihazı', 'Yalnızca bir kez kullanılabilir. Gizlenme özelliğini ancak müttefiklerinden işaret alınca kapat.'),
}

CLOAK_INFO_1 = 'Gemini uzun süre görünmez kılar.'
CLOAK_INFO_2 = 'Özel ekipman yuvasına takılır.'
CLOAK_INFO_3 = 'Gizlenmeyi açıp kapatmak için Özel ekipman menüsündeki gizlenme simgesine tıkla.'
