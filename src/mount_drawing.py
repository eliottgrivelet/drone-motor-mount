"""Engineering drawing of the final mount (version 4)."""
import math

from cad.eng_drawing import Sheet, eng_drawing

from mount import M3_CLEARANCE, MOTOR_BOLT_CIRCLE, SHAFT_CLEARANCE, TUBE_OD, mount_v4_model

# Version 4's sizes, as passed to mount_v1 in mount_v4_model (defaults for the rest)
PLATE_T, WALL, CLAMP_LEN, EAR, SLIT, DISC_D = 2.5, 5.0, 30.0, 8.0, 2.5, 44.0
BORE_R = TUBE_OD / 2
TUBE_Z = -(PLATE_T + WALL + BORE_R)
BLOCK_W = TUBE_OD + 2 * WALL
BOTTOM = TUBE_Z - BORE_R - EAR
FRONT_X = -DISC_D / 2 - 1.0            # block front face: plate square half-width (23)
BACK_X = FRONT_X - CLAMP_LEN
BLOCK_X = (FRONT_X + BACK_X) / 2
SCREW_Z = BOTTOM + EAR / 2
SCREW_X = (BLOCK_X - CLAMP_LEN / 4, BLOCK_X + CLAMP_LEN / 4)
HOLE = MOTOR_BOLT_CIRCLE / 2 / math.sqrt(2)  # motor holes at 45 degrees


@eng_drawing(out="../drawings/mount-v4.pdf")
def mount_drawing():
    part = mount_v4_model().shape
    sheet = Sheet(
        "A3", title="DRONE MOTOR MOUNT", part_number="DMM-004", material="AL 6061-T6",
        revision="D", author="E. GRIVELET",
        notes=[
            "FOR T-MOTOR MN3508 ON A 16 MM OD CARBON TUBE. MOTOR FIXED WITH 4X M3 SCREWS FROM BELOW.",
            "CLAMP: 2.5 WIDE SLIT, CLOSED BY 2X M3 SCREW AND NUT THROUGH THE EARS.",
            "R1.5 FILLET WHERE THE PLATE MEETS THE CLAMP BLOCK, ALL ROUND.",
            "SIDE POCKETS 2.5 DEEP, BOTH SIDES, R3 CORNERS, 3 WALL AT FRONT AND BACK.",
            "BREAK SHARP EDGES. DIMENSIONS NOMINAL.",
        ],
        revisions=[("A", "2026-12-08", "VERSION 1"), ("B", "2026-12-08", "VERSION 2"),
                   ("C", "2026-12-08", "VERSION 3"), ("D", "2026-12-08", "VERSION 4, FINAL")],
    )
    top, front, right, iso = sheet.three_views(part, iso=True)

    # Top: outline, motor holes, shaft hole
    top.overall()
    top.note(f"4X DIA {M3_CLEARANCE:g} THRU ON DIA {MOTOR_BOLT_CIRCLE:g} B.C.", (HOLE, HOLE, 0), offset=(25, 18))
    top.note(f"DIA {SHAFT_CLEARANCE:g} THRU", (0, -SHAFT_CLEARANCE / 2, 0), offset=(25, -22))
    top.radius((0, 0, 0), DISC_D / 2, angle=150)

    # Front: block length and where it starts, clamp screw holes, plate thickness
    front.dim((BACK_X, -BLOCK_W / 2, BOTTOM), (FRONT_X, -BLOCK_W / 2, BOTTOM))
    front.dim((FRONT_X, -BLOCK_W / 2, BOTTOM), (DISC_D / 2, 0, -PLATE_T))
    front.note(f"2X DIA {M3_CLEARANCE:g} THRU", (SCREW_X[0], -BLOCK_W / 2, SCREW_Z), offset=(-30, -12))
    front.dim((SCREW_X[0], -BLOCK_W / 2, SCREW_Z), (SCREW_X[1], -BLOCK_W / 2, SCREW_Z))

    # Right: bore, block width, slit, heights
    right.overall()
    right.note(f"DIA {TUBE_OD:g} THRU", (FRONT_X, BORE_R * 0.7071, TUBE_Z - BORE_R * 0.7071), offset=(30, -20))
    right.dim((FRONT_X, -BLOCK_W / 2, BOTTOM), (FRONT_X, BLOCK_W / 2, BOTTOM))
    right.dim((FRONT_X, -BLOCK_W / 2, BOTTOM), (FRONT_X, -BLOCK_W / 2, TUBE_Z - BORE_R), orientation="v")
    front.dim((DISC_D / 2, 0, 0), (DISC_D / 2, 0, -PLATE_T), orientation="v")
    return sheet


if __name__ == "__main__":
    mount_drawing()
