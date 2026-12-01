"""Tandem-axle dump truck with a conventional cab. NSC sticker on both doors and both sides of the box.

Built in plain white until Hamid sends a photo of the real truck; the body colour is the one value BODY below.
Moving parts: tr_box (tips about Y at the rear hinge), tr_load (soil in the box), tr_axle_f / tr_axle_r1 / tr_axle_r2 (wheels).
"""
from kit import Part, empty, material, sticker

BODY = 0xeef0f3


def build(parent=None):
    W = material("truck_body", BODY, 0.45, 0.1)
    BX = material("truck_box", 0xaeb4bd, 0.55, 0.3)
    BK = material("black", 0x17191c, 0.7)
    DK = material("dark", 0x26292e, 0.6, 0.2)
    CH = material("chrome", 0xcfd3d9, 0.25, 0.8)
    GL = material("glass", 0x16242f, 0.1, 0.0, alpha=0.5)
    LT = material("lamp", 0xf7f3e3, 0.3)
    RD = material("tail", 0xc5281c, 0.4)
    SOIL = material("soil", 0x6a5136, 0.95)

    root = empty("truck", parent)
    b = Part("tr_body", root)
    for y in (-0.42, 0.42):
        b.box(DK, (7.5, 0.12, 0.24), (-0.15, y, 0.95))                                          # frame rails
    for x in (-3.5, -2.5, -0.6, 0.6):
        b.box(DK, (0.1, 0.9, 0.16), (x, 0, 0.95))                                               # cross members
    # bonnet, grille, bumper, lights
    b.prism(W, [(2.2, 1.1), (3.82, 1.1), (3.85, 1.8), (3.7, 1.92), (2.2, 2.08)], 1.6, "xz")
    b.box(CH, (0.06, 1.25, 0.72), (3.86, 0, 1.47))
    for i in range(6):
        b.box(DK, (0.07, 1.15, 0.03), (3.87, 0, 1.2 + i * 0.11))
    b.box(CH, (0.28, 2.44, 0.3), (3.97, 0, 0.85))
    for y in (-0.92, 0.92):
        b.box(LT, (0.08, 0.26, 0.2), (3.84, y, 1.42))
        b.prism(W, [(2.05, 1.05), (2.2, 1.3), (2.5, 1.42), (3.0, 1.42), (3.4, 1.3), (3.6, 1.05), (3.6, 1.22), (3.42, 1.42),
                    (3.0, 1.54), (2.5, 1.54), (2.12, 1.4)], 0.42, "xz", (0, y * 1.14, 0))             # front fenders
        b.box(BK, (0.5, 0.36, 0.05), (1.55, y * 1.2, 0.72))                                     # cab steps
        b.box(BK, (0.5, 0.36, 0.05), (1.55, y * 1.2, 1.0))
        b.cyl(CH, 0.27, 1.0, (0.3, y * 0.9, 0.74), "x", 12)                                    # fuel tanks
        b.cyl(CH, 0.07, 2.0, (0.86, y * 1.08, 2.25), "z", 8)                                     # exhaust stacks
        b.path(BK, [(2.2, y * 1.25, 2.2), (2.3, y * 1.52, 2.2)], 0.02, 5)                         # mirror arm
        b.box(BK, (0.05, 0.14, 0.42), (2.3, y * 1.52, 2.3))
        b.box(BK, (0.02, 0.62, 0.6), (-3.92, y * 0.95, 0.55))                                   # mud flaps
        b.box(RD, (0.05, 0.3, 0.12), (-3.95, y * 0.85, 1.0))                                    # tail lights
    # cab: body below the belt line, glass above, roof with visor
    b.box(W, (1.27, 2.3, 0.92), (1.565, 0, 1.56))
    b.box(W, (1.33, 2.3, 0.12), (1.595, 0, 2.94))
    b.box(W, (0.08, 2.3, 0.86), (0.97, 0, 2.45))
    b.box(W, (0.28, 2.3, 0.06), (2.33, 0, 2.86))
    for y in (-1.11, 1.11):
        b.box(W, (0.09, 0.08, 0.86), (2.15, y, 2.45))
        b.box(W, (0.09, 0.08, 0.86), (1.3, y, 2.45))
        b.box(GL, (0.76, 0.03, 0.8), (1.725, y * 1.02, 2.45))
        b.box(GL, (0.24, 0.03, 0.8), (1.14, y * 1.02, 2.45))
        b.box(BK, (0.16, 0.03, 0.05), (1.3, y * 1.045, 1.9))                                    # door handle
        b.box(DK, (0.02, 0.02, 0.9), (2.12, y * 1.04, 1.56))                                    # door seams
        b.box(DK, (0.02, 0.02, 0.9), (1.03, y * 1.04, 1.56))
    b.box(GL, (0.04, 2.1, 0.8), (2.19, 0, 2.45))
    b.box(GL, (0.03, 1.2, 0.5), (0.95, 0, 2.5))
    for y in (-0.7, -0.35, 0, 0.35, 0.7):
        b.box(LT, (0.08, 0.1, 0.05), (2.2, y, 3.02))                                            # roof marker lights
    b.finish()
    for s in (-1, 1):
        sticker(f"tr_door_sticker_{'L' if s > 0 else 'R'}", root, (1.6, s * 1.15, 1.52), 0.6, (0, s, 0))

    # dump box on its rear hinge, with ribs, cab shield and tailgate
    box = empty("tr_box", root, (-3.7, 0, 1.2))
    d = Part("tr_box_body", box)
    d.box(BX, (4.5, 2.5, 0.1), (2.05, 0, 0.05))
    d.box(BX, (0.08, 2.5, 1.45), (4.3, 0, 0.775))
    d.box(BX, (1.05, 2.5, 0.08), (4.8, 0, 1.52))                                                # cab shield
    d.box(BX, (0.08, 2.42, 1.25), (-0.2, 0, 0.72))                                              # tailgate
    for y in (-1.21, 1.21):
        d.box(BX, (4.5, 0.08, 1.3), (2.05, y, 0.75))
        d.box(BX, (4.6, 0.16, 0.1), (2.05, y, 1.43))                                            # top rail
        for x in (0.3, 1.05, 1.8, 2.55, 3.3, 4.05):
            d.box(BX, (0.1, 0.06, 1.3), (x, y * 1.045, 0.75))                                   # side ribs
        d.box(DK, (0.1, 0.06, 0.3), (-0.2, y * 0.98, 1.5))                                      # tailgate hinges
    for y in (-0.6, 0, 0.6):
        d.box(BX, (0.06, 0.1, 1.25), (-0.26, y, 0.72))
    d.finish()
    for s in (-1, 1):
        sticker(f"tr_box_sticker_{'L' if s > 0 else 'R'}", box, (2.175, s * 1.25, 0.72), 0.6, (0, s, 0))
    load = Part("tr_load", box, (2.0, 0, 0.1))
    load.ball(SOIL, 1.0, (0, 0, 0.75), (2.05, 1.12, 0.78), 10, 5)
    load.finish()

    # wheels: single fronts, dual rears
    for name, x, wide, off in (("f", 2.78, 0.32, 1.06), ("r1", -1.95, 0.62, 0.93), ("r2", -3.2, 0.62, 0.93)):
        ax = empty(f"tr_axle_{name}", root, (x, 0, 0.52))
        w = Part(f"tr_wheel_{name}", ax, share="tr_wheel_front" if name == "f" else "tr_wheel_rear")
        w.cyl(DK, 0.07, off * 2, (0, 0, 0), "y", 6)
        for y in (-off, off):
            w.cyl(BK, 0.52, wide, (0, y, 0), "y", 14)
            w.cyl(CH, 0.26, wide + 0.04, (0, y, 0), "y", 10)
            w.box(DK, (0.36, wide + 0.06, 0.07), (0, y, 0))                                     # hub bar, so the turning shows
        w.finish()
    return {"root": root, "box": box}
