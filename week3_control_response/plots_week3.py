import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

deg2rad = np.pi / 180

# Values carried from week3_control_response.py console output
wn_sp, zeta_sp = 6.299, 0.961
wn_dr, zeta_dr = 2.802, 0.199
tau_roll = 0.0781
q_peak_deg = 4.34     # deg/s magnitude for -5 deg elevator step (nose-up)
p_ss_deg = 23.27       # deg/s steady roll rate for 10 deg aileron step
beta0_deg = 4.0        # deg, assumed initial sideslip perturbation for dutch-roll release

t = np.linspace(0, 3, 900)

# ---------- 1. Short-period pitch-rate response to elevator step ----------
wd_sp = wn_sp * np.sqrt(1 - zeta_sp**2) if zeta_sp < 1 else 0
if zeta_sp < 1:
    q_t = q_peak_deg * (1 - np.exp(-zeta_sp * wn_sp * t) *
                         (np.cos(wd_sp * t) + (zeta_sp / np.sqrt(1 - zeta_sp**2)) * np.sin(wd_sp * t)))
else:
    # overdamped/critically-damped fallback
    q_t = q_peak_deg * (1 - np.exp(-wn_sp * t) * (1 + wn_sp * t))

fig1, ax1 = plt.subplots(figsize=(6.5, 4.0), dpi=200)
ax1.plot(t, q_t, color='#1F3864', lw=2.2)
ax1.axhline(q_peak_deg, color='red', lw=0.9, linestyle=':', label=f"Steady value ({q_peak_deg:.1f} deg/s)")
ax1.set_xlabel("Time (s)", fontsize=10)
ax1.set_ylabel("Pitch rate, q (deg/s)", fontsize=10)
ax1.set_title(f"Short-Period Response to 5\u00B0 Elevator Step\n(\u03C9n={wn_sp:.2f} rad/s, \u03B6={zeta_sp:.2f})",
              fontsize=10.5, fontweight='bold')
ax1.grid(True, linestyle='--', alpha=0.4)
ax1.legend(fontsize=8)
plt.tight_layout()
plt.savefig("/home/claude/short_period_response.png", dpi=200, bbox_inches='tight')
plt.close()

# ---------- 2. Roll-rate response to aileron step (first order) ----------
t2 = np.linspace(0, 0.6, 600)
p_t = p_ss_deg * (1 - np.exp(-t2 / tau_roll))

fig2, ax2 = plt.subplots(figsize=(6.5, 4.0), dpi=200)
ax2.plot(t2, p_t, color='#2E5395', lw=2.2)
ax2.axhline(p_ss_deg, color='red', lw=0.9, linestyle=':', label=f"Steady roll rate ({p_ss_deg:.1f} deg/s)")
ax2.axvline(tau_roll, color='gray', lw=0.8, linestyle='--', label=f"\u03C4 = {tau_roll:.3f} s")
ax2.set_xlabel("Time (s)", fontsize=10)
ax2.set_ylabel("Roll rate, p (deg/s)", fontsize=10)
ax2.set_title("Roll-Subsidence Response to 10\u00B0 Aileron Step\n(First-Order Approximation)",
              fontsize=10.5, fontweight='bold')
ax2.grid(True, linestyle='--', alpha=0.4)
ax2.legend(fontsize=8)
plt.tight_layout()
plt.savefig("/home/claude/roll_response.png", dpi=200, bbox_inches='tight')
plt.close()

# ---------- 3. Dutch-roll sideslip decay following a rudder doublet release ----------
t3 = np.linspace(0, 8, 1600)
wd_dr = wn_dr * np.sqrt(1 - zeta_dr**2)
beta_t = beta0_deg * np.exp(-zeta_dr * wn_dr * t3) * np.cos(wd_dr * t3)
envelope = beta0_deg * np.exp(-zeta_dr * wn_dr * t3)

fig3, ax3 = plt.subplots(figsize=(6.5, 4.0), dpi=200)
ax3.plot(t3, beta_t, color='#548235', lw=2.0, label="Sideslip, \u03B2(t)")
ax3.plot(t3, envelope, color='gray', lw=1.0, linestyle='--', label="Decay envelope")
ax3.plot(t3, -envelope, color='gray', lw=1.0, linestyle='--')
ax3.axhline(0, color='black', lw=0.6)
ax3.set_xlabel("Time (s)", fontsize=10)
ax3.set_ylabel("Sideslip angle, \u03B2 (deg)", fontsize=10)
ax3.set_title(f"Dutch-Roll Response Following a Rudder Doublet Release\n(\u03C9n={wn_dr:.2f} rad/s, \u03B6={zeta_dr:.2f})",
              fontsize=10.5, fontweight='bold')
ax3.grid(True, linestyle='--', alpha=0.4)
ax3.legend(fontsize=8)
plt.tight_layout()
plt.savefig("/home/claude/dutch_roll_response.png", dpi=200, bbox_inches='tight')
print("saved 3 control response plots")
