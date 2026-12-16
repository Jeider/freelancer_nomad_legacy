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
    Equipment.SHIPCLASS_FIGHTER: 'Cazas ligeros',
    Equipment.SHIPCLASS_ELITE: 'Cazas pesados',
    Equipment.SHIPCLASS_FREIGHTER: 'Cargueros',
}

RESTRICTIONS = {
    Equipment.SHIPCLASS_FIGHTER: 'Solo para cazas ligeros.',
    Equipment.SHIPCLASS_ELITE: 'Solo para cazas pesados.',
    Equipment.SHIPCLASS_FREIGHTER: 'Solo para cargueros y naves CSV.',
}

EFFICIENCY = {
    Weapon.EQUIP_MAIN: 'Militar',
    Weapon.EQUIP_PIRATE: 'Profesional',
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
    FACTION_RH: 'Renania · El doble de empuje lateral y en marcha atrás, pero un 10 % menos de velocidad con el propulsor.',
    FACTION_LI: 'Liberty · Un 5 % más de velocidad de crucero, pero la carga tarda más.',
    FACTION_BR: 'Bretonia · Un 10 % más de velocidad en vuelo normal, pero la menor velocidad lateral y en marcha atrás.',
    FACTION_KU: 'Kusari · Un 10 % más de velocidad con el propulsor, pero un 5 % menos de velocidad máxima en vuelo normal.',
    FACTION_CO: 'Mundos Fronterizos · El motor de crucero se carga 2 segundos antes, pero consume un 10 % más de energía en vuelo normal y de crucero.',
}

POWER_SHORT = 'Gen.'
POWER_FULL = 'Generador'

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
    FACTION_RH: 'Renania · Un 10 % más de capacidad energética.',
    FACTION_LI: 'Liberty · Un 50 % más de reserva de energía para el propulsor.',
    FACTION_BR: 'Bretonia · Un 5 % más de capacidad y de velocidad de recarga, pero un tercio menos de energía para el propulsor.',
    FACTION_KU: 'Kusari · La energía se regenera un 10 % más rápido.',
    FACTION_CO: 'Mundos Fronterizos · La energía del propulsor se regenera un 33 % más rápido.',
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
    FACTION_RH: 'Renania · Un 10 % más de capacidad, pero la regeneración consume un 10 % más de energía.',
    FACTION_LI: 'Liberty · La regeneración consume un 25 % menos de energía.',
    FACTION_BR: 'Bretonia · El escudo se reactiva 2 segundos antes.',
    FACTION_KU: 'Kusari · La regeneración es un 10 % más rápida, pero el consumo continuo aumenta un 25 %.',
    FACTION_CO: 'Mundos Fronterizos · El consumo continuo baja un 40 %, pero la capacidad y la velocidad de regeneración bajan un 10 %.',
}

THRUSTER_NAMES = {
    RH_MAIN: 'Propulsor Zwei',
    RH_CIV: 'Propulsor Null',
    RH_PIRATE: 'Propulsor Eins',
    LI_MAIN: 'Propulsor Gamma',
    LI_CIV: 'Propulsor Alfa',
    LI_PIRATE: 'Propulsor Beta',
    BR_MAIN: 'Propulsor avanzado',
    BR_CIV: 'Propulsor estándar',
    BR_PIRATE: 'Propulsor mejorado',
    KU_MAIN: 'Propulsor tipo C',
    KU_CIV: 'Propulsor tipo A',
    KU_PIRATE: 'Propulsor tipo B',
    CO_ORDER: 'Propulsor de élite',
    CO_CORSAIR: 'Propulsor pesado',
    CO_OUTCAST: 'Propulsor sobrecargado',
}

THRUSTER_FEATURES = {
    FACTION_RH: 'Renania · Mayor velocidad a costa de un mayor consumo.',
    FACTION_LI: 'Liberty · Un 50 % más de protección frente a explosiones de misiles, minas y otras municiones.',
    FACTION_BR: 'Bretonia · Menor velocidad, pero un consumo mucho menor.',
    FACTION_KU: 'Kusari · Consumo ligeramente inferior.',
    FACTION_CO: 'Mundos Fronterizos · Velocidad elevada, pero un consumo mucho mayor.',
}

ARMOR_NAMES = {
    RH_MAIN: 'Blindaje Vanguard',
    RH_CIV: 'Blindaje Revenge',
    RH_PIRATE: 'Blindaje Condor',
    LI_MAIN: 'Blindaje Express',
    LI_CIV: 'Blindaje Ceradin',
    LI_PIRATE: 'Blindaje Point Black',
    BR_MAIN: 'Blindaje Rabintex',
    BR_CIV: 'Blindaje Integris',
    BR_PIRATE: 'Blindaje Protect-Tex',
    KU_MAIN: 'Blindaje Aramid',
    KU_CIV: 'Blindaje Granite',
    KU_PIRATE: 'Blindaje Corundum',
    CO_ORDER: 'Armadura de Marte',
    CO_CORSAIR: 'Blindaje de placas',
    CO_OUTCAST: 'Blindaje de kevlar',
}

ARMOR_FEATURES = {
    FACTION_RH: 'Renania · Refuerza moderadamente el casco y ocupa poco espacio en la bodega.',
    FACTION_LI: 'Liberty · Buen equilibrio entre protección del casco y espacio ocupado.',
    FACTION_BR: 'Bretonia · Refuerza mucho el casco, pero ocupa mucho espacio en la bodega.',
    FACTION_KU: 'Kusari · Ofrece el menor refuerzo del casco, pero ocupa el mínimo espacio.',
    FACTION_CO: 'Mundos Fronterizos · Ofrece la máxima protección del casco, pero ocupa gran parte de la bodega.',
}

ENGINE_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Los cazas ligeros son los que antes entran en modo de crucero.',
    Equipment.SHIPCLASS_ELITE: 'Los cazas pesados se desplazan más rápido lateralmente y marcha atrás.',
    Equipment.SHIPCLASS_FREIGHTER: 'Los cargueros ganan un 5 % de velocidad de crucero, pero la carga tarda 1 segundo más.',
}

SHIELD_SHIP_FEATURES = {
    Equipment.SHIPCLASS_FIGHTER: 'Los escudos de los cazas ligeros resisten mejor el fuego de estaciones y naves capitales.',
    Equipment.SHIPCLASS_ELITE: None,
    Equipment.SHIPCLASS_FREIGHTER: 'Los escudos de los cargueros ofrecen un 75 % de protección contra los cañones antiescudo.',
}

ENGINE_WARNING = '¡La nave no puede despegar sin motor!'
ENGINE_HINT = 'Pulsa Z para apagar el motor y detener temporalmente su consumo de energía.'
POWER_WARNING = '¡La nave no puede despegar sin generador!'
SHIELD_HINT = 'Un escudo totalmente cargado consume menos energía que uno desactivado o en proceso de recarga.'
THRUSTER_HINT = 'La velocidad con el propulsor también depende del motor. Es menor con motores de Renania y mayor con motores de Kusari.'
ARMOR_HINT = 'El blindaje aumenta la eficacia de los nanorrobots.'
SPEED = 'Velocidad: {speed}'
VOLUME = 'Espacio en bodega: {volume}'

GUNS = {
    'dtr_lightgun': ('Víbora cornuda', 'Cañón ligero (Rebeldes de Dietrich)'),
    'dtr_heavygun': ('Beso de fuego', 'Cañón pesado (Rebeldes de Dietrich)'),
    'dtr_shieldgun': ('Goedendag', 'Cañón antiescudo (Rebeldes de Dietrich)'),
    'rh_lightgun': ('Serpiente de cascabel', 'Cañón ligero (Renania)'),
    'rh_heavygun': ('Maldición de fuego', 'Cañón pesado (Renania)'),
    'rh_civgun': ('Rayo estelar', 'Cañón civil (Renania)'),
    'rh_huntergun': ('Hoja furtiva', 'Cañón de cazarrecompensas (Renania)'),
    'rh_pirategun': ('Culebra', 'Cañón pirata (Renania)'),
    'rh_hessiangun': ('Relámpago rojo', 'Cañón (Hessianos)'),
    'rh_junkergun': ('Buitre', 'Cañón (Chatarreros)'),
    'rh_shieldgun': ('Deslumbrador', 'Cañón antiescudo (Renania)'),
    'li_lightgun': ('Venganza', 'Cañón ligero (Liberty)'),
    'li_heavygun': ('Martillo de magma', 'Cañón pesado (Liberty)'),
    'li_civgun': ('Justicia', 'Cañón civil (Liberty)'),
    'li_huntergun': ('Winchester', 'Cañón de cazarrecompensas (Liberty)'),
    'li_pirategun': ('Azrael', 'Cañón pirata (Liberty)'),
    'li_roguegun': ('Vassago', 'Cañón (Forajidos de Liberty)'),
    'li_starlinegun': ('Pistolero', 'Cañón (Banda de Starline)'),
    'li_shieldgun': ('Hoja de lava', 'Cañón antiescudo (Liberty)'),
    'br_lightgun': ('Disolvente', 'Cañón ligero (Bretonia)'),
    'br_heavygun': ('Raíl celeste', 'Cañón pesado (Bretonia)'),
    'br_civgun': ('Punto de ignición', 'Cañón civil (Bretonia)'),
    'br_huntergun': ('Destripador', 'Cañón de cazarrecompensas (Bretonia)'),
    'br_pirategun': ('Escorpión', 'Cañón pirata (Bretonia)'),
    'br_xenosgun': ('Tarántula', 'Cañón (Xenos)'),
    'br_iragun': ('Ladrón de materia', 'Cañón (Separatistas irlandeses)'),
    'br_shieldgun': ('Raíl solar', 'Cañón antiescudo (Bretonia)'),
    'ku_lightgun': ('Trueno', 'Cañón ligero (Kusari)'),
    'ku_heavygun': ('Desinfectante', 'Cañón pesado (Kusari)'),
    'ku_civgun': ('Helios', 'Cañón civil (Kusari)'),
    'ku_huntergun': ('Furia', 'Cañón de cazarrecompensas (Kusari)'),
    'ku_pirategun': ('Tantō', 'Cañón pirata (Kusari)'),
    'ku_shinobigun': ('Ninjatō', 'Cañón (Shinobi)'),
    'ku_dragongun': ('Wakizashi', 'Cañón (Dragones de Sangre)'),
    'ku_shieldgun': ('Debilitador', 'Cañón antiescudo (Kusari)'),
    'or_lightgun': ('Cerbero', 'Cañón ligero (La Orden)'),
    'or_heavygun': ('Ónice', 'Cañón pesado (La Orden)'),
    'bw_corsairgun': ('Salamanca', 'Cañón (Corsarios)'),
    'bw_shieldgun': ('Estoque', 'Cañón antiescudo (Mundos Fronterizos)'),
    'bw_outcastgun': ('Dragón', 'Cañón (Desterrados)'),
    'bw_civgun': ('Angelito', 'Cañón civil (Mundos Fronterizos)'),
    'bw_pirategun': ('Dragón de caballería', 'Cañón pirata (Mundos Fronterizos)'),
    'asf_lightgun': ('Diamante', 'Cañón pesado (ASF)'),
    'asf_heavygun': ('Diamante', 'Cañón pesado (ASF)'),
}

GUN_RATES = {
    Weapon.REFIRE_RATE_10: 'Cadencia máxima y daño mínimo por disparo.',
    Weapon.REFIRE_RATE_8: 'Cadencia alta y poco daño por disparo.',
    Weapon.REFIRE_RATE_6: 'Cadencia superior y daño algo menor por disparo.',
    Weapon.REFIRE_RATE_4: 'Cadencia y daño por disparo moderados.',
    Weapon.REFIRE_RATE_3: 'Mayor daño por disparo y cadencia algo menor.',
    Weapon.REFIRE_RATE_2: 'Mucho daño por disparo y cadencia baja.',
    Weapon.REFIRE_RATE_1: 'Daño máximo por disparo y cadencia mínima.',
}

GUN_FEATURES = {
    FACTION_RH: 'Renania · Mayor alcance.',
    FACTION_LI: 'Liberty · Mayor resistencia a explosiones de misiles, minas y otras municiones.',
    FACTION_BR: 'Bretonia · Carcasa un 50 % más resistente.',
    FACTION_KU: 'Kusari · Un 10 % más de daño a los escudos.',
    FACTION_CO: 'Mundos Fronterizos · Consumo de energía un 10 % menor.',
}

GAS_HINT = 'Licúa eficazmente las nubes de gas.'
SHIELD_GUN_HINT = 'Inflige mucho daño a los escudos sin dañar el casco.'

LAUNCHERS = {
    MAIN_MISSILE: {
        FACTION_RH: ('Destructor', 'Lanzamisiles estándar (Renania)'),
        FACTION_LI: ('Jabalina', 'Lanzamisiles estándar (Liberty)'),
        FACTION_BR: ('Mortero', 'Lanzamisiles estándar (Bretonia)'),
        FACTION_KU: ('Catapulta', 'Lanzamisiles estándar (Kusari)'),
        FACTION_CO: ('Dardo', 'Lanzamisiles estándar (Mundos Fronterizos)'),
    },
    FAST_MISSILE: {
        FACTION_RH: ('Cazador', 'Lanzador de misiles rápidos (Renania)'),
        FACTION_LI: ('Acechador', 'Lanzador de misiles rápidos (Liberty)'),
        FACTION_BR: ('Ribadoquín', 'Lanzador de misiles rápidos (Bretonia)'),
        FACTION_KU: ('Balista', 'Lanzador de misiles rápidos (Kusari)'),
        FACTION_CO: ('Cazador de fuego', 'Lanzador de misiles rápidos (Mundos Fronterizos)'),
    },
    MAIN_SUPER_MISSILE: {
        FACTION_RH: ('Supresor', 'Lanzamisiles legendario (Renania)'),
        FACTION_LI: ('Tomahawk', 'Lanzamisiles legendario (Liberty)'),
        FACTION_BR: ('Bombarda', 'Lanzamisiles legendario (Bretonia)'),
        FACTION_KU: ('Trabuquete', 'Lanzamisiles legendario (Kusari)'),
        FACTION_CO: ('Lancero', 'Lanzamisiles legendario (Mundos Fronterizos)'),
    },
    SHIELD_MISSILE: {
        FACTION_RH: ('Paralizador', 'Lanzamisiles antiescudo (Renania)'),
        FACTION_LI: ('Rebelde', 'Lanzamisiles antiescudo (Liberty)'),
        FACTION_BR: ('Culebrina', 'Lanzamisiles antiescudo (Bretonia)'),
        FACTION_KU: ('Ballesta', 'Lanzamisiles antiescudo (Kusari)'),
        FACTION_CO: ('Cazador nocturno', 'Lanzamisiles antiescudo (Mundos Fronterizos)'),
    },
    CD_MISSILE: {
        FACTION_RH: ('Avispa', 'Inhibidor de crucero (Renania)'),
        FACTION_LI: ('Aguijón', 'Inhibidor de crucero (Liberty)'),
        FACTION_BR: ('Falconete', 'Inhibidor de crucero (Bretonia)'),
        FACTION_KU: ('Arpón', 'Inhibidor de crucero (Kusari)'),
        FACTION_CO: ('Avispón', 'Inhibidor de crucero (Mundos Fronterizos)'),
    },
    TORPEDO_MISSILE: {
        FACTION_RH: ('Devastador', 'Lanzatorpedos (Renania)'),
        FACTION_LI: ('Mataestrellas', 'Lanzatorpedos (Liberty)'),
        FACTION_BR: ('Basilisco', 'Lanzatorpedos (Bretonia)'),
        FACTION_KU: ('Onagro', 'Lanzatorpedos (Kusari)'),
        FACTION_CO: ('Matasoles', 'Lanzatorpedos (Mundos Fronterizos)'),
    },
    MINE_CIV: {
        FACTION_RH: ('Barrena', 'Minador (Renania)'),
        FACTION_LI: ('Cortador', 'Minador (Liberty)'),
        FACTION_BR: ('Dron', 'Minador (Bretonia)'),
        FACTION_KU: ('Buscador', 'Minador (Kusari)'),
        FACTION_CO: ('Ratonera', 'Minador (Mundos Fronterizos)'),
    },
    MINE_PROF: {
        FACTION_RH: ('Perforador', 'Minador (Renania)'),
        FACTION_LI: ('Navaja', 'Minador (Liberty)'),
        FACTION_BR: ('Multicóptero', 'Minador (Bretonia)'),
        FACTION_KU: ('Perro encadenado', 'Minador (Kusari)'),
        FACTION_CO: ('Matamoscas', 'Minador (Mundos Fronterizos)'),
    },
    MINE_MIL: {
        FACTION_RH: ('Chillón', 'Minador (Renania)'),
        FACTION_LI: ('Destripador', 'Minador (Liberty)'),
        FACTION_BR: ('Dédalo', 'Minador (Bretonia)'),
        FACTION_KU: ('Depredador', 'Minador (Kusari)'),
        FACTION_CO: ('Cepo', 'Minador (Mundos Fronterizos)'),
    },
}

LAUNCHER_KINDS = {
    MAIN_MISSILE: 'Misil',
    FAST_MISSILE: 'Misil',
    MAIN_SUPER_MISSILE: 'Misil',
    SHIELD_MISSILE: 'Misil',
    CD_MISSILE: 'Inhibidor',
    TORPEDO_MISSILE: 'Torpedo',
    MINE_CIV: 'Mina',
    MINE_PROF: 'Mina',
    MINE_MIL: 'Mina',
}

LAUNCHER_INFO = {
    MAIN_MISSILE: 'Misil equilibrado de velocidad y potencia moderadas.',
    FAST_MISSILE: 'Este misil es más rápido, pero causa menos daño.',
    MAIN_SUPER_MISSILE: 'Misil legendario con bonificaciones de facción mejoradas.',
    SHIELD_MISSILE: 'Misil ligero diseñado para desactivar escudos enemigos.',
    CD_MISSILE: 'Este misil ligero intercepta misiles enemigos y desactiva motores de crucero. El inhibidor solo se instala en cazas.',
    TORPEDO_MISSILE: 'El torpedo causa graves daños al casco, pero maniobra con dificultad. Solo los cazas pesados pueden llevar torpedos.',
    MINE_CIV: 'Mina civil para protegerse de los piratas.',
    MINE_PROF: 'Mina de combate profesional para bloquear el avance enemigo.',
    MINE_MIL: 'Mina pesada de las fuerzas armadas regulares.',
}

LAUNCHER_FEATURES = {
    FACTION_RH: 'Renania · Un tercio más de munición.',
    FACTION_LI: 'Liberty · Radio de explosión un 20 % mayor.',
    FACTION_BR: 'Bretonia · Daño aumentado.',
    FACTION_KU: 'Kusari · Recarga un tercio más rápida.',
    FACTION_CO: 'Mundos Fronterizos · Un 25 % de probabilidad de infligir un 40 % de daño adicional.',
}

EXPLOSION_INFO = (
    'Los misiles, las minas y los torpedos son especialmente eficaces para extraer recursos de asteroides y chatarra espacial. '
    'Causan daño adicional a los puntos débiles de las naves capitales y a los componentes vulnerables de las estaciones. '
    'Son menos eficaces contra los componentes de cazas y otras naves pequeñas.'
)
AMMO_NAME = 'Munición'
AMMO_FULL = 'Munición para {name}'
AMMO_LIMIT = 'Límite de munición: {limit}'
AMMO_REQUIRED = '*Requiere munición de tipo {name}.'
AMMO_USE = 'Munición necesaria para usar {name}.'

COUNTERMEASURES = {
    1: ('Señuelo', 'Lanzador de señuelos básico'),
    2: ('Señuelo modificado', 'Lanzador de señuelos modificado'),
    3: ('Señuelo mejorado', 'Lanzador de señuelos mejorado'),
    4: ('Señuelo avanzado', 'Lanzador de señuelos avanzado'),
    5: ('Señuelo de élite', 'Lanzador de señuelos de élite'),
}

COUNTERMEASURE_INFO = 'Desvía los misiles enemigos. Úsalo cuando recibas una alerta de misil.'

SUPPLIES = {
    (REPAIR, 1): ('Nanorrobots', 'Paquete de nanorrobots', 'Nanorrobots para reparar el casco rápidamente.'),
    (BATTERY, 1): ('Baterías de escudo', 'Paquete de baterías de escudo', 'En caso de emergencia, estas baterías restauran el escudo sin esperar a que se regenere.'),
}

DEVICES = {
    'cloak_msn6': ('Camuflaje (un solo uso)', 'Dispositivo de camuflaje de un solo uso', 'Solo puedes usarlo una vez. Espera la señal de tus aliados para desactivarlo.'),
}

CLOAK_INFO_1 = 'Permite que tu nave permanezca invisible durante mucho tiempo.'
CLOAK_INFO_2 = 'Solo se instala en la ranura de contramedidas.'
CLOAK_INFO_3 = 'Para activar o desactivar el camuflaje, usa el atajo secundario de «Rayo tractor (todo) / Camuflaje». La combinación debe incluir la tecla Ctrl.'
