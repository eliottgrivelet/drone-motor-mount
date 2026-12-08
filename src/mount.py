"""Clamp-on motor mount for a T-Motor MN3508 on a 16 mm carbon tube.

Machined from 6061-T6 aluminium.
Check: cad model dfm "$ID" --process cnc --material aluminum

Coordinates: the motor sits on the top face (z = 0, centred on the origin) and
the tube runs along X under it.
"""
import math

import build123d as bd
from cad import model

# Motor (T-Motor drawing): 4 x M3 on a 25 mm circle, shaft end in the middle.
MOTOR_BOLT_CIRCLE = 25.0
M3_CLEARANCE = 3.4
SHAFT_CLEARANCE = 10.0

# Tube
TUBE_OD = 16.0


def mount_v1(plate=46.0, plate_t=6.0, wall=5.0, clamp_len=30.0, ear=8.0, slit=2.5,
             outline="rect", disc_d=44.0, side_pocket=0.0, round_block=False, joint_fillet=0.0):
    """Version 1: a flat plate with a solid clamp block under its back half. Deliberately chunky.

    The motor sits on the front of the plate, with nothing under it, so its four screws
    go in from below. The clamp block sits behind the motor, and the tube runs along X
    from the back (-X) and stops at the block's front face.
    """
    bore_r = TUBE_OD / 2
    tube_z = -(plate_t + wall + bore_r)          # tube axis height
    block_w = TUBE_OD + 2 * wall                 # across the tube (Y)
    block_bottom = tube_z - bore_r - ear         # ears under the tube carry the clamp screws
    block_h = -plate_t - block_bottom
    block_x = -(plate / 2 + clamp_len / 2)       # block centre, behind the motor

    length = plate + clamp_len
    if outline == "rect":
        # Plate: the motor square in front, running back over the clamp block
        top = bd.Pos(plate / 2 - length / 2, 0, 0) * bd.Box(
            length, plate, plate_t, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MAX))
        top = top.fillet(3.0, top.edges().filter_by(bd.Axis.Z))
    else:
        # Plate: a disc just bigger than the motor, narrowing smoothly to the
        # clamp block's width behind it (the hull of the two shapes)
        disc = bd.Circle(disc_d / 2)
        m = joint_fillet + 0.5 if joint_fillet > 0 else 0.0   # overhang, so the fillet has room all the way round
        tail = bd.Pos(block_x, 0) * bd.RectangleRounded(clamp_len + 2 * m, block_w + 2 * m, 3.0 + m)
        outline_2d = bd.make_hull((disc + tail).edges())
        top = bd.extrude(bd.Pos(0, 0, -plate_t) * outline_2d, plate_t)

    # Clamp block under the back of the plate
    block = bd.Pos(block_x, 0, -plate_t) * bd.Box(
        clamp_len, block_w, block_h, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MAX))
    if round_block:
        # Round its vertical corners to match the plate's, so nothing sticks out
        block = block.fillet(3.0, block.edges().filter_by(bd.Axis.Z))
    body = (top + block).clean()

    # Fillet the inside corner where the underside of the plate meets the block.
    # A sharp corner there is where the stress peaks (and where FEA can't settle on a value).
    if joint_fillet > 0:
        z = -plate_t
        x0, x1 = block_x - clamp_len / 2, block_x + clamp_len / 2
        joint = [e for e in body.edges()
                 if all(abs(v.Z - z) < 1e-6 and x0 - 0.01 <= v.X <= x1 + 0.01 and abs(v.Y) <= block_w / 2 + 0.01
                        for v in (e @ 0, e @ 0.5, e @ 1))]
        body = body.fillet(joint_fillet, joint)

    # Side pockets: a shallow pocket in each side face of the block, leaving a
    # 3 mm frame at the front and back and the screw ears under the tube solid
    if side_pocket > 0:
        p_top = -plate_t - max(1.5, joint_fillet + 1.0)
        p_bottom = tube_z - bore_r
        for s in (1, -1):
            pocket = bd.Box(clamp_len - 6, side_pocket * 2, p_top - p_bottom)
            pocket = pocket.fillet(3.0, pocket.edges().filter_by(bd.Axis.Y))
            body -= bd.Pos(block_x, s * block_w / 2, (p_top + p_bottom) / 2) * pocket

    # Tube bore along X, and the slit from the bore down through the ears
    bore = bd.Pos(block_x, 0, tube_z) * bd.Rot(0, 90, 0) * bd.Cylinder(bore_r, clamp_len + 2)
    cut = bd.Pos(block_x, 0, block_bottom) * bd.Box(
        clamp_len + 2, slit, tube_z - block_bottom, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    body = body - bore - cut

    # Two M3 clamp screws across the slit, through the ears
    screw_z = block_bottom + ear / 2
    for x in (block_x - clamp_len / 4, block_x + clamp_len / 4):
        body -= bd.Pos(x, 0, screw_z) * bd.Rot(90, 0, 0) * bd.Cylinder(M3_CLEARANCE / 2, block_w + 2)

    # Motor holes: 4 x M3 on the bolt circle, at 45 degrees to the tube, plus the shaft hole
    r = MOTOR_BOLT_CIRCLE / 2
    for a in (45, 135, 225, 315):
        x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        body -= bd.Pos(x, y, -plate_t / 2) * bd.Cylinder(M3_CLEARANCE / 2, plate_t + 2)
    body -= bd.Pos(0, 0, -plate_t / 2) * bd.Cylinder(SHAFT_CLEARANCE / 2, plate_t + 2)

    from bd_materials import metals
    from bd_materials.processes import machined
    body.material = metals.aluminum(process=machined())
    body.label = "mount"
    body.color = "#9aa6b2"
    return body


@model
def mount_v1_model():
    return mount_v1()


@model
def mount_v2_model():
    """Version 2: plate 6 -> 3 mm, and trimmed to a disc round the motor that tapers to the clamp."""
    return mount_v1(plate_t=3.0, outline="round")


@model
def mount_v3_model():
    """Version 3: version 2 plus a 2.5 mm pocket in each side of the clamp block."""
    return mount_v1(plate_t=3.0, outline="round", side_pocket=2.5, round_block=True)


@model
def mount_v4_model():
    """Version 4 (final): version 3 with a 2.5 mm plate and a 1.5 mm fillet where the plate meets the block."""
    return mount_v1(plate_t=2.5, outline="round", side_pocket=2.5, round_block=True, joint_fillet=1.5)


if __name__ == "__main__":
    mount_v1_model()
    mount_v2_model()
    mount_v3_model()
    mount_v4_model()
