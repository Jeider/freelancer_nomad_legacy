from world.names import *
from world.equipment import Equipment
from world.weapon import Weapon


MODEL_NAME = '{kind} {model}'

MARK_NAMES = {
    1: 'Tipo A',
    2: 'Tipo B',
    3: 'Tipo C',
    4: 'Tipo D',
    5: 'Tipo E',
}

SHIP_SHORT = {
    Equipment.SHIPCLASS_FIGHTER: 'CL',
    Equipment.SHIPCLASS_ELITE: 'CP',
    Equipment.SHIPCLASS_FREIGHTER: 'CG',
}

SHIP_CLASS = {
    Equipment.SHIPCLASS_FIGHTER: 'Caças leves',
    Equipment.SHIPCLASS_ELITE: 'Caças pesados',
    Equipment.SHIPCLASS_FREIGHTER: 'Cargueiros',
}

RESTRICTIONS = {
    Equipment.SHIPCLASS_FIGHTER: 'Apenas para caças leves.',
    Equipment.SHIPCLASS_ELITE: 'Apenas para caças pesados.',
    Equipment.SHIPCLASS_FREIGHTER: 'Apenas para cargueiros e naves CSV.',
}

EFFICIENCY = {
    Weapon.EQUIP_MAIN: 'Militar',
    Weapon.EQUIP_PIRATE: 'Profissional',
    Weapon.EQUIP_CIV: 'Civil',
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
    FACTION_RH: 'Renânia · O dobro do empuxo lateral e de ré, mas 10% menos velocidade com o propulsor.',
    FACTION_LI: 'Liberty · Velocidade de cruzeiro 5% maior, mas o motor de cruzeiro demora mais para carregar.',
    FACTION_BR: 'Bretônia · Velocidade de voo normal 10% maior, mas as menores velocidades lateral e de ré.',
    FACTION_KU: 'Kusari · Velocidade com o propulsor 10% maior, mas velocidade máxima de voo normal 5% menor.',
    FACTION_CO: 'Mundos da Fronteira · O motor de cruzeiro carrega 2 segundos mais rápido, mas consome 10% mais energia em voo normal e de cruzeiro.',
}

POWER_SHORT = 'Ger.'
POWER_FULL = 'Gerador'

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
    FACTION_RH: 'Renânia · Capacidade de energia 10% maior.',
    FACTION_LI: 'Liberty · Reserva de energia do propulsor 50% maior.',
    FACTION_BR: 'Bretônia · Capacidade e velocidade de recarga 5% maiores, mas a reserva de energia do propulsor é um terço menor.',
    FACTION_KU: 'Kusari · A energia se regenera 10% mais rápido.',
    FACTION_CO: 'Mundos da Fronteira · A energia do propulsor se regenera 33% mais rápido.',
}

SHIELD_SHORT = 'Escudo'
SHIELD_FULL = 'Escudo'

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
    FACTION_RH: 'Renânia · Capacidade do escudo 10% maior, mas a regeneração consome 10% mais energia.',
    FACTION_LI: 'Liberty · A regeneração consome 25% menos energia.',
    FACTION_BR: 'Bretônia · O escudo é reativado 2 segundos antes.',
    FACTION_KU: 'Kusari · Regeneração 10% mais rápida, mas consumo contínuo de energia 25% maior.',
    FACTION_CO: 'Mundos da Fronteira · Consumo contínuo 40% menor, mas a capacidade e a velocidade de regeneração caem 10%.',
}

THRUSTER_NAMES = {
    RH_MAIN: 'Propulsor Zwei',
    RH_CIV: 'Propulsor Null',
    RH_PIRATE: 'Propulsor Eins',
    LI_MAIN: 'Propulsor Gama',
    LI_CIV: 'Propulsor Alfa',
    LI_PIRATE: 'Propulsor Beta',
    BR_MAIN: 'Propulsor avançado',
    BR_CIV: 'Propulsor padrão',
    BR_PIRATE: 'Propulsor aprimorado',
    KU_MAIN: 'Propulsor tipo C',
    KU_CIV: 'Propulsor tipo A',
    KU_PIRATE: 'Propulsor tipo B',
    CO_ORDER: 'Propulsor de elite',
    CO_CORSAIR: 'Propulsor pesado',
    CO_OUTCAST: 'Propulsor sobrecarregado',
}

THRUSTER_FEATURES = {
    FACTION_RH: 'Renânia · Maior velocidade com maior consumo de energia.',
    FACTION_LI: 'Liberty · Proteção 50% maior contra explosões de mísseis, minas e outras munições.',
    FACTION_BR: 'Bretônia · Menor velocidade, mas consumo de energia bem menor.',
    FACTION_KU: 'Kusari · Consumo de energia um pouco menor.',
    FACTION_CO: 'Mundos da Fronteira · Alta velocidade, mas consumo de energia bem maior.',
}

ARMOR_NAMES = {
    RH_MAIN: 'Blindagem Vanguard',
    RH_CIV: 'Blindagem Revenge',
    RH_PIRATE: 'Blindagem Condor',
    LI_MAIN: 'Blindagem Express',
    LI_CIV: 'Blindagem Ceradin',
    LI_PIRATE: 'Blindagem Point Black',
    BR_MAIN: 'Blindagem Rabintex',
    BR_CIV: 'Blindagem Integris',
    BR_PIRATE: 'Blindagem Protect-Tex',
    KU_MAIN: 'Blindagem Aramid',
    KU_CIV: 'Blindagem Granite',
    KU_PIRATE: 'Blindagem Corundum',
    CO_ORDER: 'Armadura de Marte',
    CO_CORSAIR: 'Blindagem de placas',
    CO_OUTCAST: 'Blindagem de Kevlar',
}

ARMOR_FEATURES = {
    FACTION_RH: 'Renânia · Reforça moderadamente o casco e ocupa pouco espaço no porão.',
    FACTION_LI: 'Liberty · Equilíbrio entre a proteção do casco e o espaço ocupado.',
    FACTION_BR: 'Bretônia · Reforça muito o casco, mas ocupa bastante espaço no porão.',
    FACTION_KU: 'Kusari · Oferece o menor reforço ao casco, mas ocupa menos espaço que as demais.',
    FACTION_CO: 'Mundos da Fronteira · Oferece a maior proteção ao casco, mas ocupa boa parte do porão.',
}

ENGINE_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Os caças leves entram no modo de cruzeiro mais rápido que as outras naves.',
    Equipment.SHIPCLASS_ELITE: 'Os caças pesados se deslocam mais rápido para os lados e de ré.',
    Equipment.SHIPCLASS_FREIGHTER: 'Os cargueiros ganham 5% de velocidade de cruzeiro, mas o motor leva 1 segundo a mais para carregar.',
}

SHIELD_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Os escudos dos caças leves resistem melhor aos disparos de estações e naves capitais.',
    Equipment.SHIPCLASS_ELITE: None,
    Equipment.SHIPCLASS_FREIGHTER: 'Os escudos dos cargueiros oferecem 75% de proteção contra canhões antiescudo.',
}

ENGINE_WARNING = 'A nave não pode decolar sem motor!'
ENGINE_HINT = 'Pressione Z para desligar o motor e interromper temporariamente o consumo de energia dele.'
POWER_WARNING = 'A nave não pode decolar sem gerador!'
SHIELD_HINT = 'Um escudo totalmente carregado consome menos energia que um escudo desativado ou em recarga.'
THRUSTER_HINT = 'A velocidade com o propulsor também depende do motor. Motores da Renânia reduzem essa velocidade, e os de Kusari a aumentam.'
ARMOR_HINT = 'A blindagem aumenta a eficiência dos nanorrobôs.'
SPEED = 'Velocidade: {speed}'
VOLUME = 'Espaço no porão: {volume}'

GUNS = {
    'dtr_lightgun': ('Víbora-de-chifres', 'Canhão leve (Rebeldes de Dietrich)'),
    'dtr_heavygun': ('Beijo de Fogo', 'Canhão pesado (Rebeldes de Dietrich)'),
    'dtr_shieldgun': ('Goedendag', 'Canhão antiescudo (Rebeldes de Dietrich)'),
    'rh_lightgun': ('Cascavel', 'Canhão leve (Renânia)'),
    'rh_heavygun': ('Maldição das Chamas', 'Canhão pesado (Renânia)'),
    'rh_civgun': ('Raio Estelar', 'Canhão civil (Renânia)'),
    'rh_huntergun': ('Lâmina Furtiva', 'Canhão de caçador de recompensas (Renânia)'),
    'rh_pirategun': ('Cobra', 'Canhão pirata (Renânia)'),
    'rh_hessiangun': ('Raio Vermelho', 'Canhão (Hessianos)'),
    'rh_junkergun': ('Abutre', 'Canhão (Sucateiros)'),
    'rh_shieldgun': ('Ofuscador', 'Canhão antiescudo (Renânia)'),
    'li_lightgun': ('Vingança', 'Canhão leve (Liberty)'),
    'li_heavygun': ('Martelo de Magma', 'Canhão pesado (Liberty)'),
    'li_civgun': ('Justiça', 'Canhão civil (Liberty)'),
    'li_huntergun': ('Winchester', 'Canhão de caçador de recompensas (Liberty)'),
    'li_pirategun': ('Azrael', 'Canhão pirata (Liberty)'),
    'li_roguegun': ('Vassago', 'Canhão (Foras da lei de Liberty)'),
    'li_starlinegun': ('Pistoleiro', 'Canhão (Gangue Starline)'),
    'li_shieldgun': ('Lâmina de Lava', 'Canhão antiescudo (Liberty)'),
    'br_lightgun': ('Dissolvente', 'Canhão leve (Bretônia)'),
    'br_heavygun': ('Trilho Celeste', 'Canhão pesado (Bretônia)'),
    'br_civgun': ('Ponto de Fulgor', 'Canhão civil (Bretônia)'),
    'br_huntergun': ('Estripador', 'Canhão de caçador de recompensas (Bretônia)'),
    'br_pirategun': ('Escorpião', 'Canhão pirata (Bretônia)'),
    'br_xenosgun': ('Tarântula', 'Canhão (Xenos)'),
    'br_iragun': ('Ladrão de Matéria', 'Canhão (Separatistas irlandeses)'),
    'br_shieldgun': ('Trilho Solar', 'Canhão antiescudo (Bretônia)'),
    'ku_lightgun': ('Trovão', 'Canhão leve (Kusari)'),
    'ku_heavygun': ('Desinfetante', 'Canhão pesado (Kusari)'),
    'ku_civgun': ('Hélio', 'Canhão civil (Kusari)'),
    'ku_huntergun': ('Fúria', 'Canhão de caçador de recompensas (Kusari)'),
    'ku_pirategun': ('Tantō', 'Canhão pirata (Kusari)'),
    'ku_shinobigun': ('Ninjatō', 'Canhão (Shinobi)'),
    'ku_dragongun': ('Wakizashi', 'Canhão (Dragões de Sangue)'),
    'ku_shieldgun': ('Enfraquecedor', 'Canhão antiescudo (Kusari)'),
    'or_lightgun': ('Cérbero', 'Canhão leve (A Ordem)'),
    'or_heavygun': ('Ônix', 'Canhão pesado (A Ordem)'),
    'bw_corsairgun': ('Salamanca', 'Canhão (Corsários)'),
    'bw_shieldgun': ('Rapieira', 'Canhão antiescudo (Mundos da Fronteira)'),
    'bw_outcastgun': ('Serpe', 'Canhão (Exilados)'),
    'bw_civgun': ('Angelito', 'Canhão civil (Mundos da Fronteira)'),
    'bw_pirategun': ('Dragão', 'Canhão pirata (Mundos da Fronteira)'),
    'asf_lightgun': ('Diamante', 'Canhão pesado (ASF)'),
    'asf_heavygun': ('Diamante', 'Canhão pesado (ASF)'),
}

GUN_RATES = {
    Weapon.REFIRE_RATE_10: 'Cadência máxima e dano mínimo por disparo.',
    Weapon.REFIRE_RATE_8: 'Cadência alta e pouco dano por disparo.',
    Weapon.REFIRE_RATE_6: 'Cadência maior e dano um pouco menor por disparo.',
    Weapon.REFIRE_RATE_4: 'Cadência e dano por disparo moderados.',
    Weapon.REFIRE_RATE_3: 'Maior dano por disparo e cadência um pouco menor.',
    Weapon.REFIRE_RATE_2: 'Alto dano por disparo e cadência baixa.',
    Weapon.REFIRE_RATE_1: 'Dano máximo por disparo e cadência mínima.',
}

GUN_FEATURES = {
    FACTION_RH: 'Renânia · Maior alcance.',
    FACTION_LI: 'Liberty · Maior resistência a explosões de mísseis, minas e outras munições.',
    FACTION_BR: 'Bretônia · Carcaça 50% mais resistente.',
    FACTION_KU: 'Kusari · 10% mais dano aos escudos.',
    FACTION_CO: 'Mundos da Fronteira · Consumo de energia 10% menor.',
}

GAS_HINT = 'Liquefaz nuvens de gás com eficiência.'
SHIELD_GUN_HINT = 'Causa muito dano aos escudos sem danificar o casco.'

LAUNCHERS = {
    MAIN_MISSILE: {
        FACTION_RH: ('Destruidor', 'Lançador de mísseis padrão (Renânia)'),
        FACTION_LI: ('Dardo', 'Lançador de mísseis padrão (Liberty)'),
        FACTION_BR: ('Morteiro', 'Lançador de mísseis padrão (Bretônia)'),
        FACTION_KU: ('Catapulta', 'Lançador de mísseis padrão (Kusari)'),
        FACTION_CO: ('Seta', 'Lançador de mísseis padrão (Mundos da Fronteira)'),
    },
    FAST_MISSILE: {
        FACTION_RH: ('Caçador', 'Lançador de mísseis rápidos (Renânia)'),
        FACTION_LI: ('Espreitador', 'Lançador de mísseis rápidos (Liberty)'),
        FACTION_BR: ('Ribadoquim', 'Lançador de mísseis rápidos (Bretônia)'),
        FACTION_KU: ('Balista', 'Lançador de mísseis rápidos (Kusari)'),
        FACTION_CO: ('Caçador de Fogo', 'Lançador de mísseis rápidos (Mundos da Fronteira)'),
    },
    MAIN_SUPER_MISSILE: {
        FACTION_RH: ('Supressor', 'Lançador de mísseis lendário (Renânia)'),
        FACTION_LI: ('Tomahawk', 'Lançador de mísseis lendário (Liberty)'),
        FACTION_BR: ('Bombarda', 'Lançador de mísseis lendário (Bretônia)'),
        FACTION_KU: ('Trabuco', 'Lançador de mísseis lendário (Kusari)'),
        FACTION_CO: ('Lanceiro', 'Lançador de mísseis lendário (Mundos da Fronteira)'),
    },
    SHIELD_MISSILE: {
        FACTION_RH: ('Paralisador', 'Lançador de mísseis antiescudo (Renânia)'),
        FACTION_LI: ('Maverick', 'Lançador de mísseis antiescudo (Liberty)'),
        FACTION_BR: ('Colubrina', 'Lançador de mísseis antiescudo (Bretônia)'),
        FACTION_KU: ('Besta', 'Lançador de mísseis antiescudo (Kusari)'),
        FACTION_CO: ('Caçador Noturno', 'Lançador de mísseis antiescudo (Mundos da Fronteira)'),
    },
    CD_MISSILE: {
        FACTION_RH: ('Vespa', 'Bloqueador de cruzeiro (Renânia)'),
        FACTION_LI: ('Ferrão', 'Bloqueador de cruzeiro (Liberty)'),
        FACTION_BR: ('Falconete', 'Bloqueador de cruzeiro (Bretônia)'),
        FACTION_KU: ('Arpão', 'Bloqueador de cruzeiro (Kusari)'),
        FACTION_CO: ('Vespão', 'Bloqueador de cruzeiro (Mundos da Fronteira)'),
    },
    TORPEDO_MISSILE: {
        FACTION_RH: ('Devastador', 'Lançador de torpedos (Renânia)'),
        FACTION_LI: ('Mata-Estrelas', 'Lançador de torpedos (Liberty)'),
        FACTION_BR: ('Basilisco', 'Lançador de torpedos (Bretônia)'),
        FACTION_KU: ('Onagro', 'Lançador de torpedos (Kusari)'),
        FACTION_CO: ('Mata-Sóis', 'Lançador de torpedos (Mundos da Fronteira)'),
    },
    MINE_CIV: {
        FACTION_RH: ('Trado', 'Lançador de minas (Renânia)'),
        FACTION_LI: ('Cortador', 'Lançador de minas (Liberty)'),
        FACTION_BR: ('Drone', 'Lançador de minas (Bretônia)'),
        FACTION_KU: ('Buscador', 'Lançador de minas (Kusari)'),
        FACTION_CO: ('Ratoeira', 'Lançador de minas (Mundos da Fronteira)'),
    },
    MINE_PROF: {
        FACTION_RH: ('Perfurador', 'Lançador de minas (Renânia)'),
        FACTION_LI: ('Navalha', 'Lançador de minas (Liberty)'),
        FACTION_BR: ('Multicóptero', 'Lançador de minas (Bretônia)'),
        FACTION_KU: ('Cão Acorrentado', 'Lançador de minas (Kusari)'),
        FACTION_CO: ('Mata-Moscas', 'Lançador de minas (Mundos da Fronteira)'),
    },
    MINE_MIL: {
        FACTION_RH: ('Gritador', 'Lançador de minas (Renânia)'),
        FACTION_LI: ('Estripador', 'Lançador de minas (Liberty)'),
        FACTION_BR: ('Dédalo', 'Lançador de minas (Bretônia)'),
        FACTION_KU: ('Predador', 'Lançador de minas (Kusari)'),
        FACTION_CO: ('Armadilha de Urso', 'Lançador de minas (Mundos da Fronteira)'),
    },
}

LAUNCHER_KINDS = {
    MAIN_MISSILE: 'Míssil',
    FAST_MISSILE: 'Míssil',
    MAIN_SUPER_MISSILE: 'Míssil',
    SHIELD_MISSILE: 'Míssil',
    CD_MISSILE: 'Bloqueador',
    TORPEDO_MISSILE: 'Torpedo',
    MINE_CIV: 'Mina',
    MINE_PROF: 'Mina',
    MINE_MIL: 'Mina',
}

LAUNCHER_INFO = {
    MAIN_MISSILE: 'Míssil equilibrado de velocidade e potência moderadas.',
    FAST_MISSILE: 'Este míssil é mais rápido, mas causa menos dano.',
    MAIN_SUPER_MISSILE: 'Míssil lendário com bônus de facção ampliados.',
    SHIELD_MISSILE: 'Míssil leve projetado para desativar escudos inimigos.',
    CD_MISSILE: 'Este míssil leve intercepta mísseis e desativa motores de cruzeiro inimigos. O bloqueador só pode ser instalado em caças.',
    TORPEDO_MISSILE: 'O torpedo causa muito dano ao casco, mas tem pouca capacidade de manobra. Apenas caças pesados podem transportar torpedos.',
    MINE_CIV: 'Mina civil para defesa contra ataques de piratas.',
    MINE_PROF: 'Mina de combate profissional para bloquear o avanço inimigo.',
    MINE_MIL: 'Mina pesada para forças militares regulares.',
}

LAUNCHER_FEATURES = {
    FACTION_RH: 'Renânia · Um terço a mais de munição.',
    FACTION_LI: 'Liberty · Raio de explosão 20% maior.',
    FACTION_BR: 'Bretônia · Dano aumentado.',
    FACTION_KU: 'Kusari · Recarga um terço mais rápida.',
    FACTION_CO: 'Mundos da Fronteira · 25% de chance de causar 40% de dano adicional.',
}

EXPLOSION_INFO = (
    'Mísseis, minas e torpedos são especialmente eficazes na extração de recursos de asteroides e detritos espaciais. '
    'Causam dano adicional aos pontos fracos de naves capitais e aos componentes vulneráveis de estações. '
    'São menos eficazes contra componentes de caças e de outras naves pequenas.'
)
AMMO_NAME = 'Munição'
AMMO_FULL = 'Munição para {name}'
AMMO_LIMIT = 'Limite de munição: {limit}'
AMMO_REQUIRED = '*Requer munição do tipo {name}.'
AMMO_USE = 'Munição necessária para usar {name}.'

COUNTERMEASURES = {
    1: ('Isca', 'Lançador de iscas básico'),
    2: ('Isca modificada', 'Lançador de iscas modificado'),
    3: ('Isca aprimorada', 'Lançador de iscas aprimorado'),
    4: ('Isca avançada', 'Lançador de iscas avançado'),
    5: ('Isca de elite', 'Lançador de iscas de elite'),
}

COUNTERMEASURE_INFO = 'Desvia mísseis inimigos. Use ao receber um alerta de míssil.'

SUPPLIES = {
    (REPAIR, 1): ('Nanorrobôs', 'Conjunto de nanorrobôs', 'Nanorrobôs para reparos rápidos no casco.'),
    (BATTERY, 1): ('Baterias de escudo', 'Conjunto de baterias de escudo', 'Em emergências, as baterias restauram o escudo sem precisar esperar pela regeneração.'),
}

DEVICES = {
    'cloak_msn6': ('Camuflagem (uso único)', 'Dispositivo de camuflagem de uso único', 'Este dispositivo só pode ser usado uma vez. Desative-o apenas quando seus aliados derem o sinal.'),
}

CLOAK_INFO_1 = 'Mantém sua nave invisível por bastante tempo.'
CLOAK_INFO_2 = 'Só pode ser instalado no espaço reservado às contramedidas.'
CLOAK_INFO_3 = 'Para ativar ou desativar a camuflagem, use o atalho secundário de “Raio trator (tudo) / Camuflagem”. A combinação precisa incluir Ctrl.'
