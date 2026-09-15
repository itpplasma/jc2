# R8-6 controller handoff: the remaining A/B problem is six exact overlaps

Read `r8-h10-six-overlap-transfer-gpt-6-astra-pro-20260916.md` and `r8-h10-two-endpoint-source-primitives-gpt-6-astra-pro-20260916.md`.

For `h=mn`, `E=3(m+n)-2`, `I=6(m+n)+1`, choose the binomial-defect row

    ell*=6h-2E.

Its row polynomial has degree `D=3E`. The finite source window reconstructs `a_0..a_E`; the polar source window reconstructs `a_(E-5)..a_D`. Their union is EVERY coefficient and the intersection has exactly six entries. Thus whole-row compatibility is equivalent to six explicit equations (10), not a rank heuristic.

After source-free normal-form subtraction, the finite source primitive contributes only the nonzero `delta^E z^ell*` top coefficient (leading coefficient of the explicit `R_A/R_B`), while the polar source primitive has maximal z degree `ell*-3` and contributes zero directly in this row.

Therefore the only possible cancellation is by legitimate source-free resonant forcing linked through the SAME global `F,G`. Independent formal endpoint resonances are forbidden and would make the test vacuous.

This is the exact finite target for a controller symbolic elimination: express the six overlaps after the existing R7 projection recurrence/composition gauge, eliminate the globally linked resonance constants, and test whether the source direction survives. The row sizes at the calibrations are small in recovered coordinates:

    (2,7): E=25, I=55, D=75, overlap a_20..a_25;
    (3,7): E=28, I=61, D=84, overlap a_23..a_28.

No Groebner basis is needed to build this 6-row quotient. A fixed-calibration nonzero determinant would remain only a calibration; the desired proof must simplify symbolically on `n=4m-1` and `2n=5m-1`.
