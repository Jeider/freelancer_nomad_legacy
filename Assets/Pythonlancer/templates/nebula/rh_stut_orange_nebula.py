from templates.simple_template import SimpleTemplate


class RhStutOrangeNebulaTemplate(SimpleTemplate):
    EXCLUSION_TINT_BY_SHELL = {'solar\\nebula_mod\\exclusion_walker_new.3db': '254, 255, 255'}

    TEMPLATE = '''
[TexturePanels]
file = solar\\nebula\\walker_shapes.ini

[Volumetric]
style = walker
cloud_colour_a = 211, 135, 164
cloud_colour_b = 50, 32, 44
brightness = 1.0
contrast = 1.0
saturation = 0.55
density_scale = 1.0
cloud_scale = 1.0
detail_scale = 1.0
vein_intensity = 1.0
exclusion_density = 0.25
object_fog_scale = 1.0

[Fog]
fog_enabled = 1
near = 200
distance = 4000
color = 130, 85, 50

[properties]
flag = nebula

[Exclusion Zones]
{exclusions}

[Exterior]
shape = walker_exterior1
shape = walker_exterior2
shape = walker_exterior3
shape = walker_exterior4
shape_weights = 1, 1, 1, 1
fill_shape = walker_circle
plane_slices = 8
bit_radius = 6000
bit_radius_random_variation = 0.500000
min_bits = 10
max_bits = 15
move_bit_percent = 0.500000
equator_bias = 0.500000
color = 255, 255, 255


[NebulaLight]
ambient = 150, 100, 20
sun_burnthrough_intensity = 0.6
sun_burnthrough_scaler = 1.5

[Clouds]
max_distance = 1500
puff_count = 250
puff_radius = 150
puff_colora = 250, 180, 70
puff_colorb = 60, 43, 0
puff_max_alpha = 0.3
puff_shape = walker_cloud1
puff_shape = walker_cloud2
puff_shape = walker_cloud3
puff_shape = walker_cloud4
puff_weights = 1, 1, 1, 1
puff_drift = 3.000000
near_fade_distance = 100, 200

[BackgroundLightning]
duration = 0.550000
gap = 4.000000
color = 0, 0, 0

'''
