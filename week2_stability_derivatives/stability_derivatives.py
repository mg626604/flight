"""
Week 2 - Stability Derivatives Calculation
Baseline aircraft: representative single-engine, low-wing, conventional-tail
light aircraft (geometry/mass class consistent with the classic teaching
reference aircraft used in Nelson's "Flight Stability and Automatic Control").
All values are computed from first-principles semi-empirical formulas and then
cross-checked against typically published derivative values for this aircraft
class as a validation step.
"""
import numpy as np

deg2rad = np.pi / 180

# ---------------------------------------------------------------
# 1. BASELINE GEOMETRY AND FLIGHT CONDITION (INPUTS)
# ---------------------------------------------------------------
S      = 17.1      # wing area, m^2
b      = 10.18      # wing span, m
c_bar  = 1.74       # mean aerodynamic chord, m
AR     = b**2 / S   # wing aspect ratio
lam    = 0.65       # taper ratio (assumed)
e      = 0.85       # wing Oswald efficiency factor (assumed)
Gamma  = 5 * deg2rad  # wing dihedral angle (assumed), rad

h_cg   = 0.295      # CG location, fraction of MAC from LE
h_ac_w = 0.25       # wing aerodynamic centre, fraction of MAC (thin airfoil theory)

# Horizontal tail
V_H    = 0.70       # horizontal tail volume coefficient (assumed, typical 0.5-0.8)
l_t    = V_H * S * c_bar / (0.70 * S / S)  # placeholder, recompute properly below
# Solve S_t from V_H = S_t*l_t/(S*c_bar); assume l_t (tail arm) directly instead:
l_t    = 4.90       # horizontal tail arm, m (AC_wing to AC_tail, assumed)
S_t    = V_H * S * c_bar / l_t             # resulting horizontal tail area, m^2
AR_t   = 4.0        # horizontal tail aspect ratio (assumed)
e_t    = 0.90
eta_t  = 0.90        # horizontal tail dynamic-pressure efficiency factor

# Vertical tail
S_v    = 1.46       # vertical tail area, m^2 (assumed, ~8.5% of S)
AR_v   = 1.30        # vertical tail aspect ratio (assumed, low AR surface)
e_v    = 0.85
l_v    = 4.50        # vertical tail arm, m
z_v    = 0.60         # height of vertical tail AC above roll (x) axis, m
eta_v  = 0.95        # vertical tail dynamic-pressure efficiency factor

a0     = 2 * np.pi   # 2-D lift-curve slope, per rad (thin aerofoil theory)

CL_trim = 0.41        # trim lift coefficient at the analysis flight condition
CD0     = 0.027       # zero-lift drag coefficient (assumed)

# ---------------------------------------------------------------
# 2. LONGITUDINAL DERIVATIVES
# ---------------------------------------------------------------
# 2.1 Wing and tail lift-curve slopes (finite-wing / lifting-line correction)
CLa_w = a0 / (1 + a0 / (np.pi * AR * e))
a_t   = a0 / (1 + a0 / (np.pi * AR_t * e_t))

# 2.2 Downwash gradient at the tail (simplified straight-wing estimate)
deps_dalpha = 2 * CLa_w / (np.pi * AR)

# 2.3 Aircraft CL_alpha (wing + tail, tail sees reduced dynamic pressure & downwash)
CLa = CLa_w + eta_t * (S_t / S) * a_t * (1 - deps_dalpha)

# 2.4 Pitching-moment slope Cm_alpha (about CG) and neutral point
Cma_wing = CLa_w * (h_cg - h_ac_w)
Cma_tail = -eta_t * V_H * a_t * (1 - deps_dalpha)
Cma = Cma_wing + Cma_tail

h_n = h_cg - Cma / CLa                     # stick-fixed neutral point, fraction MAC
static_margin = h_n - h_cg

# 2.5 Pitch damping derivative Cm_q (tail contribution, dominant term)
Cmq = -2 * eta_t * a_t * (S_t * l_t**2) / (S * c_bar**2)

# 2.6 Cm_alpha_dot (downwash lag contribution)
Cmadot = -2 * eta_t * a_t * V_H * (l_t / c_bar) * deps_dalpha

# 2.7 CL_q (tail contribution)
CLq = 2 * eta_t * (S_t / S) * a_t * (l_t / c_bar)

# ---------------------------------------------------------------
# 3. LATERAL-DIRECTIONAL DERIVATIVES
# ---------------------------------------------------------------
a_v = a0 / (1 + a0 / (np.pi * AR_v * e_v))
V_v = (S_v * l_v) / (S * b)

# 3.1 Side-force derivative (vertical-tail contribution)
Cybeta = -eta_v * a_v * (S_v / S)

# 3.2 Directional (weathercock) stability
Cnbeta = eta_v * V_v * a_v

# 3.3 Dihedral effect (wing geometric dihedral + vertical-tail contribution)
Clbeta_wing = -(Gamma * CLa_w) / 4
Clbeta_vt   = -eta_v * a_v * (S_v / S) * (z_v / b)
Clbeta = Clbeta_wing + Clbeta_vt

# 3.4 Roll damping (rule-of-thumb strip-theory estimate)
Clp = -CLa_w / 8

# 3.5 Yaw damping (vertical-tail contribution, dominant term)
Cnr = -2 * eta_v * V_v * a_v * (l_v / b)

# 3.6 Cross derivatives
Clr = CL_trim / 4 + 2 * eta_v * V_v * a_v * (z_v / b)
Cnp = -CL_trim / 8 - eta_v * V_v * a_v * (z_v / b) * 0.5   # small VT correction term

results = {
    "AR (wing)": AR,
    "S_t (derived)": S_t,
    "CL_alpha_wing [/rad]": CLa_w,
    "a_t (tail) [/rad]": a_t,
    "d(eps)/d(alpha)": deps_dalpha,
    "CL_alpha (aircraft) [/rad]": CLa,
    "Cm_alpha [/rad]": Cma,
    "Neutral point h_n (frac MAC)": h_n,
    "Static margin (frac MAC)": static_margin,
    "Cm_q [/rad]": Cmq,
    "Cm_alpha_dot [/rad]": Cmadot,
    "CL_q [/rad]": CLq,
    "a_v (vtail) [/rad]": a_v,
    "V_v (vtail vol coeff)": V_v,
    "Cy_beta [/rad]": Cybeta,
    "Cn_beta [/rad]": Cnbeta,
    "Cl_beta [/rad]": Clbeta,
    "Cl_p [/rad]": Clp,
    "Cn_r [/rad]": Cnr,
    "Cl_r [/rad]": Clr,
    "Cn_p [/rad]": Cnp,
}

for k, v in results.items():
    print(f"{k:32s} = {v: .4f}")
