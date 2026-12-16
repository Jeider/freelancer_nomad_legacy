from templates.simple_template import SimpleTemplate


class Tau4WhiteNebulaTemplate(SimpleTemplate):
	TEMPLATE = '''
[TexturePanels]
file = solar\\nebula\\generic_shapes.ini

[Volumetric]
style = tau4
cloud_colour_a = 122, 103, 98
cloud_colour_b = 95, 73, 67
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
color = 61, 45, 33

[properties]
flag = nebula

[Exclusion Zones]
{exclusions}

[Exterior]
shape = generic_exterior1
shape = generic_exterior2
shape = generic_exterior3
shape = generic_exterior4
shape_weights = 1, 1, 1, 1  
fill_shape = nebula_circle2
plane_slices = 3
bit_radius = 6000
bit_radius_random_variation = 0.200000
min_bits = 7
max_bits = 14
move_bit_percent = 0.30000
equator_bias = 0.500000
color = 95, 73, 67

[NebulaLight]
ambient = 33, 23, 17
sun_burnthrough_intensity = 0.5
sun_burnthrough_scaler = 1.5

[Clouds]
max_distance = 1500
puff_count = 250
puff_radius = 100
puff_colora = 122, 103, 98
puff_colorb = 95, 73, 67
puff_max_alpha = 0.5
puff_shape = generic_cloud1
puff_shape = generic_cloud2
puff_shape = generic_cloud3
puff_shape = generic_cloud4
puff_weights = 1, 1, 1, 1
puff_drift = 1.000000
near_fade_distance = 125, 200

[BackgroundLightning]
duration = 0.750000
gap = 10.000000
color = 55, 50, 60



'''