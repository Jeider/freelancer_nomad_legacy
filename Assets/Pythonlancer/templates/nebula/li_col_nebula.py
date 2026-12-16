from templates.simple_template import SimpleTemplate


class ColumbiaMainNebulaTemplate(SimpleTemplate):
	TEMPLATE = '''
[TexturePanels]
file = solar\\nebula\\crow_shapes.ini

[Volumetric]
style = generic
cloud_colour_a = 220, 90, 180
cloud_colour_b = 255, 120, 200
brightness = 1.0
contrast = 1.0
saturation = 1.0
density_scale = 1.0
cloud_scale = 1.0
detail_scale = 1.0
vein_intensity = 1.0
exclusion_density = 0.25
object_fog_scale = 1.0

[Fog]
fog_enabled = 1
near = 200
distance = 3000
color = 110, 50, 90

[properties]
flag = nebula

[Exclusion Zones]
{exclusions}

[Exterior]
shape = crow_exterior1
shape = crow_exterior2
shape = crow_exterior3
shape = crow_exterior4
shape_weights = 1, 1, 1, 1
fill_shape = crow_circle
plane_slices = 3
bit_radius = 8000
bit_radius_random_variation = 0.400000
min_bits = 7
max_bits = 12
move_bit_percent = 0.0
equator_bias = 0.4
color = 220, 90, 180

[NebulaLight]
ambient = 60, 25, 45
sun_burnthrough_intensity = 0.5
sun_burnthrough_scaler = 1.5

[Clouds]
max_distance = 1500
puff_count = 250
puff_radius = 100
puff_colora = 220, 90, 180
puff_colorb = 255, 120, 200
puff_max_alpha = 0.500000
puff_shape = crow_cloud1
puff_shape = crow_cloud2
puff_shape = crow_cloud3
puff_shape = crow_cloud4
puff_weights = 1, 1, 1, 1
puff_drift = 1.000000
puff_cloud_size = 1
near_fade_distance = 125, 200
lightning_intensity = 1.000000
lightning_color = 25, 75, 85
lightning_gap = 20.000000
lightning_duration = 0.500000

[BackgroundLightning]
duration = 0.750000
gap = 5.000000
color = 60, 100, 85
'''


class ColumbiaSmallNebulaTemplate(SimpleTemplate):
	TEMPLATE = '''
[TexturePanels]
file = solar\\nebula\\crow_shapes.ini

[Volumetric]
style = generic
cloud_colour_a = 220, 90, 180
cloud_colour_b = 255, 120, 200
brightness = 1.0
contrast = 1.0
saturation = 1.0
density_scale = 1.0
cloud_scale = 1.0
detail_scale = 1.0
vein_intensity = 1.0
exclusion_density = 0.25
object_fog_scale = 1.0

[Fog]
fog_enabled = 1
near = 200
distance = 3000
color = 110, 50, 90

[properties]
flag = nebula

[Exclusion Zones]
{exclusions}

[Exterior]
shape = crow_exterior1
shape = crow_exterior2
shape = crow_exterior3
shape = crow_exterior4
shape_weights = 1, 1, 1, 1
fill_shape = crow_circle
plane_slices = 3
bit_radius = 6000
bit_radius_random_variation = 0.400000
min_bits = 7
max_bits = 12
move_bit_percent = 0
equator_bias = 0.4
color = 220, 90, 180

[NebulaLight]
ambient = 50, 80, 100
sun_burnthrough_intensity = 0.5
sun_burnthrough_scaler = 1.5

[Clouds]
max_distance = 1500
puff_count = 250
puff_radius = 100
puff_colora = 220, 90, 180
puff_colorb = 255, 120, 200
puff_max_alpha = 0.500000
puff_shape = crow_cloud1
puff_shape = crow_cloud2
puff_shape = crow_cloud3
puff_shape = crow_cloud4
puff_weights = 1, 1, 1, 1
puff_drift = 1.000000
puff_cloud_size = 1
near_fade_distance = 125, 200
lightning_intensity = 1.000000
lightning_color = 25, 75, 85
lightning_gap = 20.000000
lightning_duration = 0.500000

[BackgroundLightning]
duration = 0.750000
gap = 5.000000
color = 60, 100, 85
'''