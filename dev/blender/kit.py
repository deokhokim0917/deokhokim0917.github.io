"""Shared Blender parts kit for the planet's space-colony buildings.
Every part is bevelled and smooth-shaded so nothing reads as a raw primitive.
Coordinates: Blender metres, Z up, the building's front faces -Y (becomes +Z in glTF)."""
import bpy, bmesh, math
from mathutils import Vector

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def S():
    return bpy.context.scene

_M = {}
def mat(name, color, rough=.5, metal=0., emit=None, estr=0., alpha=1.):
    if name in _M: return _M[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = estr
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha
        try: m.surface_render_method = 'BLENDED'
        except Exception: pass
    _M[name] = m; return m

def palette(accent=(.95, .45, .16), accent2=(.95, .78, .12)):
    return dict(
        HULL=mat('Hull', (.88, .87, .84), .38), HULL2=mat('Hull2', (.74, .75, .76), .45),
        TRIM=mat('Trim', (.30, .33, .38), .35, .6), DARK=mat('Dark', (.08, .09, .11), .5, .3),
        ACC=mat('Accent', accent, .4), STRIPE=mat('Stripe', accent2, .45),
        GLASS=mat('Glass', (.05, .07, .10), .08, .2, emit=(1., .72, .42), estr=1.6),
        CLEAR=mat('Clear', (.55, .75, .85), .05, .1, alpha=.35),
        PANEL=mat('Solar', (.06, .10, .22), .15, .5), LAMP=mat('Lamp', (1, .9, .7), .3, emit=(1., .85, .55), estr=6.),
        WOOD=mat('Wood', (.55, .36, .2), .7), RUBBER=mat('Rubber', (.12, .12, .13), .9),
        COPPER=mat('Copper', (.85, .5, .3), .3, .9), LEAF=mat('Leaf', (.22, .5, .2), .7), SOIL=mat('Soil', (.25, .17, .11), .95))

def finish(o, bevel=.03, seg=3, smooth=True, sub=0, angle=35):
    if sub:
        m = o.modifiers.new('sub', 'SUBSURF'); m.levels = sub; m.render_levels = sub
    if bevel:
        b = o.modifiers.new('bev', 'BEVEL'); b.width = bevel; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(angle)
    if smooth and o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = True
        o.modifiers.new('ws', 'WEIGHTED_NORMAL').keep_sharp = True
    return o

def add(o, m):
    o.data.materials.append(m); return o

def box(size, loc, m, rot=(0, 0, 0), **k):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = size; bpy.ops.object.transform_apply(scale=True)
    return finish(add(o, m), **k)

def cyl(r, h, loc, m, verts=48, rot=(0, 0, 0), r2=None, **k):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=h, location=loc, rotation=rot)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2, depth=h, location=loc, rotation=rot)
    return finish(add(bpy.context.object, m), **k)

def sphere(r, loc, m, seg=32, scale=(1, 1, 1), **k):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc)
    o = bpy.context.object; o.scale = scale; bpy.ops.object.transform_apply(scale=True)
    k.setdefault('bevel', 0)
    return finish(add(o, m), **k)

def torus(R_, r, loc, m, rot=(0, 0, 0), seg=64):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, major_segments=seg, minor_segments=12, location=loc, rotation=rot)
    return finish(add(bpy.context.object, m), bevel=0)

def lathe(name, prof, m, loc=(0, 0, 0), segs=64, bevel=.02):
    """Revolve a (radius, z) profile into one continuous surface."""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); rings = []
    for (r, z) in prof:
        rings.append([bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for a in [i / segs * 2 * math.pi for i in range(segs)]])
    for a, b in zip(rings, rings[1:]):
        for i in range(segs): bm.faces.new((a[i], a[(i + 1) % segs], b[(i + 1) % segs], b[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); S().collection.objects.link(o); o.location = loc
    return finish(add(o, m), bevel=bevel, seg=2)

def tube(pts, r, m, res=3):
    cu = bpy.data.curves.new('tube', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = res
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts): sp.points[i].co = (*p, 1)
    o = bpy.data.objects.new('tube', cu); S().collection.objects.link(o); o.data.materials.append(m); return o

def text(s, loc, size, m, rot=(math.pi / 2, 0, 0), depth=.02, align='CENTER'):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = depth; o.data.align_x = align; o.data.align_y = 'CENTER'
    o.data.materials.append(m); return o

# ---------- composite parts ----------
def hatch(c, r, P, facing=-1):
    """Round hatch door on a wall facing -Y: thick frame, dark gap, door plate, handle bar, lamp."""
    torus(r, r * .14, c, P['TRIM'], rot=(math.pi / 2, 0, 0))
    cyl(r * .92, .08, c + Vector((0, -.01, 0)), P['DARK'], rot=(math.pi / 2, 0, 0), bevel=.02)
    cyl(r * .82, .06, c + Vector((0, -.06, 0)), P['HULL'], rot=(math.pi / 2, 0, 0), bevel=.015)
    torus(r * .5, .02, c + Vector((0, -.1, 0)), P['TRIM'], rot=(math.pi / 2, 0, 0), seg=40)
    box((.07, .025, r * .9), c + Vector((0, -.11, 0)), P['ACC'], bevel=.012, seg=2)
    cyl(.06, .03, c + Vector((0, -.1, r + .02)), P['LAMP'], rot=(math.pi / 2, 0, 0), bevel=0)

def slide_door(c, w, h, P):
    """Rounded-rectangle sliding door with a porthole, set in a frame (wall faces -Y)."""
    box((w + .24, .16, h + .2), c + Vector((0, 0, 0)), P['TRIM'], bevel=.06, seg=3)
    box((w, .14, h), c + Vector((0, -.04, 0)), P['DARK'], bevel=.04)
    box((w / 2 - .02, .08, h - .06), c + Vector((-w / 4, -.1, 0)), P['HULL'], bevel=.035)
    box((w / 2 - .02, .08, h - .06), c + Vector((w / 4, -.1, 0)), P['HULL'], bevel=.035)
    for sx in (-1, 1):
        cyl(.12, .04, c + Vector((sx * w / 4, -.15, h * .2)), P['GLASS'], rot=(math.pi / 2, 0, 0), bevel=.01)
        torus(.13, .02, c + Vector((sx * w / 4, -.15, h * .2)), P['TRIM'], rot=(math.pi / 2, 0, 0), seg=32)
    box((.04, .02, h * .3), c + Vector((-.06, -.15, -h * .1)), P['ACC'], bevel=.01, seg=2)

def ramp(x, y0, y1, z1, w, P, rails=True):
    """Ramp from the ground at y0 up to height z1 at y1 (y1 > y0), with posts and hand rails."""
    L = math.hypot(y1 - y0, z1); ang = math.atan2(z1, y1 - y0); yc = (y0 + y1) / 2
    box((w, L, .08), (x, yc, z1 / 2), P['TRIM'], rot=(ang, 0, 0), bevel=.025)
    for i in range(int(L / .25)):
        t = (i + .5) / int(L / .25)
        box((w * .92, .03, .012), (x, y0 + (y1 - y0) * t, z1 * t + .045), P['DARK'], rot=(ang, 0, 0), bevel=0)
    if rails:
        for sx in (-w / 2 - .02, w / 2 + .02):
            box((.05, L, .05), (x + sx, yc, z1 / 2 + .55), P['ACC'], rot=(ang, 0, 0), bevel=.012, seg=2)
            for t in (.08, .5, .92):
                cyl(.022, .55, (x + sx, y0 + (y1 - y0) * t, z1 * t + .28), P['DARK'], verts=12, bevel=0)

def stairs(x, y_front, z_top, w, n, P, depth=.32):
    for i in range(n):
        h = z_top * (i + 1) / n
        box((w, depth, h), (x, y_front + depth * (n - i - .5), h / 2), P['TRIM'], bevel=.02)

def legs(rad, n, z_top, P, phase=0.):
    for k in range(n):
        a = k / n * 2 * math.pi + phase; p = Vector((rad * math.cos(a), rad * math.sin(a), 0))
        cyl(.09, z_top, p + Vector((0, 0, z_top / 2)), P['TRIM'], verts=16, bevel=.01)
        cyl(.22, .07, p + Vector((0, 0, .035)), P['DARK'], verts=24, bevel=.02)
        box((.05, .05, z_top * .9), p * 1.07 + Vector((0, 0, z_top * .45)), P['HULL2'], rot=(0, 0, a), bevel=.01, seg=2)

def dish(loc, r, P, tilt=40, yaw=25):
    cyl(.06, .75, (loc[0], loc[1], loc[2] - .55), P['TRIM'], verts=16, bevel=.01)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=r, location=(0, 0, 0))
    d = bpy.context.object; bm = bmesh.new(); bm.from_mesh(d.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > -r * .44], context='VERTS'); bm.to_mesh(d.data); bm.free()
    d.scale = (1, 1, .55); bpy.ops.object.transform_apply(scale=True); d.location = loc
    d.rotation_euler = (math.radians(180 + tilt), 0, math.radians(yaw)); add(d, P['HULL'])
    s = d.modifiers.new('sol', 'SOLIDIFY'); s.thickness = .03; finish(d, bevel=0)
    cyl(.025, r * .7, (loc[0], loc[1], loc[2] + .07), P['TRIM'], verts=8, bevel=0, rot=(math.radians(tilt), 0, math.radians(yaw)))

def mast(loc, h, P):
    cyl(.03, h, (loc[0], loc[1], loc[2] + h / 2), P['TRIM'], verts=12, bevel=0)
    for i in range(3):
        box((.18 - i * .04, .015, .015), (loc[0], loc[1], loc[2] + h * (.45 + i * .17)), P['TRIM'], bevel=0)
    sphere(.07, (loc[0], loc[1], loc[2] + h + .05), P['LAMP'])

def vent(loc, P, rot=0):
    box((.42, .3, .22), loc, P['TRIM'], rot=(0, 0, rot), bevel=.03)
    for i in range(3):
        box((.36, .025, .03), (loc[0] + (i - 1) * .1 * math.sin(rot), loc[1] + (i - 1) * .1 * math.cos(rot), loc[2] + .12), P['DARK'], rot=(0, 0, rot), bevel=0)

def solar(loc, P, w=1.5, h=1.0, tilt=-35, yaw=0):
    x, y, z = loc
    box((.12, .12, z - .1), (x, y, (z - .1) / 2), P['TRIM'], bevel=.02)
    box((w + .06, .06, h + .06), (x, y + .02, z), P['TRIM'], rot=(math.radians(tilt), 0, math.radians(yaw)), bevel=.015, seg=2)
    box((w, .05, h), (x, y - .01, z), P['PANEL'], rot=(math.radians(tilt), 0, math.radians(yaw)), bevel=.01, seg=2)

def wall_lamp(loc, P):
    box((.14, .1, .2), loc, P['TRIM'], bevel=.02)
    box((.1, .05, .12), (loc[0], loc[1] - .05, loc[2]), P['LAMP'], bevel=.01)

def window_ring(r, z, a0, a1, n, P, w=.62, h=.42, cz=0.):
    for k in range(n):
        a = a0 + (a1 - a0) * (k + .5) / n
        c = Vector((r * math.cos(a), r * math.sin(a), z))
        box((.16, w, h), c, P['TRIM'], rot=(0, 0, a), bevel=.04)
        box((.14, w - .12, h - .12), c + Vector((math.cos(a), math.sin(a), 0)) * .03, P['GLASS'], rot=(0, 0, a), bevel=.03, seg=2)

def planter(loc, P, w=.6, plant=True):
    box((w, w * .6, .4), (loc[0], loc[1], .2), P['HULL2'], bevel=.04)
    box((w - .08, w * .6 - .08, .04), (loc[0], loc[1], .4), P['SOIL'], bevel=0)
    if plant:
        for i in range(3):
            sphere(.15 + .03 * i, (loc[0] + (i - 1) * w * .28, loc[1], .55 + .05 * (i % 2)), P['LEAF'], seg=16, scale=(1, 1, .85))

def crate(loc, s, P, rot=0):
    box((s, s, s), (loc[0], loc[1], s / 2 + loc[2]), P['HULL2'], rot=(0, 0, rot), bevel=.03)
    for dz in (-.35, .35):
        box((s + .02, s * .12, s * .08), (loc[0], loc[1], s / 2 + loc[2] + dz * s), P['ACC'], rot=(0, 0, rot), bevel=.01)

def export(path):
    for o in S().objects:
        if o.type in ('CURVE', 'FONT'):
            bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', export_apply=True, use_selection=False)
    n = 0
    for o in S().objects:
        if o.type == 'MESH': n += len(o.data.polygons)
    print('EXPORTED', path, n)

# ================= Seedpod style (the planet's own architecture) =================
def seed_palette(cap):
    P = palette(accent=(.80, .45, .22))
    P.update(
        SHELL=mat('Shell', (.70, .58, .45), .82),                 # printed regolith
        SHELL2=mat('ShellDark', (.52, .43, .34), .86),
        CAP=mat('Cap', cap, .32),                                 # glazed ceramic cap
        COPPER=mat('Copper', (.72, .36, .2), .3, .95),
        BRASS=mat('Brass', (.74, .56, .26), .32, .9),
        AMBER=mat('Amber', (.12, .09, .06), .1, .1, emit=(1., .66, .34), estr=2.2),
        MOSS=mat('Moss', (.26, .48, .22), .9), MOSS2=mat('Moss2', (.36, .56, .26), .9),
        LEAFPV=mat('LeafPV', (.10, .22, .20), .18, .55),
        PLANK=mat('Plank', (.58, .40, .25), .75), PLANK2=mat('Plank2', (.48, .32, .19), .78))
    return P

def printed_shell(name, prof, m, segs=72, ridge=.014, period=.075, bevel=0):
    """Lathe a profile and press fine horizontal ridges into it, like 3D-printed walls."""
    dense = []
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
        n = max(1, int(abs(z1 - z0) / (period / 3)))
        for i in range(n):
            t = i / n; dense.append((r0 + (r1 - r0) * t, z0 + (z1 - z0) * t))
    dense.append(prof[-1])
    out = []
    for (r, z) in dense:
        k = 1 if r > .3 else r / .3
        out.append((r + ridge * k * (.5 + .5 * math.cos(z / period * 2 * math.pi)), z))
    return lathe(name, out, m, segs=segs, bevel=bevel)

def petal_cap(c, r, h, m, petals=12, droop=.18, thick=.06, top_r=.0, segs=96):
    """Glazed cap whose rim is scalloped into soft petals; one continuous shell."""
    me = bpy.data.meshes.new('cap'); bm = bmesh.new(); rings = []
    rows = 18
    for j in range(rows + 1):
        v = j / rows                                   # 0 = rim, 1 = top
        ring = []
        for i in range(segs):
            a = i / segs * 2 * math.pi
            scal = (1 - v) ** 2 * droop * (.5 + .5 * math.cos(a * petals))
            rr = max(top_r, r * math.cos(v * math.pi / 2)) * (1 + .03 * (1 - v) * math.cos(a * petals))
            z = h * math.sin(v * math.pi / 2) - scal
            ring.append(bm.verts.new((c[0] + rr * math.cos(a), c[1] + rr * math.sin(a), c[2] + z)))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for i in range(segs): bm.faces.new((a[i], a[(i + 1) % segs], b[(i + 1) % segs], b[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('cap', me); S().collection.objects.link(o); add(o, m)
    s = o.modifiers.new('sol', 'SOLIDIFY'); s.thickness = thick; s.offset = 1
    return finish(o, bevel=0)

def arched_door(c, w, h, P, wall_y=None):
    """Rounded-top door in a copper frame, with a small round window and a brass handle (wall faces -Y)."""
    def arch(w_, h_, y, depth, m, bev=.03):
        me = bpy.data.meshes.new('arch'); bm = bmesh.new()
        pts = [(-w_ / 2, 0), (w_ / 2, 0)]
        rr = w_ / 2
        for i in range(17):
            a = i / 16 * math.pi; pts.append((rr * math.cos(a), h_ - rr + rr * math.sin(a)))
        pts = [pts[0], pts[1]] + pts[2:]
        vs = [bm.verts.new((c[0] + x, y, c[2] + z)) for (x, z) in pts]
        f = bm.faces.new(vs); bm.normal_update()
        ext = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, verts=[e for e in ext['geom'] if isinstance(e, bmesh.types.BMVert)], vec=(0, depth, 0))
        bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('arch', me); S().collection.objects.link(o); add(o, m)
        return finish(o, bevel=bev, seg=3, angle=30)
    y = c[1]
    arch(w + .3, h + .15, y - .06, .3, P['COPPER'], .035)          # frame
    arch(w, h, y - .1, .3, P['DARK'], .02)                         # recess
    arch(w - .08, h - .06, y - .14, .12, P['PLANK'], .025)         # door leaf
    for i in range(4):                                             # plank grooves
        box((.015, .03, h - .5), (c[0] - w / 2 + .1 + i * (w - .2) / 3, y - .16, c[2] + (h - .5) / 2 + .05), P['PLANK2'], bevel=0)
    cyl(.13, .06, (c[0], y - .16, c[2] + h - .42), P['AMBER'], rot=(math.pi / 2, 0, 0), bevel=.01)
    torus(.14, .025, (c[0], y - .19, c[2] + h - .42), P['BRASS'], rot=(math.pi / 2, 0, 0), seg=32)
    sphere(.045, (c[0] + w / 2 - .14, y - .2, c[2] + h * .45), P['BRASS'])

def porthole(c, a, r, P, wall_r):
    """Round copper-rimmed window on a curved wall at angle a (radians around Z)."""
    n = Vector((math.cos(a), math.sin(a), 0)); p = Vector(c) + n * (wall_r + .02)
    rot = (math.pi / 2, 0, a + math.pi / 2)
    torus(r, r * .2, p, P['COPPER'], rot=rot, seg=40)
    cyl(r * .95, .08, p - n * .02, P['AMBER'], rot=rot, verts=32, bevel=.01)
    box((r * 1.8, .03, .025), p + n * .03, P['COPPER'], rot=(0, 0, a + math.pi / 2), bevel=0)  # window bar

def leaf_solar(base, P, h=1.7, yaw=0., tilt=35, size=1.):
    """Signature leaf-shaped solar panel on a curved copper stem: pointed leaf, cell grid, copper midrib and veins."""
    bx, by, bz = base
    top = Vector((bx + .25 * math.cos(yaw), by + .25 * math.sin(yaw), bz + h))
    tube([(bx, by, bz), (bx + .05 * math.cos(yaw), by + .05 * math.sin(yaw), bz + h * .55), tuple(top)], .045, P['COPPER'])
    L = 1.25 * size; W = .42 * size; rows = 16
    me = bpy.data.meshes.new('leaf'); bm = bmesh.new(); grid = []
    for j in range(rows + 1):
        t = j / rows; hw = W * (math.sin(t * math.pi) ** .7) * (1 - .25 * t)
        grid.append([bm.verts.new((x * hw, t * L, .07 * math.sin(t * math.pi) - .06 * x * x)) for x in (-1, -.5, 0, .5, 1)])
    for a_, b_ in zip(grid, grid[1:]):
        for i in range(4): bm.faces.new((a_[i], a_[i + 1], b_[i + 1], b_[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('leafpv', me); S().collection.objects.link(o); add(o, P['LEAFPV'])
    s = o.modifiers.new('sol', 'SOLIDIFY'); s.thickness = .035; finish(o, bevel=0)
    rot = (math.radians(tilt), 0, yaw - math.pi / 2)
    # copper midrib and paired side veins, built in leaf space then posed with the leaf
    parts = [tube([(0, .02, .09), (0, L * .5, .1), (0, L * .97, .02)], .018, P['COPPER'])]
    for j in range(1, 6):
        t = j / 6.5; hw = W * (math.sin(t * math.pi) ** .7) * (1 - .25 * t) * .85
        for sx in (-1, 1):
            parts.append(tube([(0, t * L, .09), (sx * hw, t * L + .14, .06)], .01, P['COPPER']))
    for p in [o] + parts:
        p.location = top; p.rotation_euler = rot
def lantern(loc, P, h=1.6, hang=False):
    x, y, z = loc
    if not hang:
        cyl(.04, h, (x, y, z + h / 2), P['COPPER'], verts=12, bevel=0)
        tube([(x, y, z + h), (x + .18, y, z + h + .12), (x + .32, y, z + h)], .025, P['COPPER'])
        x += .32; z = z + h - .22
    sphere(.13, (x, y, z), P['LAMP'], seg=20, scale=(1, 1, 1.15))
    for k in range(4):
        a = k / 4 * 2 * math.pi
        tube([(x + .15 * math.cos(a), y + .15 * math.sin(a), z - .14), (x + .16 * math.cos(a), y + .16 * math.sin(a), z), (x + .15 * math.cos(a), y + .15 * math.sin(a), z + .15)], .012, P['COPPER'])
    cyl(.12, .05, (x, y, z + .18), P['COPPER'], verts=20, r2=.04, bevel=0)

def moss_ring(r, n, P, z=0., spread=.25, seed=3):
    import random; rng = random.Random(seed)
    for k in range(n):
        a = rng.random() * 2 * math.pi; rr = r + rng.uniform(-spread, spread * .5)
        s = rng.uniform(.1, .22)
        sphere(s, (rr * math.cos(a), rr * math.sin(a), z + s * .3), P['MOSS'] if k % 3 else P['MOSS2'], seg=12, scale=(1.3, 1.3, .6))

def plaque(text_, loc, P, w=1.2, size=.16, yaw=0.):
    x, y, z = loc
    box((w, .06, .34), (x, y, z), P['PLANK'], rot=(0, 0, yaw), bevel=.03)
    box((w + .06, .04, .4), (x, y + .03, z), P['COPPER'], rot=(0, 0, yaw), bevel=.015)
    text(text_, (x, y - .04, z - .01), size, P['BRASS'], rot=(math.pi / 2, 0, yaw), depth=.015)

def stepping_stones(y0, y1, P, n=4, x=0.):
    for i in range(n):
        t = (i + .5) / n
        cyl(.32 - .03 * (i % 2), .08, (x + .12 * math.sin(i * 2.1), y0 + (y1 - y0) * t, .03), P['SHELL2'], verts=20, bevel=.03)
