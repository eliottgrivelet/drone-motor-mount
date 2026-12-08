# Drone motor mount

Making a clamp-on motor mount for a quadcopter as light as possible without it failing.

The mount clamps onto a 16 mm carbon-fibre tube arm and holds a brushless motor. It's machined aluminium (6061-T6). Each version gets checked with stress analysis (FEA) under three loads: full thrust, motor torque and a hard landing. A version passes if it keeps a safety factor of at least 2 against yield in all three. Then I take material out where the stress is low and check again.

## Status

Version 1 is modelled and checked: it is far stronger than it needs to be. Next: version 2. The motor and loads are in [loads.md](loads.md).

## Versions

| Version | Mass | Lowest safety factor | What changed |
|---|---|---|---|
| 1 | 96.7 g | 67.6 (thrust) | Starting point: a solid 6 mm plate and a solid clamp block |

## Not covered

Vibration, fatigue, crash impacts and physical testing are outside this study.
