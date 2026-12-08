# Drone motor mount

![The final mount (version 4) on its carbon tube](images/render-v4.png)

Making a clamp-on motor mount for a quadcopter as light as possible without it failing.

The mount clamps onto a 16 mm carbon-fibre tube arm and holds a brushless motor. It's machined aluminium (6061-T6). Each version gets checked with stress analysis (FEA) under three loads: full thrust, motor torque and a hard landing. A version passes if it keeps a safety factor of at least 2 against yield in all three. Then I take material out where the stress is low and check again.

## Status

Version 4 is the final design: 53.5 g, 45 % lighter than version 1, with a safety factor of 10.3 and 0.12 mm of deflection at full thrust. Its engineering drawing is in [drawings/mount-v4.pdf](drawings/mount-v4.pdf). The motor and loads are in [loads.md](loads.md).

## Versions

| Version | Mass | Lowest safety factor | What changed |
|---|---|---|---|
| 1 | 96.7 g | 67.6 (thrust) | Starting point: a solid 6 mm plate and a solid clamp block |
| 2 | 62.2 g | 19.2 (thrust) | Plate 6 → 3 mm, outline trimmed to a disc round the motor tapering to the clamp |
| 3 | 55.4 g | 18.8 (thrust) | 2.5 mm pocket in each side of the clamp block; block corners rounded to match the plate |
| **4 (final)** | **53.5 g** | **10.3 (thrust)** | Plate 3 → 2.5 mm (picked from the sweep), 1.5 mm fillet where the plate meets the block |

## Plate thickness sweep

Version 3 with only the plate thickness changed, from 1.5 to 4 mm, under full thrust:

![Safety factor and deflection against mass for plate thicknesses 1.5 to 4 mm](images/plate-sweep.png)

| Plate | Mass | Safety factor | Deflection at the motor end |
|---|---|---|---|
| 1.5 mm | 45.3 g | 4.3 | 0.56 mm |
| 2.0 mm | 48.6 g | 6.9 | 0.25 mm |
| 2.5 mm | 52.0 g | 10.8 | 0.13 mm |
| 3.0 mm | 55.4 g | 14.4 | 0.08 mm |
| 3.5 mm | 58.7 g | 18.4 | 0.05 mm |
| 4.0 mm | 62.1 g | 24.3 | 0.04 mm |

Every thickness passes on strength. Deflection rises much faster than mass falls below about 2.5 mm, so stiffness, not strength, decides how thin the plate can go.

These runs use a finer mesh (1.2 mm) than the version table (2.4 mm), so the 3 mm row reads a higher peak than version 3 does. The peak sits on the sharp inside corner where the plate meets the block, and a sharp corner's stress keeps climbing as the mesh gets finer. 2 to 3 mm away from the corner both meshes agree (about 13 MPa for the 3 mm plate). The safety factors above use the corner peak, so they are on the safe side.

## Version 4: checking the answer settled

Versions 1 to 3 had a sharp inside corner where the plate meets the block, and the peak stress sat right on it. A sharp corner's stress keeps climbing as the mesh gets finer, so that peak was never a real number. Version 4 has a 1.5 mm fillet there, and the peak now settles:

| Mesh size | Peak stress (thrust) | Change |
|---|---|---|
| Version 3, sharp corner: 2.4 mm → 1.2 mm | 14.7 → 19.2 MPa | +31 % |
| Version 4, filleted: 1.2 mm → 0.8 mm | 25.7 → 26.9 MPa | +4 % |

Version 4 results (0.8 mm mesh for thrust, 1.2 mm for the others):

| Load case | Peak stress | Safety factor | Deflection |
|---|---|---|---|
| Thrust, 35.3 N up | 26.9 MPa | 10.3 | 0.12 mm |
| Landing, 29.4 N down | 21.4 MPa | 12.9 | 0.10 mm |
| Motor torque, 0.70 N·m | 1.4 MPa | 199 | 0.002 mm |

The CNC check passes with warnings about the fillet along the sides of the block, which would need a long, thin tool if cut from below. Cut from the side, in the same setup as the side pockets, it is only about 3.5 mm deep.

## SolidWorks model

[solidworks/mount-v4.SLDPRT](solidworks/mount-v4.SLDPRT) is version 4 rebuilt in SolidWorks 2027 as a feature tree: plate, clamp block, bore, slit, clamp screw holes, motor holes, joint fillet and side pockets. With the 6061-T6 material assigned it weighs 53.53 g, the same as the original model.

![Version 4 in SolidWorks](images/solidworks-v4.png)

## Not covered

Vibration, fatigue, crash impacts and physical testing are outside this study.
