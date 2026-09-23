# Review: bn3 nodal dicritical oracle (fresh independent reviewer, Opus)

| card | |
|---|---|
| verdict | FAIL as an oracle for the stated inequality. First bad bridge: proof.md s.4 (l.64-67), "a second base point ... must be contributing" at M4. It is false: the whole Bezout drop of 3 sits at the single point [1:0:0]. The card's first-gap claim that pi, Z, nu, beta_x, E_h, delta_h are undefined in the repo is also false |
| salvage (IPWS) | s.1 node collision (trivial, not new); s.2 Keller search for deg p1,q1<=2 (no Keller solution; the J==0 locus is one irreducible family through w=u+cf); s.3 table (generic degrees 3,5,6,6, J, leading forms, gcds, route-A spurious factor at M4) |
| inequality nu d_x-beta_x <= sum_h delta_h (C.pi(E_h))_aff | NOT TESTED by the packet, and not tested here |
| exclusion | none. The flag 'claimed-exclusion' is unwarranted: no cell, h_N or map class is removed |
| base | HEAD 21e466b8; packet untracked, read 23 Sep 2026 |
| my oracle | Singular (not sympy): keller_search.sing (N=2, with a minAssGTZ decomposition), keller_search_N3.sing, degree_infinity.sing (char 32003 vdim plus local multiplicity at infinity); logs are beside the scripts |
| novelty | s.1 is the premise of row 8c: noninjectivity on L0 is why a Keller F would be a counterexample. s.2 is also implied by the known small-degree results, since any Keller pair of degree <=100 is an automorphism and therefore injective, contradicting s.1 |
| consumer impact | FA/23 attack 5 (row 8c (b1) weight bound) is unchanged. Nothing may cite s.4 |
| next | on M1-M4 (or M'_d), compute X, Z, d_x and beta_x literally, plus the E_h, delta_h of a resolution of F at [1:0:0], using the definitions in bn1 (E3) and bn2 l.136 |

## 1. Section 1 (node collision): valid, trivial
If u1^2=u2^2 and u1!=u2, then u2=-u1. The cubic condition gives 2u1(u1^2+eta)=0, so u1=+-sqrt(-eta).
Both points map to (-eta, 0), which I checked by substitution. The step uses only F|L0, so it holds for
every control that has this restriction and excludes nothing. The phrase "no-go" oversells it: this is
the defining feature of the nodal cell, not a new obstruction.

## 2. Section 2 (Keller search): confirmed on a different engine
Setup in Singular over Q(eta). The unknowns are the coefficients of p1 and q1. J(0,0)=eta*a(1). I took
the ideal of the non-constant coefficients of J together with t*J(0,0)-1.
- N=2: the Groebner basis is {1}, so there is no solution with a nonzero constant Jacobian.
- N=3: also {1}. This goes beyond the author's scope.
- J==0 locus at N=2: minAssGTZ returns exactly one prime. Its points are
  P=(u+cf)^2 and Q=(u+cf)^3+eta(u+cf), with c=q_0_2/3.
This matches the family sympy.solve printed. "Factors through f+u" in proof.md l.30 is the special
case c=1, and the general linear form is u+cf. sympy.solve is not a completeness certificate, but the
Singular decomposition supplies that certificate for N=2.

## 3. Section 3 (table): confirmed
Hand elimination through the P-equation, cross-checked in Singular:
- M4: f=x/u^2-1 gives u*(u^6+2u^4-yu^3-2xu^2+x^2)=0. The factor u is the spurious one: P-x has
  leading f-coefficient u^2. The true degree is 6.
- vdim(std(P-x0,Q-y0)) at three points in char 32003 gives 3,3,3 | 5,5,5 | 6,6,6 | 6,6,6.
- The J, top forms and gcds in the table all agree. The script labels "M1_d3".."M4_d6" do not match
  the degrees (3,5,6,6). This is cosmetic.

## 4. Section 4: first bad bridge
Local intersection multiplicities of the projective closures at [f:u:z]=[1:0:0], computed in the
chart f=1 with ordering ds: M1 3, M2 1, M3 0, M4 3. So affine count + infinity = Bezout holds exactly
for all four maps (3+3=6, 5+1=6, 6+0=6, 6+3=9).
- The top forms have u=0 as their only common zero in every case where the gcd is nontrivial.
- In M4 there is therefore no second base point, affine or at infinity. The inference at l.66-67
  is wrong.
- The heuristic "drop = 2*gcd-degree" (l.62-63) also fails on M1 (3 vs 4) and M2 (1 vs 2). It holds
  only for M3 (0=0). The bound "up to 2*mult" has no proof and is contradicted by M4.
- Hand check for M4: in the chart f=1, Q=u(1+u^2+z^2)-yz^3 forces u~yz^3. Then P=u^2(1+z)-xz^3
  has order 3.
- Consequence: gcd(Ptop,Qtop) is not a usable proxy for the base-point multiplicity at infinity, and
  still less for the dicritical data E_h and delta_h.

## 5. The stated gap is false
- The objects are defined in bn1-nodal-vh-global-geometry: X, pi, Z and d_x in s.1; nu(s), beta_x and
  E3 at l.51.
- The weight bound "sum_h delta_h (C.pi(E_h))_aff" with delta_h=deg(F|E_h) is stated as the next test
  in bn2-nodal-keyroot-crossing-bound, l.136.
- FA/23 attack 5 (l.140-144) restates the task in these terms.
- The packet itself lists both files under depends-on. Nothing prevented a literal computation on
  M1-M4: X, Z and d_x make sense for any finite dominant map, and the Keller-specific (B) and
  Theorem A are not needed for the weight identity E3.

## 6. Applicability and controls
- Actual source: none of M1-M4 is Keller, and s.2 shows none exists at low degree, as expected. So
  nothing in the packet touches an actual plane Keller pair, or the M'_d model of bn2 (s.4), where
  the weight d-2 must be tested.
- Controls: s.1 and s.3 use neither the plane nor the mate, so they cannot separate a control.
  Formally the control list in the card is inherited from bn1 and correct. It is simply not engaged,
  because no Keller hypothesis is used.
- The 3D control is irrelevant here: no universal implication is claimed.

## 7. Scope of the pass on the salvage
The following are INDEPENDENT-PASS-WITH-SCOPE as exact statements about these explicit maps:
- s.1 as stated;
- s.2 for deg p1,q1<=2 (plus N=3 here);
- the s.3 table.
They support no row-8c status change. Section 4 and the card's first-gap sentence must be struck or
corrected before any reuse.
