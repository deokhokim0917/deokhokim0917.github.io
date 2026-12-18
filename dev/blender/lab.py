"""Research Lab: a bulb-shaped seedpod with a glass observation crown and, on a flower stem,
the tetrahedral 4-mic sphere enclosure from Deokho's MEMS microphone research."""
import sys, math; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from kit import *

reset()
P = seed_palette(cap=(.16, .52, .52))
TEALG = mat('TealGlow', (.2, .6, .6), .2, emit=(.35, 1., .95), estr=2.2)
PCB = mat('PCB', (.08, .34, .18), .4)
CHIP = mat('Chip', (.06, .06, .07), .35, .2)
GOLD = mat('Gold', (.9, .7, .3), .25, 1.)

# plinth, printed lower body (bulb base), collar cap and glass crown
printed_shell('plinth', [(0, 0), (2.45, 0), (2.5, .1), (2.45, .28), (0, .28)], P['SHELL2'], ridge=.01, period=.1)
printed_shell('body', [(1.95, .28), (2.15, .6), (2.25, 1.1), (2.15, 1.6), (1.85, 1.95), (1.55, 2.1), (0, 2.12)], P['SHELL'])
petal_cap((0, 0, 1.85), 2.2, .45, P['CAP'], petals=10, droop=.16, thick=.07, top_r=1.45)
torus(1.47, .06, (0, 0, 2.28), P['COPPER'], seg=80)
sphere(1.42, (0, 0, 2.25), P['CLEAR'], seg=48, scale=(1, 1, .82))
for k in range(6):                                             # copper meridians on the crown like leaf veins
    a = k / 6 * math.pi * 2
    tube([(1.43 * math.cos(a) * math.cos(v), 1.43 * math.sin(a) * math.cos(v), 2.25 + 1.17 * math.sin(v)) for v in [j / 10 * math.pi / 2 for j in range(11)]], .014, P['COPPER'])
# instruments inside the crown: a glowing core on a pedestal and a small telescope
cyl(.25, .5, (0, 0, 2.45), P['TRIM'], verts=24, bevel=.02)
sphere(.28, (0, 0, 2.85), TEALG, seg=28)
cyl(.14, 1.2, (.55, .25, 2.75), P['HULL'], verts=24, rot=(math.radians(55), 0, math.radians(30)), bevel=.02)
cyl(.17, .14, (.95, .55, 3.15), P['TRIM'], verts=24, rot=(math.radians(55), 0, math.radians(30)), bevel=.02)

# the flower-stem instrument: tetrahedral sphere enclosure with 4 MEMS mic ports, on a curved copper stem
stem = [(-1.0, .9, 2.0), (-1.15, 1.0, 3.0), (-.95, 1.05, 3.9), (-.7, 1.0, 4.35)]
tube(stem, .07, P['COPPER'])
for (t, s_) in ((.35, 1), (.6, -1)):                          # two leaves on the stem
    p0 = Vector(stem[1]).lerp(Vector(stem[2]), t)
    tube([tuple(p0), tuple(p0 + Vector((.3 * s_, .1, .25))), tuple(p0 + Vector((.55 * s_, .05, .2)))], .05, P['MOSS2'])
hc = Vector((-.7, 1.0, 4.62))
sphere(.36, hc, P['HULL'], seg=40)
torus(.37, .018, hc, P['TRIM'], rot=(math.pi / 2, 0, 0), seg=48)
torus(.37, .018, hc, P['TRIM'], rot=(0, math.pi / 2, 0), seg=48)
for v in [Vector(x).normalized() for x in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]:   # tetrahedral mic ports
    p = hc + v * .36
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=.08, depth=.06, location=p)
    o = bpy.context.object; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = v.to_track_quat('Z', 'X'); add(o, P['COPPER']); finish(o, bevel=.01)
    sphere(.045, hc + v * .39, P['DARK'], seg=12)
sphere(.05, hc + Vector((0, 0, .42)), TEALG, seg=12)

# front: arched door, plaque, steps; STM32 board in a lit window; portholes
arched_door((0, -2.18, .28), 1.0, 1.75, P)
box((1.2, .55, .14), (0, -2.3, .07), P['SHELL2'], bevel=.03)
plaque('RESEARCH LAB', (0, -2.06, 2.0), P, w=1.6, size=.15)
for a in [math.radians(d) for d in (-35, 25, 75, 125, 175, 215)]:
    porthole((0, 0, 1.15), a, .28, P, 2.24)
# big side window showing a dev board on a bench (the STM32 bring-up)
wa = math.radians(-145); n = Vector((math.cos(wa), math.sin(wa), 0)); wc = n * 2.2 + Vector((0, 0, 1.15))
box((.14, 1.0, .65), wc, P['COPPER'], rot=(0, 0, wa), bevel=.04)
box((.12, .88, .53), wc + n * .02, P['AMBER'], rot=(0, 0, wa), bevel=.03)
box((.5, .7, .06), wc + n * .2 + Vector((0, 0, -.3)), P['PLANK'], rot=(0, 0, wa), bevel=.015)
box((.36, .5, .03), wc + n * .2 + Vector((0, 0, -.25)), PCB, rot=(0, 0, wa), bevel=.005)
box((.1, .1, .025), wc + n * .2 + Vector((0, 0, -.225)), CHIP, rot=(0, 0, wa), bevel=.003)
for i in range(6):
    box((.012, .2, .012), wc + n * .2 + Vector((0, 0, -.235)) + Vector((-math.sin(wa), math.cos(wa), 0)) * (.18 - i * .07), GOLD, rot=(0, 0, wa), bevel=0)

# leaf solar panels, lanterns, a sound-wave sculpture of rings by the path, moss
leaf_solar((1.9, 1.5, 0), P, h=1.8, yaw=math.radians(60), tilt=28)
leaf_solar((2.15, -.4, 0), P, h=1.4, yaw=math.radians(-10), tilt=34, size=.8)
lantern((-1.5, -2.9, 0), P, h=1.4)
for i, r in enumerate((.18, .32, .46)):
    torus(r, .025, (1.45, -2.75, .75), P['COPPER'] if i % 2 else P['CAP'], rot=(math.pi / 2, 0, math.radians(20)), seg=40)
cyl(.04, .55, (1.45, -2.75, .28), P['COPPER'], verts=12, bevel=0)
cyl(.2, .06, (1.45, -2.75, .03), P['SHELL2'], verts=20, bevel=.02)
moss_ring(2.45, 40, P, spread=.28, seed=7)
stepping_stones(-2.7, -4.2, P, n=3)

export(sys.argv[-1] if sys.argv[-1].endswith('.glb') else 'lab_seed.glb')
