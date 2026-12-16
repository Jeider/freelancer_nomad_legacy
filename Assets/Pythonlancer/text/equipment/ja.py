from world.names import *
from world.equipment import Equipment
from world.weapon import Weapon


MODEL_NAME = '{model} {kind}'

MARK_NAMES = {
    1: 'タイプ A',
    2: 'タイプ B',
    3: 'タイプ C',
    4: 'タイプ D',
    5: 'タイプ E',
}

SHIP_SHORT = {
    Equipment.SHIPCLASS_FIGHTER: '軽戦',
    Equipment.SHIPCLASS_ELITE: '重戦',
    Equipment.SHIPCLASS_FREIGHTER: '貨物',
}

SHIP_CLASS = {
    Equipment.SHIPCLASS_FIGHTER: '軽戦闘機',
    Equipment.SHIPCLASS_ELITE: '重戦闘機',
    Equipment.SHIPCLASS_FREIGHTER: '貨物船',
}

RESTRICTIONS = {
    Equipment.SHIPCLASS_FIGHTER: '軽戦闘機専用。',
    Equipment.SHIPCLASS_ELITE: '重戦闘機専用。',
    Equipment.SHIPCLASS_FREIGHTER: '貨物船およびCSV専用。',
}

EFFICIENCY = {
    Weapon.EQUIP_MAIN: '軍用',
    Weapon.EQUIP_PIRATE: '業務用',
    Weapon.EQUIP_CIV: '民間用',
}

ENGINE_SHORT = 'エンジン'
ENGINE_FULL = 'エンジン'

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
    FACTION_RH: 'ラインラント · 横方向と後方への推力は2倍になるが、ブースト時の速度は10%低下する。',
    FACTION_LI: 'リバティ · 巡航速度が5%上がるが、巡航開始までの充電時間が長くなる。',
    FACTION_BR: 'ブレトニア · 通常飛行速度が10%上がるが、横移動と後退の速度は最も遅い。',
    FACTION_KU: 'クサリ · ブースト時の速度が10%上がるが、通常飛行時の最高速度は5%低下する。',
    FACTION_CO: '辺境宙域 · 巡航までの充電時間が2秒短くなるが、通常飛行中も巡航中も消費エネルギーが10%増える。',
}

POWER_SHORT = '発電機'
POWER_FULL = '発電機'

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
    FACTION_RH: 'ラインラント · エネルギー容量が10%増える。',
    FACTION_LI: 'リバティ · ブースト用のエネルギー容量が50%増える。',
    FACTION_BR: 'ブレトニア · 容量と充電速度が5%上がるが、ブースト用のエネルギー容量は3分の1減る。',
    FACTION_KU: 'クサリ · エネルギーの回復が10%速くなる。',
    FACTION_CO: '辺境宙域 · ブースト用エネルギーの回復が33%速くなる。',
}

SHIELD_SHORT = 'シールド'
SHIELD_FULL = 'シールド'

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
    FACTION_RH: 'ラインラント · シールド容量が10%増えるが、回復時の消費エネルギーも10%増える。',
    FACTION_LI: 'リバティ · 回復時の消費エネルギーが25%減る。',
    FACTION_BR: 'ブレトニア · シールドの再起動が2秒早くなる。',
    FACTION_KU: 'クサリ · 回復速度が10%上がるが、常時消費するエネルギーが25%増える。',
    FACTION_CO: '辺境宙域 · 常時消費するエネルギーが40%減るが、容量と回復速度がともに10%低下する。',
}

THRUSTER_NAMES = {
    RH_MAIN: 'ツヴァイ・ブースター',
    RH_CIV: 'ヌル・ブースター',
    RH_PIRATE: 'アインス・ブースター',
    LI_MAIN: 'ガンマ・ブースター',
    LI_CIV: 'アルファ・ブースター',
    LI_PIRATE: 'ベータ・ブースター',
    BR_MAIN: '高性能ブースター',
    BR_CIV: '標準ブースター',
    BR_PIRATE: '改良型ブースター',
    KU_MAIN: 'C型ブースター',
    KU_CIV: 'A型ブースター',
    KU_PIRATE: 'B型ブースター',
    CO_ORDER: '精鋭用ブースター',
    CO_CORSAIR: '大型ブースター',
    CO_OUTCAST: '過負荷型ブースター',
}

THRUSTER_FEATURES = {
    FACTION_RH: 'ラインラント · 速度が上がる一方で消費エネルギーも増える。',
    FACTION_LI: 'リバティ · ミサイルや機雷などの爆発に対する防御力が50%上がる。',
    FACTION_BR: 'ブレトニア · 速度は下がるが、消費エネルギーが大幅に減る。',
    FACTION_KU: 'クサリ · 消費エネルギーがわずかに減る。',
    FACTION_CO: '辺境宙域 · 高速だが、消費エネルギーが大幅に増える。',
}

ARMOR_NAMES = {
    RH_MAIN: 'Vanguard 装甲',
    RH_CIV: 'Revenge 装甲',
    RH_PIRATE: 'Condor 装甲',
    LI_MAIN: 'Express 装甲',
    LI_CIV: 'Ceradin 装甲',
    LI_PIRATE: 'Point Black 装甲',
    BR_MAIN: 'Rabintex 装甲',
    BR_CIV: 'Integris 装甲',
    BR_PIRATE: 'Protect-Tex 装甲',
    KU_MAIN: 'Aramid 装甲',
    KU_CIV: 'Granite 装甲',
    KU_PIRATE: 'Corundum 装甲',
    CO_ORDER: 'マルス装甲',
    CO_CORSAIR: 'プレート装甲',
    CO_OUTCAST: 'ケブラー装甲',
}

ARMOR_FEATURES = {
    FACTION_RH: 'ラインラント · 貨物室をあまり使わずに船体の強度を適度に高める。',
    FACTION_LI: 'リバティ · 船体の保護と貨物室の使用量のバランスがよい。',
    FACTION_BR: 'ブレトニア · 船体を大幅に強化するが、貨物室を圧迫する。',
    FACTION_KU: 'クサリ · 船体の強化効果は最も小さいが、貨物室の使用量も最も少ない。',
    FACTION_CO: '辺境宙域 · 船体の強化効果は最大だが、貨物室の大部分を占める。',
}

ENGINE_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: '軽戦闘機は最も短時間で巡航に移行できる。',
    Equipment.SHIPCLASS_ELITE: '重戦闘機は横移動と後退が速い。',
    Equipment.SHIPCLASS_FREIGHTER: '貨物船は巡航速度が5%上がるが、充電にかかる時間が1秒延びる。',
}

SHIELD_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: '軽戦闘機のシールドはステーションや大型艦からの砲撃に強い。',
    Equipment.SHIPCLASS_ELITE: None,
    Equipment.SHIPCLASS_FREIGHTER: '貨物船のシールドはあらゆる対シールド砲に対して75%の防御力を持つ。',
}

ENGINE_WARNING = 'エンジンがないと発進できません！'
ENGINE_HINT = 'Zキーでエンジンを停止すると、その間はエンジンがエネルギーを消費しません。'
POWER_WARNING = '発電機がないと発進できません！'
SHIELD_HINT = 'シールドが満充電のときは、停止中や充電中よりも消費エネルギーが少なくなる。'
THRUSTER_HINT = 'ブースト時の速度はエンジンにも左右される。ラインラント製では低下し、クサリ製では上昇する。'
ARMOR_HINT = '装甲はナノボットの修復効率を高める。'
SPEED = '速度: {speed}'
VOLUME = '貨物室の使用量: {volume}'

GUNS = {
    'dtr_lightgun': ('ホーンバイパー', '軽砲 (ディートリヒ反乱軍)'),
    'dtr_heavygun': ('炎の口づけ', '重砲 (ディートリヒ反乱軍)'),
    'dtr_shieldgun': ('ゴーデンダッグ', '対シールド砲 (ディートリヒ反乱軍)'),
    'rh_lightgun': ('ガラガラヘビ', '軽砲 (ラインラント)'),
    'rh_heavygun': ('炎の呪い', '重砲 (ラインラント)'),
    'rh_civgun': ('スタービーム', '民間用砲 (ラインラント)'),
    'rh_huntergun': ('隠し刃', '賞金稼ぎ用砲 (ラインラント)'),
    'rh_pirategun': ('ナッター', '海賊用砲 (ラインラント)'),
    'rh_hessiangun': ('赤い稲妻', '艦載砲 (ヘッセン団)'),
    'rh_junkergun': ('ハゲタカ', '艦載砲 (ジャンク屋)'),
    'rh_shieldgun': ('ダズラー', '対シールド砲 (ラインラント)'),
    'li_lightgun': ('復讐', '軽砲 (リバティ)'),
    'li_heavygun': ('マグマハンマー', '重砲 (リバティ)'),
    'li_civgun': ('正義', '民間用砲 (リバティ)'),
    'li_huntergun': ('ウィンチェスター', '賞金稼ぎ用砲 (リバティ)'),
    'li_pirategun': ('アズラエル', '海賊用砲 (リバティ)'),
    'li_roguegun': ('ヴァサゴ', '艦載砲 (リバティ・ローグ)'),
    'li_starlinegun': ('ガンスリンガー', '艦載砲 (スターライン一味)'),
    'li_shieldgun': ('溶岩の刃', '対シールド砲 (リバティ)'),
    'br_lightgun': ('ディゾルバー', '軽砲 (ブレトニア)'),
    'br_heavygun': ('スカイレール', '重砲 (ブレトニア)'),
    'br_civgun': ('発火点', '民間用砲 (ブレトニア)'),
    'br_huntergun': ('リッパー', '賞金稼ぎ用砲 (ブレトニア)'),
    'br_pirategun': ('サソリ', '海賊用砲 (ブレトニア)'),
    'br_xenosgun': ('タランチュラ', '艦載砲 (ゼノス)'),
    'br_iragun': ('物質泥棒', '艦載砲 (アイルランド分離主義者)'),
    'br_shieldgun': ('サンレール', '対シールド砲 (ブレトニア)'),
    'ku_lightgun': ('雷鳴', '軽砲 (クサリ)'),
    'ku_heavygun': ('ディスインフェクター', '重砲 (クサリ)'),
    'ku_civgun': ('ヘリオス', '民間用砲 (クサリ)'),
    'ku_huntergun': ('激怒', '賞金稼ぎ用砲 (クサリ)'),
    'ku_pirategun': ('短刀', '海賊用砲 (クサリ)'),
    'ku_shinobigun': ('忍者刀', '艦載砲 (シノビ)'),
    'ku_dragongun': ('脇差', '艦載砲 (ブラッドドラゴン)'),
    'ku_shieldgun': ('弱体化砲', '対シールド砲 (クサリ)'),
    'or_lightgun': ('ケルベロス', '軽砲 (オーダー)'),
    'or_heavygun': ('オニキス', '重砲 (オーダー)'),
    'bw_corsairgun': ('サラマンカ', '艦載砲 (コルセア)'),
    'bw_shieldgun': ('レイピア', '対シールド砲 (辺境宙域)'),
    'bw_outcastgun': ('飛竜', '艦載砲 (アウトキャスト)'),
    'bw_civgun': ('アンヘリート', '民間用砲 (辺境宙域)'),
    'bw_pirategun': ('竜騎兵', '海賊用砲 (辺境宙域)'),
    'asf_lightgun': ('ダイヤモンドバック', '重砲 (ASF)'),
    'asf_heavygun': ('ダイヤモンドバック', '重砲 (ASF)'),
}

GUN_RATES = {
    Weapon.REFIRE_RATE_10: '連射速度は最高で、単発の威力は最低。',
    Weapon.REFIRE_RATE_8: '連射速度が速く、単発の威力は低い。',
    Weapon.REFIRE_RATE_6: '連射速度がやや速く、単発の威力はやや低い。',
    Weapon.REFIRE_RATE_4: '連射速度も単発の威力も標準的。',
    Weapon.REFIRE_RATE_3: '単発の威力がやや高く、連射速度はやや遅い。',
    Weapon.REFIRE_RATE_2: '単発の威力が高く、連射速度は遅い。',
    Weapon.REFIRE_RATE_1: '単発の威力は最高で、連射速度は最低。',
}

GUN_FEATURES = {
    FACTION_RH: 'ラインラント · 射程が長い。',
    FACTION_LI: 'リバティ · ミサイルや機雷などの爆発に強い。',
    FACTION_BR: 'ブレトニア · 砲の耐久力が50%高い。',
    FACTION_KU: 'クサリ · シールドへのダメージが10%増える。',
    FACTION_CO: '辺境宙域 · 消費エネルギーが10%減る。',
}

GAS_HINT = 'ガス雲を効率よく液化する。'
SHIELD_GUN_HINT = 'シールドに大きなダメージを与えるが、船体にはダメージを与えない。'

LAUNCHERS = {
    MAIN_MISSILE: {
        FACTION_RH: ('デストロイヤー', '標準ミサイル発射機 (ラインラント)'),
        FACTION_LI: ('ジャベリン', '標準ミサイル発射機 (リバティ)'),
        FACTION_BR: ('モルタル', '標準ミサイル発射機 (ブレトニア)'),
        FACTION_KU: ('カタパルト', '標準ミサイル発射機 (クサリ)'),
        FACTION_CO: ('ダーツ', '標準ミサイル発射機 (辺境宙域)'),
    },
    FAST_MISSILE: {
        FACTION_RH: ('ハンター', '高速ミサイル発射機 (ラインラント)'),
        FACTION_LI: ('ストーカー', '高速ミサイル発射機 (リバティ)'),
        FACTION_BR: ('リボードカン', '高速ミサイル発射機 (ブレトニア)'),
        FACTION_KU: ('バリスタ', '高速ミサイル発射機 (クサリ)'),
        FACTION_CO: ('炎の狩人', '高速ミサイル発射機 (辺境宙域)'),
    },
    MAIN_SUPER_MISSILE: {
        FACTION_RH: ('サプレッサー', '伝説級ミサイル発射機 (ラインラント)'),
        FACTION_LI: ('トマホーク', '伝説級ミサイル発射機 (リバティ)'),
        FACTION_BR: ('ボンバード', '伝説級ミサイル発射機 (ブレトニア)'),
        FACTION_KU: ('トレビュシェット', '伝説級ミサイル発射機 (クサリ)'),
        FACTION_CO: ('ランサー', '伝説級ミサイル発射機 (辺境宙域)'),
    },
    SHIELD_MISSILE: {
        FACTION_RH: ('パラライザー', '対シールドミサイル発射機 (ラインラント)'),
        FACTION_LI: ('マーベリック', '対シールドミサイル発射機 (リバティ)'),
        FACTION_BR: ('カルバリン', '対シールドミサイル発射機 (ブレトニア)'),
        FACTION_KU: ('クロスボウ', '対シールドミサイル発射機 (クサリ)'),
        FACTION_CO: ('夜の狩人', '対シールドミサイル発射機 (辺境宙域)'),
    },
    CD_MISSILE: {
        FACTION_RH: ('ワスプ', '巡航妨害装置 (ラインラント)'),
        FACTION_LI: ('スティンガー', '巡航妨害装置 (リバティ)'),
        FACTION_BR: ('ファルコネット', '巡航妨害装置 (ブレトニア)'),
        FACTION_KU: ('ハープーン', '巡航妨害装置 (クサリ)'),
        FACTION_CO: ('ホーネット', '巡航妨害装置 (辺境宙域)'),
    },
    TORPEDO_MISSILE: {
        FACTION_RH: ('デバステーター', '魚雷発射管 (ラインラント)'),
        FACTION_LI: ('星砕き', '魚雷発射管 (リバティ)'),
        FACTION_BR: ('バジリスク', '魚雷発射管 (ブレトニア)'),
        FACTION_KU: ('オナガー', '魚雷発射管 (クサリ)'),
        FACTION_CO: ('太陽殺し', '魚雷発射管 (辺境宙域)'),
    },
    MINE_CIV: {
        FACTION_RH: ('スクリュー', '機雷敷設機 (ラインラント)'),
        FACTION_LI: ('カッター', '機雷敷設機 (リバティ)'),
        FACTION_BR: ('ドローン', '機雷敷設機 (ブレトニア)'),
        FACTION_KU: ('シーカー', '機雷敷設機 (クサリ)'),
        FACTION_CO: ('ネズミ捕り', '機雷敷設機 (辺境宙域)'),
    },
    MINE_PROF: {
        FACTION_RH: ('ドリラー', '機雷敷設機 (ラインラント)'),
        FACTION_LI: ('レイザー', '機雷敷設機 (リバティ)'),
        FACTION_BR: ('マルチコプター', '機雷敷設機 (ブレトニア)'),
        FACTION_KU: ('番犬', '機雷敷設機 (クサリ)'),
        FACTION_CO: ('ハエたたき', '機雷敷設機 (辺境宙域)'),
    },
    MINE_MIL: {
        FACTION_RH: ('スクリーマー', '機雷敷設機 (ラインラント)'),
        FACTION_LI: ('リッパー', '機雷敷設機 (リバティ)'),
        FACTION_BR: ('ダイダロス', '機雷敷設機 (ブレトニア)'),
        FACTION_KU: ('プレデター', '機雷敷設機 (クサリ)'),
        FACTION_CO: ('トラバサミ', '機雷敷設機 (辺境宙域)'),
    },
}

LAUNCHER_KINDS = {
    MAIN_MISSILE: 'ミサイル',
    FAST_MISSILE: 'ミサイル',
    MAIN_SUPER_MISSILE: 'ミサイル',
    SHIELD_MISSILE: 'ミサイル',
    CD_MISSILE: '巡航妨害弾',
    TORPEDO_MISSILE: '魚雷',
    MINE_CIV: '機雷',
    MINE_PROF: '機雷',
    MINE_MIL: '機雷',
}

LAUNCHER_INFO = {
    MAIN_MISSILE: '速度と威力のバランスが取れた標準的なミサイル。',
    FAST_MISSILE: '飛行速度は高いが、威力は低い。',
    MAIN_SUPER_MISSILE: '勢力ボーナスが強化された伝説級ミサイル。',
    SHIELD_MISSILE: '敵のシールドを無力化する軽量ミサイル。',
    CD_MISSILE: '敵のミサイルを迎撃し、巡航エンジンを停止させる軽量ミサイル。巡航妨害装置は戦闘機専用。',
    TORPEDO_MISSILE: '船体に大きなダメージを与えるが、旋回性能が低い魚雷。重戦闘機のみ搭載可能。',
    MINE_CIV: '海賊の襲撃に備える民間用機雷。',
    MINE_PROF: '敵の進路を遮断する業務用戦闘機雷。',
    MINE_MIL: '正規軍向けの大型機雷。',
}

LAUNCHER_FEATURES = {
    FACTION_RH: 'ラインラント · 弾薬の搭載量が3分の1増える。',
    FACTION_LI: 'リバティ · 爆発半径が20%広がる。',
    FACTION_BR: 'ブレトニア · 威力が上がる。',
    FACTION_KU: 'クサリ · 再装填速度が3分の1上がる。',
    FACTION_CO: '辺境宙域 · 25%の確率で40%の追加ダメージを与える。',
}

EXPLOSION_INFO = (
    'ミサイル、機雷、魚雷は小惑星や宇宙ごみからの資源採取に特に適している。'
    '大型艦の弱点やステーションの脆弱な部位に追加ダメージを与える一方、戦闘機などの小型船の部品には効果が低い。'
)
AMMO_NAME = '弾薬'
AMMO_FULL = '{name} 専用弾薬'
AMMO_LIMIT = '弾薬搭載数：{limit}'
AMMO_REQUIRED = '*{name} 用の弾薬が必要です。'
AMMO_USE = '{name} の使用に必要な弾薬。'

COUNTERMEASURES = {
    1: ('デコイ', '基本型デコイ射出機'),
    2: ('改造型デコイ', '改造型デコイ射出機'),
    3: ('改良型デコイ', '改良型デコイ射出機'),
    4: ('高性能デコイ', '高性能デコイ射出機'),
    5: ('精鋭用デコイ', '精鋭用デコイ射出機'),
}

COUNTERMEASURE_INFO = '接近するミサイルをそらす装置。ミサイル警報が出たら使用してください。'

SUPPLIES = {
    (REPAIR, 1): ('ナノボット', 'ナノボットセット', '船体を素早く修復するナノボット。'),
    (BATTERY, 1): ('シールド電池', 'シールド電池セット', '緊急時にシールドの自然回復を待たずに充電できる。'),
}

DEVICES = {
    'cloak_msn6': ('ステルス装置（使い切り）', '使い切りステルス装置', '使用できるのは1回のみ。味方の合図を待って解除してください。'),
}

CLOAK_INFO_1 = '長時間にわたって機体を不可視にする。'
CLOAK_INFO_2 = 'デコイ射出機のスロットにのみ装着できる。'
CLOAK_INFO_3 = '「トラクタービーム（すべて）/ ステルス」の第2キー設定で切り替えます。必ずCtrlキーを含む組み合わせを指定してください。'
