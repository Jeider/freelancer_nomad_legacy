from templates.simple_template import SimpleTemplate


class MunchenLargeBlueNebulaTemplate(SimpleTemplate):
    TEMPLATE = '''
[TexturePanels]
file = solar\\nebula\\generic_shapes.ini

[properties]
flag = nebula

[Volumetric]
style = badlands
cloud_colour_a = 33.15, 30.6, 61.2
cloud_colour_b = 102, 91.8, 140.25
brightness = 1.0
contrast = 1.0
saturation = 1.0
density_scale = 1.0
cloud_scale = 1.0
detail_scale = 1.0
exclusion_density = 0.25
object_fog_scale = 1.0

[Fog]
fog_enabled = 1
near = 200
distance = 3000
color = 10, 7, 30

[Exclusion Zones]
{exclusions}

[Exterior]
shape = generic_exterior1
shape = generic_exterior2
shape = generic_exterior3
shape = generic_exterior4
shape_weights = 1, 1, 1, 1
fill_shape = nebula_circle2
plane_slices = 5
bit_radius = 6000
bit_radius_random_variation = 0.200000
min_bits = 5
max_bits = 8
move_bit_percent = 0.500000
equator_bias = 0.500000
color = 40, 30, 90

[NebulaLight]
ambient = 15, 10, 45
sun_burnthrough_intensity = 0.5
sun_burnthrough_scaler = 1.5

[Clouds]
max_distance = 1500
puff_count = 250
puff_radius = 100
puff_colora = 45, 40, 160
puff_colorb = 55, 10, 20
puff_max_alpha = 0.500000
puff_shape = generic_cloud1
puff_shape = generic_cloud2
puff_shape = generic_cloud3
puff_shape = generic_cloud4
puff_weights = 1, 1, 1, 1
puff_drift = 1.000000
near_fade_distance = 125, 200
lightning_intensity = 1.000000
lightning_color = 65, 25, 85
lightning_gap = 5.000000
lightning_duration = 0.500000

[BackgroundLightning]
duration = 0.750000
gap = 3.000000
color = 35, 15, 65

[DynamicLightning]
gap = 1
duration = 0.400000
color = 180, 200, 220
ambient_intensity = 1
intensity_increase = 1

'''