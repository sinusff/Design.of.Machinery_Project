# Project: Horseback Riding Simulator Mechanism (`Topic #32`)

- **Course:** Mechanism Design (`Sharif University of Technology`, Fall 1405)
- **Instructor:** Dr. Amin Talaeizadeh
- **Teaching Assistant:** Amirsalar Barji
- **Student:** `Sina Famil Feizi`
- **Student ID:** `401108064`
- **Project Type:** Individual

---

# 1. Problem Introduction and Mechanism Application

## 1.1 Mechanism Introduction and Overall Function
A **horseback riding simulator** is a mechanical device designed to reproduce the rhythmic, combined motion of a horse's back on a moving seat platform (saddle). In real horseback riding, the rider does not experience simple up-and-down motion alone; instead, the saddle undergoes a smooth, periodic combination of:

- **`Surge` (`X`-axis):** forward and backward oscillation,
- **`Heave` (`Y`-axis):** vertical rising and falling motion, and
- **`Pitch` (`theta`):** gentle nose-up and nose-down tilting.

The mechanism studied in this project converts a **single continuous rotational input** (from an electric motor at constant angular speed `omega_2`) into a **repeating, smooth, combined oscillating motion** of the rider platform.

## 1.2 Real-World Need and Problem Statement
Access to real horses for training, physical therapy, or exercise is often limited by **high cost, space requirements, weather conditions, safety risks (falls or unpredictable animal behavior), and animal care demands**.

For beginners, rehabilitation patients, and indoor fitness users, there is a clear engineering need for a **compact, safe, affordable, and predictable mechanical platform** that reproduces the core planar riding motion (`surge`, `heave`, and `pitch`) continuously with minimal mechanical complexity and maintenance.

## 1.3 Real-World Applications
Horseback riding simulator mechanisms are widely used across four main areas:

1. **Medical Rehabilitation & Physical Therapy (`Hippotherapy`):**
   Used in clinics and rehabilitation centers to help patients (e.g., children with cerebral palsy, stroke survivors, or people with lower-back pain and posture issues) improve balance, trunk control, coordination, and core strength in a safe, repeatable indoor setting.
2. **Home Fitness & Core-Exercise Equipment:**
   Compact indoor machines that engage abdominal, back, pelvic, and thigh muscles through low-impact, rhythmic balance challenges.
3. **Equestrian Training & Skill Development:**
   Used by riding schools so beginners can safely learn posture, rhythm, and balance—and experienced riders can practice seat stability—before or between real riding sessions.
4. **Entertainment, Virtual Reality (`VR`), & Amusement Rides:**
   Mechanical riding horses in arcades, theme parks, and interactive `VR` simulators that synchronize platform motion with visual riding scenes.

## 1.4 Review of Existing Examples and Functional Characteristics
Existing horseback riding simulators fall into four general categories:

| Category | Typical Architecture | Key Functional Characteristics | Main Limitations |
|---|---|---|---|
| **Multi-`DoF` Professional Simulators** | `6-DoF` `Stewart Platform` (electro-mechanical or hydraulic actuators) | Very high realism (`surge`, `sway`, `heave`, `pitch`, `roll`, `yaw`); programmable gaits (`walk`, `trot`, `canter`). | Very expensive; complex multi-actuator control; high maintenance; large footprint. |
| **Clinical `Hippotherapy` Simulators** | Multi-axis motorized mechanical base (typically `2–3 DoF` with cam/linkage drives) | Smooth, repetitive, adjustable speed; safe medical-grade ergonomics; consistent therapeutic rhythm. | Moderate-to-high cost; heavier mechanical structure; specialized servicing. |
| **Home Fitness Riding Machines** | Compact electric motor with cam/crank-linkage drive (e.g., `Panasonic Joba`-style or `OSIM uGallop`-style) | Compact footprint; quiet indoor operation; low-impact continuous oval or figure-eight oscillation; simple user controls. | Limited gait variety; usually fixed stroke amplitude. |
| **Simple Mechanical / Arcade Horses** | `1-DoF` planar linkage (e.g., `Crank-Rocker` or dual-crank linkage) driven by a single motor | Very low cost; high durability; simple maintenance; predictable, continuous periodic motion with no complex electronics. | Fixed planar motion path (no lateral `roll`/`sway`). |

## 1.5 Recommended Images to Include in the Report
Add **3–4 clean, cited images** to this section before final PDF export:

- **`Figure 1-1`:** Example of a professional multi-`DoF` equestrian simulator (e.g., `Racewood`-style riding simulator used for rider training).
- **`Figure 1-2`:** Example of a compact home fitness riding simulator (e.g., `Panasonic Joba` or `OSIM uGallop`-type seat trainer).
- **`Figure 1-3`:** Example of a clinical `Hippotherapy` / rehabilitation riding simulator.
- **`Figure 1-4`:** Schematic comparison of horse saddle motion components (`surge`, `heave`, and `pitch` in the sagittal `X-Y` plane).

> *Note: Include a numbered caption and source URL/reference beneath each image.*

## 1.6 Functional Requirements and Design Constraints
To guide conceptual design and enable objective validation in `Section 7`, the target mechanism must satisfy the following requirements:

| # | Requirement Category | Target Specification | Engineering Reason |
|---|---|---|---|
| `1` | **Motion Type** | Combined oscillating planar motion: `surge` (`X`), `heave` (`Y`), and `pitch` (`theta`) | Reproduces the primary sagittal-plane feel of horseback riding. |
| `2` | **Input & Mobility** | `DoF = 1`, single continuous rotary motor (`omega_2 = 60 rpm = 2*pi rad/s`, `alpha_2 = 0`) | Low cost, simple control, rhythmic `1 cycle/s` stride frequency. |
| `3` | **Continuous Operation** | Full `360 deg` crank rotation with no `Dead Points`, `Change Points`, or separate circuits | Ensures smooth, uninterrupted cyclic motion without stalling. |
| `4` | **Saddle `Pitch` Range** | Gentle tilting within `|pitch| <= 12 deg` relative to horizontal | Realistic riding tilt while keeping the rider safe and balanced. |
| `5` | **Vertical `Heave` (`Y_P`)** | `0.08 m` to `0.20 m` peak-to-peak | Noticeable bouncing feel without excessive vertical travel or discomfort. |
| `6` | **Horizontal `Surge` (`X_P`)** | `0.10 m` to `0.25 m` peak-to-peak | Noticeable forward–backward rocking coordinated with `heave`. |
| `7` | **Transmission Angle (`gamma`)** | `40 deg <= gamma <= 140 deg` across the entire cycle | Guarantees smooth force transmission and avoids binding or high joint loads. |
| `8` | **Compact Footprint** | Base frame length `r_1 <= 0.80 m` | Fits comfortably in indoor, clinic, or home spaces. |
| `9` | **Simplicity & Reliability** | Minimum links and `Revolute` (`R`) pin joints only (no sliding rails requiring frequent lubrication) | Low manufacturing cost, lower friction, easy CAD/assembly, minimal wear. |
| `10` | **Dynamic Smoothness** | Continuous, periodic velocity and acceleration curves with no impact or discontinuity | Ensures rider comfort and reduces structural vibration. |