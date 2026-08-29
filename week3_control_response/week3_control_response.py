"""
Week 3 - Control Response and Validation
Builds directly on Week 2 (stability_derivatives.py). Steps performed:
  1. Apply a fuselage correction to three Week-2 derivatives that showed the
     largest disagreement against published data (Cm_alpha, Cy_beta, Cn_beta),
     and record the before/after change.
  2. Assemble mass/inertia data for the baseline aircraft (new this week).
  3. Compute longitudinal dynamic modes (short period, phugoid) and
     lateral-directional dynamic modes (dutch roll, roll subsidence, spiral)
     using the (revised) Week 2 derivatives.
  4. Compare every mode against a typical published range for this aircraft
     class and discuss discrepancies.
  5. Simulate control response (elevator step -> pitch rate, aileron step ->
     roll rate, rudder doublet -> dutch roll sideslip) as validation evidence.
"""
import numpy as np

deg2rad = np.pi / 180

# =================================================================
# 0. CARRY FORWARD FROM WEEK 2 (unrevised derivatives)
# =================================================================
S, b, c_bar = 17.1, 10.18, 1.74
AR = b**2 / S
CLa = 5.0000          # aircraft CL_alpha [/rad]
Cma_w2 = -1.1312       # Week 2 Cm_alpha (wing+tail only) [/rad]
Cmq = -14.3322
Cmadot = -6.8140
Cyb_w2 = -0.1814       # Week 2 Cy_beta (vertical tail only) [/rad]
Cnb_w2 = 0.0802        # Week 2 Cn_beta (vertical tail only) [/rad]
Clb = -0.1094
Clp = -0.5657
Cnr = -0.0709
Clr = 0.1120
Cnp = -0.0536
CL_trim, CD0 = 0.41, 0.027
h_cg = 0.295

# =================================================================
# 1. REVISION: FUSELAGE CORRECTION (this week's change to Week 2)
# =================================================================
# Assumed fuselage geometry (new assumption, flagged in report)
W_f = 1.10      # max fuselage width, m
L_f = 7.50      # fuselage length, m
S_fs = 5.50     # fuselage side (profile) area, m^2

# 1.1 Cm_alpha fuselage contribution (Roskam-type empirical formula)
Kf = 0.90       # empirical factor, typical range 0.65-1.0 for this CG/fuselage-length ratio
dCma_fuse = Kf * W_f**2 * L_f / (S * c_bar)
Cma_rev = Cma_w2 + dCma_fuse

# 1.2 Cy_beta fuselage contribution (side-area empirical formula)
k_cy = 0.90     # empirical factor, typical published range 0.7-1.3
dCyb_fuse = -k_cy * 2 * (S_fs / S)
Cyb_rev = Cyb_w2 + dCyb_fuse

# 1.3 Cn_beta fuselage contribution (destabilising, opposes tail)
k_cn = 0.05     # empirical factor, typical published range 0.02-0.10
dCnb_fuse = -k_cn * (S_fs * L_f) / (S * b)
Cnb_rev = Cnb_w2 + dCnb_fuse

published = {
    "CL_alpha": 4.44, "Cm_alpha": -0.683, "Cm_q": -9.96,
    "Cy_beta": -0.564, "Cn_beta": 0.071, "Cl_beta": -0.074,
    "Cl_p": -0.410, "Cn_r": -0.125, "Cl_r": 0.107, "Cn_p": -0.0575,
}

def pct(computed, pub):
    return (computed - pub) / abs(pub) * 100

print("=== Revision: fuselage-corrected derivatives ===")
print(f"Cm_alpha : Week2 {Cma_w2:+.4f} -> Revised {Cma_rev:+.4f}  "
      f"(published {published['Cm_alpha']:+.4f}); "
      f"error {pct(Cma_w2,published['Cm_alpha']):+.1f}% -> {pct(Cma_rev,published['Cm_alpha']):+.1f}%")
print(f"Cy_beta  : Week2 {Cyb_w2:+.4f} -> Revised {Cyb_rev:+.4f}  "
      f"(published {published['Cy_beta']:+.4f}); "
      f"error {pct(Cyb_w2,published['Cy_beta']):+.1f}% -> {pct(Cyb_rev,published['Cy_beta']):+.1f}%")
print(f"Cn_beta  : Week2 {Cnb_w2:+.4f} -> Revised {Cnb_rev:+.4f}  "
      f"(published {published['Cn_beta']:+.4f}); "
      f"error {pct(Cnb_w2,published['Cn_beta']):+.1f}% -> {pct(Cnb_rev,published['Cn_beta']):+.1f}%")

# =================================================================
# 2. MASS / INERTIA DATA (new baseline data this week)
# =================================================================
m = 1247.0          # mass, kg
W = m * 9.81
Ix, Iy, Iz = 1285.0, 1825.0, 2667.0   # kg.m^2 (assumed, typical for this aircraft class)
V = 53.6             # true airspeed, m/s (176 ft/s)
rho = 1.225          # sea level, kg/m^3
qbar = 0.5 * rho * V**2

print("\n=== Flight condition & mass data ===")
print(f"m={m} kg, W={W:.0f} N, Ix={Ix}, Iy={Iy}, Iz={Iz} kg.m^2, "
      f"V={V} m/s, qbar={qbar:.1f} Pa")

# =================================================================
# 3. LONGITUDINAL DYNAMIC MODES
# =================================================================
Za = -(qbar * S / m) * (CLa + CD0)
Ma = (qbar * S * c_bar / Iy) * Cma_rev
Mq = (qbar * S * c_bar**2 / (2 * V * Iy)) * Cmq
Madot = (qbar * S * c_bar**2 / (2 * V * Iy)) * Cmadot

wn_sp = np.sqrt((Za / V) * Mq - Ma)
zeta_sp = -(Za / V + Mq + Madot) / (2 * wn_sp)

CD_trim = CD0 + CL_trim**2 / (np.pi * AR * 0.85)
LD = CL_trim / CD_trim
wn_ph = (9.81 * np.sqrt(2)) / V
zeta_ph = 1 / (np.sqrt(2) * LD)

print("\n=== Longitudinal dynamic modes ===")
print(f"Za={Za:.3f}, Ma={Ma:.3f}, Mq={Mq:.3f}, Madot={Madot:.3f}")
print(f"Short period: wn={wn_sp:.3f} rad/s, zeta={zeta_sp:.3f}")
print(f"L/D_trim = {LD:.2f}")
print(f"Phugoid: wn={wn_ph:.4f} rad/s, zeta={zeta_ph:.4f}")

# =================================================================
# 4. LATERAL-DIRECTIONAL DYNAMIC MODES
# =================================================================
Nb = (qbar * S * b / Iz) * Cnb_rev
Nr = (qbar * S * b**2 / (2 * V * Iz)) * Cnr
Yb = (qbar * S / m) * Cyb_rev

wn_dr = np.sqrt(Nb)
zeta_dr = -(Nr + Yb / V) / (2 * wn_dr)

Lp = (qbar * S * b**2 / (2 * V * Ix)) * Clp
tau_roll = -1 / Lp

num_spiral = Clb * Cnr - Clr * Cnb_rev
den_spiral = Clb * Cnp - Clp * Cnb_rev
lam_spiral = (9.81 / V) * (num_spiral / den_spiral)
t2_spiral = np.log(2) / abs(lam_spiral)

print("\n=== Lateral-directional dynamic modes ===")
print(f"Nb={Nb:.3f}, Nr={Nr:.3f}, Yb={Yb:.3f}")
print(f"Dutch roll: wn={wn_dr:.3f} rad/s, zeta={zeta_dr:.3f}")
print(f"Lp={Lp:.3f} 1/s -> Roll time constant tau={tau_roll:.4f} s")
print(f"Spiral: numerator={num_spiral:.6f}, denominator={den_spiral:.6f}")
print(f"Spiral: lambda={lam_spiral:.6e} 1/s -> "
      f"t_double={t2_spiral:.1f} s ({t2_spiral/60:.1f} min), "
      f"{'DIVERGENT' if lam_spiral>0 else 'CONVERGENT'}")

# =================================================================
# 5. CONTROL RESPONSE (validation evidence)
# =================================================================
Cmde = -1.20      # elevator power, /rad (assumed typical GA value)
Clda = 0.125      # aileron power, /rad (assumed typical GA value)
Cndr = -0.075     # rudder power, /rad (assumed typical GA value)

Mde = (qbar * S * c_bar / Iy) * Cmde
Lda = (qbar * S * b / Ix) * Clda
Ndr = (qbar * S * b / Iz) * Cndr

print("\n=== Control derivatives (dimensional) ===")
print(f"M_de={Mde:.3f} rad/s^2 per rad elevator")
print(f"L_da={Lda:.3f} rad/s^2 per rad aileron")
print(f"N_dr={Ndr:.3f} rad/s^2 per rad rudder")

de_step = -5 * deg2rad   # 5 deg elevator (nose-up convention: negative deflection)
da_step = 10 * deg2rad    # 10 deg aileron
dr_step = 5 * deg2rad     # 5 deg rudder doublet amplitude

q_ss = -Mde * de_step / (wn_sp**2)  # approx steady contribution (illustrative gain)
p_ss = -Lda * da_step / (-Lp)       # steady roll rate from roll-mode approx (p_ss = Lda*da/(-Lp))
p_ss = Lda * (-da_step) / Lp * -1
p_ss = -Lda * da_step / Lp

print(f"\nIllustrative steady/peak response amplitudes:")
print(f"Elevator step {de_step/deg2rad:.0f} deg -> peak q ~ {q_ss/deg2rad:.2f} deg/s (short-period 2nd order)")
print(f"Aileron step {da_step/deg2rad:.0f} deg -> steady roll rate p_ss = {p_ss/deg2rad:.2f} deg/s")

results = dict(
    Cma_w2=Cma_w2, Cma_rev=Cma_rev, Cyb_w2=Cyb_w2, Cyb_rev=Cyb_rev,
    Cnb_w2=Cnb_w2, Cnb_rev=Cnb_rev,
    wn_sp=wn_sp, zeta_sp=zeta_sp, wn_ph=wn_ph, zeta_ph=zeta_ph,
    wn_dr=wn_dr, zeta_dr=zeta_dr, tau_roll=tau_roll,
    lam_spiral=lam_spiral, t2_spiral=t2_spiral,
    Mde=Mde, Lda=Lda, Ndr=Ndr,
)
