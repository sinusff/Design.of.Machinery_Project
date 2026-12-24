import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyArrowPatch, Polygon

os.makedirs("figures", exist_ok=True)

# Exact geometry (open configuration at theta_2 = 60 deg)
r1, r2, r3, r4 = 0.60, 0.10, 0.62, 0.30
r5 = 0.38
alpha = np.deg2rad(20)
t2 = np.deg2rad(60)

K1 = r1 / r2
K2 = r1 / r4
K3 = (r2**2 - r3**2 + r4**2 + r1**2) / (2 * r2 * r4)
K4 = r1 / r3
K5 = (r4**2 - r1**2 - r2**2 - r3**2) / (2 * r2 * r3)

A_c = np.cos(t2) - K1 - K2 * np.cos(t2) + K3
B_c = -2 * np.sin(t2)
C_c = K1 - (K2 + 1) * np.cos(t2) + K3
t4 = 2 * np.arctan((-B_c - np.sqrt(B_c**2 - 4 * A_c * C_c)) / (2 * A_c))

D_c = np.cos(t2) - K1 + K4 * np.cos(t2) + K5
E_c = -2 * np.sin(t2)
F_c = K1 + (K4 - 1) * np.cos(t2) + K5
t3 = 2 * np.arctan((-E_c - np.sqrt(E_c**2 - 4 * D_c * F_c)) / (2 * D_c))

O2 = np.array([0.0, 0.0])
O4 = np.array([r1, 0.0])
A = np.array([r2 * np.cos(t2), r2 * np.sin(t2)])
B = np.array([r1 + r4 * np.cos(t4), r4 * np.sin(t4)])
P = A + np.array([r5 * np.cos(t3 + alpha), r5 * np.sin(t3 + alpha)])

def draw_ground_pivot(ax, center, size=0.036):
    cx, cy = center
    tri = Polygon([
        [cx, cy],
        [cx - size, cy - size * 1.15],
        [cx + size, cy - size * 1.15]
    ], closed=True, facecolor="#e0e0e0", edgecolor="black", linewidth=1.3, zorder=3)
    ax.add_patch(tri)
    yb = cy - size * 1.15
    ax.plot([cx - size * 1.3, cx + size * 1.3], [yb, yb], "k-", lw=1.4, zorder=3)
    for hx in np.linspace(cx - size * 1.15, cx + size * 1.0, 6):
        ax.plot([hx, hx - 0.016], [yb, yb - 0.022], "k-", lw=0.9, zorder=3)

fig, ax = plt.subplots(figsize=(8.6, 5.2), dpi=150)
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

# Reference dashed lines (GCS + LNCS horizontal axes)
ax.plot([-0.14, 0.78], [0, 0], "k--", lw=0.9, alpha=0.55, zorder=1)
ax.plot([A[0], A[0] + 0.30], [A[1], A[1]], "k--", lw=0.9, alpha=0.55, zorder=1)

# Ground link 1
ax.plot([O2[0], O4[0]], [O2[1], O4[1]], color="#424242", lw=2.2, ls="-.", zorder=2)

# Coupler shaded triangle (Link 3: A-B-P)
tri3 = Polygon([A, B, P], closed=True, facecolor="#bbdefb", edgecolor="#1565c0",
               alpha=0.55, lw=1.8, zorder=2)
ax.add_patch(tri3)

# Main binary links (2, 3, 4) and AP line
ax.plot([O2[0], A[0]], [O2[1], A[1]], color="#c62828", lw=3.8, zorder=4)
ax.plot([A[0], B[0]], [A[1], B[1]], color="#1565c0", lw=3.2, zorder=4)
ax.plot([O4[0], B[0]], [O4[1], B[1]], color="#2e7d32", lw=3.5, zorder=4)
ax.plot([A[0], P[0]], [A[1], P[1]], color="#0d47a1", lw=2.0, ls="-", zorder=4)

# Visual saddle seat bar centered at P (neutral horizontal line for conceptual clarity)
ax.plot([P[0] - 0.14, P[0] + 0.14], [P[1], P[1]],
        color="#6d4c41", lw=6.5, solid_capstyle="round", zorder=5)

# Ground pivots
draw_ground_pivot(ax, O2)
draw_ground_pivot(ax, O4)

# Revolute pin joints (standard hollow white circles)
for pt in [O2, A, B, O4]:
    ax.scatter(pt[0], pt[1], s=75, facecolor="white", edgecolor="black", lw=1.8, zorder=6)
ax.scatter(P[0], P[1], s=85, facecolor="#9c27b0", edgecolor="black", lw=1.6, zorder=7)

# Angle arcs
# theta_2
ax.add_patch(Arc(O2, 0.11, 0.11, angle=0, theta1=0, theta2=np.rad2deg(t2),
                 color="#c62828", lw=1.5, zorder=5))
ax.text(0.068, 0.028, r"$\theta_2$", fontsize=11, color="#c62828", fontweight="bold")

# theta_3
ax.add_patch(Arc(A, 0.34, 0.34, angle=0, theta1=0, theta2=np.rad2deg(t3),
                 color="#1565c0", lw=1.5, zorder=5))
ax.text(A[0] + 0.19, A[1] + 0.024, r"$\theta_3$", fontsize=11, color="#1565c0", fontweight="bold")

# alpha (between AB and AP)
ax.add_patch(Arc(A, 0.25, 0.25, angle=0, theta1=np.rad2deg(t3),
                 theta2=np.rad2deg(t3 + alpha), color="#6a1b9a", lw=1.5, zorder=5))
mid_a = t3 + 0.5 * alpha
ax.text(A[0] + 0.155 * np.cos(mid_a), A[1] + 0.155 * np.sin(mid_a),
        r"$\alpha$", fontsize=11, color="#6a1b9a", fontweight="bold", ha="center", va="center")

# theta_4
ax.add_patch(Arc(O4, 0.16, 0.16, angle=0, theta1=0, theta2=np.rad2deg(t4),
                 color="#2e7d32", lw=1.5, zorder=5))
ax.text(O4[0] + 0.088, 0.072, r"$\theta_4$", fontsize=11, color="#2e7d32", fontweight="bold")

# Input rotation arrow omega_2 (CCW around O2, shifted cleanly clear)
w_arrow = FancyArrowPatch(
    (-0.056, 0.068), (-0.086, -0.026),
    connectionstyle="arc3,rad=0.32",
    arrowstyle="-|>", mutation_scale=13, lw=2.0, color="#c62828", zorder=6
)
ax.add_patch(w_arrow)
ax.text(-0.145, 0.028, r"$\omega_2$", fontsize=11.5, color="#c62828", fontweight="bold")

# Point & Link labels (all polished, zero overlap)
ax.text(O2[0], -0.095, r"$O_2$ (Motor)", fontsize=10, fontweight="bold", ha="center")
ax.text(O4[0], -0.095, r"$O_4$", fontsize=10, fontweight="bold", ha="center")
ax.text(A[0] - 0.032, A[1] + 0.026, "A", fontsize=11, fontweight="bold")
ax.text(B[0] + 0.022, B[1] + 0.015, "B", fontsize=11, fontweight="bold")
ax.text(P[0], P[1] + 0.042, "P (Saddle Seat)", fontsize=10, fontweight="bold",
        color="#6a1b9a", ha="center")

ax.text(0.30, -0.036, r"Link 1 ($r_1$, Ground)", fontsize=9.8, ha="center", color="#424242")
ax.annotate(r"Link 2 ($r_2$)", xy=(0.024, 0.044), xytext=(-0.105, 0.145),
            fontsize=9.5, color="#c62828", fontweight="bold", ha="center",
            arrowprops=dict(arrowstyle="->", color="#c62828", lw=1.2))
ax.text(0.335, 0.188, r"Link 3 ($r_3$, Coupler)", fontsize=9.8, color="#1565c0", ha="center",
        rotation=np.rad2deg(t3))
ax.text(0.175, 0.235, r"$r_5$", fontsize=10, color="#0d47a1", fontweight="bold")
ax.text(0.638, 0.165, r"Link 4 ($r_4$, Rocker)", fontsize=9.6, color="#2e7d32", ha="left")

# Coordinate triad label (X, Y)
ax.add_patch(FancyArrowPatch((0.68, 0.0), (0.80, 0.0),
                             arrowstyle="-|>", mutation_scale=11, lw=1.4, color="black"))
ax.add_patch(FancyArrowPatch((0.0, 0.0), (0.0, 0.43),
                             arrowstyle="-|>", mutation_scale=11, lw=1.4, color="black", alpha=0.35))
ax.text(0.815, 0.0, "X", fontsize=10.5, fontweight="bold", va="center")
ax.text(-0.022, 0.43, "Y", fontsize=10.5, fontweight="bold", ha="right")

ax.set_xlim(-0.20, 0.87)
ax.set_ylim(-0.14, 0.47)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("Figure 2-1: Preliminary Kinematic Diagram of the Selected Four-Bar Riding Simulator",
             fontsize=11.8, fontweight="bold", pad=10)

out = os.path.join("figures", "figure_2_1_kinematic_schematic.png")
plt.savefig(out, dpi=300, bbox_inches="tight", facecolor="white")
print(f"Saved: {out}")
plt.show()