from pathlib import Path


# Zero-based position of the first debris field in each system.
SYSTEMS = {
    'rh_biz': 0, 'rh_stut': 4, 'rh_ber': 7,
    'li_mnh': 12, 'li_for': 17, 'li_col': 23,
    'br_wrw': 26, 'br_cam': 31, 'br_avl': 35,
    'ku_ksu': 38, 'ku_hns': 42, 'ku_hkd': 46,
}

# Two 200 m sections and two 100 m assemblies per field.
LONG_A = (145, 157, 169, 181, 193, 146, 158, 170, 182, 194, 147, 159, 171, 183, 195)
LONG_B = (160, 172, 184, 196, 148, 161, 173, 185, 197, 149, 162, 174, 186, 198, 150)
COMPACT_A = (151, 163, 175, 187, 199, 152, 164, 176, 188, 200, 153, 165, 177, 189, 201)
COMPACT_B = (166, 178, 190, 202, 154, 167, 179, 191, 203, 155, 168, 180, 192, 204, 156)
NUMBERS = range(145, 205)
MODELS = tuple(f'din_debris_d{number}' for number in NUMBERS)

DYNAMIC = """[DynamicAsteroids]
asteroid = din_debris_d{number}
decoration_lod = 1
count = {count}
placement_radius = 2000
placement_offset = 600
max_velocity = 10
max_angular_velocity = 0.1
color_shift = 1, 1, 1
"""

MODEL = r"""DA_archetype = solar\asteroids_mod\debris\dyn_debris_d{number}.3db
material_library = solar\asteroids_mod\debris\dyn_debris.mat
mass = 400
hit_pts = 750
explosion_arch = explosion_dast_debris"""

CLIENT = """[DynamicAsteroid]
nickname = din_debris_d{number}
{model}
"""

SERVER = """[Solar]
nickname = srv_din_debris_d{number}
{model}
ids_name = 60200
ids_info = 60200
type = SERVER_ASTEROID
destructible = true
LODranges = 0, 800, 6000
MinSpecLOD = 0
distance_render = 6000
"""


def get_field_content(system, index):
    field = SYSTEMS[system] + index - 1
    # Change partners after each pass through the 15 columns.
    rotation = field // 15
    return '\n'.join([
        DYNAMIC.format(number=LONG_A[field % 15], count=20),
        DYNAMIC.format(number=COMPACT_A[(field + 2 * rotation) % 15], count=20),
        DYNAMIC.format(number=LONG_B[(field + rotation) % 15], count=20),
        DYNAMIC.format(number=COMPACT_B[(field + 3 * rotation) % 15], count=8),
    ])


def get_archetypes(template):
    entries = []
    for number in NUMBERS:
        model = MODEL.format(number=number)
        entries.append(template.format(number=number, model=model))
    return '\n'.join(entries)


def sync(data_folder):
    if data_folder.build_to_folder:
        return

    source = Path(__file__).resolve().parents[2] / 'assets' / 'asteroid_debris'
    for number in NUMBERS:
        for extension in ('3db', 'sur'):
            name = f'dyn_debris_d{number}.{extension}'
            data_folder.sync_data_file('SOLAR/ASTEROIDS_MOD/DEBRIS/' + name, (source / name).read_bytes())

    data_folder.sync_data_file('SOLAR/debris_dynamics.ini', get_archetypes(CLIENT))
    data_folder.sync_data_file('SOLAR/debris_solars.ini', get_archetypes(SERVER))
