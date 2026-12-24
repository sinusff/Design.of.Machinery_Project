# 2. Conceptual Design and Type Synthesis

## 2.1 Task Classification and Mechanism Concept
Based on the functional requirements defined in `Section 1`, this mechanism must guide a riding saddle platform along a smooth, repeating planar path while controlling its tilt (`pitch`). In mechanism synthesis terminology (`Sessions 4 & 7`), this task is primarily a **`Motion Generator`**: both the **position path** `(X_P, Y_P)` of the rider seat point `P` and the **angular orientation** `theta_3` of the saddle platform matter simultaneously.

To achieve the simplest, most reliable, and easiest-to-maintain solution, the selected concept is a **planar, closed kinematic chain (`CKC`) `Grashof` `Crank-Rocker` four-bar linkage** with a rigid saddle platform mounted on the coupler link.

## 2.2 Structure and Main Components
The complete mechanism consists of **four rigid links** connected by **four `Revolute` (`R`) pin joints**, driven by a **single electric motor** mounted on the stationary base frame:

1. **Base Frame (`Link 1` — `Ground`):** Rigid stationary structure anchored to the floor, supporting fixed bearings at `O_2` (front motor mount) and `O_4` (rear pivot mount).
2. **Drive Crank (`Link 2` — `Input / Driver`):** Shortest link, rigidly coupled to the motor shaft at `O_2`. Rotates continuously `360 deg` at constant angular velocity `omega_2`.
3. **Saddle Coupler (`Link 3` — `Coupler`):** Main moving frame joining crank pin `A` and rocker pin `B`. It is rigidly extended upward to carry the rider saddle platform centered at point `P` (offset by length `r_5` and fixed angle `alpha` relative to line `AB`).
4. **Rear Support Rocker (`Link 4` — `Output / Follower`):** Oscillating link pivoting about `O_4` and supporting the rear pin `B` of the saddle coupler.

## 2.3 Links, Joints, Input, and Output Summary

### Links (`L = 4`)
| Link # | Name | Role / Motion Type | Kinematic Order (`#` of Joints) | Description |
|---|---|---|---|---|
| `1` | `Ground` (`O_2 O_4`) | Fixed reference frame | `Binary` (`2` joints: `O_2, O_4`) | Stationary frame of length `r_1` (`theta_1 = 0`). |
| `2` | `Crank` (`O_2 A`) | `Input` (`Driver`) — pure continuous rotation | `Binary` (`2` joints: `O_2, A`) | Shortest link (`r_2`); driven continuously by the motor. |
| `3` | `Coupler` (`A–B–P`) | `Output Carrier` — complex motion (translation + rotation) | `Binary` (`2` joints: `A, B`) | Rigidly extended into a triangular saddle frame carrying seat point `P`. |
| `4` | `Rocker` (`O_4 B`) | `Follower` — pure oscillating rotation | `Binary` (`2` joints: `O_4, B`) | Rear support link (`r_4`) swinging between angular limits. |

> *Note: Functionally, `Link 3` is drawn as a rigid triangle (`A–B–P`) because point `P` carries the saddle, while kinematically it connects to only two pin joints (`A` and `B`).*

### Joints (`J_1 = 4`, `J_2 = 0`)
| Joint | Connected Links | Joint Type | Pair Class | `Joint DoF` | Constraints Removed |
|---|---|---|---|---|---|
| `O_2` | `Link 1 – Link 2` | Grounded `Revolute` (`R`) pin | `Lower Pair` (`Full Joint`) | `1` (`rotation`) | `2` |
| `A` | `Link 2 – Link 3` | Moving `Revolute` (`R`) pin | `Lower Pair` (`Full Joint`) | `1` (`rotation`) | `2` |
| `B` | `Link 3 – Link 4` | Moving `Revolute` (`R`) pin | `Lower Pair` (`Full Joint`) | `1` (`rotation`) | `2` |
| `O_4` | `Link 4 – Link 1` | Grounded `Revolute` (`R`) pin | `Lower Pair` (`Full Joint`) | `1` (`rotation`) | `2` |

- **System Input:** Continuous rotation angle `theta_2(t)` of `Link 2` at constant angular speed `omega_2` (`alpha_2 = 0`).
- **System Output:** Combined planar motion of the saddle platform on `Link 3`:
  - `Surge`: horizontal displacement `X_P(t)`
  - `Heave`: vertical displacement `Y_P(t)`
  - `Pitch`: angular tilt `pitch(t) = theta_3(t) - theta_3_neutral`

## 2.4 Preliminary Kinematic Schematic
- **`Figure 2-1`:** *Preliminary kinematic diagram of the planar `Crank-Rocker` horseback riding simulator (`figures/figure_2_1_kinematic_schematic.png`).*

Standard kinematic symbols (`Session 2`) are used: hatched ground pivots (`O_2`, `O_4`), hollow circles for moving pin joints (`A`, `B`), a solid shaded coupler triangle (`A–B–P`) representing the rigid saddle carrier, and link-angle conventions measured counter-clockwise (`CCW`) from the positive `X`-axis.

## 2.5 Comparison of Candidate Mechanism Alternatives (Type Synthesis Trade-Off)
Following the principle that type synthesis is an engineering **trade-off** (`Session 7`), six candidate mechanisms capable of generating riding motion were evaluated:

| Candidate Mechanism | Mobility (`L, J_1, J_2, DoF`) | Motion Quality | Friction / Wear | Complexity & Cost | Why Selected / Rejected |
|---|---|---|---|---|---|
| **`Grashof` `Crank-Rocker` Four-Bar** | `L=4, J_1=4, J_2=0, DoF=1` | Smooth combined `surge + heave + pitch` oval | **Very low** (all `Lower Pairs`) | **Lowest** (`4` bars, `1` motor) | **SELECTED:** Simplest possible closed linkage meeting all `Section 1` requirements with closed-form kinematics. |
| **`Crank-Slider` Mechanism** | `L=4, J_1=4, J_2=0, DoF=1` | Primarily rectilinear (`heave` or `surge`); limited oval feel | Moderate–high (`P`-joint sliding & lubrication) | Low | Rejected: sliding rail increases wear, friction, and maintenance; poor combined riding path compared to a `4-bar` coupler. |
| **`Cam-Follower` Mechanism** | `L=3, J_1=2, J_2=1, DoF=1` | Customizable vertical profile; weak combined `surge+pitch` | High (`Higher Pair` line contact stress & wear) | Medium (precision cam profile + spring) | Rejected: requires high-precision machining, return spring or grooved cam, and suffers higher noise and wear. |
| **`Geared Five-Bar (GFBM)`** | `L=5, J_1=5, J_2=1, DoF=1` | Very rich wave or figure-eight gallop path | Moderate (gear tooth mesh) | Medium–high (gears + phase setup) | Rejected: adds gear manufacturing, backlash, noise, and lubrication beyond what is needed for a compact simulator. |
| **`Watt II` Six-Bar Linkage** | `L=6, J_1=7, J_2=0, DoF=1` | Asymmetric, non-sinusoidal gallop motion | Low (all `R`-joints) | Medium (`+2` links, `+3` pins) | Rejected: extra joints increase size, weight, clearance (`play`), and assembly cost with marginal benefit for a simple trainer. |
| **`6-DoF` `Stewart Platform` (`6UPS`)** | `L=14, J_1=6, J_2=6 (U), J_3=6 (S), DoF=6` | Maximum realism (`walk`, `trot`, `canter`, lateral `roll`) | Low–moderate | **Very high** (`6` actuators + control) | Rejected: excessive cost, size, and control complexity for a simple, affordable indoor mechanism. |

### Final Selection Justification
The **`Grashof` `Crank-Rocker` four-bar linkage** is selected because it offers the **best balance of simplicity, reliability, safety, and motion realism**:
- Minimum possible number of links (`4`) for a `1-DoF` pin-jointed planar linkage.
- Uses exclusively **`Lower Pair` `Revolute` joints** (surface contact → lower stress, lower friction, quiet operation, easy lubrication).
- Generates **all three sagittal-plane riding motions** (`surge`, `heave`, and `pitch`) simultaneously from **one** constant-speed motor.
- Allows **exact closed-form analytical synthesis and analysis** (`Sessions 16, 19, 20`) with zero numerical iteration.

## 2.6 Degrees of Freedom (`DoF`) Calculation
The mechanism lies in a single vertical (`X-Y`) plane, so planar mobility equations apply (`Session 3`).

### Method 1: `Gruebler's Equation`
Since all grounded pivots belong to the same fixed frame (`G = 1`):

```text
M = 3(L - 1) - 2J
  = 3(4 - 1) - 2(4)
  = 9 - 8
  = 1
```

### Method 2: `Kutzbach's Equation`
Separating `Full Joints` (`J_1 = 4` revolute pins) and `Half Joints` (`J_2 = 0`):

```text
DoF = M = 3(L - 1) - 2J_1 - J_2
        = 3(4 - 1) - 2(4) - 0
        = 1
```

### Physical Meaning & Parity Check
- **`DoF = +1`** confirms the system is a **constrained mechanism** (neither a locked structure `DoF = 0` nor under-constrained `DoF >= 2`): specifying **one independent variable** (`theta_2`) uniquely determines the position, velocity, and acceleration of every link in the chosen branch (`open` configuration).
- According to the link-count parity rule (`Session 3`), a `1-DoF` planar mechanism with only `Full Joints` (`J_2 = 0`) requires an **even number of links**, which `L = 4` satisfies.

## 2.7 Operating Principle
When the electric motor rotates `Crank 2` (`r_2`, shortest link) counter-clockwise at constant speed `omega_2`:
1. Because the link lengths are selected to satisfy **`Class I` `Grashof` condition (`S + L < P + Q`)** with the shortest link as the input crank (`Crank-Rocker` inversion), `Link 2` executes a **full, continuous `360 deg` rotation**.
2. As pin `A` moves around its circular path (`O_2`-centered), the coupler `Link 3` pulls and pushes pin `B`, causing the rear rocker `Link 4` to **oscillate smoothly** between its two extreme angular positions.
3. Because point `A` traces a circle while point `B` swings along a circular arc, the rigid saddle platform mounted on `Link 3` (point `P`) simultaneously translates vertically (**`heave`**), shifts horizontally (**`surge`**), and tilts gently (**`pitch`**):
   - **Rising Phase (`A` moves upward):** The front of the saddle lifts and tilts nose-up, simulating the horse rising into a stride.
   - **Falling Phase (`A` moves downward):** The front of the saddle lowers and tilts nose-down, simulating the landing/recovery phase.
4. Every complete revolution of the motor produces **one full rhythmic horseback riding cycle**, repeating continuously with no dead points or impact.