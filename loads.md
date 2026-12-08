# Loads

## Motor

T-Motor MN3508 KV580. The numbers come from T-Motor's spec page and test table ([store.tmotor.com](https://store.tmotor.com/goods-354-MN3508.html)).

- Size: Ø41.8 mm, 35.1 mm tall including the shaft
- Weight: 103 g with cables, 82 g without
- Base mounting: 4 × M3 on a Ø25 mm circle, plus a centre recess where the shaft end sits
- Advertised max thrust: 1.8 kg
- Test point used below: 14 × 4.8 in carbon prop, 14.8 V (4S), 100 % throttle, giving 1520 g thrust, 6100 RPM and 224.96 W input

## Load cases

### 1. Full thrust: 35.3 N up

The advertised 1.8 kg is higher than the measured 1520 g, so I used it.

1.8 kg × 2 (margin) = 3.6 kgf × 9.81 m/s² = **35.3 N**, pulling up through the four motor screws.

### 2. Motor torque: 0.70 N·m

T-Motor doesn't list torque, so I estimated it from power and speed.

- ω = 6100 RPM × 2π / 60 = 638.8 rad/s
- τ = P / ω = 224.96 W / 638.8 rad/s = 0.352 N·m

This is an upper bound because it treats all the electrical input as shaft power, and real motors are closer to 80 %. With the ×2 margin it comes to **0.70 N·m**, applied about the motor axis. That also covers the 400 W short-burst rating, which works out to 0.63 N·m at the same speed.

### 3. Hard landing: 29.4 N down

These two values are assumptions:

- All-up weight: 3.0 kg. Four motors give about 6 kg of thrust, and a 2:1 thrust-to-weight ratio is normal for this kind of drone.
- Landing factor: 4 g, for a rough landing that isn't a crash.

3.0 kg × 4 × 9.81 m/s² / 4 arms = **29.4 N** per mount, pushing down on the motor face.

## Pass rule

Every load case must keep a von Mises safety factor of at least 2.0 against the yield strength of 6061-T6, which is 276 MPa. That means the peak stress has to stay under 138 MPa. Single-element spikes at sharp corners don't count, and each one is noted where it shows up.

## Simplifications

- The carbon tube is treated as rigid and fixed, and the clamp as bonded to it.
- Loads go in through the screw holes, with no bolt preload or contact modelled.
- Static loads only. Vibration, fatigue and crash impacts are not checked.
