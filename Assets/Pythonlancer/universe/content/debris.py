from pathlib import Path


# Starting column for each system. Each field takes one model from each row.
SYSTEMS = {
    'rh_biz': 2, 'rh_stut': 7, 'rh_ber': 5,
    'li_mnh': 6, 'li_for': 0, 'li_col': 8,
    'br_wrw': 1, 'br_cam': 10, 'br_avl': 11,
    'ku_ksu': 4, 'ku_hns': 3, 'ku_hkd': 9,
}

SHAFTS = (97, 98, 99, 100, 101, 102, 121, 122, 123, 124, 125, 126)
WALLS = (103, 104, 105, 106, 107, 108, 127, 128, 129, 130, 131, 132)
FRAMES = (109, 110, 111, 112, 113, 114, 133, 134, 135, 136, 137, 138)
DECKS = (115, 116, 117, 118, 119, 120, 139, 140, 141, 142, 143, 144)
MODELS = tuple(f'din_debris_d{number}' for number in range(97, 145))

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
LODranges = 0, 180, 6000
MinSpecLOD = 0
distance_render = 6000
"""


def get_field_content(system, index):
    start = SYSTEMS[system]
    zone = index - 1
    # Different strides give 52 distinct groups, each model appears 4 or 5 times.
    return '\n'.join([
        DYNAMIC.format(number=SHAFTS[(start + 2 * zone) % 12], count=20),
        DYNAMIC.format(number=WALLS[(start + 7 * zone) % 12], count=20),
        DYNAMIC.format(number=FRAMES[(start + 10 * zone) % 12], count=20),
        DYNAMIC.format(number=DECKS[(start + 11 * zone) % 12], count=8),
    ])


def get_archetypes(template):
    entries = []
    for number in range(97, 145):
        model = MODEL.format(number=number)
        entries.append(template.format(number=number, model=model))
    return '\n'.join(entries)


def sync(data_folder):
    if data_folder.build_to_folder:
        return

    source = Path(__file__).resolve().parents[2] / 'assets' / 'asteroid_debris'
    for number in range(97, 145):
        for extension in ('3db', 'sur'):
            name = f'dyn_debris_d{number}.{extension}'
            data_folder.sync_data_file('SOLAR/ASTEROIDS_MOD/DEBRIS/' + name, (source / name).read_bytes())

    data_folder.sync_data_file('SOLAR/debris_dynamics.ini', get_archetypes(CLIENT))
    data_folder.sync_data_file('SOLAR/debris_solars.ini', get_archetypes(SERVER))
