from world.names import *
from world.equipment import Equipment
from world.weapon import Weapon


MODEL_NAME = '{model} {kind}'

MARK_NAMES = {
    1: '유형 A',
    2: '유형 B',
    3: '유형 C',
    4: '유형 D',
    5: '유형 E',
}

SHIP_SHORT = {
    Equipment.SHIPCLASS_FIGHTER: '경전',
    Equipment.SHIPCLASS_ELITE: '중전',
    Equipment.SHIPCLASS_FREIGHTER: '화물',
}

SHIP_CLASS = {
    Equipment.SHIPCLASS_FIGHTER: '경전투기',
    Equipment.SHIPCLASS_ELITE: '중전투기',
    Equipment.SHIPCLASS_FREIGHTER: '화물선',
}

RESTRICTIONS = {
    Equipment.SHIPCLASS_FIGHTER: '경전투기 전용.',
    Equipment.SHIPCLASS_ELITE: '중전투기 전용.',
    Equipment.SHIPCLASS_FREIGHTER: '화물선 및 CSV 전용.',
}

EFFICIENCY = {
    Weapon.EQUIP_MAIN: '군용',
    Weapon.EQUIP_PIRATE: '전문가용',
    Weapon.EQUIP_CIV: '민간용',
}

ENGINE_SHORT = '엔진'
ENGINE_FULL = '엔진'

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
    FACTION_RH: '라인란트 · 측면 및 후진 추력이 두 배지만 추가 추진 시 속도가 10% 낮습니다.',
    FACTION_LI: '리버티 · 순항 속도는 5% 높지만 순항 엔진 충전 시간이 더 깁니다.',
    FACTION_BR: '브레토니아 · 일반 비행 속도는 10% 높지만 측면 이동과 후진 속도는 가장 낮습니다.',
    FACTION_KU: '쿠사리 · 추가 추진 시 속도가 10% 높지만 일반 비행 최고 속도는 5% 낮습니다.',
    FACTION_CO: '변경 세계 · 순항 충전 시간이 2초 짧지만 일반 비행과 순항 모두 에너지 소모량이 10% 많습니다.',
}

POWER_SHORT = '발전기'
POWER_FULL = '발전기'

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
    FACTION_RH: '라인란트 · 에너지 용량이 10% 큽니다.',
    FACTION_LI: '리버티 · 추진기용 에너지 비축량이 50% 많습니다.',
    FACTION_BR: '브레토니아 · 용량과 충전 속도는 5% 높지만 추진기용 에너지 비축량은 3분의 1 적습니다.',
    FACTION_KU: '쿠사리 · 에너지 회복 속도가 10% 빠릅니다.',
    FACTION_CO: '변경 세계 · 추진기 에너지 회복 속도가 33% 빠릅니다.',
}

SHIELD_SHORT = '보호막'
SHIELD_FULL = '보호막'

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
    FACTION_RH: '라인란트 · 보호막 용량이 10% 크지만 회복 시 에너지 소모량도 10% 많습니다.',
    FACTION_LI: '리버티 · 보호막 회복 시 에너지 소모량이 25% 적습니다.',
    FACTION_BR: '브레토니아 · 보호막이 2초 일찍 재가동됩니다.',
    FACTION_KU: '쿠사리 · 회복 속도가 10% 빠르지만 상시 에너지 소모량이 25% 많습니다.',
    FACTION_CO: '변경 세계 · 상시 에너지 소모량은 40% 적지만 용량과 회복 속도는 각각 10% 낮습니다.',
}

THRUSTER_NAMES = {
    RH_MAIN: '츠바이 추진기',
    RH_CIV: '눌 추진기',
    RH_PIRATE: '아인스 추진기',
    LI_MAIN: '감마 추진기',
    LI_CIV: '알파 추진기',
    LI_PIRATE: '베타 추진기',
    BR_MAIN: '고급 추진기',
    BR_CIV: '표준 추진기',
    BR_PIRATE: '개량형 추진기',
    KU_MAIN: 'C형 추진기',
    KU_CIV: 'A형 추진기',
    KU_PIRATE: 'B형 추진기',
    CO_ORDER: '정예 추진기',
    CO_CORSAIR: '중형 추진기',
    CO_OUTCAST: '과부하 추진기',
}

THRUSTER_FEATURES = {
    FACTION_RH: '라인란트 · 속도가 높지만 에너지 소모량도 많습니다.',
    FACTION_LI: '리버티 · 미사일과 기뢰 등 탄약 폭발에 대한 방어력이 50% 높습니다.',
    FACTION_BR: '브레토니아 · 속도가 낮지만 에너지 소모량이 훨씬 적습니다.',
    FACTION_KU: '쿠사리 · 에너지 소모량이 약간 적습니다.',
    FACTION_CO: '변경 세계 · 속도가 높지만 에너지 소모량이 훨씬 많습니다.',
}

ARMOR_NAMES = {
    RH_MAIN: 'Vanguard 장갑',
    RH_CIV: 'Revenge 장갑',
    RH_PIRATE: 'Condor 장갑',
    LI_MAIN: 'Express 장갑',
    LI_CIV: 'Ceradin 장갑',
    LI_PIRATE: 'Point Black 장갑',
    BR_MAIN: 'Rabintex 장갑',
    BR_CIV: 'Integris 장갑',
    BR_PIRATE: 'Protect-Tex 장갑',
    KU_MAIN: 'Aramid 장갑',
    KU_CIV: 'Granite 장갑',
    KU_PIRATE: 'Corundum 장갑',
    CO_ORDER: '마르스 장갑',
    CO_CORSAIR: '판금 장갑',
    CO_OUTCAST: '케블라 장갑',
}

ARMOR_FEATURES = {
    FACTION_RH: '라인란트 · 선체를 적당히 보강하며 화물칸을 적게 차지합니다.',
    FACTION_LI: '리버티 · 선체 보호 효과와 화물칸 점유량이 균형을 이룹니다.',
    FACTION_BR: '브레토니아 · 선체를 크게 보강하지만 화물칸을 많이 차지합니다.',
    FACTION_KU: '쿠사리 · 선체 보강 효과가 가장 작지만 화물칸도 가장 적게 차지합니다.',
    FACTION_CO: '변경 세계 · 선체 보강 효과가 가장 크지만 화물칸의 상당 부분을 차지합니다.',
}

ENGINE_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: '경전투기는 순항 모드로 가장 빠르게 전환합니다.',
    Equipment.SHIPCLASS_ELITE: '중전투기는 측면 이동과 후진 속도가 더 빠릅니다.',
    Equipment.SHIPCLASS_FREIGHTER: '화물선은 순항 속도가 5% 높지만 충전에 1초가 더 걸립니다.',
}

SHIELD_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: '경전투기 보호막은 정거장과 대형 함선의 포격을 더 잘 막습니다.',
    Equipment.SHIPCLASS_ELITE: None,
    Equipment.SHIPCLASS_FREIGHTER: '화물선 보호막은 모든 보호막 파괴포에 대해 75%의 방어 효과를 제공합니다.',
}

ENGINE_WARNING = '엔진이 없으면 이륙할 수 없습니다!'
ENGINE_HINT = 'Z 키를 눌러 엔진을 끄면 엔진의 에너지 소모가 일시적으로 중단됩니다.'
POWER_WARNING = '발전기가 없으면 이륙할 수 없습니다!'
SHIELD_HINT = '완전히 충전된 보호막은 정지 상태나 충전 중일 때보다 에너지를 적게 소모합니다.'
THRUSTER_HINT = '추가 추진 속도는 엔진에 따라 달라집니다. 라인란트 엔진은 속도를 낮추고 쿠사리 엔진은 속도를 높입니다.'
ARMOR_HINT = '장갑은 나노봇의 수리 효율을 높입니다.'
SPEED = '속도: {speed}'
VOLUME = '화물칸 점유량: {volume}'

GUNS = {
    'dtr_lightgun': ('뿔살무사', '경포 (디트리히 반군)'),
    'dtr_heavygun': ('불꽃의 입맞춤', '중포 (디트리히 반군)'),
    'dtr_shieldgun': ('후덴다흐', '보호막 파괴포 (디트리히 반군)'),
    'rh_lightgun': ('방울뱀', '경포 (라인란트)'),
    'rh_heavygun': ('화염의 저주', '중포 (라인란트)'),
    'rh_civgun': ('별빛', '민간용 함포 (라인란트)'),
    'rh_huntergun': ('은밀한 칼날', '현상금 사냥꾼 함포 (라인란트)'),
    'rh_pirategun': ('나터', '해적 함포 (라인란트)'),
    'rh_hessiangun': ('붉은 번개', '함포 (헤센단)'),
    'rh_junkergun': ('독수리', '함포 (고철 수집가)'),
    'rh_shieldgun': ('섬광', '보호막 파괴포 (라인란트)'),
    'li_lightgun': ('복수', '경포 (리버티)'),
    'li_heavygun': ('마그마 망치', '중포 (리버티)'),
    'li_civgun': ('정의', '민간용 함포 (리버티)'),
    'li_huntergun': ('윈체스터', '현상금 사냥꾼 함포 (리버티)'),
    'li_pirategun': ('아즈라엘', '해적 함포 (리버티)'),
    'li_roguegun': ('바사고', '함포 (리버티 무법자)'),
    'li_starlinegun': ('총잡이', '함포 (스타라인 조직)'),
    'li_shieldgun': ('용암 칼날', '보호막 파괴포 (리버티)'),
    'br_lightgun': ('용해자', '경포 (브레토니아)'),
    'br_heavygun': ('하늘 궤도', '중포 (브레토니아)'),
    'br_civgun': ('인화점', '민간용 함포 (브레토니아)'),
    'br_huntergun': ('파괴자', '현상금 사냥꾼 함포 (브레토니아)'),
    'br_pirategun': ('전갈', '해적 함포 (브레토니아)'),
    'br_xenosgun': ('타란툴라', '함포 (제노스)'),
    'br_iragun': ('물질 도둑', '함포 (아일랜드 분리주의자)'),
    'br_shieldgun': ('태양 궤도', '보호막 파괴포 (브레토니아)'),
    'ku_lightgun': ('천둥', '경포 (쿠사리)'),
    'ku_heavygun': ('정화자', '중포 (쿠사리)'),
    'ku_civgun': ('헬리오스', '민간용 함포 (쿠사리)'),
    'ku_huntergun': ('분노', '현상금 사냥꾼 함포 (쿠사리)'),
    'ku_pirategun': ('단도', '해적 함포 (쿠사리)'),
    'ku_shinobigun': ('닌자도', '함포 (시노비)'),
    'ku_dragongun': ('와키자시', '함포 (블러드 드래곤)'),
    'ku_shieldgun': ('약화기', '보호막 파괴포 (쿠사리)'),
    'or_lightgun': ('케르베로스', '경포 (기사단)'),
    'or_heavygun': ('오닉스', '중포 (기사단)'),
    'bw_corsairgun': ('살라망카', '함포 (코르세어)'),
    'bw_shieldgun': ('레이피어', '보호막 파괴포 (변경 세계)'),
    'bw_outcastgun': ('비룡', '함포 (추방자)'),
    'bw_civgun': ('앙헬리토', '민간용 함포 (변경 세계)'),
    'bw_pirategun': ('용기병', '해적 함포 (변경 세계)'),
    'asf_lightgun': ('다이아몬드백', '중포 (ASF)'),
    'asf_heavygun': ('다이아몬드백', '중포 (ASF)'),
}

GUN_RATES = {
    Weapon.REFIRE_RATE_10: '연사 속도는 가장 빠르고 발당 피해는 가장 낮습니다.',
    Weapon.REFIRE_RATE_8: '연사 속도가 빠르고 발당 피해가 낮습니다.',
    Weapon.REFIRE_RATE_6: '연사 속도가 약간 빠르고 발당 피해가 약간 낮습니다.',
    Weapon.REFIRE_RATE_4: '연사 속도와 발당 피해가 보통입니다.',
    Weapon.REFIRE_RATE_3: '발당 피해가 약간 높고 연사 속도가 약간 느립니다.',
    Weapon.REFIRE_RATE_2: '발당 피해가 높고 연사 속도가 느립니다.',
    Weapon.REFIRE_RATE_1: '발당 피해는 가장 높고 연사 속도는 가장 느립니다.',
}

GUN_FEATURES = {
    FACTION_RH: '라인란트 · 사거리가 더 깁니다.',
    FACTION_LI: '리버티 · 미사일과 기뢰 등 탄약 폭발에 더 강합니다.',
    FACTION_BR: '브레토니아 · 외장 내구도가 50% 높습니다.',
    FACTION_KU: '쿠사리 · 보호막에 주는 피해가 10% 증가합니다.',
    FACTION_CO: '변경 세계 · 에너지 소모량이 10% 적습니다.',
}

GAS_HINT = '가스 구름을 효율적으로 액화합니다.'
SHIELD_GUN_HINT = '보호막에는 큰 피해를 주지만 선체에는 피해를 주지 않습니다.'

LAUNCHERS = {
    MAIN_MISSILE: {
        FACTION_RH: ('파괴자', '표준 미사일 발사기 (라인란트)'),
        FACTION_LI: ('투창', '표준 미사일 발사기 (리버티)'),
        FACTION_BR: ('박격포', '표준 미사일 발사기 (브레토니아)'),
        FACTION_KU: ('투석기', '표준 미사일 발사기 (쿠사리)'),
        FACTION_CO: ('다트', '표준 미사일 발사기 (변경 세계)'),
    },
    FAST_MISSILE: {
        FACTION_RH: ('사냥꾼', '고속 미사일 발사기 (라인란트)'),
        FACTION_LI: ('추적자', '고속 미사일 발사기 (리버티)'),
        FACTION_BR: ('리볼데퀸', '고속 미사일 발사기 (브레토니아)'),
        FACTION_KU: ('발리스타', '고속 미사일 발사기 (쿠사리)'),
        FACTION_CO: ('불꽃 사냥꾼', '고속 미사일 발사기 (변경 세계)'),
    },
    MAIN_SUPER_MISSILE: {
        FACTION_RH: ('제압자', '전설급 미사일 발사기 (라인란트)'),
        FACTION_LI: ('토마호크', '전설급 미사일 발사기 (리버티)'),
        FACTION_BR: ('봄바드', '전설급 미사일 발사기 (브레토니아)'),
        FACTION_KU: ('트레뷰셋', '전설급 미사일 발사기 (쿠사리)'),
        FACTION_CO: ('창기병', '전설급 미사일 발사기 (변경 세계)'),
    },
    SHIELD_MISSILE: {
        FACTION_RH: ('마비 장치', '보호막 파괴 미사일 발사기 (라인란트)'),
        FACTION_LI: ('매버릭', '보호막 파괴 미사일 발사기 (리버티)'),
        FACTION_BR: ('컬버린', '보호막 파괴 미사일 발사기 (브레토니아)'),
        FACTION_KU: ('석궁', '보호막 파괴 미사일 발사기 (쿠사리)'),
        FACTION_CO: ('밤의 사냥꾼', '보호막 파괴 미사일 발사기 (변경 세계)'),
    },
    CD_MISSILE: {
        FACTION_RH: ('말벌', '순항 방해기 (라인란트)'),
        FACTION_LI: ('독침', '순항 방해기 (리버티)'),
        FACTION_BR: ('팰커넷', '순항 방해기 (브레토니아)'),
        FACTION_KU: ('작살', '순항 방해기 (쿠사리)'),
        FACTION_CO: ('장수말벌', '순항 방해기 (변경 세계)'),
    },
    TORPEDO_MISSILE: {
        FACTION_RH: ('파멸자', '어뢰 발사관 (라인란트)'),
        FACTION_LI: ('별의 파괴자', '어뢰 발사관 (리버티)'),
        FACTION_BR: ('바실리스크', '어뢰 발사관 (브레토니아)'),
        FACTION_KU: ('오나거', '어뢰 발사관 (쿠사리)'),
        FACTION_CO: ('태양 사냥꾼', '어뢰 발사관 (변경 세계)'),
    },
    MINE_CIV: {
        FACTION_RH: ('나사', '기뢰 부설기 (라인란트)'),
        FACTION_LI: ('절단기', '기뢰 부설기 (리버티)'),
        FACTION_BR: ('드론', '기뢰 부설기 (브레토니아)'),
        FACTION_KU: ('탐색자', '기뢰 부설기 (쿠사리)'),
        FACTION_CO: ('쥐덫', '기뢰 부설기 (변경 세계)'),
    },
    MINE_PROF: {
        FACTION_RH: ('굴착기', '기뢰 부설기 (라인란트)'),
        FACTION_LI: ('면도날', '기뢰 부설기 (리버티)'),
        FACTION_BR: ('멀티콥터', '기뢰 부설기 (브레토니아)'),
        FACTION_KU: ('사슬개', '기뢰 부설기 (쿠사리)'),
        FACTION_CO: ('파리채', '기뢰 부설기 (변경 세계)'),
    },
    MINE_MIL: {
        FACTION_RH: ('비명', '기뢰 부설기 (라인란트)'),
        FACTION_LI: ('리퍼', '기뢰 부설기 (리버티)'),
        FACTION_BR: ('다이달로스', '기뢰 부설기 (브레토니아)'),
        FACTION_KU: ('포식자', '기뢰 부설기 (쿠사리)'),
        FACTION_CO: ('곰덫', '기뢰 부설기 (변경 세계)'),
    },
}

LAUNCHER_KINDS = {
    MAIN_MISSILE: '미사일',
    FAST_MISSILE: '미사일',
    MAIN_SUPER_MISSILE: '미사일',
    SHIELD_MISSILE: '미사일',
    CD_MISSILE: '순항 방해기',
    TORPEDO_MISSILE: '어뢰',
    MINE_CIV: '기뢰',
    MINE_PROF: '기뢰',
    MINE_MIL: '기뢰',
}

LAUNCHER_INFO = {
    MAIN_MISSILE: '속도와 위력이 균형 잡힌 표준 미사일입니다.',
    FAST_MISSILE: '비행 속도가 빠르지만 피해량은 낮습니다.',
    MAIN_SUPER_MISSILE: '세력 보너스가 강화된 전설급 미사일입니다.',
    SHIELD_MISSILE: '적의 보호막을 무력화하는 경량 미사일입니다.',
    CD_MISSILE: '적의 미사일을 요격하고 순항 엔진을 정지시키는 경량 미사일입니다. 순항 방해기는 전투기에만 장착할 수 있습니다.',
    TORPEDO_MISSILE: '선체에 큰 피해를 주지만 기동성이 낮은 어뢰입니다. 중전투기에만 장착할 수 있습니다.',
    MINE_CIV: '해적의 공격을 막기 위한 민간용 기뢰입니다.',
    MINE_PROF: '적의 진격을 막는 전문가용 전투 기뢰입니다.',
    MINE_MIL: '정규군용 중기뢰입니다.',
}

LAUNCHER_FEATURES = {
    FACTION_RH: '라인란트 · 탄약 적재량이 3분의 1 증가합니다.',
    FACTION_LI: '리버티 · 폭발 반경이 20% 증가합니다.',
    FACTION_BR: '브레토니아 · 피해량이 증가합니다.',
    FACTION_KU: '쿠사리 · 재장전 속도가 3분의 1 증가합니다.',
    FACTION_CO: '변경 세계 · 25% 확률로 40%의 추가 피해를 줍니다.',
}

EXPLOSION_INFO = (
    '미사일, 기뢰, 어뢰는 소행성과 우주 잔해에서 자원을 채취하는 데 특히 효과적입니다. '
    '대형 함선의 약점과 정거장의 취약한 부품에는 추가 피해를 주지만 전투기와 기타 소형 함선의 부품에는 효과가 떨어집니다.'
)
AMMO_NAME = '탄약'
AMMO_FULL = '{name} 전용 탄약'
AMMO_LIMIT = '탄약 한도: {limit}'
AMMO_REQUIRED = '*{name} 유형의 탄약이 필요합니다.'
AMMO_USE = '{name} 사용에 필요한 탄약입니다.'

COUNTERMEASURES = {
    1: ('미끼', '기본 미끼 발사기'),
    2: ('변형 미끼', '변형 미끼 발사기'),
    3: ('개량 미끼', '개량 미끼 발사기'),
    4: ('고급 미끼', '고급 미끼 발사기'),
    5: ('정예 미끼', '정예 미끼 발사기'),
}

COUNTERMEASURE_INFO = '날아오는 미사일을 유인합니다. 미사일 경보가 울리면 사용하세요.'

SUPPLIES = {
    (REPAIR, 1): ('나노봇', '나노봇 세트', '선체를 신속하게 수리하는 나노봇입니다.'),
    (BATTERY, 1): ('보호막 배터리', '보호막 배터리 세트', '긴급 상황에서 자연 회복을 기다리지 않고 보호막을 충전할 수 있습니다.'),
}

DEVICES = {
    'cloak_msn6': ('은폐 장치 (일회용)', '일회용 은폐 장치', '한 번만 사용할 수 있습니다. 아군의 신호를 받은 뒤에만 해제하세요.'),
}

CLOAK_INFO_1 = '함선을 오랫동안 보이지 않게 합니다.'
CLOAK_INFO_2 = '미끼 발사기 슬롯에만 장착할 수 있습니다.'
CLOAK_INFO_3 = '‘견인 광선(전체) / 은폐’의 두 번째 단축키로 은폐를 전환하세요. 키 조합에 반드시 Ctrl 키를 포함해야 합니다.'
