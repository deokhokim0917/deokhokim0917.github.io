"""Circuits Classroom: a flower bud whose petals have opened into a glass lecture dome.
Inside: a glowing circuit board on the wall and benches with scopes and power supplies (TA for 50+ students)."""
import sys, math; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
from kit import *

reset()
P = seed_palette(cap=(.92, .74, .3))
LINE = mat('CircuitLine', (.3, .9, 1.), .3, emit=(.35, .9, 1.), estr=3.5)
BOARD = mat('Board', (.05, .12, .14), .6)
SCR = mat('Scope', (.04, .1, .06), .2, emit=(.3, 1., .45), estr=2.)
PSU = mat('PSU', (.85, .82, .72), .5)

R0 = 2.55
printed_shell('plinth', [(0, 0), (R0 + .25, 0), (R0 + .3, .1), (R0 + .25, .26), (0, .26)], P['SHELL2'], ridge=.01, period=.1)
printed_shell('wall', [(R0, .26), (R0 + .05, .55), (R0, .9), (0, .92)], P['SHELL'])
# glass dome inside the petals
sphere(R0 - .1, (0, 0, .9), P['CLEAR'], seg=56, scale=(1, 1, .85))
# petals: tall glazed petals around the dome that open outward at their tips
for k in range(12):
    a = k / 12 * 2 * math.pi + math.pi / 12
    if abs(math.atan2(math.sin(a + math.pi / 2), math.cos(a + math.pi / 2))) < .45: continue   # leave the entrance open
    me = bpy.data.meshes.new('petal'); bm = bmesh.new(); rows = 14; cols = 7; grid = []
    for j in range(rows + 1):
        t = j / rows; w = .72 * math.sin(min(1, t * 1.1) * math.pi) ** .55 * (1 - .2 * t) + .02
        z = .85 + t * 2.45; rr = R0 + .05 - .55 * math.sin(t * math.pi * .55) + .5 * t ** 3
        row = []
        for i in range(cols + 1):
            u = (i / cols - .5) * 2
            ang = a + u * w / rr
            cup = .08 * (1 - u * u)
            row.append(bm.verts.new(((rr + cup) * math.cos(ang), (rr + cup) * math.sin(ang), z)))
        grid.append(row)
    for g0, g1 in zip(grid, grid[1:]):
        for i in range(cols): bm.faces.new((g0[i], g0[i + 1], g1[i + 1], g1[i]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('petal', me); S().collection.objects.link(o); add(o, P['CAP'])
    sol = o.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = .06; finish(o, bevel=0, sub=1)
    # copper midrib up each petal
    tube([((R0 + .1 - .55 * math.sin(t * math.pi * .55) + .5 * t ** 3) * math.cos(a), (R0 + .1 - .55 * math.sin(t * math.pi * .55) + .5 * t ** 3) * math.sin(a), .9 + t * 2.4) for t in [j / 10 for j in range(11)]], .02, P['COPPER'])
# bud tip: a little copper finial with a lamp
cyl(.18, .2, (0, 0, .9 + (R0 - .1) * .85 + .05), P['COPPER'], verts=24, r2=.06, bevel=.02)
sphere(.08, (0, 0, .9 + (R0 - .1) * .85 + .22), P['LAMP'])

# inside: the glowing circuit board on the back wall, benches with scopes and PSUs, rows of stools
box((2.4, .08, 1.2), (0, 1.75, 1.55), BOARD, bevel=.03); box((2.5, .06, 1.3), (0, 1.79, 1.55), P['COPPER'], bevel=.02)
segs = [((-1.0, 1.0), (-.4, 1.0)), ((-.4, 1.0), (-.4, 1.4)), ((-.4, 1.4), (.3, 1.4)), ((.3, 1.4), (.3, 1.9)), ((.3, 1.9), (1.0, 1.9)),
        ((-1.0, 1.9), (-.2, 1.9)), ((-.2, 1.9), (-.2, 1.65)), ((.3, 1.65), (.8, 1.65)), ((.8, 1.65), (.8, 1.2)), ((.8, 1.2), (1.05, 1.2))]
for (x0, z0), (x1, z1) in segs:
    box((abs(x1 - x0) + .03, .02, abs(z1 - z0) + .03), ((x0 + x1) / 2, 1.7, (z0 + z1) / 2), LINE, bevel=0)
for (x, z) in ((-.4, 1.2), (.3, 1.65), (.8, 1.42)):                   # components on the lines
    box((.16, .03, .08), (x, 1.69, z), P['STRIPE'], bevel=.01)
for row, y in enumerate((.6, -.25)):
    box((3.0, .5, .06), (0, y, .95), P['PLANK'], bevel=.02)
    for x in (-1.4, 1.4): box((.06, .45, .7), (x, y, .6), P['TRIM'], bevel=.01)
    for k in range(3):
        x = -1.0 + k * 1.0
        box((.3, .24, .2), (x - .12, y + .05, 1.08), P['HULL2'], bevel=.03); box((.18, .02, .12), (x - .14, y - .08, 1.1), SCR, bevel=.005)
        box((.2, .2, .14), (x + .18, y + .05, 1.05), PSU, bevel=.02); cyl(.025, .02, (x + .14, y - .06, 1.05), mat('Red', (.8, .15, .1), .4), verts=12, rot=(math.pi / 2, 0, 0), bevel=0)
    for k in range(5): cyl(.13, .05, (-1.2 + k * .6, y - .55, .5), P['CAP'], verts=20, bevel=.015); cyl(.03, .45, (-1.2 + k * .6, y - .55, .25), P['TRIM'], verts=10, bevel=0)

# entrance: a short printed tunnel through the petals with an arched door
tz = .26
vz = -R0 - .15
printed_shell('vestibule', [(.95, 0), (1.0, .3), (1.0, 2.05), (.9, 2.2), (0, 2.22)], P['SHELL'])
bpy.context.object.location = (0, vz, tz)
petal_cap((0, vz, tz + 2.05), 1.12, .55, P['CAP'], petals=7, droop=.14, thick=.05)
torus(.97, .05, (0, vz, tz + 2.05), P['COPPER'], seg=64)
arched_door((0, vz - .95, tz), 1.0, 1.75, P)
box((1.3, .5, .12), (0, vz - 1.1, .06), P['SHELL2'], bevel=.03)
plaque('CIRCUITS 101', (0, vz - 1.0, tz + 1.98), P, w=1.6, size=.14)
# A-frame chalk sign out front with a sine wave and Ohm's law
for sx in (-1, 1):
    box((.7, .05, .95), (-1.75, -3.45 + sx * .14, .5), P['PLANK'], rot=(sx * math.radians(14), 0, 0), bevel=.02)
box((.58, .02, .7), (-1.75, -3.6, .55), BOARD, rot=(math.radians(-14), 0, 0), bevel=.01)
tube([(-1.75 + .5 * (i / 16 - .5), -3.62 - .04 * i / 16 * 0, .7 + .08 * math.sin(i / 16 * 4 * math.pi)) for i in range(17)], .008, mat('Chalk', (.95, .95, .9), .9))
text('V=IR', (-1.75, -3.64, .42), .1, mat('Chalk', (.95, .95, .9), .9), rot=(math.pi / 2 + math.radians(-14), 0, 0), depth=.005)
# outdoor bench (registered as a seat), leaf solar, lanterns, moss
box((1.2, .42, .07), (1.75, -3.1, .48), P['PLANK'], bevel=.02); box((1.2, .07, .36), (1.75, -2.9, .72), P['PLANK'], rot=(math.radians(-12), 0, 0), bevel=.02)
for x in (1.25, 2.25): box((.07, .38, .46), (x, -3.1, .23), P['COPPER'], bevel=.015)
leaf_solar((2.6, 1.4, 0), P, h=2.2, yaw=math.radians(40), tilt=32)
lantern((-1.1, -3.9, 0), P, h=1.35); lantern((1.0, -3.95, 0), P, h=1.35)
moss_ring(R0 + .3, 40, P, spread=.3, seed=13)
stepping_stones(-3.6, -5.0, P, n=3)

export(sys.argv[-1] if sys.argv[-1].endswith('.glb') else 'classroom_seed.glb')
