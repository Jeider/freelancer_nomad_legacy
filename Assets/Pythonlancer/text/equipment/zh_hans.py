from world.names import *
from world.equipment import Equipment
from world.weapon import Weapon


MODEL_NAME = '{model} {kind}'

MARK_NAMES = {
    1: '型号 A',
    2: '型号 B',
    3: '型号 C',
    4: '型号 D',
    5: '型号 E',
}

SHIP_SHORT = {
    Equipment.SHIPCLASS_FIGHTER: '轻战',
    Equipment.SHIPCLASS_ELITE: '重战',
    Equipment.SHIPCLASS_FREIGHTER: '货船',
}

SHIP_CLASS = {
    Equipment.SHIPCLASS_FIGHTER: '轻型战机',
    Equipment.SHIPCLASS_ELITE: '重型战机',
    Equipment.SHIPCLASS_FREIGHTER: '货船',
}

RESTRICTIONS = {
    Equipment.SHIPCLASS_FIGHTER: '仅限轻型战机安装。',
    Equipment.SHIPCLASS_ELITE: '仅限重型战机安装。',
    Equipment.SHIPCLASS_FREIGHTER: '仅限货船和 CSV 安装。',
}

EFFICIENCY = {
    Weapon.EQUIP_MAIN: '军用',
    Weapon.EQUIP_PIRATE: '专业',
    Weapon.EQUIP_CIV: '民用',
}

ENGINE_SHORT = '引擎'
ENGINE_FULL = '引擎'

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
    FACTION_RH: '莱茵兰 · 侧向和反向推力翻倍，但加力速度降低 10%。',
    FACTION_LI: '自由邦 · 巡航速度提高 5%，但巡航引擎需要更长时间充能。',
    FACTION_BR: '不列颠尼亚 · 常规飞行速度提高 10%，但侧移和倒飞速度最低。',
    FACTION_KU: '九州 · 加力速度提高 10%，但常规飞行的最高速度降低 5%。',
    FACTION_CO: '边境世界 · 巡航充能时间缩短 2 秒，但常规飞行和巡航时的能耗均提高 10%。',
}

POWER_SHORT = '发电机'
POWER_FULL = '发电机'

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
    FACTION_RH: '莱茵兰 · 储能容量提高 10%。',
    FACTION_LI: '自由邦 · 加力器的能量储备提高 50%。',
    FACTION_BR: '不列颠尼亚 · 储能容量和能量恢复速度提高 5%，但加力器的能量储备减少三分之一。',
    FACTION_KU: '九州 · 能量恢复速度提高 10%。',
    FACTION_CO: '边境世界 · 加力器的能量恢复速度提高 33%。',
}

SHIELD_SHORT = '护盾'
SHIELD_FULL = '护盾'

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
    FACTION_RH: '莱茵兰 · 护盾容量提高 10%，但恢复时的能耗提高 10%。',
    FACTION_LI: '自由邦 · 护盾恢复时的能耗降低 25%。',
    FACTION_BR: '不列颠尼亚 · 护盾提前 2 秒重新启动。',
    FACTION_KU: '九州 · 护盾恢复速度提高 10%，但持续能耗提高 25%。',
    FACTION_CO: '边境世界 · 持续能耗降低 40%，但护盾容量和恢复速度均降低 10%。',
}

THRUSTER_NAMES = {
    RH_MAIN: '二号加力器',
    RH_CIV: '零号加力器',
    RH_PIRATE: '一号加力器',
    LI_MAIN: '伽马加力器',
    LI_CIV: '阿尔法加力器',
    LI_PIRATE: '贝塔加力器',
    BR_MAIN: '高级加力器',
    BR_CIV: '标准加力器',
    BR_PIRATE: '改进型加力器',
    KU_MAIN: 'C 型加力器',
    KU_CIV: 'A 型加力器',
    KU_PIRATE: 'B 型加力器',
    CO_ORDER: '精英加力器',
    CO_CORSAIR: '重型加力器',
    CO_OUTCAST: '过载加力器',
}

THRUSTER_FEATURES = {
    FACTION_RH: '莱茵兰 · 加力速度更高，但能耗也更高。',
    FACTION_LI: '自由邦 · 对导弹、太空雷等弹药爆炸的防护提高 50%。',
    FACTION_BR: '不列颠尼亚 · 加力速度较低，但能耗大幅降低。',
    FACTION_KU: '九州 · 能耗略微降低。',
    FACTION_CO: '边境世界 · 加力速度很高，但能耗大幅提高。',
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
    CO_ORDER: '战神装甲',
    CO_CORSAIR: '板甲',
    CO_OUTCAST: '凯夫拉装甲',
}

ARMOR_FEATURES = {
    FACTION_RH: '莱茵兰 · 适度提升船体强度，占用少量货舱空间。',
    FACTION_LI: '自由邦 · 船体防护和货舱占用量较为均衡。',
    FACTION_BR: '不列颠尼亚 · 大幅提升船体强度，但占用较多货舱空间。',
    FACTION_KU: '九州 · 船体强度加成最低，但占用的货舱空间最少。',
    FACTION_CO: '边境世界 · 船体强度加成最高，但占用大量货舱空间。',
}

ENGINE_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: '轻型战机进入巡航模式最快。',
    Equipment.SHIPCLASS_ELITE: '重型战机的侧移和倒飞速度更高。',
    Equipment.SHIPCLASS_FREIGHTER: '货船的巡航速度提高 5%，但充能时间增加 1 秒。',
}

SHIELD_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: '轻型战机的护盾能更好地抵御空间站和主力舰的炮火。',
    Equipment.SHIPCLASS_ELITE: None,
    Equipment.SHIPCLASS_FREIGHTER: '货船护盾对所有破盾炮提供 75% 的防护。',
}

ENGINE_WARNING = '未安装引擎，飞船无法起飞！'
ENGINE_HINT = '按 Z 关闭引擎，暂时停止引擎耗能。'
POWER_WARNING = '未安装发电机，飞船无法起飞！'
SHIELD_HINT = '护盾充满后，能耗低于充能状态或关闭状态。'
THRUSTER_HINT = '加力速度也取决于引擎。莱茵兰引擎会降低加力速度，九州引擎则会提高加力速度。'
ARMOR_HINT = '装甲能提高纳米机器人的修复效率。'
SPEED = '速度: {speed}'
VOLUME = '占用货舱空间: {volume}'

GUNS = {
    'dtr_lightgun': ('角蝰', '轻型炮 (迪特里希叛军)'),
    'dtr_heavygun': ('火吻', '重型炮 (迪特里希叛军)'),
    'dtr_shieldgun': ('古登达格', '破盾炮 (迪特里希叛军)'),
    'rh_lightgun': ('响尾蛇', '轻型炮 (莱茵兰)'),
    'rh_heavygun': ('烈焰诅咒', '重型炮 (莱茵兰)'),
    'rh_civgun': ('星光束', '民用炮 (莱茵兰)'),
    'rh_huntergun': ('隐刃', '赏金猎人炮 (莱茵兰)'),
    'rh_pirategun': ('游蛇', '海盗炮 (莱茵兰)'),
    'rh_hessiangun': ('红色闪电', '舰炮 (黑森帮)'),
    'rh_junkergun': ('秃鹫', '舰炮 (废品商)'),
    'rh_shieldgun': ('炫光', '破盾炮 (莱茵兰)'),
    'li_lightgun': ('复仇', '轻型炮 (自由邦)'),
    'li_heavygun': ('熔岩之锤', '重型炮 (自由邦)'),
    'li_civgun': ('正义', '民用炮 (自由邦)'),
    'li_huntergun': ('温彻斯特', '赏金猎人炮 (自由邦)'),
    'li_pirategun': ('阿兹拉尔', '海盗炮 (自由邦)'),
    'li_roguegun': ('瓦沙克', '舰炮 (自由邦流寇)'),
    'li_starlinegun': ('神枪手', '舰炮 (星线帮)'),
    'li_shieldgun': ('熔岩之刃', '破盾炮 (自由邦)'),
    'br_lightgun': ('溶解者', '轻型炮 (不列颠尼亚)'),
    'br_heavygun': ('天轨', '重型炮 (不列颠尼亚)'),
    'br_civgun': ('闪点', '民用炮 (不列颠尼亚)'),
    'br_huntergun': ('撕裂者', '赏金猎人炮 (不列颠尼亚)'),
    'br_pirategun': ('毒蝎', '海盗炮 (不列颠尼亚)'),
    'br_xenosgun': ('狼蛛', '舰炮 (排外者)'),
    'br_iragun': ('物质窃贼', '舰炮 (爱尔兰分离主义者)'),
    'br_shieldgun': ('日轨', '破盾炮 (不列颠尼亚)'),
    'ku_lightgun': ('惊雷', '轻型炮 (九州)'),
    'ku_heavygun': ('净化者', '重型炮 (九州)'),
    'ku_civgun': ('赫利俄斯', '民用炮 (九州)'),
    'ku_huntergun': ('狂怒', '赏金猎人炮 (九州)'),
    'ku_pirategun': ('短刀', '海盗炮 (九州)'),
    'ku_shinobigun': ('忍刀', '舰炮 (忍者)'),
    'ku_dragongun': ('胁差', '舰炮 (血龙帮)'),
    'ku_shieldgun': ('削弱者', '破盾炮 (九州)'),
    'or_lightgun': ('地狱三头犬', '轻型炮 (教团)'),
    'or_heavygun': ('缟玛瑙', '重型炮 (教团)'),
    'bw_corsairgun': ('萨拉曼卡', '舰炮 (海盗)'),
    'bw_shieldgun': ('刺剑', '破盾炮 (边境世界)'),
    'bw_outcastgun': ('巨龙', '舰炮 (流放者)'),
    'bw_civgun': ('小天使', '民用炮 (边境世界)'),
    'bw_pirategun': ('龙骑兵', '海盗炮 (边境世界)'),
    'asf_lightgun': ('菱斑响尾蛇', '重型炮 (ASF)'),
    'asf_heavygun': ('菱斑响尾蛇', '重型炮 (ASF)'),
}

GUN_RATES = {
    Weapon.REFIRE_RATE_10: '射速最高，单发伤害最低。',
    Weapon.REFIRE_RATE_8: '射速高，单发伤害低。',
    Weapon.REFIRE_RATE_6: '射速略高，单发伤害略低。',
    Weapon.REFIRE_RATE_4: '射速和单发伤害适中。',
    Weapon.REFIRE_RATE_3: '单发伤害略高，射速略低。',
    Weapon.REFIRE_RATE_2: '单发伤害高，射速低。',
    Weapon.REFIRE_RATE_1: '单发伤害最高，射速最低。',
}

GUN_FEATURES = {
    FACTION_RH: '莱茵兰 · 射程更远。',
    FACTION_LI: '自由邦 · 更能抵御导弹、太空雷等弹药的爆炸。',
    FACTION_BR: '不列颠尼亚 · 炮体强度提高 50%。',
    FACTION_KU: '九州 · 对护盾的伤害提高 10%。',
    FACTION_CO: '边境世界 · 能耗降低 10%。',
}

GAS_HINT = '能高效液化气云。'
SHIELD_GUN_HINT = '对护盾造成大量伤害，但不会损伤船体。'

LAUNCHERS = {
    MAIN_MISSILE: {
        FACTION_RH: ('毁灭者', '标准导弹发射器 (莱茵兰)'),
        FACTION_LI: ('标枪', '标准导弹发射器 (自由邦)'),
        FACTION_BR: ('迫击炮', '标准导弹发射器 (不列颠尼亚)'),
        FACTION_KU: ('弹射器', '标准导弹发射器 (九州)'),
        FACTION_CO: ('飞镖', '标准导弹发射器 (边境世界)'),
    },
    FAST_MISSILE: {
        FACTION_RH: ('猎人', '高速导弹发射器 (莱茵兰)'),
        FACTION_LI: ('潜行者', '高速导弹发射器 (自由邦)'),
        FACTION_BR: ('多管炮', '高速导弹发射器 (不列颠尼亚)'),
        FACTION_KU: ('弩炮', '高速导弹发射器 (九州)'),
        FACTION_CO: ('烈焰猎手', '高速导弹发射器 (边境世界)'),
    },
    MAIN_SUPER_MISSILE: {
        FACTION_RH: ('压制者', '传奇导弹发射器 (莱茵兰)'),
        FACTION_LI: ('战斧', '传奇导弹发射器 (自由邦)'),
        FACTION_BR: ('重炮', '传奇导弹发射器 (不列颠尼亚)'),
        FACTION_KU: ('配重投石机', '传奇导弹发射器 (九州)'),
        FACTION_CO: ('枪骑兵', '传奇导弹发射器 (边境世界)'),
    },
    SHIELD_MISSILE: {
        FACTION_RH: ('麻痹者', '破盾导弹发射器 (莱茵兰)'),
        FACTION_LI: ('独行侠', '破盾导弹发射器 (自由邦)'),
        FACTION_BR: ('长炮', '破盾导弹发射器 (不列颠尼亚)'),
        FACTION_KU: ('十字弩', '破盾导弹发射器 (九州)'),
        FACTION_CO: ('暗夜猎手', '破盾导弹发射器 (边境世界)'),
    },
    CD_MISSILE: {
        FACTION_RH: ('黄蜂', '巡航干扰器 (莱茵兰)'),
        FACTION_LI: ('毒刺', '巡航干扰器 (自由邦)'),
        FACTION_BR: ('猎鹰炮', '巡航干扰器 (不列颠尼亚)'),
        FACTION_KU: ('鱼叉', '巡航干扰器 (九州)'),
        FACTION_CO: ('大黄蜂', '巡航干扰器 (边境世界)'),
    },
    TORPEDO_MISSILE: {
        FACTION_RH: ('摧毁者', '鱼雷发射器 (莱茵兰)'),
        FACTION_LI: ('灭星者', '鱼雷发射器 (自由邦)'),
        FACTION_BR: ('蛇怪', '鱼雷发射器 (不列颠尼亚)'),
        FACTION_KU: ('野驴投石机', '鱼雷发射器 (九州)'),
        FACTION_CO: ('弑日者', '鱼雷发射器 (边境世界)'),
    },
    MINE_CIV: {
        FACTION_RH: ('螺旋钻', '布雷器 (莱茵兰)'),
        FACTION_LI: ('切割者', '布雷器 (自由邦)'),
        FACTION_BR: ('无人机', '布雷器 (不列颠尼亚)'),
        FACTION_KU: ('搜寻者', '布雷器 (九州)'),
        FACTION_CO: ('捕鼠器', '布雷器 (边境世界)'),
    },
    MINE_PROF: {
        FACTION_RH: ('钻探者', '布雷器 (莱茵兰)'),
        FACTION_LI: ('剃刀', '布雷器 (自由邦)'),
        FACTION_BR: ('多旋翼机', '布雷器 (不列颠尼亚)'),
        FACTION_KU: ('链犬', '布雷器 (九州)'),
        FACTION_CO: ('苍蝇拍', '布雷器 (边境世界)'),
    },
    MINE_MIL: {
        FACTION_RH: ('尖啸者', '布雷器 (莱茵兰)'),
        FACTION_LI: ('撕裂者', '布雷器 (自由邦)'),
        FACTION_BR: ('代达罗斯', '布雷器 (不列颠尼亚)'),
        FACTION_KU: ('捕食者', '布雷器 (九州)'),
        FACTION_CO: ('捕熊夹', '布雷器 (边境世界)'),
    },
}

LAUNCHER_KINDS = {
    MAIN_MISSILE: '导弹',
    FAST_MISSILE: '导弹',
    MAIN_SUPER_MISSILE: '导弹',
    SHIELD_MISSILE: '导弹',
    CD_MISSILE: '巡航干扰器',
    TORPEDO_MISSILE: '鱼雷',
    MINE_CIV: '太空雷',
    MINE_PROF: '太空雷',
    MINE_MIL: '太空雷',
}

LAUNCHER_INFO = {
    MAIN_MISSILE: '速度和威力适中的均衡型导弹。',
    FAST_MISSILE: '飞行速度更快，但伤害较低。',
    MAIN_SUPER_MISSILE: '阵营加成更强的传奇导弹。',
    SHIELD_MISSILE: '用于瘫痪敌方护盾的轻型导弹。',
    CD_MISSILE: '这种轻型导弹可拦截敌方导弹并使敌方巡航引擎失效。巡航干扰器仅限战机安装。',
    TORPEDO_MISSILE: '鱼雷能对船体造成大量伤害，但机动性很低。仅限重型战机搭载。',
    MINE_CIV: '抵御海盗袭击的民用太空雷。',
    MINE_PROF: '用于阻挡敌军推进的专业战斗太空雷。',
    MINE_MIL: '正规军使用的重型太空雷。',
}

LAUNCHER_FEATURES = {
    FACTION_RH: '莱茵兰 · 备弹量增加三分之一。',
    FACTION_LI: '自由邦 · 爆炸半径增加 20%。',
    FACTION_BR: '不列颠尼亚 · 伤害提高。',
    FACTION_KU: '九州 · 装填速度提高三分之一。',
    FACTION_CO: '边境世界 · 有 25% 的概率造成 40% 的额外伤害。',
}

EXPLOSION_INFO = (
    '导弹、太空雷和鱼雷特别适合从小行星和太空残骸中开采资源。'
    '它们能对主力舰的弱点和空间站的脆弱部件造成额外伤害，但对战机和其他小型飞船部件的效果较差。'
)
AMMO_NAME = '弹药'
AMMO_FULL = '{name} 专用弹药'
AMMO_LIMIT = '备弹量：{limit}'
AMMO_REQUIRED = '*需要 {name} 型弹药。'
AMMO_USE = '供 {name} 使用。'

COUNTERMEASURES = {
    1: ('诱饵', '基础诱饵发射器'),
    2: ('改装型诱饵', '改装型诱饵发射器'),
    3: ('改进型诱饵', '改进型诱饵发射器'),
    4: ('高级诱饵', '高级诱饵发射器'),
    5: ('精英诱饵', '精英诱饵发射器'),
}

COUNTERMEASURE_INFO = '能引开来袭的导弹。收到导弹警报时使用。'

SUPPLIES = {
    (REPAIR, 1): ('纳米机器人', '纳米机器人套装', '用于快速修复船体的纳米机器人。'),
    (BATTERY, 1): ('护盾电池', '护盾电池组', '紧急情况下可使用电池迅速恢复护盾，无需等待护盾自行充能。'),
}

DEVICES = {
    'cloak_msn6': ('一次性隐形装置', '一次性隐形装置', '此装置只能使用一次。收到友军信号后再解除隐形。'),
}

CLOAK_INFO_1 = '让飞船长时间保持隐形。'
CLOAK_INFO_2 = '只能安装在诱饵发射器槽位。'
CLOAK_INFO_3 = '使用“牵引光束（全部）/ 隐形”的第二组快捷键切换隐形状态。组合键必须包含 Ctrl 键。'
