"""Advising Office: a sprout tower of printed segments with copper nodes, a leaf balcony,
a clock (hands are animated in the game), a notice board for the 9-person peer-advisor team, and a bench."""
import sys, math; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from kit import *

reset()
P = seed_palette(cap=(.62, .52, .86))
CARD = [mat('CardA', (.98, .86, .5), .8), mat('CardB', (.6, .85, .95), .8), mat('CardC', (.98, .62, .6), .8), mat('CardD', (.75, .95, .7), .8)]
FACE = mat('ClockFace', (.97, .94, .86), .5)

# three printed segments narrowing upward, like bamboo/sprout nodes, with copper node rings
segs = [(0, 1.95, 2.0, 1.85), (1.95, 3.55, 1.65, 1.55), (3.55, 4.75, 1.32, 1.2)]
printed_shell('plinth', [(0, 0), (2.3, 0), (2.35, .1), (2.3, .25), (0, .25)], P['SHELL2'], ridge=.01, period=.1)
for i, (z0, z1, r0, r1) in enumerate(segs):
    zz0 = z0 + (.25 if i == 0 else 0)
    printed_shell(f'seg{i}', [(r0, zz0), (r0 + .06, zz0 + .2), ((r0 + r1) / 2 + .08, (zz0 + z1) / 2), (r1 + .05, z1 - .15), (r1, z1), (0, z1 + .01)], P['SHELL'])
    torus(r1 + .02, .07, (0, 0, z1), P['COPPER'], seg=80)
# lilac cap with a sprout tip
petal_cap((0, 0, 4.7), 1.45, .95, P['CAP'], petals=9, droop=.18, thick=.07)
tube([(0, 0, 5.5), (.05, 0, 5.95), (.15, 0, 6.2)], .07, P['MOSS2'])
for sx in (-1, 1): tube([(.15, 0, 6.15), (.15 + .3 * sx, .05, 6.4), (.15 + .55 * sx, 0, 6.42)], .05, P['MOSS2'])
# clock on the top segment's front (hands are added in the game so they can tell the real time)
cc = Vector((0, -1.33, 4.12))
cyl(.48, .08, cc, P['COPPER'], rot=(math.pi / 2, 0, 0), verts=48, bevel=.02)
cyl(.42, .06, cc + Vector((0, -.04, 0)), FACE, rot=(math.pi / 2, 0, 0), verts=48, bevel=.01)
for k in range(12):
    a = k / 12 * 2 * math.pi
    box((.025, .02, .08 if k % 3 else .13), cc + Vector((.34 * math.sin(a), -.08, .34 * math.cos(a))), P['DARK'], rot=(0, a, 0), bevel=0)
cyl(.03, .04, cc + Vector((0, -.09, 0)), P['BRASS'], rot=(math.pi / 2, 0, 0), verts=12, bevel=0)
# leaf balcony at the second segment, with a copper railing and two potted plants
bc = Vector((-.2, -1.75, 1.97))
sphere(1.0, bc, P['MOSS2'], seg=32, scale=(1.15, .62, .07))
tube([(bc.x - 1.1, bc.y + .1, bc.z), (bc.x, bc.y - .2, bc.z + .02), (bc.x + 1.1, bc.y + .1, bc.z)], .02, P['COPPER'])
pts = [(bc.x + 1.05 * math.cos(a), bc.y + .55 * math.sin(a), bc.z + .55) for a in [math.pi + i / 14 * math.pi for i in range(15)]]
tube(pts, .025, P['COPPER'])
for (x, y, z) in pts[::3]: cyl(.015, .55, (x, y, z - .28), P['COPPER'], verts=8, bevel=0)
for x in (-.75, .55):
    cyl(.14, .22, (bc.x + x, bc.y - .1, bc.z + .14), P['CAP'], verts=20, r2=.17, bevel=.02); sphere(.17, (bc.x + x, bc.y - .1, bc.z + .35), P['LEAF'], seg=14)
box((.9, .1, 1.3), (0, -1.6, 2.65), P['COPPER'], bevel=.04)                 # balcony door
box((.78, .08, 1.18), (0, -1.64, 2.65), P['AMBER'], bevel=.03)
# windows in bands
for i, (z, r) in enumerate(((1.1, 2.0), (2.7, 1.66), (4.05, 1.32))):
    for k in range(5 if i < 2 else 3):
        a = math.radians(-20 + k * (300 / (5 if i < 2 else 3)))
        if i == 2 and abs(math.atan2(math.sin(a + math.pi / 2), math.cos(a + math.pi / 2))) < .6: continue
        if i == 1 and abs(math.atan2(math.sin(a + math.pi / 2), math.cos(a + math.pi / 2))) < .5: continue
        porthole((0, 0, z), a, .26 if i < 2 else .22, P, r + .06)
# entrance: arched door, step, plaque, and a canopy leaf over the door
arched_door((0, -2.02, .25), 1.0, 1.7, P)
box((1.25, .55, .13), (0, -2.15, .065), P['SHELL2'], bevel=.03)
plaque('ADVISING', (bc.x, bc.y - .62, bc.z + .42), P, w=1.3, size=.16)
# notice board for the advising team: cork board with pinned cards
box((1.1, .08, .8), (1.45, -1.85, 1.25), P['PLANK'], rot=(0, 0, math.radians(30)), bevel=.03)
box((.98, .06, .68), (1.43, -1.89, 1.25), mat('Cork', (.72, .55, .36), .95), rot=(0, 0, math.radians(30)), bevel=.01)
for k in range(9):                                   # nine cards, one per advisor
    x = -.32 + (k % 3) * .32; z = 1.45 - (k // 3) * .2
    o = box((.2, .015, .14), (1.43 + x * math.cos(math.radians(30)), -1.92 + x * math.sin(math.radians(30)), z), CARD[k % 4], rot=(0, math.radians((k * 7) % 11 - 5), math.radians(30)), bevel=0)
    sphere(.015, (1.43 + x * math.cos(math.radians(30)), -1.94 + x * math.sin(math.radians(30)), z + .05), mat('Pin', (.85, .2, .2), .4), seg=8)
# bench (registered as a seat in the game) and planters
box((1.2, .42, .07), (-1.6, -2.75, .48), P['PLANK'], rot=(0, 0, math.radians(-25)), bevel=.02)
box((1.2, .07, .36), (-1.52, -2.57, .72), P['PLANK'], rot=(math.radians(-12), 0, math.radians(-25)), bevel=.02)
for dx in (-.5, .5): box((.07, .38, .46), (-1.6 + dx * math.cos(math.radians(-25)), -2.75 + dx * math.sin(math.radians(-25)), .23), P['COPPER'], rot=(0, 0, math.radians(-25)), bevel=.015)
for (x, y) in ((-.95, -2.45), (.95, -2.45)):
    cyl(.24, .45, (x, y, .22), P['SHELL2'], verts=24, r2=.3, bevel=.03); sphere(.28, (x, y, .6), P['LEAF'], seg=16, scale=(1, 1, .85))
leaf_solar((1.7, 1.2, 0), P, h=2.3, yaw=math.radians(50), tilt=30)
lantern((1.1, -2.9, 0), P, h=1.45)
moss_ring(2.3, 34, P, spread=.3, seed=17)
stepping_stones(-2.6, -4.0, P, n=3)

export(sys.argv[-1] if sys.argv[-1].endswith('.glb') else 'office_seed.glb')
