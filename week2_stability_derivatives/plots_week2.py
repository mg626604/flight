import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# ---------- Figure 1: Aircraft geometry / moment-arm schematic (side view) ----------
fig, ax = plt.subplots(figsize=(7.5, 3.4), dpi=200)

# Fuselage reference line
ax.plot([0, 6.2], [0, 0], color='black', lw=1.5)

# Wing (at x=1.6, representing quarter-chord/AC location)
x_ac_w = 1.6
ax.plot([x_ac_w - 0.05, x_ac_w + 0.05], [0.35, -0.35], color='#1F3864', lw=6, solid_capstyle='butt')
ax.text(x_ac_w, 0.55, "Wing AC\n(25% MAC)", ha='center', fontsize=8, color='#1F3864')

# CG location
x_cg = x_ac_w + (0.295 - 0.25) * 1.74
ax.plot(x_cg, 0, marker='o', color='red', ms=7, zorder=5)
ax.text(x_cg, -0.28, "CG\n(29.5% MAC)", ha='center', fontsize=8, color='red')

# Horizontal tail AC
l_t = 4.90
x_ht = x_ac_w + l_t
ax.plot([x_ht - 0.04, x_ht + 0.04], [0.28, -0.28], color='#2E5395', lw=5, solid_capstyle='butt')
ax.text(x_ht, 0.48, "H-Tail AC", ha='center', fontsize=8, color='#2E5395')

# Vertical tail (drawn above fuselage line, arm shown separately)
l_v = 4.50
x_vt = x_ac_w + l_v
ax.plot([x_vt, x_vt], [0, 0.9], color='#548235', lw=5, solid_capstyle='butt')
ax.text(x_vt, 1.05, "V-Tail AC", ha='center', fontsize=8, color='#548235')

# Moment-arm dimension lines
def dim_line(x0, x1, y, label, color='black'):
    ax.annotate('', xy=(x1, y), xytext=(x0, y),
                 arrowprops=dict(arrowstyle='<->', color=color, lw=0.9))
    ax.text((x0 + x1) / 2, y - 0.18, label, ha='center', fontsize=8, color=color)

dim_line(x_ac_w, x_ht, -0.9, "l_t = 4.90 m (H-tail arm)")
dim_line(x_ac_w, x_vt, -1.3, "l_v = 4.50 m (V-tail arm)")

ax.set_xlim(-0.3, 7.0)
ax.set_ylim(-1.7, 1.4)
ax.axis('off')
ax.set_title("Baseline Aircraft Reference Geometry (Side View, Not to Aerodynamic Scale)",
              fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig("/home/claude/geometry_schematic.png", dpi=200, bbox_inches='tight')
plt.close()

# ---------- Figure 2: CL vs alpha (wing, tail, aircraft) ----------
alpha_deg = np.linspace(-4, 14, 100)
alpha_rad = alpha_deg * np.pi / 180

CLa_w = 4.526
a_t = 4.039
deps = 0.4754
eta_t = 0.90
S_t_over_S = 4.2506 / 17.1
CLa_total = CLa_w + eta_t * S_t_over_S * a_t * (1 - deps)

alpha0_w = -1.5 * np.pi / 180  # zero-lift angle, wing (assumed, typical cambered aerofoil)

CL_wing = CLa_w * (alpha_rad - alpha0_w)
CL_total = CLa_total * (alpha_rad - alpha0_w)
CL_stall_limit = 1.45  # assumed CL_max for reference line

fig2, ax2 = plt.subplots(figsize=(6.5, 4.6), dpi=200)
ax2.plot(alpha_deg, CL_wing, '--', color='#8FAADC', lw=2, label="Wing alone")
ax2.plot(alpha_deg, CL_total, '-', color='#1F3864', lw=2.4, label="Full aircraft (wing + tail)")
ax2.axhline(CL_stall_limit, color='red', lw=1, linestyle=':', label="Assumed CL_max = 1.45")
ax2.axhline(0.41, color='green', lw=1, linestyle=':', label="Trim CL = 0.41")
ax2.axvline(0, color='gray', lw=0.6)
ax2.axhline(0, color='gray', lw=0.6)
ax2.set_xlabel("Angle of Attack, α (deg)", fontsize=10)
ax2.set_ylabel("Lift Coefficient, CL", fontsize=10)
ax2.set_title("Computed Lift-Curve Slope: Wing vs. Full Aircraft", fontsize=11, fontweight='bold')
ax2.legend(fontsize=8, loc='upper left')
ax2.grid(True, linestyle='--', alpha=0.4)
plt.tight_layout()
plt.savefig("/home/claude/cl_alpha_plot.png", dpi=200, bbox_inches='tight')
print("saved both figures")
