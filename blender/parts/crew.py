"""Schematic crew figure: no face, white hard hat, royal blue NSC vest with yellow-green reflective stripes,
and the NSC sticker on the back of the vest. Simple on purpose, like the rest of the street model.

Moving parts per figure (n = its name): n_torso (bends at the hip, about Y), n_armL and n_armR (swing at the shoulder, about Y).
"""
from kit import Part, empty, material, sticker


def build(name, parent=None, seated=False, tool=None):
    VEST = material("vest", 0x1c4fc4, 0.7)
    STRIPE = material("stripe", 0xd8f23c, 0.5)
    HAT = material("hardhat", 0xf4f5f6, 0.4)
    BODY = material("figure", 0xc8c1b6, 0.8)          # neutral mannequin tone
    SLEEVE = material("sleeve", 0x4b5261, 0.8)
    LEG = material("trousers", 0x2f3542, 0.85)
    BK = material("black", 0x17191c, 0.7)
    WOOD = material("wood", 0xb08a55, 0.8)
    DK = material("dark", 0x26292e, 0.6, 0.2)

    root = empty(name, parent)
    legs = Part(f"{name}_legs", root, share=None if seated else "crew_legs")
    hip = 0.92
    if seated:                                         # origin is the seat: thighs forward, shins down
        hip = 0.08
        for y in (-0.1, 0.1):
            legs.tube(LEG, (0, y, 0.08), (0.42, y, 0.08), 0.08)
            legs.tube(LEG, (0.42, y, 0.08), (0.46, y, -0.36), 0.07)
            legs.box(BK, (0.26, 0.11, 0.09), (0.5, y, -0.38))
    else:
        for y in (-0.1, 0.1):
            legs.tube(LEG, (0, y, 0.09), (0, y, hip), 0.08)
            legs.box(BK, (0.27, 0.115, 0.09), (0.04, y, 0.045))
    legs.box(LEG, (0.2, 0.36, 0.16), (0, 0, hip))
    legs.finish()

    torso = empty(f"{name}_torso", root, (0, 0, hip))
    t = Part(f"{name}_body", torso, share="crew_body")
    t.box(VEST, (0.24, 0.4, 0.56), (0, 0, 0.33))
    t.box(STRIPE, (0.25, 0.41, 0.06), (0, 0, 0.16))                                             # waist band
    for y in (-0.135, 0.135):
        t.box(STRIPE, (0.25, 0.055, 0.43), (0, y, 0.4))                                         # shoulder stripes, front and back
    t.box(SLEEVE, (0.2, 0.5, 0.1), (0, 0, 0.553))                                                # shoulders
    t.cyl(BODY, 0.05, 0.1, (0, 0, 0.64), "z", 8)
    t.ball(BODY, 0.115, (0, 0, 0.77), (1, 1, 1.08), 10, 6)                                      # head
    t.ball(HAT, 0.135, (0, 0, 0.83), (1.08, 1, 0.72), 10, 6)                                    # hard hat shell
    t.cyl(HAT, 0.165, 0.018, (0.035, 0, 0.815), "z", 12)                                        # brim
    t.finish()
    sticker(f"{name}_vest_sticker", torso, (-0.12, 0, 0.42), 0.18, (-1, 0, 0), share="crew_vest_sticker")

    arms = {}
    for side, y in (("L", 0.26), ("R", -0.26)):
        a = empty(f"{name}_arm{side}", torso, (0, y, 0.55))
        p = Part(f"{name}_arm{side}_body", a, share=None if tool and side == "R" else "crew_arm")
        p.tube(SLEEVE, (0, 0, 0.02), (0, 0, -0.52), 0.055)
        p.ball(BODY, 0.06, (0, 0, -0.58), u=8, v=5)
        if tool == "shovel" and side == "R":
            p.tube(WOOD, (0.0, 0, -0.3), (0.32, 0, -1.42), 0.02, 6)
            p.box(DK, (0.03, 0.2, 0.3), (0.36, 0, -1.55), (0, -0.28, 0))
        p.finish()
        arms[side] = a
    return {"root": root, "torso": torso, "armL": arms["L"], "armR": arms["R"]}
