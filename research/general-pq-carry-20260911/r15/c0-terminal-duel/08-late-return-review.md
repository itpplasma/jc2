# Late-return independent review

R15-C0, 2026-09-16. Terminal verdict OPEN.

## HC2 mixed binomial: INDEPENDENT PASS, unbounded scoped theorem

Pin `f7b393f6cf76200c42f9dbed875590cde15799cb`, `r15/hc2-poisson-elimination/02-mixed-dual-producer.md` under `research/general-pq-carry-20260911/`.

For n>=2, m,k>=1 and a in C*, put F=a*r^m+q^k, D=k+n*m and rho=a*m*n*(-1/4)^m/k. The algebra A=C[z]/(z^D-rho) is nonzero and z is already a unit in it. Sending q to z, w to 1/2, and r to -1/(4z^n) respects the surface relation. The images of {F,q} and {F,r} vanish because of 2w-1; the third generator bracket maps to

    k*z^(n-1-n*m)*(z^D-rho)=0.

The derivation rule proves the image of {F,G} is zero for EVERY polynomial G. The coefficient-of-1 functional in the degree<D normal form sends 1 to 1, and on q^i*r^j*w^e it is exactly

    [D divides i-n*j] * (-1/4)^j * 2^-e * rho^((i-n*j)/D).

Thus this is a proved all-mate-support dual. The scalar inverses of rho are licensed by a!=0. No rational F or G is accepted and the evaluation quotient is not claimed to be a Poisson quotient for every Hamiltonian. It is the critical-ideal quotient for this F. Polynomial Poisson-shear conjugacy transfers the dual exactly as claimed.

The m=1 exclusion is already contained in X1's constant-affine-r theorem; m>=2 is additional family scope, not all mixed F. The global property causing the obstruction is an actual nonzero Hamiltonian critical quotient. The assertion that all remaining potential first coordinates have such a quotient would be a NEW theorem; it is not implied by the family formula. HC2's reported thousands of mixed-column tests are not separately claimed re-executed here; the unbounded quotient proof is independently reconstructed above.

## X1 expanded support: INDEPENDENT PASS / EXACT COMPUTATION at n=2,4,6

Pin `b22c1a139d6b7c15d04f670e26a8316cdb5b2c08`, `r15/x1-poisson-counterexample/08-expanded-bilinear-support.md`.

An independent full bracket matrix was constructed on the eight nonconstant monomials (q,r,qr,w,qw,rw,qrw,q^2), retaining all 28 wedge columns and every output row. At n=2 it has 21 rows and eight affine parameters; at n=4 and 6 it has 23 rows and six affine parameters. These dimensions and the seven stated forced consequences were obtained from the entire affine system, not assumed.

Substituting that full affine solution into the author's combination of THREE actual Pluecker quadrics gives respectively 48, 8 and 96/25. These are the claimed nonzero constants 12(n+2)/(n-1)^2. Hence no decomposable bracket-one wedge exists in this complete shared support. The q^2 modes are retained, not fixed to zero. This independently verifies the three claimed enlarged systems, with no promotion to arbitrary n or arbitrary supports.

`python check_expanded_support.py` passes 33 checks, using only the controller's own symbolic monomial generator in check_hc2_duals.py. It does not execute a producer script or trust their Groebner output. Script SHA256 eddf06fc85c3ce57f0bec29300c42988fe538e29066563df7e3499a4d60e2130; dependency SHA256 427f9b149d36ed48c665a29fe53512b1b66056847b30d26f518793e19b7f6ef8; output SHA256 f3922ea2e15f319d95c96096dcab9cc2d5e06cb96c6f534c8c03f6ebb32ad86e.

X1's `02-linear-mate-search.md` at this pin reports 27 fixed-F/40-column certificates. Its bounded scope is correctly stated. This controller has inspected the claim and support but has NOT independently replayed all 27 stored duals; their exact numerical census remains author-reported, separate from the independent W/R and shared-support passes above.

## P2 contracted exits: INDEPENDENT PASS, explicit antecedents

Pin `2fd3e4eb3de015eceb3ce58624512eb6134c6e3a`, `r15/p2-resolved-boundary/05-finite-image-pivot-and-terminal-consumer.md`.

Assume d includes EVERY noncontracted finite boundary image under consideration, and E is actually finite-image with a_E=m_E and c_E>=2. The already reviewed exit balance forces a neighbor B with a_B-m_B>0. Since B meets g=0, m_B>=0 and hence a_B>0. If B mapped to a finite curve, completeness/reducedness of d would give m_B=a_B. If it mapped to an infinity ruling, the other coordinate would be nonconstant and the horizontal-pole formula would give a_B<0. Both contradict the exit. Thus B is contracted to a point. Similarly a zero-label component is contracted to an infinity point.

This proves a sharper necessary attachment restriction, not the exclusion of contracted attachments. The forced-resolution identity-map control realizes an infinity-contracted exit and so prevents discarding all such components merely because phi contracts them. No finite-image original-counterexample control is supplied by that example. Nor has this review proved arbitrary-counterexample coverage of an E with c_E>=2. The antecedent must be kept if this refinement is used downstream.

The polynomial-inverse consumer in the note agrees with the independent denominator-divisor argument in controller note 06. Its original-field condition remains unproduced. The auxiliary mixed-prime and normalized-eigenfunction fallback statements are retained at their cited R14/R12 hypotheses; this addendum does not claim a fresh independent review of the full imported ramification formula. The decisive failure stated by P2 is that no native finite-etale globalization or normalized original-field eigenfunction was produced, not that a boundary-only modification proves one.

## Cross-feed and next-round gate

X1/HC2 should exchange the mixed critical-quotient formula as an explicit family certificate and retain the overlapping cases as duplicates, not extra terminal coverage. P1/P2 should distinguish three mechanisms: a Hamiltonian critical point, non-gluing of polynomial primitives at a finite base value, and a generic-fibre omitted-point module. None may be substituted for another without an actual original-source bridge.

No terminal candidate or arbitrary original-degree-one proof is present in these returns. They add scoped constraints and exact falsifiers. They do not supply a demonstrated case-2 smaller finishing theorem; R16 is not authorized by this controller merely because more bounded supports have been eliminated.
