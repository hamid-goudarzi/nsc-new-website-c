"""Things around the work zone: the shored trench, caution tape, traffic cones, barricades, flagger paddles, passing cars and a length of pipe."""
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


def trench(parent, x0, x1, y, width=1.36, depth=3.5):
    """The open cut along the storm main: soil walls and a bedded floor, held by two trench boxes, with a ladder out.

    Its materials are named trench_* so the page script can keep the trench on show while the machines step aside.
    The matching opening in the road surface is cut by the page script (TRENCH in scripts/under3d.src.mjs).
    """
    WALL = material("trench_wall", 0x57432d, 0.95)
    BED = material("trench_bed", 0x8d8f8c, 0.9)
    ST = material("trench_steel", 0x6f7885, 0.55, 0.5)
    DK = material("trench_dark", 0x26292e, 0.6, 0.2)
    LAD = material("trench_ladder", 0xf2c230, 0.5, 0.3)
    EDGE = material("trench_edge", 0xe9edf2, 0.7)
    group = empty("trench", parent)
    h, cx, ln = width / 2, (x0 + x1) / 2, x1 - x0
    p = Part("trench_cut", group)
    for s in (-1, 1):
        p.box(WALL, (ln, 0.06, depth), (cx, y + s * (h + 0.03), -depth / 2))
        p.box(EDGE, (ln + 0.2, 0.07, 0.03), (cx, y + s * (h + 0.1), 0.012))                      # sawcut line in the asphalt
    for x in (x0 - 0.03, x1 + 0.03):
        p.box(WALL, (0.06, width, depth), (x, y, -depth / 2))
        p.box(EDGE, (0.07, width + 0.27, 0.03), (x + (0.07 if x > cx else -0.07), y, 0.012))
    p.box(BED, (ln, width, 0.12), (cx, y, -depth + 0.06))                                         # pipe bedding
    p.finish()
    plate = depth - 0.15
    for i, bx in enumerate((x0 + 1.65, x0 + 4.8)):                                                # two 3 m trench boxes, end to end
        b = Part(f"trenchbox_{i + 1}", group, (bx, y, 0), share="trenchbox")
        for s in (-1, 1):
            yy = s * (h - 0.07)
            b.box(ST, (3.0, 0.1, plate), (0, yy, 0.25 - plate / 2))
            b.box(DK, (3.0, 0.14, 0.12), (0, yy, 0.25))
            b.box(DK, (3.0, 0.14, 0.2), (0, yy, 0.25 - plate + 0.1))
            for x in (-1.2, 1.2):
                b.box(DK, (0.16, 0.14, plate - 0.2), (x, yy * 0.93, 0.25 - plate / 2))
        for x in (-1.2, 1.2):
            for z in (-0.3, -1.5, -2.7):
                b.cyl(ST, 0.075, width - 0.2, (x, 0, z), "y", 8)                                  # spreaders
        b.finish()
    lad = Part("trench_ladder", group, (x0 + 0.55, y - h + 0.22, 0))
    for s in (-1, 1):
        lad.tube(LAD, (s * 0.2, 0, -depth + 0.1), (s * 0.2, -0.1, 1.0), 0.025, 6)
    for k in range(13):
        z = -depth + 0.35 + k * 0.32
        lad.tube(LAD, (-0.2, -0.1 * (z + depth) / (depth + 1), z), (0.2, -0.1 * (z + depth) / (depth + 1), z), 0.018, 5)
    lad.finish()
    return group


def tape(parent, runs):
    """Caution tape on delineator posts. runs: lists of (x, y) points; a post stands at each point, tape runs between."""
    OR = material("cone", 0xff5a1f, 0.6)
    WH = material("white", 0xf4f5f6, 0.5)
    BK = material("black", 0x17191c, 0.7)
    TAPE = material("tape", 0xffd21a, 0.55, two_sided=True)
    p = Part("tape", parent)
    seen = set()
    for run in runs:
        for x, y in run:
            if (x, y) in seen:
                continue
            seen.add((x, y))
            p.cyl(BK, 0.17, 0.05, (x, y, 0.025), "z", 8)
            p.cyl(OR, 0.04, 1.05, (x, y, 0.55), "z", 8)
            p.cyl(WH, 0.045, 0.1, (x, y, 0.9), "z", 8)
        for (ax, ay), (bx, by) in zip(run, run[1:]):
            ln, yaw = math.hypot(bx - ax, by - ay), math.atan2(by - ay, bx - ax)
            for z in (0.98, 0.62):                                                               # two lines of tape
                p.box(TAPE, (ln, 0.012, 0.075), ((ax + bx) / 2, (ay + by) / 2, z), (0, 0, yaw))
    return p.finish()


def paddle(name, parent, loc):
    """A flagger's STOP / SLOW paddle: red face one way, orange the other. The page script turns it about its pole."""
    RED = material("stop", 0xd42a20, 0.5)
    SLOW = material("slow", 0xff8a1f, 0.5)
    WH = material("white", 0xf4f5f6, 0.5)
    DK = material("dark", 0x26292e, 0.6, 0.2)
    o = empty(name, parent, loc)
    p = Part(name + "_sign", o, share="paddle")
    p.cyl(DK, 0.018, 1.95, (0, 0, 0.975), "z", 6)
    p.cyl(WH, 0.26, 0.016, (0, 0, 2.1), "x", 8)                                                  # white rim
    p.cyl(RED, 0.225, 0.012, (0.012, 0, 2.1), "x", 8)
    p.cyl(SLOW, 0.225, 0.012, (-0.012, 0, 2.1), "x", 8)
    p.finish()
    return o


def car(name, parent, colour):
    """A plain passing car, no make: body, glass, wheels and lamps."""
    BODY = material(name + "_paint", colour, 0.4, 0.3)
    BK = material("black", 0x17191c, 0.7)
    GL = material("glass", 0x16242f, 0.1, 0.0, alpha=0.5)
    LT = material("lamp", 0xf7f3e3, 0.3)
    RD = material("tail", 0xc5281c, 0.4)
    o = empty(name, parent)
    p = Part(name + "_body", o)
    p.prism(BODY, [(-2.15, 0.3), (2.1, 0.3), (2.2, 0.62), (1.95, 0.82), (-2.05, 0.9), (-2.2, 0.7)], 1.78, "xz")
    p.prism(GL, [(-1.6, 0.88), (0.95, 0.84), (0.35, 1.36), (-1.1, 1.38)], 1.6, "xz")
    p.box(BODY, (1.5, 1.62, 0.06), (-0.38, 0, 1.4))
    for x in (-1.4, 1.38):
        for y in (-0.82, 0.82):
            p.cyl(BK, 0.33, 0.24, (x, y, 0.33), "y", 12)
    for y in (-0.62, 0.62):
        p.box(LT, (0.05, 0.36, 0.12), (2.17, y, 0.66))
        p.box(RD, (0.05, 0.36, 0.1), (-2.19, y, 0.74))
    p.finish()
    return o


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
