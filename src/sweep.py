"""Plate thickness sweep: version 3 with the plate at 1.5 to 4 mm, everything else the same."""
from cad import model

from mount import mount_v1


def v3_with_plate(t):
    return mount_v1(plate_t=t, outline="round", side_pocket=2.5, round_block=True)


@model
def sweep_t1_5():
    return v3_with_plate(1.5)


@model
def sweep_t2_0():
    return v3_with_plate(2.0)


@model
def sweep_t2_5():
    return v3_with_plate(2.5)


@model
def sweep_t3_0():
    return v3_with_plate(3.0)


@model
def sweep_t3_5():
    return v3_with_plate(3.5)


@model
def sweep_t4_0():
    return v3_with_plate(4.0)


if __name__ == "__main__":
    for m in (sweep_t1_5, sweep_t2_0, sweep_t2_5, sweep_t3_0, sweep_t3_5, sweep_t4_0):
        handle = m()
        name = m.__name__.replace("sweep_t", "").replace("_", ".")
        handle.export(f"step/sweep/plate-{name}mm.step")
