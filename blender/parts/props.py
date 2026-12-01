"""Things around the work zone: traffic cones, barricades, a trench box (shoring), the spoil pile and a length of pipe."""
import math
import random

import bpy
from kit import Part, empty, material


def cones(parent, spots):
    OR = material("cone", 0xff5a1f, 0.6)
    WH = material("white", 0xf4f5f6, 0.5)
    BK = material("black", 0x17191c, 0.7)
    group = empty("cones", parent)
    p = Part("cone_1", group, (*spots[0], 0), share="cone")
    p.box(BK, (0.38, 0.38, 0.035), (0, 0, 0.018))
    p.cyl(OR, 0.14, 0.7, (0, 0, 0.385), "z", 10, r2=0.03)
    p.cyl(WH, 0.098, 0.13, (0, 0, 0.44), "z", 10, r2=0.076)
    first = p.finish()
    for i, (x, y) in enumerate(spots[1:], 2):
        o = bpy.data.objects.new(f"cone_{i}", first.data)       # same mesh, placed again
        bpy.context.scene.collection.objects.link(o)
        o.parent, o.location = group, (x, y, 0)
    return group


def barricade(name, parent, loc, yaw=0.0):
    OR = material("cone", 0xff5a1f, 0.6)
    WH = material("white", 0xf4f5f6, 0.5)
    DK = material("dark", 0x26292e, 0.6, 0.2)
    p = Part(name, parent, loc, share="barricade")
    for y in (-0.85, 0.85):
        p.tube(DK, (-0.3, y, 0), (0, y, 1.0), 0.025, 6)
        p.tube(DK, (0.3, y, 0), (0, y, 1.0), 0.025, 6)
    for z in (0.5, 0.88):
        for i in range(6):
            p.box(OR if i % 2 == 0 else WH, (0.03, 0.3, 0.2), (0, -0.75 + i * 0.3, z))
    o = p.finish()
    o.rotation_euler = (0, 0, yaw)
    return o


def trench_box(parent, loc):
    ST = material("shoring", 0x6f7885, 0.55, 0.5)
    DK = material("dark", 0x26292e, 0.6, 0.2)
    p = Part("trenchbox", parent, loc)
    for y in (-0.62, 0.62):
        p.box(ST, (3.0, 0.1, 2.5), (0, y, -0.95))
        p.box(DK, (3.0, 0.14, 0.12), (0, y, 0.24))                                              # top edge
        p.box(DK, (3.0, 0.14, 0.2), (0, y, -2.1))                                               # cutting edge
        for x in (-1.2, 1.2):
            p.box(DK, (0.16, 0.16, 2.3), (x, y * 1.1, -0.95))                                   # end posts
    for x in (-1.2, 1.2):
        for z in (-0.15, -1.7):
            p.cyl(ST, 0.075, 1.14, (x, 0, z), "y", 8)                                           # spreaders
    return p.finish()


def spoil(parent, loc):
    SOIL = material("soil", 0x6a5136, 0.95)
    random.seed(7)
    p = Part("spoil", parent, loc)
    p.cyl(SOIL, 1.5, 0.95, (0, 0, 0.47), "z", 9, r2=0.3, smooth=False)
    p.cyl(SOIL, 0.9, 0.6, (1.1, 0.5, 0.3), "z", 7, r2=0.2, smooth=False)
    for v in p.bm.verts:                                                                        # rough it up a little
        if v.co.z > 0.05:
            v.co.x += random.uniform(-0.12, 0.12)
            v.co.y += random.uniform(-0.12, 0.12)
            v.co.z += random.uniform(-0.08, 0.08)
    return p.finish()


def pipe_length(parent, loc):
    PIPE = material("pipe", 0x2fbf6a, 0.5)             # storm green, the same colour code as the mains in the scene
    WOOD = material("wood", 0xb08a55, 0.8)
    DK = material("dark", 0x26292e, 0.6, 0.2)
    p = Part("pipe_length", parent, loc)
    p.cyl(PIPE, 0.2, 3.2, (0, 0, 0.32), "x", 14)
    p.cyl(PIPE, 0.235, 0.3, (1.5, 0, 0.32), "x", 14)                                            # bell end
    p.cyl(DK, 0.17, 3.22, (0, 0, 0.32), "x", 10)                                                # dark bore
    for x in (-1.0, 1.0):
        p.box(WOOD, (0.14, 0.7, 0.12), (x, 0, 0.06))
    return p.finish()
