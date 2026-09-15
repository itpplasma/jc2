# R7 continuation: the nonzero-m critical portrait and dynamical exclusion

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
This proves a new all-multiplicity critical-tail constraint in the m!=0
stratum and a second unbounded-location family exclusion. It does not prove
the arbitrary c=0,b!=0 sector empty. Here c=[y^2]A, not m.

```text
TERMINAL CLAIM: exclude every full corrected c=0,b!=0 normalized scalar lift.
ESTABLISHED: the exact R6 differentiated residual; the rational map f=-Z;
  Epstein's refined critical-tail theorem, audited in the companion note.
NEW: reconstruct the m!=0 critical portrait without importing m=0 orders;
  retain the simple-A f=1 resonance and f=2 cancellation in a residual G;
  exclude an arbitrary-location family at both leading signs.
FIRST GAP: enough unmarked critical tails remain possible on general profiles.
FALSIFIER: a missed critical point, a wrong local order at f=1 or f=2,
  or a full solution violating the exact tail inequality (8).
FORBIDDEN: divide by m-3*beta*q_1 or f-2; infer equality at an exceptional
  stratum; count critical multiplicity as independent infinite orbit tails.
CHECK: check_r7_ggv_nonzero_m_dynamics.py, original-square and jet oracles.
```

## 0. Provenance, hypothesis and notation

Own branch: worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915.
This follows theorem commit 81bdb7d058658b8d134a394f529277a5cb172194 and
handoff 2724626906823041d2c3c9513ac51aa4531c858f. Main was still
4a7add6104d021c2f2f3b0e903f66d15096b56c9 when that checkpoint was pushed.
The preceding note records the current branch/packet audit. No controller
file, other worker's branch, or earlier mathematical note is modified.

References relative to this directory:
[Dyn] r7-ggv-critical-orbit-budget-gpt-6-astra-pro-20260915.md, sections 1--3.
[Z] r7-ggv-odd-critical-map-gpt-6-astra-pro-20260915.md, sections 1--3.
[R6] r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md, identity (10),
  and its reviewed companion r6-mixed-moment-gpt-6-astra-pro-20260915.md.
[C2] r3-resj-uniform-astra-c2-20260914.md, contact lemma in section 1.
[E] A. L. Epstein, arXiv:math/9902158v1, Theorem 1, PDF pages 1--2;
  the exact source, signs and applicability are audited in [Dyn], section 1.
[I] r7-ggv-infinity-rigidity-gpt-6-astra-pro-20260915.md, Theorems 1--2.

Assume the FULL normalized scalar GGV system over C with c=0,b!=0,m!=0,
q monic of degree d>=3, q(0)=m, q'(0)=0, deg A=2d,
A(0)=-m^2/4, A'(0)=b. Both leading roots are retained.
Let H contain contacts with their full multiplicities. Divide noncontacts
into J_R (regular A-value) and J_S (simple zero of A), each with complete
q-multiplicities. Thus

 q=H J_R J_S, h=deg H, t=deg rad H,
 j_R=deg J_R, u_R=deg rad J_R, j_S=deg J_S,
 S=rad J_S, s=deg S, d=h+j_R+j_S.

The mixed contact case has h>=1. All factors are units at y=0 and pairwise
coprime where required by their disjoint types. Set

 P=H^2 S, ell=2h+s, T=N/P, R=1-2yT,
 theta^2=d/3, nu=ord_0 T>=2,
 Q_J=2y(N'P-NP')+NP+2yN^2.                              (1)

The order nu is finite, because theta!=0. No assumption T_2!=0 is used.
The map f=-Z from [Z] has degree 2ell and derivative

 f(x)=x-1/(2xT(x^2)), f'(x)=Q_J(x^2)/(2x^2N(x^2)^2).     (2)

## 1. The full equation and the local orders it actually forces

Write

 B_T=R'+6yRT^2, C_T=R'+3RT, J_T=2yT'+T+2yT^2.

[R6]'s exact differentiated reconstruction gives

 2R(q-m)q'-q^2 B_T+2mq C_T+4by J_T=0.                  (3)

It follows from E=0 and reconstruction, not from an arbitrary profile.
For an off-solution check, if K=q^2-2mq+4by-4AR and
F=A'-6yT^2A-b(1+3yT)+(3/2)mqT, the left side of (3) is
RK'-KB_T+4R^2 F. The checker also verifies the independent original-square
syzygy E+4AyF=[3q^2/8+(3/2)A(R-2)]K.

**Lemma 1 (regular noncontact).** At a root beta of J_R of multiplicity r,

 ord_beta J_T=r-1,
 leading coefficient =m R(beta) r q_r/(2b beta),
 q_r=[(y-beta)^r]q.                                    (4)

Both lifts of beta have critical order r-1 for f. If N(beta)=0, its zero
order is exactly r, and the lifts are poles of f with finite orbit to infinity.

Proof. T,R,B_T,C_T are regular there and R(beta)=b*beta/A(beta)!=0.
The first term of (3) has exact leading term
-2mR(beta)r q_r*(y-beta)^(r-1). The next two have order at least r.
This proves (4), including r=1. If T has a zero of order g>=1, direct
substitution in J_T gives order g-1; hence g=r. Formula (2), or [Z]'s
critical identity at a pole, gives the asserted local degrees. QED.

In particular a SIMPLE regular noncontact is NOT critical when m!=0.
Treating it as a critical point of order one would silently reuse m=0.

**Lemma 2 (simple-A noncontact, exceptional strata included).** At a root
beta of J_S of q-multiplicity r, each lift has critical order at least

 sigma(r)=1 (r=1), 3 (r=2), r (r>=3).                    (5)

For r>=3 the order is exactly r. For r=1 the leading coefficient of J_T
at its possible simple pole is

              q_1*(m-3 beta q_1)/b.                    (6)

When m=3 beta q_1 it vanishes, and the critical order increases to at least
two. For r=2 the constant coefficient of J_T also vanishes, giving at least
critical order three. Neither exceptional factor is inverted.

Proof. Put z=y-beta. Since T has residue one,

 R=-2beta/z+O(1),
 B_T=-12beta^2/z^3+O(z^-2), C_T=-4beta/z^2+O(z^-1).

For r>=3 the first and third terms of (3) combine at degree r-2 to
4beta*m*(r-2)*q_r, while the second has larger order 2r-3.
Consequently J_T has exact order r-2 and nonzero coefficient
-m*(r-2)*q_r/b. The identity
J_T(x^2)=f'(x)/(2(x-f(x))^2) adds two to this order, proving (5).
For r=2 the constant contribution 4beta*m*(r-2)*q_r cancels; all remaining
terms have order at least one, so ord J_T>=1. For r=1 the second term
contributes at the same degree -1; collection yields (6). Independently,
a residue-one pole of T always gives ord J_T>=-1 and f'(x0)=0.
These observations prove every part of the statement. QED.

## 2. A polynomial recording every unassigned critical point

Let S_2 be the squarefree product of simple-A locations whose q-multiplicity
is exactly two, and let n_2=deg S_2. The previous lemmas and the source order
imply a unique monic polynomial G with

 Q_J=theta(2theta-1)y^nu (J_R/rad J_R) J_S S_2 G,
 Delta_m=deg G=5h+2s-d-nu-1+u_R-n_2 >=0.                 (7)

This is an ordinary polynomial factorization with multiplicities. At a
contact Q_J is nonzero, because its term 2yN^2 is a unit there. At zero
its order is exactly nu: the first coefficient of J_T is (2nu+1) times
that of T. Lemma 1 gives exact orders at J_R. Hence gcd(G,yH J_R)=1.
G MAY have zeros at S, accounting for the excess critical multiplicities
in the exceptional strata of Lemma 2; those zeros are not discarded.
The degree and leading coefficient in (7) follow from
Q_J~theta(2theta-1)y^(2ell-1) and d=h+j_R+j_S.

Remove from G every factor supported on N*S, with its FULL multiplicity,
and denote the remaining monic polynomial by G_fin. For Delta_m>0 it can
be computed as G/gcd(G,(NS)^Delta_m); for G=1 define G_fin=1. Put

 g=deg rad G_fin,
 w=number of distinct roots beta of J_R with r_beta>=2 and N(beta)!=0.

This is not a squarefreeness hypothesis. Zeros of N produce poles of f,
while zeros of S are fixed points of f, even when G has extra factors there.
All of them have finite forward orbit.

## 3. The global critical-tail theorem for m!=0

Use the same contact invariants as [Dyn]:

 a_bad=# {contact alpha: Re(e_alpha-Res_alpha T)<=0},
 epsilon=1 if theta<0, zero if theta>0.

Contacts give parabolic fixed points of multiplicity 2e_alpha in both
m strata, and infinity has multiplier 2theta/(2theta-1). Thus [Dyn]'s
lower bound gamma(f)>=2(2h-t+a_bad)+epsilon is unchanged.

**Theorem 1.** Every full mixed m!=0 solution satisfies

                 2h-t+a_bad+epsilon <= w+g.             (8)

In particular,

 d <= 3h+2s+t+u_R+w-nu-1-n_2-a_bad-epsilon.              (9)

The sharper version subtracts Delta_m-g from the right side of (9).

Proof. The complete critical classification is now supplied by (7), not
by the m=0 dictionary. The source x=0 is a critical pole of order 2nu+1;
it has the finite orbit 0 -> infinity. Every other critical pole also maps
to infinity. Simple-A points, including every additional critical order
recorded by an S-factor of G, are critical fixed points. Regular noncontacts
are critical only for r>=2; those with N=0 again map to infinity.
Consequently the only possible generators of infinite critical tails are
the two lifts of each of the w remaining regular points and each of the g
roots of G_fin. Therefore delta(f)<=2(w+g). Apply Epstein's theorem and
round the epsilon=1 case as in [Dyn] to get (8). Substitute g<=Delta_m
from (7), and rearrange, to obtain (9). No q-root or critical point was
assumed real, and no exceptional local factor was divided away. QED.

As before, sum_contacts(e_alpha-Res_alpha T)=h+s-theta; hence
 theta>=h+s implies a_bad>=1. This optional improvement does not assume
that the individual residues are real.

## 4. A second unbounded-location exclusion

**Corollary 1.** Suppose

 q=H(y)(y-beta)^j,
 H monic squarefree of degree n>=1, H(0)!=0,
 beta H(beta)!=0,

all roots of H are contacts, beta is simple-A, and every corrected
initial condition (including q'(0)=0) holds. Necessarily

             j <= 3n-1-1_{j=2}-epsilon.                 (10)

Thus for n>=2 all j>=3n are excluded at either leading root. For the
negative leading root, j=3n-1 is excluded as well.

Proof. Here h=t=n, u_R=w=0,s=1,n_2=1_{j=2},d=n+j and nu>=2.
Apply (9), omitting only a_bad and replacing nu by its lower bound. QED.

For every n>=2 the range 3n<=j<=5n+2 passes the earlier R6 bound
 d<=6h+3s-1, but fails (10). The number of nonzero root locations is n+1
and is unbounded. This result does not assert that these count labels
admit the other local equations, and does not replace their saturation.
It excludes any full solution of those labels, irrespective of locations.
The previously required real-location or bounded-location assumptions are
absent. The m=0 companion gives a different, stronger threshold there;
neither theorem silently substitutes one m stratum for the other.

**Corollary 2.** If J_R is squarefree and G is supported only on N*S,
there is no full contact solution: then w=g=0, while 2h-t>=h>=1.
This includes a saturated G=1 profile, but does not claim all G=1 profiles
have squarefree J_R.

## 5. Controls, verification and first gap

The checker begins with the ORIGINAL square and independently differentiates
reconstruction to obtain (3). Its Laurent oracles keep the r=1 resonance,
r=2 cancellation, complex regular values, all r>=3, and nu>2. The critical
charts distinguish a pole from a zero of f'. It tests both leading signs
and verifies the arithmetic over unboundedly parametrized families using
finite regressions of the uniform written proof, not a scan-as-proof.

Final local run: **1832 PASS, 0 FAIL, 2.596 seconds**. All frozen predictions
matched. No rational Groebner basis, numerical iteration, independent referee
or repository-wide gate is claimed. The external theorem remains an explicit
citation, not something certified by this finite checker.

The m!=0 large-degree H1/S1 CRT controls have simple regular q-roots.
Here u_R=d-2, so (7) gives Delta_m=2, NOT 8-d. A draft mistakenly omitted
u_R in this calculation; direct algebra caught the issue before
publication, and the checker now guards it and the claim was removed. The dynamical budget alone need not
reject these controls. The retained R6 bound d<=8 and the exact T-only u_1
tests reject the specified rational profiles independently. No local
polynomiality control is promoted to a full solution.

**First gap:** when w+g is large enough, the infinite-tail supply still may
meet (8). Nothing here forces the eligible critical points preperiodic or
bounds their independent infinite tails below the demand. The exact scalar
invariant beta_T must still be constant and nonzero for a full lift. Neither
(7) nor (8) proves that impossible on every profile. Therefore the arbitrary
mixed sector and the terminal B16/JC2 claims remain OPEN, not promoted.
