"""Tracked excavator in the size and colours of NSC's 25-tonne machine: yellow body, black cab frame and undercarriage.

No maker's name or badge is modelled. The only marking is the NSC sticker on both sides of the boom, where the crew
put it on the real machine. Moving parts (named so the page script can find them):
  ex_house (turns about Z)  >  ex_boom  >  ex_stick  >  ex_bucket   (each turns about Y), ex_load (soil in the bucket)
"""
import math

from kit import Part, empty, material, ram, stadium, sticker


def build(parent=None):
    Y = material("yellow", 0xf0b323, 0.5, 0.1)
    BK = material("black", 0x17191c, 0.7)
    DK = material("dark", 0x26292e, 0.6, 0.2)
    TR = material("track", 0x3b3531, 0.85, 0.3)
    GL = material("glass", 0x16242f, 0.1, 0.0, alpha=0.5)
    LT = material("lamp", 0xf7f3e3, 0.3)
    SOIL = material("soil", 0x6a5136, 0.95)

    root = empty("excavator", parent)

    # undercarriage: two tracks with pads, sprockets, idlers and rollers, joined by the car body and slew ring
    u = Part("ex_under", root)
    for s in (-1, 1):
        y = s * 1.2
        u.prism(TR, stadium(1.8, 0.45, 0.47, 7), 0.6, "xz", (0, y, 0))
        u.prism(BK, stadium(1.75, 0.2, 0.47, 4), 0.5, "xz", (0, y + s * 0.09, 0))            # track frame
        for i in range(10):                                                                    # track pads, top and bottom runs
            x = -1.8 + i * 0.4
            u.box(DK, (0.09, 0.62, 0.05), (x, y, 0.94))
            u.box(DK, (0.09, 0.62, 0.05), (x, y, 0.015))
        for e in (-1, 1):                                                                      # pads round the ends
            for k in range(1, 5):
                a = -math.pi / 2 + k * math.pi / 5
                u.box(DK, (0.07, 0.62, 0.07), (e * (1.8 + 0.47 * math.cos(a)), y, 0.47 + 0.47 * math.sin(a)), (0, -e * a, 0))
            u.cyl(DK, 0.34, 0.66, (e * 1.8, y, 0.47), "y", 12)                                  # sprocket / idler
            u.cyl(BK, 0.13, 0.7, (e * 1.8, y, 0.47), "y", 8)
        for i in range(6):
            u.cyl(DK, 0.1, 0.64, (-1.25 + i * 0.5, y, 0.19), "y", 8)                            # bottom rollers
        for x in (-0.7, 0.7):
            u.cyl(DK, 0.08, 0.64, (x, y, 0.76), "y", 8)                                         # carrier rollers
    u.box(BK, (1.9, 1.9, 0.42), (0, 0, 0.6))                                                    # car body
    u.box(BK, (0.5, 2.3, 0.3), (0.7, 0, 0.55))
    u.box(BK, (0.5, 2.3, 0.3), (-0.7, 0, 0.55))
    u.cyl(DK, 0.78, 0.16, (0, 0, 0.97), "z", 16)                                                # slew ring
    u.finish()

    # upper structure: turns on the slew ring
    house = empty("ex_house", root, (0, 0, 1.05))
    h = Part("ex_house_body", house)
    h.prism(BK, [(1.55, -1.45), (1.55, 1.45), (-1.2, 1.45), (-1.72, 0.95), (-1.72, -0.95), (-1.2, -1.45)], 0.25, "xy", (0, 0, 0.125))
    h.prism(Y, [(-1.0, 1.43), (-1.28, 1.43), (-1.8, 0.9), (-1.8, -0.9), (-1.28, -1.43), (-1.0, -1.43)], 1.0, "xy", (0, 0, 0.75))   # counterweight
    h.box(Y, (1.3, 2.84, 1.05), (-0.37, 0, 0.775))                                              # engine bay
    h.box(DK, (1.18, 2.6, 0.06), (-0.37, 0, 1.33))                                              # engine cover
    h.box(DK, (0.5, 0.9, 0.05), (-0.45, -0.5, 1.38))
    for i in range(5):                                                                          # cooling louvres, both sides
        z = 0.55 + i * 0.13
        h.box(BK, (0.85, 0.03, 0.05), (-0.42, -1.425, z))
        h.box(BK, (0.5, 0.03, 0.05), (-0.6, 1.425, z))
    h.box(BK, (0.03, 0.02, 0.85), (0.02, 1.43, 0.78))                                           # service door seam
    h.box(Y, (1.25, 0.86, 0.72), (0.9, -0.99, 0.61))                                            # tank and tool box beside the boom
    h.box(DK, (1.15, 0.78, 0.04), (0.9, -0.99, 0.99))
    for z in (0.42, 0.68):                                                                      # steps
        h.box(BK, (0.36, 0.05, 0.04), (1.2, -1.45, z))
    h.path(BK, [(1.5, -1.38, 1.0), (1.5, -1.38, 1.6), (0.32, -1.38, 1.6), (0.32, -1.38, 1.3)], 0.022)   # handrail
    h.path(BK, [(0.25, -1.36, 1.36), (0.25, -1.36, 1.75), (-0.95, -1.36, 1.75), (-0.95, -1.36, 1.36)], 0.022)
    h.cyl(DK, 0.07, 0.5, (-0.75, -0.75, 1.6), "z", 8)                                           # exhaust
    h.cyl(BK, 0.085, 0.1, (-0.75, -0.75, 1.88), "z", 8)
    h.box(BK, (0.55, 0.62, 0.6), (0.95, -0.12, 0.52))                                           # boom foot
    # cab on the left: yellow lower panel, black frame, glass all round, seat inside
    h.box(Y, (1.2, 1.02, 0.42), (0.95, 0.89, 0.46))
    for x in (0.38, 1.52):
        for y in (0.41, 1.37):
            h.box(BK, (0.07, 0.07, 1.3), (x, y, 1.32))
    h.box(BK, (0.05, 0.05, 1.3), (0.98, 1.38, 1.32))                                            # door post
    h.box(BK, (1.28, 1.1, 0.08), (0.95, 0.89, 2.0))                                             # roof
    h.box(BK, (1.2, 1.02, 0.05), (0.95, 0.89, 0.69))
    h.box(GL, (0.02, 0.9, 1.25), (1.53, 0.89, 1.33))
    h.box(GL, (0.02, 0.9, 1.25), (0.37, 0.89, 1.33))
    h.box(GL, (1.08, 0.02, 1.25), (0.95, 1.385, 1.33))
    h.box(GL, (1.08, 0.02, 1.25), (0.95, 0.395, 1.33))
    h.box(BK, (0.46, 0.46, 0.1), (0.78, 0.89, 0.86))                                            # seat
    h.box(BK, (0.1, 0.46, 0.6), (0.56, 0.89, 1.18))
    for y in (0.6, 1.18):
        h.box(LT, (0.06, 0.16, 0.1), (1.57, y, 2.06))                                           # work lights
    h.box(BK, (0.04, 0.1, 0.28), (1.6, 1.5, 1.5))                                               # mirror
    h.finish()

    # boom: pinned at the foot, banana shaped, with the NSC sticker on both sides toward the stick end
    boom = empty("ex_boom", house, (0.95, -0.12, 0.72))
    b = Part("ex_boom_body", boom)
    b.prism(Y, [(-0.25, -0.28), (0.3, -0.33), (2.3, 0.35), (5.5, -0.2), (5.75, -0.05), (5.75, 0.12), (5.5, 0.22), (2.75, 1.12),
                (2.2, 1.1), (-0.1, 0.33), (-0.3, 0.1)], 0.46, "xz")
    for x, z in ((0, 0), (5.6, 0)):
        b.cyl(DK, 0.17, 0.54, (x, 0, z), "y", 10)                                               # pins
    b.box(DK, (0.3, 0.74, 0.22), (2.35, 0, 0.45))                                               # boom cylinder lugs
    b.box(DK, (0.36, 0.2, 0.24), (2.9, 0, 1.18))                                                # stick cylinder lug
    for y in (-0.12, 0.12):                                                                     # hoses along the top
        b.path(BK, [(0.1, y, 0.42), (2.3, y, 1.16), (2.8, y, 1.18)], 0.025, 5)
        b.path(BK, [(3.6, y, 0.9), (5.3, y, 0.33)], 0.025, 5)
    b.finish()
    for s in (-1, 1):
        sticker(f"ex_boom_sticker_{'L' if s > 0 else 'R'}", boom, (3.95, s * 0.23, 0.4), 0.5, (0, s, 0), (0.28, 0, 0.96))

    stick = empty("ex_stick", boom, (5.6, 0, 0))
    st = Part("ex_stick_body", stick)
    st.prism(Y, [(-0.78, 0.2), (-0.62, 0.44), (0, 0.38), (0.5, 0.3), (2.9, 0.13), (3.02, 0), (2.9, -0.13), (0.3, -0.25), (-0.2, -0.15)], 0.36, "xz")
    st.cyl(DK, 0.13, 0.44, (2.9, 0, 0), "y", 10)
    st.cyl(DK, 0.1, 0.42, (-0.65, 0, 0.3), "y", 8)
    st.box(DK, (0.3, 0.18, 0.2), (0.45, 0, 0.36))
    st.path(BK, [(0.1, 0.1, 0.4), (2.3, 0.1, 0.2)], 0.02, 5)
    st.finish()

    # bucket: curved shell, side plates, teeth. It hangs below its pin with the opening toward the machine.
    bucket = empty("ex_bucket", stick, (2.9, 0, 0))
    outer = [(0, 0.1), (0.45, -0.05), (0.75, -0.5), (0.7, -1.0), (0.35, -1.3), (-0.15, -1.36)]
    cx, cz = 0.22, -0.62
    inner = [(cx + (x - cx) * 0.88, cz + (z - cz) * 0.88) for x, z in outer]
    bk = Part("ex_bucket_body", bucket)
    bk.prism(DK, outer + inner[::-1], 0.9, "xz")
    for s in (-1, 1):
        bk.prism(Y, outer, 0.05, "xz", (0, s * 0.47, 0))
    for i in range(5):
        bk.box(LT, (0.24, 0.08, 0.05), (-0.26, -0.36 + i * 0.18, -1.37), (0, -0.12, 0))            # teeth
    bk.box(DK, (0.3, 0.34, 0.22), (0.3, 0, 0.14))
    bk.finish()
    load = Part("ex_load", bucket)
    load.ball(SOIL, 0.42, (0.22, 0, -0.72), (1.0, 0.95, 0.9), 8, 5)
    load.finish()

    rams = [ram("boomL", house, (1.47, 0.21, 0.5), boom, (2.35, 0.33, 0.45), 1.45, 1.45, 0.1),
            ram("boomR", house, (1.47, -0.45, 0.5), boom, (2.35, -0.33, 0.45), 1.45, 1.45, 0.1),
            ram("stick", boom, (2.9, 0, 1.2), stick, (-0.65, 0, 0.3), 2.0, 1.7, 0.1),
            ram("bucket", stick, (0.45, 0, 0.42), bucket, (0.42, 0, 0.2), 1.6, 1.5, 0.08)]
    return {"root": root, "house": house, "boom": boom, "stick": stick, "bucket": bucket, "rams": rams}
