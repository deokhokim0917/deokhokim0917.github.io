"""Home: an acorn-pod hab in the planet's Seedpod style."""
import sys, math; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from kit import *

reset()
P = seed_palette(cap=(.58, .24, .15))
P['CAP2'] = mat('Cap2', (.48, .19, .12), .3)
FLW = [mat('FlowerA', (.95, .55, .62), .5), mat('FlowerB', (.98, .82, .35), .5), mat('FlowerC', (.62, .58, .95), .5)]

# plinth and printed body
printed_shell('plinth', [(0, 0), (2.85, 0), (2.9, .1), (2.85, .3), (0, .3)], P['SHELL2'], ridge=.01, period=.1)
printed_shell('body', [(2.35, .3), (2.5, .6), (2.6, 1.1), (2.55, 1.7), (2.35, 2.15), (2.05, 2.45), (1.2, 2.6), (0, 2.62)], P['SHELL'])
torus(2.33, .07, (0, 0, 2.2), P['COPPER'], seg=96)
# acorn cap with petal rim, and a sprout chimney on top
petal_cap((0, 0, 2.15), 2.55, 1.3, P['CAP'], petals=14, droop=.22, thick=.08)
# acorn-cap scales: rows of overlapping glazed tiles that sit on (and follow) the cap surface
import bmesh as _bm
for row, v in enumerate((.18, .34, .5, .66, .8)):
    n = int(34 * math.cos(v * math.pi / 2)) + 6
    for k in range(n):
        a = (k + .5 * (row % 2)) / n * 2 * math.pi
        rr = 2.55 * math.cos(v * math.pi / 2); z = 2.15 + 1.3 * math.sin(v * math.pi / 2)
        nrm = Vector((math.cos(v * math.pi / 2) / 2.55 * math.cos(a), math.cos(v * math.pi / 2) / 2.55 * math.sin(a), math.sin(v * math.pi / 2) / 1.3)).normalized()
        p = Vector((rr * math.cos(a), rr * math.sin(a), z)) + nrm * .04
        bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=7, radius=1, location=p)
        o_ = bpy.context.object; o_.scale = (.2 - .02 * row, .14, .045)
        o_.rotation_mode = 'QUATERNION'; o_.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(nrm) @ Vector((0, 0, 1)).rotation_difference(Vector((0, 0, 1)))
        o_.rotation_quaternion = nrm.to_track_quat('Z', 'X')
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True); add(o_, P['CAP2']); finish(o_, bevel=0)
tube([(.35, .2, 3.35), (.4, .25, 3.75), (.55, .3, 4.05)], .13, P['SHELL2'])
cyl(.17, .12, (.55, .3, 4.1), P['COPPER'], verts=24, bevel=.02)
sphere(.09, (.55, .3, 4.2), P['AMBER'])
for s_ in (-1, 1):                                      # two sprout leaves
    tube([(.55, .3, 4.15), (.55 + .25 * s_, .3, 4.45), (.55 + .5 * s_, .3, 4.5)], .05, P['MOSS2'])

# front: arched door, plaque, wall lanterns
arched_door((0, -2.52, .3), 1.05, 1.95, P)
box((1.2, .5, .15), (0, -2.55, .075), P['SHELL2'], bevel=.03)   # door step
plaque('HOME', (0, -2.6, 2.48), P, w=1.0, size=.2)
for sx in (-.95, .95):
    box((.12, .1, .2), (sx, -2.56, 1.55), P['COPPER'], bevel=.02)
    sphere(.1, (sx, -2.66, 1.55), P['LAMP'], seg=16)
# portholes around the body
for a in [math.radians(d) for d in (-40, 20, 65, 115, 160, 220)]:
    porthole((0, 0, 1.35), a, .3, P, 2.58)

# porch deck with steps, bench, planters, mailbox and a string of lanterns
for i in range(9):
    x = -1.6 + i * .4
    box((.38, 1.25, .08), (x, -3.05, .15), P['PLANK'] if i % 2 else P['PLANK2'], bevel=.015)
box((3.4, .1, .14), (0, -3.68, .07), P['PLANK2'], bevel=.02)
box((1.2, .3, .08), (0, -3.9, .04), P['PLANK'], bevel=.02)
# porch bench (the seat the game registers)
box((1.0, .4, .07), (1.05, -3.2, .6), P['PLANK'], bevel=.02)
box((1.0, .07, .4), (1.05, -3.0, .84), P['PLANK'], rot=(math.radians(-12), 0, 0), bevel=.02)
for x in (.62, 1.48):
    box((.07, .36, .42), (x, -3.2, .38), P['COPPER'], bevel=.015)
# planters with flowers
for (x, y) in ((-1.35, -2.75), (1.75, -2.6)):
    cyl(.32, .4, (x, y, .35), P['SHELL2'], verts=28, r2=.38, bevel=.04)
    cyl(.33, .03, (x, y, .55), P['SOIL'], verts=28, bevel=0)
    for k in range(7):
        a = k * 2.4; r = .08 + .12 * (k % 3) / 2
        sphere(.09, (x + r * math.cos(a), y + r * math.sin(a), .67 + .06 * (k % 2)), P['LEAF'], seg=10)
        sphere(.055, (x + r * math.cos(a), y + r * math.sin(a), .78 + .06 * (k % 2)), FLW[k % 3], seg=10)
# mailbox
cyl(.04, 1.0, (-1.95, -3.75, .5), P['COPPER'], verts=12, bevel=0)
box((.42, .26, .26), (-1.95, -3.75, 1.12), P['CAP'], bevel=.08, seg=4)
box((.04, .03, .18), (-1.72, -3.75, 1.22), P['STRIPE'], bevel=.005)
# lantern posts with a sagging string of lights between them
for x in (-1.65, 1.65):
    cyl(.05, 1.7, (x, -3.62, .85), P['PLANK2'], verts=12, bevel=0)
pts = [(-1.65 + 3.3 * t, -3.62, 1.68 - .28 * math.sin(t * math.pi)) for t in [i / 12 for i in range(13)]]
tube(pts, .01, P['DARK'])
for i in range(1, 12):
    sphere(.032, (pts[i][0], pts[i][1], pts[i][2] - .05), P['LAMP'], seg=10)

# greenhouse bubble on the +X side, with leaf-vein ribs and plants inside
gx = 2.75
printed_shell('gh_base', [(0, 0), (1.2, 0), (1.22, .25), (0, .25)], P['SHELL2'], ridge=.008)
bpy.context.object.location = (gx, .6, 0)
sphere(1.12, (gx, .6, .25), P['CLEAR'], seg=40, scale=(1, 1, .95))
for k in range(5):
    a = k / 5 * math.pi * 2
    tube([(gx + 1.13 * math.cos(a) * math.cos(v), .6 + 1.13 * math.sin(a) * math.cos(v), .25 + 1.07 * math.sin(v)) for v in [j / 8 * math.pi / 2 for j in range(9)]], .012, P['COPPER'])
for k in range(6):
    a = k * 1.1; r = .2 + .45 * (k % 3) / 2
    sphere(.22 - .03 * (k % 2), (gx + r * math.cos(a), .6 + r * math.sin(a), .45 + .08 * (k % 2)), P['LEAF'] if k % 2 else P['MOSS2'], seg=14)
tube([(gx, .6, .25), (gx - .05, .65, .85), (gx + .1, .55, 1.05)], .04, P['PLANK2'])
sphere(.3, (gx + .1, .55, 1.12), P['LEAF'], seg=16, scale=(1, 1, .8))

# signature leaf solar panel at the back, lantern by the path, moss at the base
leaf_solar((-1.9, 2.0, 0), P, h=1.9, yaw=math.radians(120), tilt=30)
lantern((1.2, -4.4, 0), P, h=1.4)
moss_ring(2.85, 46, P, z=.0, spread=.3)
stepping_stones(-4.6, -6.2, P, n=4)

export(sys.argv[-1] if sys.argv[-1].endswith('.glb') else 'home.glb')
