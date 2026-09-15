# R8-4 handoff: nonlinear disconjugacy detects the full semigroup <1>

AUTHOR PROOF, unreviewed. Branch:
worker/r8-bc-many-point-gpt-6-astra-pro-20260916.
Preceding head: 58784368248c57e2fb105341904e17c4304dab49.
Main incorporated: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
Consumers: Route B, CI/MR, Fitting-support and origin-support lanes.

New theorem: for every d>=4 and BOTH leading roots, the complete
normalized GGV system with m=mu3=0 and q=y^d+u*y^(d-1) forces u=0.
Every complex u is covered. No A-root configuration or multiplicity
assumption is used. The u=0 boundary is the homogeneous b=c=0 solution.
In particular the entire family has no bc!=0 point.

The active-drop semigroup is <1>=N at every nonzero-u point, so the
previous support-gap certificates do NOT already exclude this family.

New mechanism: reverse the exact high rows. After extracting the phase
u^r, set U_r=epsilon*(-1)^r*l_r/rho^r. Its nonlinear recurrence is a
second-order difference equation with a small nonnegative oscillatory
potential and NONNEGATIVE past-dependent forcing. A discrete Volterra
bound proves positivity of its causal Green kernels through r=2d-1.
It then follows that b*[y^3]A and c^2 have the SAME real-positive scalar
phase, while the actual origin row requires their positive combination
6b*[y^3]A+2c^2 to vanish. The changed source pivot for b is retained.

All-d proof: analytic bounds for negative a at d>=48 and positive a at
d>=12; the remaining finite degrees are certified by outward-rounded
2048-bit DYADIC intervals, integer arithmetic only, at both roots.
No numerical sign extrapolation, rational Groebner basis, or discarded
complex coefficient stratum is used. Scope is NOT arbitrary mixed support.

Note: r8-bc-dense-drop-one-gpt-6-astra-pro-20260916.md.
Checker: check_r8_dense_drop_one.py.
Executed: 78 PASS, 0 FAIL, 7.820 s; 55-second hard cap.
The original square supplies the row oracle; exact d=12 ascending-y
reconstructions separately verify both rational roots and E4!=0.
No independent referee review or repository-wide gate is claimed.

For general Q(z), the linear part is no longer quadratic and forcing
need not have one sign. That missing extension, plus m!=0, is the
remaining task, not a consequence of the one-drop proof.
