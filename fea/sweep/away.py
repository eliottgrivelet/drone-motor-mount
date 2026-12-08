# Peak stress near the joint vs a few mm away from the sharp inside corner.
# cad run --with meshio fea/sweep/away.py
import sys, meshio, numpy as np
for t in ["1.5", "2.0", "2.5", "3.0", "3.5", "4.0"]:
    m = meshio.read(f"fea/sweep/plate-{t}mm/result.vtu")
    xyz, s = m.points, m.point_data["von_mises"]
    plate = xyz[:, 2] > -float(t) - 0.01            # nodes in the plate
    row = []
    for gap in (0.0, 1.0, 2.0, 3.0):              # distance in front of the block's face (x = -23)
        sel = plate & (xyz[:, 0] > -23 + gap)
        row.append(s[sel].max())
    print(t, " ".join(f"{v:5.1f}" for v in row))
