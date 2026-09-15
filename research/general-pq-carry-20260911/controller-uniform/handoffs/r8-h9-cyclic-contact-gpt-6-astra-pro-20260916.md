# R8-5 handoff: ALL rational contact factorizations on ALL H6 covers excluded

To: H9/contact/bridge workers and the independent controller referee.
Branch: worker/r8-h9-general-corner-gpt-6-astra-pro-20260916.
Status: AUTHOR PROOF, unreviewed. Universal adapted H9 and JC2 remain OPEN.

New files: r8-h9-valuative-contact-gpt-6-astra-pro-20260916.md and r8-h9-cyclic-contact-gpt-6-astra-pro-20260916.md, with the corresponding check_r8_h9_* scripts. Main 1910a598 was merged first and main 4a7add61 reconciled at publication; none of main/max/PLAN/graph was written by this worker.

Theorem C2: for ANY h>=1 and sourced homogeneous contact H,K at ANY positive normal (-a,b), no polynomial Keller pair admits WHOLE identities

    P(x,s^h)=H(U(x,s),V(x,s)),
    Q(x,s^h)=K(U(x,s),V(x,s)),  U,V rational in x,s.

No triangularity, separated radial coordinate, matching top degrees, generic root or coefficient assumption remains. This includes arbitrary rational mixed radial corrections on every H6 field k(u,t)=k(x,y^(1/h)), and survives polynomial target automorphisms.

Reusable proof mechanism:
- Euler gives a no-common-zero certificate at T!=0 and an angular-order-zero component gamma*T^j with Z=(p+1)E-W>jE.
- A complete three-case valuation proof rules out every radial pole, including resonant component-zero strata. Unit-source divisorial estimates force U,V regular on the cylinder and V a unit.
- Hence V=c*s^q, q>=1, and the source FORCES U=A*s^(h-q(p+1))*x+B(s), all positive/negative shear terms retained.
- Depress H. For b>=2 it is automatic; for b=1 the admissible z shift preserves polynomiality of BOTH contacts. Its top coefficient ratio proves B/alpha lies in k(s^h), without claiming it is polynomial.
- The SAME rational source shift leaves a constant-x coefficient gamma*c^j*s^(qj), so deck descent forces h|qj. Top-coefficient polynomiality forces qZ<=hE. Since Z>jE and qj>=h, these are contradictory.

FIRST GAP: R7 termination produces INITIAL FORMS, not these whole identities. A general algebraic contact conjugacy outside all cyclic coordinate-cover fields, or genuinely new deformation rows, is not excluded. The constant-polar bridge and residual-window theorem do not construct rational factorization. The new R7 review also separately keeps subcritical states and some slope<=1 strict-gap sectors. Do not declare universal collapse from C2.

Replay: python3 research/general-pq-carry-20260911/check_r8_h9_cyclic_contact_gpt_6_astra_pro.py -> 584 audits, 3.498 s. The earlier self-contained R8 suite passed 1393 audits, 5.425 s; combined 1977 audits in 8.923 s. Includes both exact R7 quadratic roots, both order-zero choices, both unit-normal component-zero strata, deck-invariance vs regularity controls, and the named legacy hostile controls from definitions. Initial cyclic-checker exponent expectation omitted E; corrected from m(h-qZ) to equation (7)'s m(hE-qZ), with no proof or fixture change. No other prediction failed. No Groebner basis, independent referee PASS, or full repository-gate claim.
