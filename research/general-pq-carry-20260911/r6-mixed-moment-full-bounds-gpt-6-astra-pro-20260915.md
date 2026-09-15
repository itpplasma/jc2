R6-1, full-system continuation. GPT-6 Astra Pro, 15 September 2026.

**Hypotheses:** a FULL corrected normalized polynomial GGV solution over C,
c=0, b!=0, q monic of degree d>=3, deg A=2d, q(0)=m, q'(0)=0,
A(0)=-m^2/4, A'(0)=b, [y^2]A=0. Both leading roots and both m strata
are retained. Every new proved claim is **AUTHOR PROOF, unreviewed**.
The general mixed-divisor exclusion remains OPEN. This continues the note
r6-mixed-moment-gpt-6-astra-pro-20260915.md at aec8b3b; all its provenance,
reviewed inputs and controls apply. Numbering continues that note.

```text
TERMINAL: exclude all mixed divisors with >=3 distinct nonzero locations.
ESTABLISHED: preceding sections 1-2; reviewed C1 (9)+Z=0 and C2 principal
  parts. This continuation proves full-system degree bounds in both strata.
FIRST GAP: incompatibility of the full residual for arbitrary h,s.
FALSIFIER: failure of (10), a full solution violating (8) or (9).
FORBIDDEN: treating (9) of C1 alone as the full equation; dropping a
  noncontact, a repeated root, m=0, or either leading root; assuming reality.
CHECK: check_r6_mixed_moment_full.py, independent SymPy identities, <60 s.
```

## 3. Full-system degree bounds beyond the local conditions

**Theorem 3 (AUTHOR PROOF).** Factor q=y^k HJ as in [C1]: H contains
contacts with full multiplicities, J all noncontacts, S the squarefree
simple-A subfactor of J. Put h=deg H, j=deg J, s=deg S, u=deg rad J,
P=H^2 S, ell=2h+s, T=N/P and D=P-2yN. Every FULL solution satisfies

 m=0:   2d <= 6h+u+2s+1, hence d <= 5h+2s-k+1;             (8)
 m!=0:  d <= 6h+3s-1.                                      (9)

These count every regular noncontact and every repeated root of J.
They do not bound d independently of h,s and do not close the full sector.

Proof. Define J_T=2yT'+T+2yT^2, B_T=R'+6yRT^2, C_T=R'+3RT.
Differentiating K=C-4AR and using Lemma 1 gives the EXACT identity

 2R(q-m)q'-q^2 B_T+2mq C_T+4by J_T
       =R K'-K B_T+4R^2 F_T.                               (10)

Thus its left side vanishes for a full solution. Put
W=2y(N'P-NP')+NP+2yN^2, so J_T=W/P^2. The double poles cancel
at every residue-1 simple-A pole of T; hence S|W and G=W/S is polynomial.
At infinity J_T=theta(2theta-1)/y+O(y^-2), so
 deg G=4h+s-1 exactly. No real-coefficient assumption is involved.

For m=0, at a regular noncontact beta of multiplicity f, (10) gives
ord_beta J_T=2f-1 with leading coefficient
 -f R(beta) q_f^2/(2b beta), q_f=[(y-beta)^f]q.
Here R(beta)=b beta/A(beta)!=0. At a simple-A noncontact,
R=-2beta/(y-beta)+O(1) and B_T=-12beta^2/(y-beta)^3+O((y-beta)^-2).
Equation (10) instead gives ord_beta J_T=2f-3, with coefficient
 -3beta q_f^2/b !=0. Consequently the order of G there is 2f-2,
including f=1. At zero, ord G=2k-2, since the first coefficient of J_T
is (4k-3) times the nonzero first coefficient of T. Disjointness yields

 y^(2k-2) J^2/(rad(J) S) | G.

Comparing degrees gives 2k-2+2j-u-s <=4h+s-1, which is (8).
This is a consequence of the FULL equation at noncontacts, not of their
principal parts; the counterfamilies of section 2 therefore do not refute it.

For m!=0 set z=q-m and K_T=-R'+6yRT^2-6RT. Equation (10) becomes

 m^2 K_T-4by J_T=z(2Rz'-B_T z+6mR^2T).                     (11)

Clear P^3 and write
 Bnum=(D'P-DP')P+6yDN^2,
 Hnum=m^2[-(D'P-DP')P+6yDN^2-6DNP]-4by WP.
Then
 Hnum=z[2DP^2 z'-Bnum z+6mD^2 N].                          (12)

The degree of Hnum is EXACTLY 3ell=6h+3s: its leading coefficient is
-4b theta(2theta-1)!=0, whereas its m^2 summand has smaller degree.
At zero, z=O(y^2), z'=O(y) and N=O(y^2), so the bracket in (12)
is divisible by y. Hence y(q-m)|Hnum with multiplicities, and d+1<=3ell,
proving (9). This never assumes q''(0)!=0. At any root alpha of P one
also has the useful exact value Hnum(alpha)=-12m^2 alpha^2 N(alpha)^3. QED.

## First gap and controls

The bounds leave unbounded h,s. They do not prove general mixed-sector
emptiness. Both m strata and both leading roots are explicit, all repeated
J roots are counted, and no root locations or q coefficients are assumed
real. Predictions before the oracle: the signs of (10)--(12), both
noncontact orders, the top coefficient and the extra factor y in (12).
The oracle checks independent-jet identities and leading local forms; its
finite multiplicity tests are regressions, not the degree-independent proofs.
The inherited Abhyankar, b=0 homogeneous, triangular, Jacobian-zero, and
local-polynomiality-only controls are in check_r6_mixed_moment.py; the
full continuation oracle also reruns the independent square syzygy.
No rational Groebner basis, repository-wide gate or independent referee
run is claimed. The combined local check before this commit gave 97 PASS,
0 FAIL in 2.956 seconds; the two standalone checkers split those assertions.
