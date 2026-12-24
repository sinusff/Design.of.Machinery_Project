import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Polygon

os.makedirs("figures", exist_ok=True)

fig, ax = plt.subplots(figsize=(8.8, 5.4), dpi=150)
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

# Saddle center (coupler point P)
px, py = 0.0, 0.10
half_len = 0.62

# Tilted oval matching actual MATLAB 4-bar coupler path (slopes upward-right, +22 deg)
t = np.linspace(0, 2 * np.pi, 300)
oval_a, oval_b = 0.34, 0.13
tilt = np.deg2rad(22)
ox = px + oval_a * np.cos(t) * np.cos(tilt) - oval_b * np.sin(t) * np.sin(tilt)
oy = py + oval_a * np.cos(t) * np.sin(tilt) + oval_b * np.sin(t) * np.cos(tilt)
ax.plot(ox, oy, linestyle=":", color="#9c27b0", linewidth=2.0, zorder=1,
        label="Combined Saddle Path (Coupler Curve)")

# Ghosted extreme pitch positions (+/- 10 deg)
for ang_deg in [-10, 10]:
    ang = np.deg2rad(ang_deg)
    gx = [px - half_len * np.cos(ang), px + half_len * np.cos(ang)]
    gy = [py - half_len * np.sin(ang), py + half_len * np.sin(ang)]
    ax.plot(gx, gy, linestyle="--", color="#b0b0b0", linewidth=2.2, zorder=2)

# Minimal stylized horse-platform profile (neutral horizontal)
ax.plot([px - half_len, px + half_len], [py, py],
        color="#6d4c41", linewidth=9, solid_capstyle="round", zorder=3,
        label="Saddle Platform (Neutral)")

# Stylized head/neck on the left (front)
neck = Polygon([
    [-0.56, 0.11],
    [-0.74, 0.42],
    [-0.95, 0.44],
    [-1.08, 0.30],
    [-0.98, 0.24],
    [-0.82, 0.28],
    [-0.64, 0.08]
], closed=True, facecolor="#8d6e63", edgecolor="#4e342e", linewidth=1.4, zorder=4)
ax.add_patch(neck)

# Minimal tail line on the right (rear)
ax.plot([0.62, 0.80, 0.84], [0.09, -0.02, -0.18],
        color="#4e342e", linewidth=2.5, solid_capstyle="round", zorder=3)

# Front marker & Center point P
ax.scatter([-half_len], [py], s=65, color="#e65100", edgecolor="black", zorder=5)
ax.scatter([px], [py], s=85, color="#9c27b0", edgecolor="black", zorder=6,
           label="Rider Seat Point (P)")

# Label P cleanly below the oval with a subtle pointer
ax.annotate("P", xy=(px, py - 0.04), xytext=(px, py - 0.32),
            ha="center", va="center", fontsize=11.5, fontweight="bold",
            color="#6a1b9a",
            arrowprops=dict(arrowstyle="->", color="#6a1b9a", lw=1.1, alpha=0.7),
            bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.9))

# --- 1) HEAVE (Y) double-headed arrow ---
heave_arrow = FancyArrowPatch(
    (0.0, 0.36), (0.0, 0.96),
    arrowstyle="<|-|>", mutation_scale=16, linewidth=2.6, color="#1565c0", zorder=7
)
ax.add_patch(heave_arrow)
ax.text(0.0, 1.11, "Heave (Y)\nVertical Oscillation",
        ha="center", va="center", fontsize=10.5, fontweight="bold", color="#1565c0")

# --- 2) SURGE (X) double-headed arrow ---
surge_arrow = FancyArrowPatch(
    (-0.58, -0.54), (0.58, -0.54),
    arrowstyle="<|-|>", mutation_scale=16, linewidth=2.6, color="#2e7d32", zorder=7
)
ax.add_patch(surge_arrow)
ax.text(0.0, -0.75, "Surge (X)\nForward–Backward Oscillation",
        ha="center", va="center", fontsize=10.5, fontweight="bold", color="#2e7d32")

# --- 3) PITCH (theta) curved double-headed arrow ---
pitch_arrow = FancyArrowPatch(
    (0.96, -0.22), (0.96, 0.42),
    connectionstyle="arc3,rad=0.28",
    arrowstyle="<|-|>", mutation_scale=16, linewidth=2.6, color="#c62828", zorder=7
)
ax.add_patch(pitch_arrow)
ax.text(1.56, 0.10, "Pitch ($\\theta$)\nNose-Up / Nose-Down",
        ha="center", va="center", fontsize=10.5, fontweight="bold", color="#c62828")

# Small label for horse direction
ax.annotate("Front\n(Crank Side)", xy=(-0.95, 0.46), xytext=(-1.30, 0.74),
            ha="center", fontsize=9.5, color="#4e342e",
            arrowprops=dict(arrowstyle="->", color="#4e342e", lw=1.2))

# Global X-Y coordinate triad (bottom-left)
ox0, oy0 = -1.56, -0.82
ax.add_patch(FancyArrowPatch((ox0, oy0), (ox0 + 0.36, oy0),
                             arrowstyle="-|>", mutation_scale=12, lw=1.6, color="black"))
ax.add_patch(FancyArrowPatch((ox0, oy0), (ox0, oy0 + 0.36),
                             arrowstyle="-|>", mutation_scale=12, lw=1.6, color="black"))
ax.text(ox0 + 0.42, oy0, "X", fontsize=10, fontweight="bold", va="center")
ax.text(ox0, oy0 + 0.42, "Y", fontsize=10, fontweight="bold", ha="center")

# Formatting
ax.set_xlim(-1.75, 2.02)
ax.set_ylim(-0.98, 1.32)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("Figure 1-4: Sagittal-Plane Motion Components of a Horseback Riding Simulator",
             fontsize=12, fontweight="bold", pad=12)

# Clean horizontal legend centered BELOW the plot (zero overlap)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.02),
          ncol=3, frameon=True, edgecolor="#cccccc", fontsize=9.0)

output_path = os.path.join("figures", "figure_1_4_motion_components.png")
plt.savefig(output_path, dpi=300, bbox_inches="tight", facecolor="white")
print(f"Saved: {output_path}")
plt.show()