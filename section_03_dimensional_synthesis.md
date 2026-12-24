# 3. Dimensional Synthesis and Graphical Design

## 3.1 Synthesis Method and Dimension-Selection Logic
The final link lengths are determined using the **graphical `Two-Position Synthesis` method for a `Crank-Rocker` four-bar linkage** (`Session 7, Example 1` and `Session 10, Quick-Return Construction`), combined with **functional verification** of the `Grashof` criterion, transmission angle `gamma`, and rider comfort limits defined in `Section 1`.

### Step-by-Step Graphical Construction Procedure
1. **Locate Ground Pivots (`Link 1`):** Fix the front motor pivot at the origin `O_2 = (0, 0)` and place the rear rocker pivot horizontally to the right at `O_4 = (0.60, 0)`, giving a compact base length **`r_1 = d = 0.60 m`** (`<= 0.80 m` requirement).
2. **Choose Rear Rocker (`Link 4`) and Extreme Positions (`B_1`, `B_2`):** Select rocker length **`r_4 = c = 0.30 m`** and swing it between its two extreme toggle positions:
   - Extended toggle `B_1`: `theta_4_min = 79.05 deg`
   - Retracted toggle `B_2`: `theta_4_max = 119.93 deg`
   - Total rocker angular sweep: **`Delta theta_4 = 119.93 - 79.05 = 40.88 deg`**
3. **Measure Toggle Distances from `O_2`:** Draw straight construction lines from `O_2` to `B_1` and `B_2`:
   - `O_2 B_1 = 0.72 m` (extended collinear position: `r_3 + r_2`)
   - `O_2 B_2 = 0.52 m` (retracted collinear position: `r_3 - r_2`)
   - Construction angle between the rays: `delta = |180 - alpha_crank| = 5.86 deg` (`Time Ratio T_R = 185.86 / 174.14 = 1.067`, nearly symmetric stride rhythm).
4. **Determine Crank (`r_2`) and Coupler (`r_3`) Lengths (`Session 10` equations):**
   ```text
   r_2 = (O_2 B_1 - O_2 B_2) / 2 = (0.72 - 0.52) / 2 = 0.10 m
   r_3 = (O_2 B_1 + O_2 B_2) / 2 = (0.72 + 0.52) / 2 = 0.62 m
   ```
5. **Draw the Crank Circle:** Draw a circle of radius `r_2 = 0.10 m` centered at `O_2`. Its intersections with the extended ray `O_2 B_1` and extended-back ray `O_2 B_2` locate crank pins `A_1` (`theta_2 = 24.14 deg`) and `A_2` (`theta_2 = 210.00 deg`).
6. **Locate Rider Seat Point (`P`) on `Link 3`:** Construct the rigid saddle triangle `A–B–P` with **`r_5 = 0.38 m`** rotated **`alpha = 20 deg` (`CCW`)** from `AB`. This places the rider seat comfortably elevated above the middle of the coupler span.
7. **Set Neutral Saddle Orientation:** Because the coupler angle `theta_3` swings roughly between `18.8 deg` and `37.7 deg` (midpoint `≈ 28 deg`), the top flat surface of the saddle is fixed at a constant offset **`theta_3_neutral = 28.0 deg`** relative to `AB`, centering the rider's pitch around `0 deg` (horizontal).

## 3.2 Final Link Dimensions and Joint Locations

### Final Geometric Parameters
| Parameter | Symbol | Final Value | Unit | Notes |
|---|---|---|---|---|
| Ground length | `r_1` (`d`) | `0.60` | `m` | Fixed horizontal frame (`theta_1 = 0 deg`) |
| Input crank length | `r_2` (`a`) | `0.10` | `m` | Shortest link (`S`); full `360 deg` rotation |
| Coupler length | `r_3` (`b`) | `0.62` | `m` | Longest link (`L`); carries saddle triangle |
| Output rocker length | `r_4` (`c`) | `0.30` | `m` | Rear support link |
| Saddle offset length | `r_5` | `0.38` | `m` | Rigid distance from pin `A` to seat point `P` |
| Saddle offset angle | `alpha` | `20.0` | `deg` | Fixed angle from `AB` to `AP` (`CCW`) |
| Neutral seat reference | `theta_3_neutral` | `28.0` | `deg` | Saddle top surface is level when `theta_3 = 28 deg` |
| Crank angular speed | `omega_2` | `2*pi` (`60`) | `rad/s` (`rpm`) | Constant speed (`alpha_2 = 0`) |

### Fixed Ground Pivot Coordinates (`GCS`)
- **`O_2` (Motor Pivot):** `(0.000, 0.000) m`
- **`O_4` (Rocker Pivot):** `(0.600, 0.000) m`

## 3.3 Key Mechanism Positions (Exact Coordinates)
The mechanism is analyzed in the **`open` configuration** across four key operating positions (`Figure 3-2`):

| Position Description | `theta_2` (`deg`) | `theta_3` (`deg`) | `theta_4` (`deg`) | `Pitch` (`deg`) | `A = (X, Y)` (`m`) | `B = (X, Y)` (`m`) | `P = (X, Y)` (`m`) |
|---|---|---|---|---|---|---|---|
| **Extended Toggle (`B_1`)** | `24.14` | `24.14` | `79.05` | `-3.86` | `(0.0913, 0.0409)` | `(0.6570, 0.2945)` | `(0.3640, 0.3055)` |
| **Near Max Nose-Up** | `90.00` | `18.79` | `92.50` | `-9.21` | `(0.0000, 0.1000)` | `(0.5869, 0.2997)` | `(0.2961, 0.3381)` |
| **Retracted Toggle (`B_2`)** | `210.00` | `30.00` | `119.93` | `+2.00` | `(-0.0866, -0.0500)` | `(0.4503, 0.2600)` | `(0.1577, 0.2411)` |
| **Near Max Nose-Down** | `270.00` | `37.72` | `111.40` | `+9.72` | `(0.0000, -0.1000)` | `(0.4905, 0.2793)` | `(0.2030, 0.2213)` |

*(Negative `pitch` means the horse's front/head lifts above horizontal; positive `pitch` means the front dips below horizontal.)*

## 3.4 Motion Feasibility and Operating Range Verification

### 1. `Grashof` Criterion (`Session 4 & 6`)
Sorting the four link lengths: `S = 0.10 m`, `P = 0.30 m`, `Q = 0.60 m`, `L = 0.62 m`.

```text
S + L = 0.10 + 0.62 = 0.72 m
P + Q = 0.30 + 0.60 = 0.90 m
=> S + L < P + Q   (0.72 m < 0.90 m, safety margin = 0.18 m)
```

Because the **shortest link (`r_2`) is adjacent to the ground and acts as the input crank**, the mechanism is a **strict `Class I` `Grashof` `Crank-Rocker`**. The input crank rotates a full `360 deg` continuously without stalling or encountering `Change Points` or `Dead Points` for the driver.

### 2. Triangle-Inequality Closure Check (Worst Cases)
- At `theta_2 = 0 deg`: `A O_4 = r_1 - r_2 = 0.50 m` → `|r_3 - r_4| = 0.32 m < 0.50 m < r_3 + r_4 = 0.92 m` (PASS)
- At `theta_2 = 180 deg`: `A O_4 = r_1 + r_2 = 0.70 m` → `|r_3 - r_4| = 0.32 m < 0.70 m < r_3 + r_4 = 0.92 m` (PASS)

### 3. Transmission Angle (`gamma`) Verification
The transmission angle `gamma` (interior angle between `Link 3` and `Link 4`) reaches its extrema at `theta_2 = 0 deg` and `theta_2 = 180 deg`:

```text
gamma_min = arccos((r_3^2 + r_4^2 - (r_1 - r_2)^2) / (2 * r_3 * r_4))
          = arccos((0.3844 + 0.0900 - 0.2500) / 0.3720)
          = arccos(0.6032) = 52.90 deg

gamma_max = arccos((r_3^2 + r_4^2 - (r_1 + r_2)^2) / (2 * r_3 * r_4))
          = arccos((0.3844 + 0.0900 - 0.4900) / 0.3720)
          = arccos(-0.0419) = 92.40 deg
```

Both values lie comfortably inside the standard design limit **`40 deg <= gamma <= 140 deg`**, guaranteeing smooth force transmission and low joint binding risk.

### 4. Separate Motion Circuits Note
Because it is a `Grashof` `Crank-Rocker`, two geometric branches (`open` and `crossed`) exist mathematically, and the mechanism cannot cross between them without disassembling a joint (`Session 6`). The simulator is permanently assembled in the **`open` configuration** (`B` above the `O_2 O_4` ground line).

### 5. Operating Timing & Workspace Summary
- **Rocker sweep:** `79.05 deg <= theta_4 <= 119.93 deg` (`Delta theta_4 = 40.88 deg`)
- **Crank timing ratio:** `T_R = 185.86 deg / 174.14 deg = 1.067` (`delta = 5.86 deg`)
- **Workspace envelope:** `X` roughly in `[-0.10, +0.66] m`, `Y` roughly in `[-0.10, +0.34] m` (compact enough for indoor installation)

## 3.5 Graphical Design Drawings
- **`Figure 3-1`:** *Graphical `Two-Position Synthesis` construction diagram showing `O_2, O_4`, rocker sweep arc `B_1–B_2`, rays `O_2 B_1` and `O_2 B_2`, crank circle `r_2`, and toggle pin positions `A_1, A_2` (`figures/figure_3_1_synthesis_construction.png`).*
- **`Figure 3-2`:** *Four key operating positions (`Extended Toggle`, `Retracted Toggle`, `theta_2 = 90 deg`, `theta_2 = 270 deg`) overlaid with the complete rider seat path (`figures/figure_3_2_key_positions.png`).*
- **`Figure 3-3`:** *Dimensioned `SolidWorks Sketch` layout of the synthesized four-bar linkage (to be exported from `SolidWorks`).*