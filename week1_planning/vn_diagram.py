import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Illustrative V-n (flight envelope) diagram for a general aviation class aircraft
# (Values are representative/illustrative, not aircraft-specific)

V_S1 = 1.0    # normalized stall speed, clean, n=1
n_max = 3.8   # positive limit load factor (CS-23/FAR 23 normal category)
n_min = -1.52 # negative limit load factor
V_A = np.sqrt(n_max) * V_S1     # maneuvering speed
V_C = 2.4 * V_S1                 # cruise speed (illustrative)
V_D = 1.4 * V_C                  # dive speed (illustrative)
V_S1_neg = np.sqrt(abs(1/n_min)) * V_S1  # speed where negative stall curve meets n_min region reference

fig, ax = plt.subplots(figsize=(7.5, 5.2), dpi=200)

# Positive stall boundary: n = (V/V_S1)^2, from V=0 up to V_A
V_pos_stall = np.linspace(0, V_A, 100)
n_pos_stall = (V_pos_stall / V_S1) ** 2
ax.plot(V_pos_stall, n_pos_stall, 'b-', lw=2)

# Top limit line: n_max from V_A to V_D
ax.plot([V_A, V_D], [n_max, n_max], 'b-', lw=2)

# High speed limit (dive) line
ax.plot([V_D, V_D], [n_max, n_min], 'b-', lw=2)

# Negative stall boundary
V_neg_stall = np.linspace(0, V_A * 0.85, 100)
n_neg_stall = -(V_neg_stall / (V_S1 * np.sqrt(abs(n_min)))) ** 2
n_neg_stall = np.clip(n_neg_stall, n_min, 0)
ax.plot(V_neg_stall, n_neg_stall, 'b-', lw=2)

V_G = V_A * 0.85
# Bottom limit line: n_min from V_G to V_C
ax.plot([V_G, V_C], [n_min, n_min], 'b-', lw=2)
# Closing line from n_min at V_C to n_max at V_D (roughly)
ax.plot([V_C, V_D], [n_min, n_max*0], 'b-', lw=1.5, alpha=0)  # placeholder not used

# Correct closing segment from negative envelope to V_D at n=0 boundary then up to n_max at V_D handled above
ax.plot([V_C, V_D], [n_min, n_min], 'b-', lw=0, alpha=0)

# Zero line
ax.axhline(0, color='gray', lw=0.8)
ax.axvline(0, color='gray', lw=0.8)

# Reference points
pts = {
    "S (Stall, n=1)": (V_S1, 1),
    "A (Maneuvering)": (V_A, n_max),
    "C (Cruise)": (V_C, n_max),
    "D (Dive)": (V_D, n_max),
    "G (Neg. stall)": (V_G, n_min),
    "F (Neg. limit)": (V_C, n_min),
}
for label, (x, y) in pts.items():
    ax.plot(x, y, 'ko', ms=4)

ax.set_xlabel("Equivalent Airspeed, V (normalized units)", fontsize=10)
ax.set_ylabel("Load Factor, n", fontsize=10)
ax.set_title("Representative V–n Flight Envelope Diagram\n(Normal Category, Illustrative)", fontsize=11, fontweight='bold')
ax.set_xlim(0, V_D * 1.15)
ax.set_ylim(n_min - 1, n_max + 1)
ax.grid(True, linestyle='--', alpha=0.4)

ax.annotate("Positive stall\nboundary (n = (V/Vs)^2)", xy=(V_A*0.5, (V_A*0.5/V_S1)**2), xytext=(V_A*0.15, n_max*0.6),
            fontsize=8, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate("Structural limit\n(n_max)", xy=((V_A+V_C)/2, n_max), xytext=((V_A+V_C)/2 - 0.3, n_max + 0.6),
            fontsize=8, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate("Negative limit\n(n_min)", xy=((V_G+V_C)/2, n_min), xytext=((V_G+V_C)/2 - 0.3, n_min - 1.0),
            fontsize=8, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate("Dive speed\nboundary", xy=(V_D, (n_max+n_min)/2), xytext=(V_D*1.03, (n_max+n_min)/2),
            fontsize=8)

plt.tight_layout()
plt.savefig("/home/claude/vn_diagram.png", dpi=200, bbox_inches='tight')
print("saved")
