"""Small modelling kit shared by the builders in blender/parts.

Everything is plain low-polygon geometry with flat colour materials, so the exported GLB stays small for phones.
Blender axes: X along the machine (forward), Y to its left, Z up. The glTF export turns this into three.js axes
(X, Z, -Y), so a pivot that turns about Blender Y turns about three.js Z.
"""
import math
import os

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector

ROOT = os.path.dirname(os.path.abspath(__file__))
MATS = {}
SHARED = {}


def lin(h):
    """sRGB hex colour -> linear RGBA, which is what Blender materials store."""
    def c(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (c(h >> 16 & 255), c(h >> 8 & 255), c(h & 255), 1)


def material(name, colour, rough=0.6, metal=0.0, alpha=1.0, image=None, two_sided=False):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    if not m.node_tree or "Principled BSDF" not in m.node_tree.nodes:
        m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(colour)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Alpha"].default_value = alpha
    if image:
        tex = m.node_tree.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(image)
        m.node_tree.links.new(tex.outputs["Color"], b.inputs["Base Color"])
    m.use_backface_culling = not two_sided
    if alpha < 1:
        for attr, val in (("surface_render_method", "BLENDED"), ("blend_method", "BLEND")):
            try:
                setattr(m, attr, val)
            except Exception:
                pass
    m.diffuse_color = lin(colour)[:3] + (alpha,)
    MATS[name] = m
    return m


def empty(name, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None)
    o.empty_display_size = 0.25
    bpy.context.scene.collection.objects.link(o)
    o.parent = parent
    o.location = loc
    o.rotation_mode = "XYZ"
    return o


AXIS = {"z": Matrix.Identity(4), "x": Matrix.Rotation(math.pi / 2, 4, "Y"), "y": Matrix.Rotation(-math.pi / 2, 4, "X")}


class Part:
    """One rigid piece of a model. Shapes are added to it, then finish() turns it into a single mesh object."""

    def __init__(self, name, parent=None, loc=(0, 0, 0), share=None):
        """share: a key for pieces that are identical (crew bodies, wheels); the mesh is stored once and reused."""
        self.name, self.parent, self.loc, self.share = name, parent, loc, share
        self.bm = bmesh.new()
        self.slots = []

    def _tag(self, made, mat, smooth=False):
        """Give the faces of the shape just made (its vertices are in `made`) their material."""
        if mat not in self.slots:
            self.slots.append(mat)
        i = self.slots.index(mat)
        new = list({f for v in made for f in v.link_faces})
        for f in new:
            f.material_index = i
            f.smooth = smooth and len(f.verts) == 4
        return new

    def box(self, mat, size, loc, rot=(0, 0, 0)):
        m = Matrix.Translation(loc) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*size, 1))
        self._tag(bmesh.ops.create_cube(self.bm, size=1, matrix=m)["verts"], mat)

    def cyl(self, mat, r, length, loc, axis="z", seg=12, r2=None, smooth=True):
        made = bmesh.ops.create_cone(self.bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r, radius2=r if r2 is None else r2,
                                     depth=length, matrix=Matrix.Translation(loc) @ AXIS[axis])["verts"]
        self._tag(made, mat, smooth)

    def tube(self, mat, a, b, r, seg=8):
        """A round bar from point a to point b (handrails, hoses, legs)."""
        a, b = Vector(a), Vector(b)
        q = (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4()
        made = bmesh.ops.create_cone(self.bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r, radius2=r, depth=(b - a).length,
                                     matrix=Matrix.Translation((a + b) / 2) @ q)["verts"]
        self._tag(made, mat, True)

    def path(self, mat, pts, r, seg=6):
        for a, b in zip(pts, pts[1:]):
            self.tube(mat, a, b, r, seg)

    def ball(self, mat, r, loc, scale=(1, 1, 1), u=10, v=6):
        made = bmesh.ops.create_uvsphere(self.bm, u_segments=u, v_segments=v, radius=r,
                                         matrix=Matrix.Translation(loc) @ Matrix.Diagonal((*scale, 1)))["verts"]
        for f in self._tag(made, mat):
            f.smooth = True

    def prism(self, mat, pts, depth, plane="xz", loc=(0, 0, 0)):
        """A flat outline (list of 2D points) given thickness: booms, cabs, buckets, bonnets."""
        h, o = depth / 2, Vector(loc)
        put = {"xz": lambda p, d: Vector((p[0], d, p[1])), "xy": lambda p, d: Vector((p[0], p[1], d)),
               "yz": lambda p, d: Vector((d, p[0], p[1]))}[plane]
        a = [self.bm.verts.new(put(p, -h) + o) for p in pts]
        b = [self.bm.verts.new(put(p, h) + o) for p in pts]
        self.bm.faces.new(a)
        self.bm.faces.new(b[::-1])
        n = len(pts)
        for i in range(n):
            j = (i + 1) % n
            self.bm.faces.new((a[j], a[i], b[i], b[j]))
        bmesh.ops.recalc_face_normals(self.bm, faces=self._tag(a + b, mat))

    def finish(self):
        me = SHARED.get(self.share)
        if me is None:
            me = bpy.data.meshes.new(f"mesh_{self.share}" if self.share else self.name)   # never the same name as an object
            self.bm.to_mesh(me)
            for m in self.slots:
                me.materials.append(m)
            if self.share:
                SHARED[self.share] = me
        self.bm.free()
        o = bpy.data.objects.new(self.name, me)
        bpy.context.scene.collection.objects.link(o)
        o.parent = self.parent
        o.location = self.loc
        return o


def sticker(name, parent, centre, size, normal, up=(0, 0, 1), share=None):
    """The NSC sticker as its own small textured square, sitting just proud of the surface it is stuck to."""
    n, u = Vector(normal).normalized(), Vector(up).normalized()
    r = u.cross(n).normalized()
    u = n.cross(r)
    c = Vector(centre) + n * 0.012
    bm = bmesh.new()
    uv = bm.loops.layers.uv.verify()
    h = size / 2
    f = bm.faces.new([bm.verts.new(c + r * sx * h + u * sy * h) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for l, t in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        l[uv].uv = t
    me = SHARED.get(share)
    if me is None:
        me = bpy.data.meshes.new(f"mesh_{share}" if share else name)
        bm.to_mesh(me)
        me.materials.append(material("sticker", 0xffffff, rough=0.45, image=os.path.join(ROOT, "ref", "nsc-sticker.png"), two_sided=True))
        if share:
            SHARED[share] = me
    bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.parent = parent
    return o


def stadium(half, r, cz, n=8):
    """Outline of a track seen from the side: two half circles joined by straight runs."""
    pts = []
    for e, a0 in ((1, -math.pi / 2), (-1, math.pi / 2)):
        for k in range(n + 1):
            a = a0 + math.pi * k / n
            pts.append((e * half + r * math.cos(a), cz + r * math.sin(a)))
    return pts


def ram(name, parent_a, at_a, parent_b, at_b, barrel, rod, r=0.09):
    """A hydraulic cylinder between two moving parts: the barrel is pinned to one, the rod to the other.

    Each half lies along its own +X, and the page script (and aim() below) points the two halves at each other.
    """
    dark, chrome = material("dark", 0x26292e, 0.6, 0.2), material("chrome", 0xcfd3d9, 0.25, 0.8)
    a, b = empty(f"ramA_{name}", parent_a, at_a), empty(f"ramB_{name}", parent_b, at_b)
    p = Part(f"ram_{name}_barrel", a)
    p.cyl(dark, r, barrel, (barrel / 2, 0, 0), "x", 10)
    p.cyl(dark, r * 1.35, r * 1.6, (0, 0, 0), "y", 8)
    p.finish()
    p = Part(f"ram_{name}_rod", b)
    p.cyl(chrome, r * 0.55, rod, (rod / 2, 0, 0), "x", 8)
    p.cyl(dark, r * 1.2, r * 1.6, (0, 0, 0), "y", 8)
    p.finish()
    return a, b


def aim(pairs):
    """Point each ram's two halves at each other for the current pose (the page script does the same every frame)."""
    bpy.context.view_layer.update()
    for a, b in pairs:
        pa, pb = a.matrix_world.translation, b.matrix_world.translation
        for o, d in ((a, pb - pa), (b, pa - pb)):
            local = o.parent.matrix_world.to_quaternion().inverted() @ d
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = local.to_track_quat("X", "Z")
    bpy.context.view_layer.update()
