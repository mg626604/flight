# Flight Mechanics Internship

Weekly working repository for the Flight Mechanics Internship. Each week's
folder contains the Python scripts used to produce that week's results, the
generated figures, and (for reference) the submitted report.

**Intern:** Manikandan
**Track:** Flight Mechanics

## Repository

GitHub: https://github.com/mg626604/flight

## Structure

```
flight-mechanics-internship/
├── week1_planning/
│   ├── vn_diagram.py            # Generates the representative V-n envelope figure
│   └── outputs/
│       └── vn_diagram.png
├── week2_stability_derivatives/
│   ├── stability_derivatives.py # Full stability-derivative calculation (Sections 4-5 of report)
│   ├── plots_week2.py           # Geometry schematic + CL-alpha plot
│   └── outputs/
│       ├── geometry_schematic.png
│       ├── cl_alpha_plot.png
│       └── derivatives_output.txt   # Console output of stability_derivatives.py
├── reports/
│   ├── Week1_Planning_FlightEnvelope.docx
│   └── Week2_StabilityDerivatives.docx
├── requirements.txt
└── README.md
```

## Weekly Summary

### Week 1 — Planning and Flight Envelope
Research and planning phase: studied how the flight envelope (V-n diagram) is
handled in industry practice, defined scope/assumptions for the baseline
aircraft, listed reference standards (FAR/CS-23, MIL-A-8861B, MIL-F-8785C) and
tools, and produced a 6-week work plan. `vn_diagram.py` generates the
representative V-n diagram included in the report.

### Week 2 — Stability Derivatives
Hands-on calculation phase. `stability_derivatives.py` computes the full set
of longitudinal derivatives (CL_α, Cm_α, Cm_q, Cm_α̇, CL_q, neutral point,
static margin) and lateral-directional derivatives (Cy_β, Cn_β, Cl_β, Cl_p,
Cn_r, Cl_r, Cn_p) for the baseline aircraft, using standard semi-empirical
formulas (Nelson, *Flight Stability and Automatic Control*). Every result is
cross-checked against typically published values for this aircraft class; see
the report for the full worked derivation and validation table.
`plots_week2.py` generates the supporting geometry schematic and lift-curve
plots.

## Baseline Aircraft (used from Week 2 onward)

Representative single-engine, low-wing, conventional-tail light aircraft,
FAR/CS-23 Normal category:

| Parameter | Value |
|---|---|
| Wing area, S | 17.10 m² |
| Wing span, b | 10.18 m |
| Mean aerodynamic chord, c̄ | 1.74 m |
| Aspect ratio, AR | 6.06 |
| CG location | 0.295 c̄ |
| Horizontal tail volume coeff., V_H | 0.70 |
| Trim CL | 0.41 |

Full geometry and all assumptions are listed in `reports/Week2_StabilityDerivatives.docx`, Section 3 and Section 7.

## How to Run

```bash
pip install -r requirements.txt

# Week 1
cd week1_planning
python vn_diagram.py

# Week 2
cd ../week2_stability_derivatives
python stability_derivatives.py     # prints all stability derivatives
python plots_week2.py               # generates geometry schematic + CL-alpha plot
```

## References

- FAR / 14 CFR Part 23 — Airworthiness Standards: Normal Category Airplanes
- EASA CS-23
- MIL-A-8861B(ASG) — Airplane Strength and Rigidity, Flight Loads
- MIL-F-8785C — Flying Qualities of Piloted Airplanes
- Nelson, R. C., *Flight Stability and Automatic Control*
- Raymer, D. P., *Aircraft Design: A Conceptual Approach*

## Status

- [x] Week 1 — Planning and Flight Envelope
- [x] Week 2 — Stability Derivatives
- [ ] Week 3 — V-n Manoeuvre Envelope Construction
- [ ] Week 4 — Gust Envelope & Combined Envelope
- [ ] Week 5 — Sensitivity & Validation
- [ ] Week 6 — Final Documentation
