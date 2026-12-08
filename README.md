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

## Not covered

Vibration, fatigue, crash impacts and physical testing are outside this study.
