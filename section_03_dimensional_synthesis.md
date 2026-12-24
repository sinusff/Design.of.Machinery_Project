# 3. Dimensional Synthesis and Graphical Design

## 3.1 What are the final link dimensions and joint locations?
*(Requirement: Determine link dimensions and joint locations)*

### Final Link Dimensions
| Parameter | Symbol | Final Value (`m`) | Final Value (`mm`) | Role |
|---|---|---|---|---|
| Ground length | `r_1` (`d`) | `0.60` | `600` | Fixed horizontal frame (`theta_1 = 0 deg`) |
| Input crank length | `r_2` (`a`) | `0.10` | `100` | Shortest link (`S`); rotates continuously `360 deg` |
| Coupler length | `r_3` (`b`) | `0.62` | `620` | Longest link (`L`); carries rider saddle triangle |
| Output rocker length | `r_4` (`c`) | `0.30` | `300` | Rear oscillating support link |
| Seat offset length | `r_5` | `0.38` | `380` | Rigid distance from pin `A` to rider seat `P` |
| Seat offset angle | `alpha` | `20.0 deg` | `20.0 deg` | Fixed angle from `AB` to `AP` (`CCW`) |
| Neutral seat reference | `theta_3_neutral` | `28.0 deg` | `28.0 deg` | Saddle top surface is horizontal when `theta_3 = 28 deg` |
| Input angular speed | `omega_2` | `2*pi rad/s` | `60 rpm` | Constant motor speed (`alpha_2 = 0`) |

### Fixed Ground Pivot Coordinates (`GCS`)
- **`O_2` (Motor Pivot, Origin):** `(0.000, 0.000) m` → `(0, 0) mm`
- **`O_4` (Rear Rocker Pivot):** `(0.600, 0.000) m` → `(600, 0) mm`

*(Moving joints `A`, `B`, and rider seat point `P` change continuously with `theta_2`; their exact coordinates in the four required positions are listed below in `Section 3.2`.)*

---

## 3.2 How is the mechanism positioned in the required operating states?
*(Requirement: Draw the mechanism in the required positions)*

The mechanism is assembled permanently in the **`open` configuration** (`B` above the `O_2 O_4` ground line). The table below reports exact angles and joint locations for the four key positions drawn in **`Figure 3-2`**:

| Operating Position | `theta_2` (`deg`) | `theta_3` (`deg`) | `theta_4` (`deg`) | `Pitch` (`deg`) | `A = (X, Y)` (`m`) | `B = (X, Y)` (`m`) | `P = (X, Y)` (`m`) |
|---|---|---|---|---|---|---|---|
| **Extended Toggle (`B_1`)** | `24.14` | `24.14` | `79.05` | `-3.86` | `(0.0913, 0.0409)` | `(0.6570, 0.2945)` | `(0.3640, 0.3055)` |
| **Near Max Nose-Up** | `90.00` | `18.79` | `92.50` | `-9.21` | `(0.0000, 0.1000)` | `(0.5869, 0.2997)` | `(0.2961, 0.3381)` |
| **Retracted Toggle (`B_2`)** | `210.00` | `30.00` | `119.93` | `+2.00` | `(-0.0866, -0.0500)` | `(0.4503, 0.2600)` | `(0.1577, 0.2411)` |
| **Near Max Nose-Down** | `270.00` | `37.72` | `111.40` | `+9.72` | `(0.0000, -0.1000)` | `(0.4905, 0.2793)` | `(0.2030, 0.2213)` |

- **Sign convention for saddle pitch:** `pitch = theta_3 - 28.0 deg`. Negative `pitch` lifts the horse's front (nose-up); positive `pitch` dips the horse's front (nose-down).

---

## 3.3 Is the motion feasible, and what is the operating range?
*(Requirement: Check motion feasibility and operating range of the mechanism)*

### 1. `Grashof` Criterion (`Sessions 4 & 6`)
Sorting the four bar lengths gives `S = 0.10 m`, `P = 0.30 m`, `Q = 0.60 m`, and `L = 0.62 m`:

```text
S + L = 0.10 + 0.62 = 0.72 m
P + Q = 0.30 + 0.60 = 0.90 m
=> S + L < P + Q   (0.72 m < 0.90 m, margin = 0.18 m)
```

- **Result:** **PASS — `Class I` `Grashof` `Crank-Rocker`**. Because the shortest link (`r_2`) is grounded and driven as the input, it rotates continuously **`0 deg <= theta_2 <= 360 deg`** with no stalling, `Dead Points`, or `Change Points` for the motor.

### 2. Triangle-Inequality Closure Check (Extreme Input Angles)
- At `theta_2 = 0 deg`: `A O_4 = r_1 - r_2 = 0.50 m` → `|r_3 - r_4| = 0.32 m < 0.50 m < r_3 + r_4 = 0.92 m` (**PASS**)
- At `theta_2 = 180 deg`: `A O_4 = r_1 + r_2 = 0.70 m` → `|r_3 - r_4| = 0.32 m < 0.70 m < r_3 + r_4 = 0.92 m` (**PASS**)

### 3. Transmission Angle (`gamma`) Check
```text
gamma_min = arccos((r_3^2 + r_4^2 - (r_1 - r_2)^2) / (2 * r_3 * r_4))
          = arccos((0.3844 + 0.0900 - 0.2500) / 0.3720) = 52.90 deg

gamma_max = arccos((r_3^2 + r_4^2 - (r_1 + r_2)^2) / (2 * r_3 * r_4))
          = arccos((0.3844 + 0.0900 - 0.4900) / 0.3720) = 92.40 deg
```

- **Result:** **PASS — `52.90 deg <= gamma <= 92.40 deg`**, well inside the standard smooth-operation range `40 deg <= gamma <= 140 deg`.

### 4. Operating Range Summary
- **Input crank range:** Full continuous rotation (`0 deg – 360 deg`)
- **Output rocker range:** `79.05 deg <= theta_4 <= 119.93 deg` (`Delta theta_4 = 40.88 deg`)
- **Forward / return timing (`Session 10`):** `alpha_s = 185.86 deg`, `beta_s = 174.14 deg` → `Time Ratio T_R = 1.067`, construction angle `delta = 5.86 deg`
- **Approximate linkage footprint:** `X` in `[-0.10, +0.66] m`, `Y` in `[-0.10, +0.34] m`
- **Separate circuits note:** Two geometric branches (`open` and `crossed`) exist; once assembled in the `open` branch, the mechanism stays in it permanently without risk of flipping.

---

## 3.4 What are the final dimensions and graphical construction drawings?
*(Requirement: Specify final dimensions and provide drawings/graphics of the design stages)*

All final dimensions are frozen as listed in `Section 3.1` (`r_1 = 600 mm, r_2 = 100 mm, r_3 = 620 mm, r_4 = 300 mm, r_5 = 380 mm, alpha = 20 deg, theta_3_neutral = 28 deg`). The graphical stages are documented in three figures:

- **`Figure 3-1` (`figures/figure_3_1_synthesis_construction.png`):** Graphical `Two-Position Synthesis` construction showing `O_2, O_4`, crank circle `r_2`, rocker arc `r_4`, toggle rays `O_2 B_1 = 0.72 m` and `O_2 B_2 = 0.52 m`, toggle pins `A_1, A_2`, rocker sweep `Delta theta_4 = 40.88 deg`, and construction angle `delta = 5.86 deg`.
- **`Figure 3-2` (`figures/figure_3_2_key_positions.png`):** Overlay of the four key operating positions (`Extended Toggle`, `Nose-Up`, `Retracted Toggle`, `Nose-Down`) with the complete rider seat path (`P`).
- **`Figure 3-3` (`figures/figure_3_3_solidworks_sketch.png`):** Fully defined, dimensioned `SolidWorks Sketch` layout (`401108064_Synthesis_Sketch.SLDPRT`).

---

## 3.5 What method and logic were used to determine the dimensions?
*(Requirement: Explain the method and logic used to determine the dimensions)*

The dimensions were synthesized using **graphical `Two-Position Synthesis` (`Session 7, Example 1` and `Session 10`)** paired with comfort and compactness constraints from `Section 1`:

1. **Base & Footprint First:** `r_1 = 0.60 m` was chosen to stay comfortably below the `0.80 m` indoor footprint limit while keeping the saddle stable.
2. **Rocker Swing Selection:** A rear rocker length of `r_4 = 0.30 m` swinging through `Delta theta_4 = 40.88 deg` (`79.05 deg` to `119.93 deg`) keeps the rear pivot compact and positions the coupler at a gentle upward slope.
3. **Toggle Distances to Set Crank & Coupler:** Connecting `O_2` to the two extreme rocker positions `B_1` and `B_2` yields the extended and retracted collinear lengths `O_2 B_1 = 0.72 m` and `O_2 B_2 = 0.52 m`. Applying the toggle equations (`Session 10`):
   ```text
   r_2 = (O_2 B_1 - O_2 B_2) / 2 = (0.72 - 0.52) / 2 = 0.10 m
   r_3 = (O_2 B_1 + O_2 B_2) / 2 = (0.72 + 0.52) / 2 = 0.62 m
   ```
   A small crank radius (`r_2 = 0.10 m`) limits rider pitch and bounce to safe, realistic values (`~ ±9.5 deg` pitch and `~0.12 m` heave), while `delta = 5.86 deg` keeps the stride timing nearly symmetric (`T_R = 1.067`).
4. **Saddle Triangle Placement (`P`):** Placing `P` at `r_5 = 0.38 m` and `alpha = 20 deg` above `AB` positions the rider centrally over the linkage with adequate clearance above the coupler bar. Fixing the saddle surface at `theta_3_neutral = 28 deg` centers the tilt oscillation around horizontal (`0 deg`).
5. **Feasibility Check:** Finally, `Grashof` (`0.72 < 0.90 m`) and transmission angles (`52.90 deg – 92.40 deg`) were verified to confirm smooth, uninterrupted operation.