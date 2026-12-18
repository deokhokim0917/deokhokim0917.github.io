"""Neighbours, modelled in Blender in the planet's own style.
Animated parts are separate, named objects whose origin sits at the joint, so the game can rotate them.
Front faces -Y (glTF +Z). Usage: python3 chars.py pip|moss|nib out.glb"""
import sys, math; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
from kit import *

who = sys.argv[-2]; OUT = sys.argv[-1]
reset()

def set_origin(o, p):
    bpy.context.scene.cursor.location = p
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.origin_set(type='ORIGIN_CURSOR')

def join(objs, name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        if o.type != 'MESH':
            bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.convert(target='MESH'); o = bpy.context.object
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    for o in bpy.context.selected_objects:
        bpy.context.view_layer.objects.active = o
        for m in list(o.modifiers):
            try: bpy.ops.object.modifier_apply(modifier=m.name)
            except Exception: pass
    bpy.context.view_layer.objects.active = [o for o in bpy.context.selected_objects][0]
    bpy.ops.object.join(); o = bpy.context.object; o.name = name; return o

def skin_mesh(name, verts, edges, radii, m, sub=2, smooth=True):
    """Organic one-piece shape from a skeleton with per-vertex radii (Blender Skin modifier + subdivision)."""
    me = bpy.data.meshes.new(name); me.from_pydata(verts, edges, []); o = bpy.data.objects.new(name, me); S().collection.objects.link(o)
    sk = o.modifiers.new('skin', 'SKIN'); sk.use_smooth_shade = True
    for v, r in zip(o.data.skin_vertices[0].data, radii): v.radius = r if isinstance(r, tuple) else (r, r)
    o.data.skin_vertices[0].data[0].use_root = True
    sd = o.modifiers.new('sub', 'SUBSURF'); sd.levels = sub; sd.render_levels = sub
    add(o, m); return o

def track(o, nrm):
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = nrm.to_track_quat('Z', 'Y')

def eye(c, r, nrm, M, iris=(.25, .55, .45), pupil_r=.55):
    """Glossy eye: sclera, coloured iris, dark pupil and two highlights, facing along nrm."""
    parts = [sphere(r, c, M['WHITE'], seg=28)]
    ic = Vector(c) + nrm * r * .78
    for rr, m, d in ((r * .68, M['IRIS'], .0), (r * .68 * pupil_r, M['PUPIL'], .012)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=rr, depth=.01, location=ic + nrm * (r * .15 + d)); o = bpy.context.object; track(o, nrm); add(o, m); finish(o, bevel=0); parts.append(o)
    up = Vector((0, 0, 1)); side = nrm.cross(up).normalized()
    parts.append(sphere(r * .16, ic + nrm * r * .3 + up * r * .28 + side * r * .2, M['SHINE'], seg=12))
    parts.append(sphere(r * .08, ic + nrm * r * .3 - up * r * .22 - side * r * .25, M['SHINE'], seg=10))
    return parts

def common(iris):
    return dict(WHITE=mat('EyeWhite', (.97, .97, .98), .12), IRIS=mat('Iris', iris, .2), PUPIL=mat('Pupil', (.03, .03, .05), .1),
                SHINE=mat('Shine', (1, 1, 1), .1, emit=(1, 1, 1), estr=1.5), BLUSH=mat('Blush', (1., .55, .62), .6), MOUTH=mat('Mouth', (.18, .08, .1), .5))

# ======================================================================= PIP
if who == 'pip':
    P = seed_palette(cap=(.93, .55, .2))
    GLOW = mat('Thrust', (.5, .95, 1.), .2, emit=(.45, .95, 1.), estr=4.)
    FACE = mat('Face', (.02, .03, .05), .06, .3)                  # the game draws the eyes onto this
    # seed-shaped printed body
    body = printed_shell('Body', [(0, .02), (.2, .05), (.33, .14), (.4, .3), (.41, .48), (.37, .64), (.28, .76), (.15, .83), (0, .85)], P['SHELL'], segs=56, ridge=.006, period=.04)
    # glazed cap and sprout antenna
    cap = petal_cap((0, 0, .66), .38, .2, P['CAP'], petals=8, droop=.06, thick=.03, segs=64)
    torus(.355, .018, (0, 0, .66), P['COPPER'], seg=48)
    tube([(0, 0, .85), (.02, 0, .95), (.06, .0, 1.03)], .016, P['COPPER'])
    for sd in (-1, 1): tube([(.06, 0, 1.02), (.06 + .07 * sd, -.01, 1.07), (.06 + .13 * sd, 0, 1.08)], .014, P['MOSS2'])
    bud = sphere(.035, (.07, 0, 1.06), P['LAMP'], seg=14)
    # face screen: an oval inset with a copper rim, UVs filling 0..1 so a canvas face maps onto it
    PROF = [(0, .02), (.2, .05), (.33, .14), (.4, .3), (.41, .48), (.37, .64), (.28, .76), (.15, .83), (0, .85)]
    def prof(z):
        for (r0, z0), (r1, z1) in zip(PROF, PROF[1:]):
            if z0 <= z <= z1: return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
        return .3
    def onshell(x, z, out): r = prof(z) + .008; return -math.sqrt(max(r * r - x * x, 1e-4)) - out
    # face screen: dense polar patch wrapped onto the shell; UVs fill 0..1 so the game's canvas face maps onto it
    RX, RZ, ZC, NS, NR = .23, .15, .47, 48, 10
    verts, faces, uvs = [(0, onshell(0, ZC, .01), ZC)], [], [(.5, .5)]
    for i in range(1, NR + 1):
        for j in range(NS):
            a = j / NS * 2 * math.pi; u, w = math.cos(a) * i / NR, math.sin(a) * i / NR
            x, z = u * RX, ZC + w * RZ; verts.append((x, onshell(x, z, .01), z)); uvs.append((u * .5 + .5, w * .5 + .5))
    idx = lambda i, j: 1 + (i - 1) * NS + j % NS
    for j in range(NS): faces.append((0, idx(1, j + 1), idx(1, j)))
    for i in range(1, NR):
        for j in range(NS): faces.append((idx(i, j), idx(i, j + 1), idx(i + 1, j + 1), idx(i + 1, j)))
    me = bpy.data.meshes.new('Face'); me.from_pydata(verts, [], faces); me.update()
    uv = me.uv_layers.new()
    for poly in me.polygons:
        for li in poly.loop_indices: uv.data[li].uv = uvs[me.loops[li].vertex_index]
    f = bpy.data.objects.new('Face', me); S().collection.objects.link(f); add(f, FACE)
    for p in me.polygons: p.use_smooth = True
    if f.data.polygons[0].normal.y > 0: f.data.flip_normals()
    # copper bezel around the screen
    pts = []
    for j in range(65):
        a = j / 64 * 2 * math.pi; x, z = math.cos(a) * (RX + .012), ZC + math.sin(a) * (RZ + .012)
        pts.append((x, onshell(x, z, .012), z))
    tube(pts, .016, P['COPPER'])
    # side lamps
    for sd in (-1, 1):
        cyl(.06, .05, (sd * .405, 0, .52), P['COPPER'], verts=24, rot=(0, math.pi / 2, 0), bevel=.01)
        cyl(.04, .02, (sd * .435, 0, .52), P['LAMP'], verts=20, rot=(0, math.pi / 2, 0), bevel=0)
    # hover ring and thruster
    torus(.26, .035, (0, 0, .03), P['COPPER'], seg=48)
    thr = cyl(.14, .1, (0, 0, -.02), P['TRIM'], verts=32, r2=.09, bevel=.01)
    glow = cyl(.09, .02, (0, 0, -.075), GLOW, verts=24, bevel=0); glow.name = 'Thruster'
    core = join([o for o in S().objects if o.type in ('MESH', 'CURVE') and o.name not in ('Face', 'Thruster')], 'PipBody')
    # arms: copper shoulder ball, printed upper arm, mitten hand; origin at the shoulder
    for sd, nm in ((-1, 'ArmL'), (1, 'ArmR')):
        sh = Vector((sd * .37, 0, .36))
        parts = [sphere(.05, sh, P['COPPER'], seg=16),
                 cyl(.035, .16, sh + Vector((sd * .03, 0, -.09)), P['SHELL'], verts=20, rot=(0, sd * .3, 0), bevel=.01),
                 sphere(.025, sh + Vector((sd * .055, 0, -.18)), P['COPPER'], seg=12),
                 sphere(.06, sh + Vector((sd * .07, -.01, -.24)), P['CAP'], seg=20, scale=(1, .8, 1.15))]
        a = join(parts, nm); set_origin(a, sh)
    export(OUT)

# ======================================================================= MOSS
elif who == 'moss':
    P = seed_palette(cap=(.4, .56, .3))
    M = common((.95, .72, .2))
    SKIN = mat('Skin', (.63, .52, .82), .55); BELLY = mat('Belly', (.86, .8, .92), .6)
    CRY = mat('Crystal', (.45, .9, 1.), .06, .1, emit=(.3, .85, 1.), estr=1.2)
    EYEG = mat('EyeGlow', (1., .9, .55), .2, emit=(1., .8, .4), estr=2.5)
    # body: one organic mass from a short spine (skin modifier), with a pale belly underneath
    body = skin_mesh('Body', [(0, .7, .45), (0, .2, .5), (0, -.3, .5), (0, -.65, .48)], [(0, 1), (1, 2), (2, 3)],
                     [(.48, .4), (.62, .48), (.62, .5), (.42, .42)], SKIN)
    belly = sphere(.55, (0, 0, .32), BELLY, seg=32, scale=(1.05, 1.5, .45))
    # shell: a mossy dome with a rim of plates and crystal clusters
    shell = sphere(.82, (0, 0, .5), P['CAP'], seg=48, scale=(1.0, 1.32, .72))
    bm = bmesh.new(); bm.from_mesh(shell.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -.02], context='VERTS')
    import random; rng = random.Random(5)
    for v in bm.verts:
        n = v.co.normalized(); v.co += n * (.035 * math.sin(v.co.x * 9 + 1) * math.cos(v.co.y * 7) + .02 * rng.random())
    bm.to_mesh(shell.data); bm.free(); s_ = shell.modifiers.new('sol', 'SOLIDIFY'); s_.thickness = .05
    for k in range(14):                                         # rim plates
        a = k / 14 * 2 * math.pi
        sphere(.17, (.8 * math.cos(a), 1.05 * math.sin(a), .5), P['SHELL2'], seg=14, scale=(1.2, 1.2, .45))
    for k in range(40):                                         # moss tufts
        a = rng.random() * 2 * math.pi; el = rng.uniform(.25, 1.2)
        p = Vector((.82 * math.cos(a) * math.cos(el), 1.08 * math.sin(a) * math.cos(el), .5 + .59 * math.sin(el)))
        sphere(rng.uniform(.05, .1), p, P['MOSS'] if k % 2 else P['MOSS2'], seg=10, scale=(1.3, 1.3, .7))
    for (a, el, s) in ((.6, .9, 1.), (2.5, .7, .8), (4.2, 1.0, .9), (5.4, .55, .7), (1.6, 1.25, 1.1)):   # crystal clusters
        base = Vector((.82 * math.cos(a) * math.cos(el), 1.08 * math.sin(a) * math.cos(el), .5 + .59 * math.sin(el)))
        nrm = Vector((base.x / .82 ** 2, base.y / 1.08 ** 2, (base.z - .5) / .59 ** 2)).normalized()
        for j in range(3):
            off = Vector((rng.uniform(-.06, .06), rng.uniform(-.06, .06), 0))
            bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=.06 * s, radius2=.0, depth=.3 * s * (1 - .2 * j), location=base + off + nrm * .1 * s)
            o = bpy.context.object; d = (nrm + Vector((rng.uniform(-.3, .3), rng.uniform(-.3, .3), 0))).normalized(); track(o, d); add(o, CRY); finish(o, bevel=0, smooth=False)
    core = join([o for o in S().objects if o.type == 'MESH'], 'MossBody')
    # neck + head as one piece (origin at the neck base) so the game can graze/look with it
    neck = skin_mesh('Neck', [(0, -.8, .55), (0, -1.0, .8), (0, -1.12, 1.05), (0, -1.22, 1.18)], [(0, 1), (1, 2), (2, 3)],
                     [.16, .13, .12, .1], SKIN)
    head = sphere(.26, (0, -1.32, 1.22), SKIN, seg=32, scale=(1.05, 1.15, .88))
    snout = sphere(.16, (0, -1.52, 1.14), SKIN, seg=24, scale=(1.15, .9, .75))
    parts = [neck, head, snout]
    for sd in (-1, 1):
        parts += eye((sd * .12, -1.48, 1.28), .065, Vector((sd * .35, -1, .15)).normalized(), M)
        parts.append(sphere(.045, (sd * .17, -1.52, 1.13), M['BLUSH'], seg=12, scale=(1, .4, .7)))
        st = skin_mesh('Stalk', [(sd * .1, -1.28, 1.42), (sd * .16, -1.3, 1.62), (sd * .2, -1.32, 1.75)], [(0, 1), (1, 2)], [.035, .028, .022], SKIN)
        parts += [st, sphere(.055, (sd * .21, -1.33, 1.8), EYEG, seg=16)]
    bpy.ops.mesh.primitive_torus_add(major_radius=.07, minor_radius=.012, major_segments=24, minor_segments=6, location=(0, -1.63, 1.08), rotation=(math.pi / 2 - .3, 0, 0))
    sm = bpy.context.object; bm = bmesh.new(); bm.from_mesh(sm.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > 0], context='VERTS'); bm.to_mesh(sm.data); bm.free(); add(sm, M['MOUTH']); parts.append(sm)
    n_ = join(parts, 'Neck'); set_origin(n_, (0, -.8, .55))
    # six legs, origin at the hip
    for side in (-1, 1):
        for k, y in enumerate((-.45, 0, .45)):
            hip = Vector((side * .55, y, .4))
            leg = skin_mesh('Leg', [tuple(hip), tuple(hip + Vector((side * .14, 0, -.2))), tuple(hip + Vector((side * .17, 0, -.38)))], [(0, 1), (1, 2)], [.13, .1, .12], SKIN)
            foot = sphere(.12, hip + Vector((side * .18, -.03, -.39)), BELLY, seg=16, scale=(1.1, 1.3, .5))
            l_ = join([leg, foot], f'Leg{"LR"[side > 0]}{k}'); set_origin(l_, hip)
    export(OUT)

# ======================================================================= NIB
elif who == 'nib':
    P = seed_palette(cap=(.4, .56, .3))
    M = common((.35, .65, .95))
    FUR = mat('Fur', (.42, .82, .68), .85); FUR2 = mat('FurLight', (1., .86, .74), .85)
    BULB = mat('Bulb', (1., .65, .88), .3, emit=(1., .45, .8), estr=2.2)
    # pear-shaped body with a cream belly, little cheeks and a tuft of fur on top
    body = sphere(.3, (0, 0, .3), FUR, seg=40, scale=(1, .95, .92))
    bm = bmesh.new(); bm.from_mesh(body.data)
    for v in bm.verts:
        z = v.co.z; v.co.x *= 1 + .12 * max(0, -z / .3); v.co.y *= 1 + .12 * max(0, -z / .3)
    bm.to_mesh(body.data); bm.free()
    belly = sphere(.22, (0, -.13, .25), FUR2, seg=28, scale=(1, .55, 1.05))
    parts = [body, belly]
    for k in range(5):                                          # fur tuft
        a = (k - 2) * .35
        tube([(0, .02, .55), (math.sin(a) * .06, .0, .66), (math.sin(a) * .12, .04, .7)], .022 - .002 * abs(k - 2), FUR)
    for sd in (-1, 1):
        parts.append(sphere(.05, (sd * .17, -.24, .26), M['BLUSH'], seg=14, scale=(1, .4, .7)))
        f_ = sphere(.08, (sd * .12, -.08, .02), FUR2, seg=16, scale=(1, 1.4, .55)); parts.append(f_)
    bpy.ops.mesh.primitive_torus_add(major_radius=.045, minor_radius=.01, major_segments=24, minor_segments=6, location=(0, -.285, .24), rotation=(math.pi / 2 - .2, 0, 0))
    sm = bpy.context.object; bm = bmesh.new(); bm.from_mesh(sm.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > 0], context='VERTS'); bm.to_mesh(sm.data); bm.free(); add(sm, M['MOUTH'])
    tail = sphere(.075, (0, .3, .22), BULB, seg=16)
    core = join([o for o in S().objects if o.type in ('MESH', 'CURVE') and o != tail], 'NibBody'); tail.name = 'Tail'
    # eyes (separate so the game can blink them)
    for sd, nm in ((-1, 'EyeL'), (1, 'EyeR')):
        c = Vector((sd * .11, -.22, .36)); e = join(eye(c, .085, Vector((sd * .25, -1, .05)).normalized(), M), nm); set_origin(e, c)
    # floppy ears with glowing bulb tips, origin at the root
    for sd, nm in ((-1, 'EarL'), (1, 'EarR')):
        root = Vector((sd * .13, .0, .5))
        ear = skin_mesh('Ear', [tuple(root), tuple(root + Vector((sd * .06, .02, .16))), tuple(root + Vector((sd * .14, .08, .3))), tuple(root + Vector((sd * .2, .16, .36)))],
                        [(0, 1), (1, 2), (2, 3)], [(.06, .03), (.1, .028), (.085, .024), (.04, .02)], FUR)
        inner = skin_mesh('EarIn', [tuple(root + Vector((sd * .07, -.01, .15))), tuple(root + Vector((sd * .14, .05, .28)))], [(0, 1)], [(.05, .01), (.045, .01)], M['BLUSH'])
        tip = sphere(.055, root + Vector((sd * .22, .19, .37)), BULB, seg=16)
        e = join([ear, inner, tip], nm); set_origin(e, root)
    export(OUT)
