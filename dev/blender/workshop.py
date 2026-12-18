"""Club Workshop: a pea-pod lying on its side, split open at the front into a roll-up shutter,
with build stations outside (Electronics Club: 30+ members, several builds at once)."""
import sys, math; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
from kit import *

reset()
P = seed_palette(cap=(.42, .58, .34))
PCB = mat('PCB', (.08, .34, .18), .4); SCR = mat('Scope', (.04, .1, .06), .2, emit=(.3, 1., .45), estr=2.)
RED = mat('ToolRed', (.75, .18, .14), .4); CANV = mat('Canvas', (.86, .82, .7), .9); CANV2 = mat('Canvas2', (.42, .58, .34), .9)
L, Rr = 4.6, 1.5          # pod length (X) and radius

def pod(name, r, length, m, ridge=.012, z0=0., squash=1.):
    """Printed pod: a capsule along X whose radius swells in the middle and pinches at the tips."""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); rows = 64; segs = 56; rings = []
    for j in range(rows + 1):
        t = j / rows; x = (t - .5) * length
        rr = r * (math.sin(t * math.pi) ** .55)
        rr += ridge * math.cos(x / .075 * 2 * math.pi) * (rr / r)
        rings.append([bm.verts.new((x, rr * math.cos(a), z0 + rr * math.sin(a) * squash)) for a in [i / segs * 2 * math.pi for i in range(segs)]])
    for a, b in zip(rings, rings[1:]):
        for i in range(segs): bm.faces.new((a[i], a[(i + 1) % segs], b[(i + 1) % segs], b[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); S().collection.objects.link(o); return finish(add(o, m), bevel=0)

# skids and cradle
for x in (-1.4, 1.4):
    box((.3, 2.4, .22), (x, 0, .11), P['TRIM'], bevel=.04)
    box((.18, 1.6, .7), (x, 0, .55), P['SHELL2'], bevel=.05)
# printed pod body (ridges run around it), then the sage pod husk wrapping the back and top
body = pod('body', Rr, L, P['SHELL'], z0=1.55)
husk = pod('husk', Rr + .09, L + .25, P['CAP'], ridge=0., z0=1.55)
bm = bmesh.new(); bm.from_mesh(husk.data)                       # cut the husk open at the front-bottom so it reads as a split pod
bmesh.ops.delete(bm, geom=[v for v in bm.verts if (v.co.y < -.35 and v.co.z < 2.35) or v.co.z < 1.0], context='VERTS'); bm.to_mesh(husk.data); bm.free()
s = husk.modifiers.new('sol', 'SOLIDIFY'); s.thickness = .07; s.offset = 1
# seam along the top of the husk, and pod tips in copper
tube([((t - .5) * (L + .1), 0, 1.55 + (Rr + .16) * (math.sin(t * math.pi) ** .55)) for t in [i / 24 for i in range(1, 24)]], .03, P['COPPER'])
for sx in (-1, 1):
    cyl(.16, .3, (sx * (L / 2 + .08), 0, 1.55), P['COPPER'], verts=24, rot=(0, math.pi / 2, 0), r2=.05, bevel=.02)

# roll-up shutter in the open front: copper frame, slats, half raised, hazard sill
fz = .62; fw = 2.1; fh = 1.55
box((fw + .3, .22, .16), (0, -1.38, fz + fh + .05), P['COPPER'], bevel=.04)
for sx in (-1, 1):
    box((.16, .22, fh + .2), (sx * (fw / 2 + .08), -1.38, fz + fh / 2), P['COPPER'], bevel=.04)
box((fw, .1, fh), (0, -1.2, fz + fh / 2), P['DARK'], bevel=.02)        # dark interior behind
for i in range(7):                                                      # slats (top part, raised)
    box((fw, .06, .1), (0, -1.36, fz + fh - .08 - i * .11), P['HULL2'] if i % 2 else P['HULL'], bevel=.02, seg=2)
for i in range(8):                                                      # hazard sill
    box((fw / 8 - .02, .3, .06), (-fw / 2 + (i + .5) * fw / 8, -1.4, fz - .03), P['STRIPE'] if i % 2 else P['DARK'], bevel=.01)
# warm interior glow seen through the opening: shelves with parts bins
box((fw - .2, .05, .9), (0, -.8, fz + .55), P['AMBER'], bevel=.01)
for i in range(3):
    box((fw - .3, .3, .04), (0, -.95, fz + .35 + i * .28), P['PLANK'], bevel=.01)
    for k in range(5): box((.22, .2, .14), (-.7 + k * .35, -1.0, fz + .45 + i * .28), [RED, P['ACC'], P['STRIPE'], CANV2, P['HULL2']][(k + i) % 5], bevel=.02)

# canvas awning over the build stations (striped), on copper poles
for x in (-2.2, 2.2):
    cyl(.045, 2.2, (x, -2.6, 1.1), P['COPPER'], verts=12, bevel=0)
for i in range(10):
    x = -2.2 + (i + .5) * .44
    box((.44, 1.5, .04), (x, -2.0, 2.15), CANV if i % 2 else CANV2, rot=(math.radians(-14), 0, 0), bevel=.01)
for i in range(10):
    x = -2.2 + (i + .5) * .44
    bpy.ops.mesh.primitive_circle_add(vertices=24, radius=.2, fill_type='NGON', location=(x, -2.73, 1.98), rotation=(math.pi / 2, 0, 0))
    sc_ = bpy.context.object; bm_ = bmesh.new(); bm_.from_mesh(sc_.data); bmesh.ops.delete(bm_, geom=[v for v in bm_.verts if v.co.y > .01], context='VERTS'); bm_.to_mesh(sc_.data); bm_.free()
    add(sc_, CANV if i % 2 else CANV2); sol_ = sc_.modifiers.new('s', 'SOLIDIFY'); sol_.thickness = .02
# two workbenches with stations: oscilloscope, soldering iron, board, wire spools
for bx in (-1.25, 1.25):
    box((1.5, .7, .07), (bx, -2.25, .9), P['PLANK'], bevel=.02)
    for x in (bx - .65, bx + .65):
        for y in (-1.98, -2.52): box((.06, .06, .9), (x, y, .45), P['TRIM'], bevel=.01)
    box((1.4, .6, .04), (bx, -2.25, .35), P['PLANK2'], bevel=.01)
# station A: oscilloscope with glowing trace + probe
box((.42, .32, .3), (-1.6, -2.15, 1.09), P['HULL2'], bevel=.04)
box((.26, .02, .18), (-1.66, -2.32, 1.12), SCR, bevel=.01)
tube([(-1.66 + .13 * (i / 10 - .5) * 2, -2.335, 1.12 + .06 * math.sin(i / 10 * 2 * math.pi * 2)) for i in range(11)], .006, mat('Trace', (.5, 1, .6), .3, emit=(.6, 1, .7), estr=4))
for k in range(3): cyl(.02, .03, (-1.45 + k * .05, -2.32, 1.03), P['DARK'], verts=12, rot=(math.pi / 2, 0, 0), bevel=0)
# station B: soldering iron in stand + board on a helping-hands clamp
cyl(.05, .3, (-1.0, -2.2, 1.06), P['TRIM'], verts=16, rot=(math.radians(60), 0, 0), bevel=.005)
sphere(.03, (-1.0, -2.33, 1.13), mat('Hot', (1, .5, .2), .3, emit=(1, .45, .15), estr=5), seg=10)
box((.36, .26, .025), (-.8, -2.15, .96), PCB, rot=(0, 0, .2), bevel=.005)
for k in range(5): box((.04, .04, .02), (-.9 + k * .05, -2.15, .98), mat('Chip', (.06, .06, .07), .35, .2), bevel=0)
# station C/D: spools of wire, a toolbox, a multimeter
for k, m in enumerate((RED, P['ACC'], P['STRIPE'])):
    cyl(.09, .1, (.7 + k * .22, -2.35, 1.0), m, verts=24, rot=(math.pi / 2, 0, 0), bevel=.02)
box((.5, .25, .22), (1.55, -2.2, 1.05), RED, bevel=.03); box((.3, .05, .04), (1.55, -2.2, 1.2), P['TRIM'], bevel=.01)
box((.16, .08, .28), (1.15, -2.12, 1.08), P['STRIPE'], bevel=.02)
# stools for members
for (x, y) in ((-1.8, -3.05), (-.6, -3.1), (.6, -3.05), (1.8, -3.1)):
    cyl(.2, .06, (x, y, .62), P['CAP'], verts=24, bevel=.02); cyl(.04, .6, (x, y, .31), P['TRIM'], verts=12, bevel=0); cyl(.16, .03, (x, y, .02), P['TRIM'], verts=20, bevel=.01)

# roof: gear plaque on a stem, exhaust stack with a cap, leaf solar
gc = Vector((0, .15, 3.6))
me = bpy.data.meshes.new('gear'); bm = bmesh.new(); pts = []
for i in range(48):
    a = i / 48 * 2 * math.pi; tooth = .62 if (i // 2) % 2 == 0 else .5
    pts.append(bm.verts.new((tooth * math.cos(a), 0, tooth * math.sin(a))))
f = bm.faces.new(pts); ext = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, verts=[e for e in ext['geom'] if isinstance(e, bmesh.types.BMVert)], vec=(0, .1, 0))
bm.to_mesh(me); bm.free(); g = bpy.data.objects.new('gear', me); S().collection.objects.link(g); g.location = gc; add(g, P['COPPER']); finish(g, bevel=.015, seg=2)
cyl(.3, .12, gc + Vector((0, -.05, 0)), P['PLANK'], rot=(math.pi / 2, 0, 0), verts=32, bevel=.02)
text('CLUB', gc + Vector((0, -.12, 0)), .16, P['BRASS'], rot=(math.pi / 2, 0, 0), depth=.02)
cyl(.05, .5, (0, .15, 3.05), P['COPPER'], verts=12, bevel=0)
cyl(.14, 1.1, (1.7, .45, 3.2), P['COPPER'], verts=24, bevel=.02); cyl(.24, .08, (1.7, .45, 3.8), P['TRIM'], verts=24, r2=.1, bevel=.02)
leaf_solar((-2.2, 1.2, 0), P, h=2.6, yaw=math.radians(110), tilt=30)
plaque('CLUB WORKSHOP', (0, -1.55, 2.45), P, w=1.8, size=.14)
lantern((2.45, -2.9, 0), P, h=1.5)
moss_ring(2.6, 36, P, spread=.35, seed=11)
stepping_stones(-3.4, -4.6, P, n=2)

export(sys.argv[-1] if sys.argv[-1].endswith('.glb') else 'workshop_seed.glb')
