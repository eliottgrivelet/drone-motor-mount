# Drone motor mount

Making a clamp-on motor mount for a quadcopter as light as possible without it failing.

The mount clamps onto a 16 mm carbon-fibre tube arm and holds a brushless motor. It's machined aluminium (6061-T6). Each version gets checked with stress analysis (FEA) under three loads: full thrust, motor torque and a hard landing. A version passes if it keeps a safety factor of at least 2 against yield in all three. Then I take material out where the stress is low and check again.

## Status

Version 3 is modelled and checked: 43 % lighter than version 1 and still far above the safety factor of 2. The motor and loads are in [loads.md](loads.md).

## Versions

| Version | Mass | Lowest safety factor | What changed |
|---|---|---|---|
| 1 | 96.7 g | 67.6 (thrust) | Starting point: a solid 6 mm plate and a solid clamp block |
| 2 | 62.2 g | 19.2 (thrust) | Plate 6 → 3 mm, outline trimmed to a disc round the motor tapering to the clamp |
| 3 | 55.4 g | 18.8 (thrust) | 2.5 mm pocket in each side of the clamp block; block corners rounded to match the plate |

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

## Not covered

Vibration, fatigue, crash impacts and physical testing are outside this study.
