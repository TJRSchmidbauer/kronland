"""Build and render the original K004 stone keep with Blender Cycles."""
import argparse
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("png", nargs="?", type=Path)
parser.add_argument("--blend", type=Path)
arguments = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
if arguments.png is None and arguments.blend is None:
    parser.error("specify a PNG render, a Blender project, or both")
bpy.ops.wm.read_factory_settings(use_empty=True)
rng = random.Random(1250)


def material(name, color, engraved=False):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    surface = nodes.get("Principled BSDF")
    surface.inputs["Base Color"].default_value = (*color, 1)
    surface.inputs["Roughness"].default_value = .92
    if engraved:
        links = mat.node_tree.links
        coordinates = nodes.new("ShaderNodeTexCoord")
        wave = nodes.new("ShaderNodeTexWave")
        wave.bands_direction = 'DIAGONAL'
        wave.inputs["Scale"].default_value = 5
        wave.inputs["Distortion"].default_value = 3
        links.new(coordinates.outputs["Object"], wave.inputs["Vector"])
        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = .12
        ramp.color_ramp.elements[0].color = (*(v * .56 for v in color), 1)
        ramp.color_ramp.elements[1].position = .42
        ramp.color_ramp.elements[1].color = (*color, 1)
        links.new(wave.outputs["Fac"], ramp.inputs["Fac"])
        links.new(ramp.outputs["Color"], surface.inputs["Base Color"])
    return mat


stone = [material("Limestone", (v, v * .76, v * .50), True) for v in (.54, .62, .68)]
mortar = material("Dark mortar", (.23, .15, .09))
dark = material("Recesses", (.043, .027, .016))
roof = material("Burnt sienna tiles", (.39, .13, .065), True)
grass = material("Dry grass", (.30, .30, .14), True)
soil = material("Apron", (.26, .19, .092), True)
wine = material("Banner linen", (.38, .08, .045))


def mesh(name, vertices, faces, mat):
    data = bpy.data.meshes.new(name)
    data.from_pydata(vertices, [], faces)
    data.update()
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    data.materials.append(mat)
    return obj


def box(name, x, y, z, w, d, h, mat, bevel=0):
    a, b = x + w, y + d
    low = [(x, y, z), (a, y, z), (a, b, z), (x, b, z)]
    vertices = low + [(u, v, z + h) for u, v, _ in low]
    obj = mesh(name, vertices, [(3, 2, 1, 0), (0, 1, 5, 4), (1, 2, 6, 5),
                                 (2, 3, 7, 6), (0, 4, 7, 3), (4, 5, 6, 7)], mat)
    if bevel:
        edge = obj.modifiers.new("Cut edges", 'BEVEL')
        edge.width = bevel
        edge.segments = 1
    return obj


def masonry(x, y, w, d, height, crenels=True):
    box("Wall core", x, y, 0, w, d, height, mortar)
    courses = math.ceil(height / .55)
    for row in range(courses):
        rise = height / courses
        for across, length, fixed in ((True, w, y + d), (False, d, x + w)):
            offset = 0
            while offset < length - .04:
                span = min(length - offset, rng.uniform(.72, 1.28))
                block = max(.01, span - .045)
                z = row * rise + .025
                mat = rng.choices(stone, (2, 5, 3))[0]
                if across:
                    box("Ashlar", x + offset, fixed - .08, z, block, .15, rise - .045, mat, .026)
                else:
                    box("Ashlar", fixed - .08, y + offset, z, .15, block, rise - .045, mat, .026)
                offset += span
    box("Coping", x - .16, y - .16, height, w + .32, d + .32, .20, stone[2], .035)
    if crenels:
        for xx in (x, x + w - .36):
            for i in range(math.ceil(d / 1.15)):
                box("Merlon", xx, y + d * i / math.ceil(d / 1.15), height + .20,
                    .36, .51, .51, stone[1], .045)
        for yy in (y, y + d - .36):
            for i in range(1, math.ceil(w / 1.15) - 1):
                box("Merlon", x + w * i / math.ceil(w / 1.15), yy, height + .20,
                    .55, .36, .51, stone[1], .045)


def opening(x, y, z, width, height):
    radius = width / 2
    spring = z + height - radius
    arc = [(x + radius * math.cos(i * math.pi / 12), y, spring + radius * math.sin(i * math.pi / 12))
           for i in range(13)]
    coords = [(x - radius, y, z), (x + radius, y, z), *arc]
    mesh("Deep arched opening", coords, [tuple(range(len(coords)))], dark)
    for i in range(12):
        start = i * math.pi / 12 + .015
        end = (i + 1) * math.pi / 12 - .015
        coords = [(x + r * math.cos(a), y + .02, spring + r * math.sin(a))
                  for a, r in ((start, radius), (start, radius + .15), (end, radius + .15), (end, radius))]
        mesh("Voussoir", coords, [(0, 1, 2, 3)], stone[i % 3])


# The apron, curtain walls, tower, and roof have independent model-space geometry.
base = [(11.8 * math.cos(i * math.tau / 18) * rng.uniform(.86, 1.09),
         8.6 * math.sin(i * math.tau / 18) * rng.uniform(.86, 1.09), -.33) for i in range(18)]
skirt = [(x * .92, y * .92, -.59) for x, y, _ in base]
mesh("Earthen skirt", skirt + base, [(i, (i + 1) % 18, (i + 1) % 18 + 18, i + 18)
                                    for i in range(18)], soil)
mesh("Yellow-green grass apron", base, [tuple(range(18))], grass)
masonry(-8, -5, 16, .62, 2.1)
masonry(-8, -5, .62, 10, 2.1)
masonry(2.4, -4.1, 5.2, 4.7, 8.7)
for xx in (3.5, 6.4):
    for zz in (3.1, 5.7):
        opening(xx, .68, zz, .43, 1.3)

box("Hall", -5.7, -3.4, 0, 6.2, 4.7, 3.8, stone[1])
opening(-2.8, 1.31, .06, .95, 1.65)
mesh("Gabled tile roof", [(-6, -3.7, 3.7), (.8, -3.7, 3.7), (.8, 1.6, 3.7),
                         (-6, 1.6, 3.7), (-6, -1.05, 6), (.8, -1.05, 6)],
     [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], roof)
for i in range(1, 9):
    t = i / 9
    box("Tile course", -5.95, 1.6 - 2.65 * t, 3.7 + 2.3 * t, 6.7, .035, .035, mortar)
masonry(7.38, -5, .62, 10, 2.3)
masonry(-8, 4.4, 6.2, .62, 2.4)
masonry(1.7, 4.4, 6.3, .62, 2.4)
masonry(-1.85, 3.9, 3.55, 1.65, 3.4)
opening(-.075, 5.63, -.015, 1.65, 2.45)
for x, y, h in ((-8.6, 3.8, 4.7), (6.6, 3.8, 4.9), (-8.4, -5.6, 4)):
    masonry(x, y, 2.15, 2.15, h)
    opening(x + 1.07, y + 2.23, h * .49, .33, .85)

box("Flagstaff", 5.1, -1.55, 8.9, .075, .075, 3.0, mortar)
mesh("Swallowtail banner", [(5.17, -1.52, 11.8), (6.2, -1.39, 11.64),
                            (7.2, -1.59, 11.78), (6.83, -1.53, 11.26),
                            (7.2, -1.61, 10.83), (6.2, -1.42, 10.94),
                            (5.17, -1.52, 10.98)], [(0, 1, 5, 6), (1, 2, 3, 5), (3, 4, 5)], wine)

scene = bpy.context.scene
scene.world = bpy.data.worlds.new("Soft overcast")
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs[0].default_value = (.58, .54, .46, 1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value = .65
bpy.ops.object.light_add(type='SUN', location=(-10, 2, 20))
sun = bpy.context.object
sun.rotation_euler = (Vector((-1, 0.5, -2))).to_track_quat('-Z', 'Y').to_euler()
sun.data.energy = 2.15
sun.data.angle = .12
bpy.ops.object.camera_add(location=(25, 25, 19.56))
camera = bpy.context.object
camera.rotation_euler = (Vector((0, 0, 2)) - camera.location).to_track_quat('-Z', 'Y').to_euler()
camera.data.type = 'ORTHO'
camera.data.ortho_scale = 26
scene.camera = camera
scene.render.engine = 'CYCLES'
scene.cycles.samples = 20
scene.cycles.use_denoising = False
scene.render.resolution_x = 850
scene.render.resolution_y = 660
scene.render.resolution_percentage = 100
scene.render.threads_mode = 'FIXED'
scene.render.threads = 4
scene.render.film_transparent = True
scene.render.image_settings.color_mode = 'RGBA'
scene.view_settings.view_transform = 'AgX'
scene.render.filepath = "//keep-render.png"
if arguments.blend:
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(arguments.blend.resolve()), compress=True)
if arguments.png:
    scene.render.filepath = str(arguments.png.resolve())
    bpy.ops.render.render(write_still=True)
