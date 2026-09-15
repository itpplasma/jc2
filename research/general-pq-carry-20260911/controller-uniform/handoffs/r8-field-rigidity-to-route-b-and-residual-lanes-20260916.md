# R8-4 handoff: reconstruct the full lift over the upper-half field of A

AUTHOR PROOF, unreviewed. Branch:
worker/r8-bc-many-point-gpt-6-astra-pro-20260916.
First mathematical checkpoint: a546ff4db56c7d9c6614fab0193060975dc40ccc.
Main incorporated: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
Consumers: Route B, corrected-system contract, CI/MR, coefficient-space,
and actual-field norm/profile workers. No H9/H10 dependency is asserted.

## New full-solution theorem, BOTH m strata and BOTH leading roots

For a FULL corrected normalized GGV solution, d>=4, define S_A as the
formal root with leading y^d of

    (S_A^2-4A)^2=(32/3)yAA'.

Its scalar pivot is 4(1-4a)!=0. Its polynomial part Z_A is determined
by A_(2d),...,A_d ALONE, and

    Z_A=q-m/2, m=2Z_A(0), q=Z_A+Z_A(0), A(0)=-Z_A(0)^2.

Hence the ENTIRE normalized lift is defined over the coefficient field
of the upper half of A. No extension of that field can supply a missing
lift. This explicitly strengthens the previous real-descent result; it
does not duplicate the c=m=0 global-connection lane's fixed-T theorem.

Consequence: if -A(0) is nonsquare in the ACTUAL coefficient field K
of A (or any specified larger coefficient field), no full lift exists
even over C. This is a genuine m!=0 exclusion,
not a claim that C has nonsquares. For K=Q(a,i), let u=2 unless d=6r^2,
and u=3 then. Every member of the family

    A=a*y^(2d)+sum_(j=3)^(2d-1) xi_j*y^j+y^2+8y-u, xi_j in K,

is excluded at both roots and all xi-zero boundaries. The all-zero xi
member is proved SQUAREFREE for EVERY d>=4, and the family has dense
nonzero squarefree members, including genuinely nonreal coefficients: K intersect R=Q(a),
so adjoining i cannot adjoin the missing positive square root. Thus this
theorem actually sees many simple roots and does not rely on a multiplicity budget.

## Additional source constraints and the preserved zero stratum

For u2=[y^2]q set Omega=10c^2+18b*A3-3m^2*A4. The ACTUAL fourth row gives

    (3m*u2-4c)^2=4Omega.

Omega must be a square in the same field. For m!=0 and Omega=0 the
fifth row loses its new-coefficient pivot; do NOT divide by that pivot.
It requires instead

    m^4*A5=(6m^2*c+30b^2)*A3+18b*c^2.

The full high rows also give the exact radical tail:

    S_A=q-m/2 + ((3-4a)/(3*(1-4a)))*b*y^(1-d)+O(y^(-d)).

Thus y^-1 through y^(2-d) vanish, but the next coefficient is nonzero
when b!=0. The checker retains dense COMPLETE-high-row controls where
this entire gap holds and E4..E_(2d) do not all vanish. No converse is
claimed.

## Important continuation: cubic irreducibility is AUTOMATIC off shell

Writing P(X)=(8/3)E with q replaced by X+m/2 gives a depressed quartic
X^4+UX^2+WX+Z, U=-8A+4by-3m^2/2, W=m*(4by+(8/3)cy^2-m^2).
For z=q-m/2, its divided difference is ALWAYS

    C(X)=(P(X)-P(z))/(X-z)=(X+z)(X^2+z^2+U)+W.

The new degree-gap lemma proves C irreducible over C(y) whenever
W!=0, deg W<deg z=d, deg(2z^2+U)=2d. These hold at every normalized
m!=0 leading-root coefficient point, even when E!=0. Norm(X+z)=-W,
the origin discriminant -16m^6, and the infinity orders 2d-2,-d,-d
are ALSO automatic. The W-double-root stratum m^2*c/b^2=-3/2 is kept.

This is NOT the c-free cubic response/resolvent used by the parallel CI
lane; the two constructions have different variables and hypotheses.

Therefore do not turn this irreducible norm cubic into an independent
full-solution obstruction. Only on E=0 is it a factor of P, rather than
of P-P(z). That missing remainder is precisely the still-open problem.
An all-d hostile family with all origin jets and every high row above
2d+2, yet E4=-2, is proved in the continuation. The known monomial-plus-
constant exclusions are not reclaimed as new work.

## Reproducibility and remaining mission

Files in research/general-pq-carry-20260911:
- r8-bc-field-rigidity-gpt-6-astra-pro-20260916.md
- check_r8_bc_field_rigidity.py: 55 PASS, 0 FAIL, latest 1.318 s;
  SHA256 26c8691131f74dc57178dc81a60fc7d4bfad4147a0886b7cef40c1788dc7fdae.
- r8-bc-cubic-off-shell-gpt-6-astra-pro-20260916.md
- check_r8_bc_cubic_off_shell.py: 41 PASS, 0 FAIL, latest 0.965 s;
  SHA256 08d734edbdc9c9821f3fac20de889cb696ab4f90af6e2668448e75bfa44d5c30.

Both checkers use original-square oracles and have 55-second hard caps.
No rational Groebner bases or large CAS jobs. One norm comparison first
failed because it used expression-tree rather than expanded-polynomial
equality; no mathematical prediction or theorem changed after repair.
The three bracket controls are executed; the four chart-side controls
remain explicitly scope-only, not falsely counted as executions.

FIRST GAP: general complex A may satisfy both actual-field square tests;
the full source/upper-half remainder must still be excluded. No new
proof of the m=0 surrounding-origin locus or the general m!=0 many-point
locus is supplied. The unrestricted bc!=0 theorem, B16 and JC2 remain
OPEN. No independent referee approval or repository-wide gate is claimed.
