# The d=4 chart system at m=2 is empty for every odd n: author proof

13 September 2026 (reviewed 14 September). **PROVED HERE at the stated
scope, independently audited (Astra one-shot, lane L-H; 164 counted exact
identity checks; independent Opus review with a 397-check oracle that
imports nothing from the lane, `controller-uniform/review_oracle_uniform_two_n_opus.py`,
full text `controller-uniform/review-uniform-two-n-opus.md`, recorded in
`chris-wave-independent-reviews-20260913.md`; no invalid step found; the
n=9 case confirmed by two independent routes, one of which uses neither
(Q) nor (O)).** Scope: the finite d=4 literal-chart system at m=2,
alpha=1, c,lambda_0!=0, has no solution with kappa!=0 for any odd n>=3,
conditional on the corner data of `chart-polygon-consequences.md` and the
GGV corner theorem at their recorded status. Repairs from the review,
applied here as addenda to the unchanged lane text:

- (G1, load-bearing, used but unstated) in Lemma S the retained even part
  E(F) satisfies deg_F E <= (n-1)/2, because deg_w F^i=6i, deg_w G=3n and
  the top rows r^(2i)w^(6i), (-r)^n w^(3n) cannot cancel (equivalently
  8i<=4n from the total degree); without it E(F) could dominate P_n.
- (G2) Lemma S uses deg_w P_n <= 3n, from F^(n/2)=(-1)^n r^n w^(3n)(1+O(1/w)).
- (G3) the abstract's "applied at three weights this forces A linear in r"
  is to be read as: at each of the three weights the support leaves a
  one-parameter leading cubic (-v^3+e, -v^3+bv, -v^3+f) that is squarefree
  exactly off its zero stratum, and the zero stratum is the branch the
  chain continues on; the body proves exactly this.
- (C24) in the square-root normal form of `chart-polygon-consequences.md`
  section 8, E_1=K+WA_2=rY identically; the uniform proof establishes the
  "W constant" half (W=z) for every odd n but NOT "E_1=0": Y_0 stays free
  to the end (in the n=5, b_0=2 stratum it is pinned to alpha z, not 0),
  and no shift w->w+mu r repairs this. The fixed-n certificates reach
  E_1=0 only in their own r-dependent coordinates v=w-L.
- (B1) the checker digest: `check_uniform_two_n_emptiness.py` was edited
  after the freeze by commits bce202a and a6b0cd9 (import plumbing only);
  its current SHA256 is d46550911239ffbda93cd47f4821d07be440412940b38c167d360a01dbf7f594.
- (B2, B3) the checker imports `solve_chart_system_two_five_seven` and
  checks the uniform pole step only at n in {3,5,7,9} and through the n=7
  specialization; the independent oracle above verifies the exact pole
  orders (n+1)(3-b_0)+1 versus 9-b_0 symbolically with every lower
  constant retained, the arithmetic for all odd n<=1999, and the (O)
  equation by Groebner basis [1] for n=3,5,7,9 in all three strata.

**T11, 14 September.** B2 and B3 above are closed, no status change.
(B2) `scripts/frozen-checks.yaml`'s `direct-uniform-two-n-emptiness` entry
now runs `check_uniform_two_n_emptiness.py` together with a second command
over six sections of `controller-uniform/review_oracle_uniform_two_n_opus.py`
(`shift table completion controls named_controls sqrtnf`; 213 checks, no
import from the lane), so the gate itself exercises an oracle independent of
`solve_chart_system_two_five_seven`; the pole-specific sections (`poles`,
`bign`, `replay`, `direct9`, `congruence`, `lemmaT`) cost minutes each and are
left out of the gate entry, but are unchanged and were run once, standalone,
for this note. (B3) the pole-order step of section 5 is restated for general
odd n=2h+1: ord(D)=6-2b_0, ord(D')=7-2b_0, ord(D' R_h(D))=(n+1)(3-b_0)+1,
ord(w/M-T/M^2)=9-b_0, equality forcing n(3-b_0)=5; and verified from these
definitions at n=9,11,13 in all three b_0 strata by
`check_t11_two_n_independence.py`, a standalone script using neither the
shipped checker's n<=7 specialization nor the oracle's own `pole_order()`
technique (exact symbolic limits at two disjoint rational witnesses per
case; 91 checks, under 2 seconds).

The audited (2,7) mechanism (25 versus 9, 17 versus 8, 9 versus 7) is
reproduced verbatim at n=7; (2,3) and (2,5) agree in conclusion by other
routes; the n=5 witness is not excluded, for the right reason (its right
side 5r^2/8 is even in s). With the bridge lemma this is half of B>20;
general m (H2) remains open. Claim: the finite d=4 literal-chart system at m=2 has no
solution with kappa!=0 for every odd n>=3. With the bridge lemma and the
still-open general m this is half of B>20.

Mechanism (to be reviewed line by line):
1. **Lemma S (square leading face)** and **Lemma T (squarefree leading
   cubic excludes a nonconstant remainder):** if the leading cubic of the
   root A in the relevant weight has three distinct roots, the highest odd
   Magnus mode produces a nonzero Jacobian term that the lower modes
   cannot cancel; applied at three weights this forces A to be linear in
   r.
2. **Uniform reduction to degree two in r:** further square-face
   comparisons force F quadratic in r, uniformly in n.
3. **Rational completion:** completing that square forces a rational
   primitive of 1/M^2 for the remaining cubic M, hence a triple root; the
   odd equation then has incompatible pole orders for every odd n except
   one stratum at n=5 (b_0=2).
4. **The sole equality case n=5, b_0=2:** three exact coefficient
   equations exclude it. Every lower Magnus constant and every zero
   stratum is retained; the hostile controls keep their stated defects.

Review plan (controller): re-derive Lemma T independently (it is the new
step and the one most likely to hide a genericity assumption), check
that "three weights" cover every configuration of the leading cubic
including repeated roots, replay the n=9 computation, and compare the
endgame with the square-root normal form of
`chart-polygon-consequences.md` section 8. Until that review the status is
AUTHOR PROOF. JC2 remains OPEN.

Frozen lane files: candidate SHA256 `d7d84f28cafd7ba454954f538fa384403a9ce2a1e94a76b74d3349a3258d96f6`, checker SHA256 `e4ed02ca8c733c9164757339192a4f449023e4ae828707ec208975b3d2447308` (copied
verbatim as `check_uniform_two_n_emptiness.py`).

The lane text follows unchanged.

---

# Uniform d=4 chart exclusion at m=2

**Current status: AUTHOR PROOF, complete and self-reviewed. The exact system is empty for every odd n>=3 with kappa!=0. Independent review has not been performed.**

Started 2026-09-13 21:18 UTC. Initial status: DISCOVER; the initial predictions below preceded the proof.
All work is confined to this scratch directory. No repository modification or state-changing git operation is authorized.

TERMINAL CLAIM: For every odd integer n>=3, the literal d=4 chart system over C with m=2, descended polynomial F,G, leading forms H^2,H^n, and J(F,G)=-kappa*w has no solution with kappa!=0.
ESTABLISHED: The supplied polynomial root-projection and high-row reduction; the fixed (2,3),(2,5),(2,7) certificates at their recorded evidence scopes.
FIRST GAP: Derive a uniform contradiction from the five residual equations with all lower odd Magnus constants retained. In particular, forcing W to a nonzero constant has not yet been established uniformly.
FALSIFIER: An admissible residual solution with kappa!=0, or an exact control contradicting a proposed intermediate implication.
FORBIDDEN INFERENCES: Do not transplant n=3 equations R2=R1=0 to higher n; the n=5 witness has R2=r^2. Do not discard zero strata, confuse polynomial projection with descent, or promote bounded computation to a universal theorem.
CHECK: Compare universal Laurent-tail identities against independently differentiated n=3,5,7 certificates and compute n=9 as a test. Retain failures of the finite-row, near-Keller, extreme-row and n=5 controls.

## Initial prediction P1 (before computation)
For S=sqrt(F), N_n={S^n}_-, and P_n=[S^n]_+, the exact recurrence is N_(n+2)={F*N_n}_- because F*P_n is polynomial. The Jacobian residual is J(F,P_n)=-J(F,N_n). The retained odd-mode combination must be used; it cannot be replaced by N_n alone without a justified normalization.

## Prediction P2: the uniform quadratic-r suffix
After w_old=w+r suppose the full equations imply
A=r*M(w)+N(w), B=r*B1(w)+B0(w),
where M is a negative-monic cubic, deg N<=2, deg B1=2 with nonzero leading coefficient, and deg B0<=1. Complete the square with s=M*r+T0, T0=N+B1/(2M), D=B0-N*B1/M-B1^2/(4M^2). Then F=s^2+D. For arbitrary odd n=2h+1, a degree-n polynomial G in s solving the transported Jacobian should force
H0'=-kappa/(2M^2),
D'*R_h(D)=kappa*(w/M-T0/M^2),
where R_h has degree h and fixed leading coefficient binom(n/2,h), with every lower odd constant retained. The rational primitive forces M to have one triple root. At that root b=ord B1 in {0,1,2}, the two pole orders are
(n+1)*(3-b)+1 and 9-b.
They differ for every odd n>=7. At n=5,b=2 they coincide; this is a limitation of this suffix, already covered by the separate n=5 certificate. This is a named prediction before independent algebraic checks, not an established uniform reduction.

## Prediction P3: exact n=9 test
The independent binomial positive projection at n=9 is
P9=sum_(k=0)^4 binom(9/2,k)*A^(9-2k)*B^k
   +binom(9/2,5)*[B^5/A]_+ +binom(9/2,6)*[B^6/A^3]_+.
Its full determinant is
-binomial(9/2,4)*B^4*J(A,B)
 +binomial(9/2,5)*J(F,[B^5/A]_+)
 +binomial(9/2,6)*J(F,[B^6/A^3]_+).
It should have no rows above 4 and should equal the tail recurrence on all five remaining rows, including independent derivative jets. Lower modes P5,P3,P1 remain arbitrary after the single allowed constant translation removes P7.

## P3 outcome (21:23 UTC)
The generic n=9 direct Jacobian and all five independently generated tail rows agree exactly, with six independent coefficient derivative jets. All rows above four vanish. The corresponding comparisons also pass at n=1,3,5,7. The supplied complete n=3 certificate has replayed successfully. No nonexistence inference is made from these identity checks.
For n=9 with W=0, the single-mode numerator is
N4^(9)=-(21/512)*r^3*Y^5*(A2*Y+3U).
Since N4^(7)=-(7/256)*r^3*Y^5 and the n=1,3,5 terms vanish on W=0, the full retained combination still has N4 divisible by r^3. Thus the n=9 W=0 stratum is excluded by N4=kappa/2, without saturation. This does not force a nonconstant W to be constant.

## Prediction P4: uniform first Newton-face eliminations
In the chart w_old=w+r, the fixed support permits successively the weighted leading forms
v^6+U7, v^6+Y5*v, v^6+W4*v^2, and (-v^3+e)^2+U6,
at weights (wt r,wt w)=(6,5),(5,4),(4,3),(3,2), after the preceding coefficients vanish. The high-row projection and the full Jacobian force each leading G form to have ratio n/2 to F and hence force each displayed F form to be a square when n is odd. A square differing from a cubic square by a polynomial of degree<=2 has zero difference. Thus U7=Y5=W4=U6=0 should hold uniformly, with all zero strata retained. This argument stops after the e-face: if e!=0, the next weight is no longer controlled by the -r*w^3 corner. It does not itself eliminate Y4 or e.

## Prediction P5: fixed n=9 elimination test
The n=9 full five-numerator system, with lambda5,lambda3,lambda1 arbitrary after removing lambda7 by translation, should admit an exact coefficient reduction analogous to n=7. This is a discriminator for the proposed quadratic-r reduction, not a proof for other n. I will retain the first obstruction if the chain changes.

## Prediction P6: squarefree leading-cubic obstruction (new uniform mechanism)
Give r,w positive integer weights (a,b), let A have weight d and weighted leading form s^d*M(v) under r=s^a,w=s^b*v, with M a cubic with three distinct roots. Let B have positive weight ell<2d and leading form s^ell*V(v), deg V<=2. Write n=2h+1, k=h+1. The highest weighted part of the negative tail of F^(n/2) is
binom(n/2,k)*s^(k*ell-d)*L(v),
L={V^k/M}_- at v=infinity. Later binomial terms have lower weight; every lower odd mode has smaller tail weight because ell>0.
The leading Jacobian residual is a nonzero scalar times
M*(d*M*L'-(k*ell-d)*M'*L),
of weight d+k*ell-a-b. At a simple root alpha of M its value is
-k*ell*M'(alpha)*V(alpha)^k.
A nonzero quadratic V cannot vanish at all three roots, so this polynomial is nonzero. If its weight exceeds the right-hand side, the full system is impossible. The assertion depends on commuting the weighted leading part with the negative-w projection; that interchange is to be proved explicitly, not assumed.

Applications predicted: after the first pure-face eliminations, e!=0 gives M=-v^3+e at weights (3,2), b!=0 gives M=-v^3+b*v at weights (2,1), and f!=0 gives M=-v^3+f at weights (3,1). In each case the Jacobian residual weight exceeds wt(r+w) for every nonconstant B and every odd n>=3. Constant B gives J=0. Therefore e=b=f=0 uniformly. Further square-face eliminations should give deg_r B<=1 and hence the quadratic-r suffix, without any coefficient equation depending on n.

## Prediction P7: resolve the sole pole-order equality
In the quadratic-r suffix equality of the two pole orders is possible only for n=5 and ord B1=2. Write M=-(w-alpha)^3, v=w-alpha, B1=z*v^2, z!=0. Descent then gives N=-v^2+alpha*v+H and B0=z*v+C. Consequently
D=d0+z*H/v-z^2/(4v^2).
Set t=1/v and R(D)=(15/8)*D^2+(3/2)*delta3*D+delta1. The odd equation becomes
(z*H-z^2*t/2)*R(d0+z*H*t-z^2*t^2/4)
 =kappa*(1+alpha*t-t^2+alpha*t^3+H*t^4-z*t^5/2).
The t^5 coefficient predicts kappa=15*z^5/128. The t^4 coefficient then predicts H=0. The constant coefficient then predicts kappa=0, contradiction. All lower constants remain arbitrary. These are named predictions before exact replay.

# Complete proof candidate: uniform exclusion for every odd n>=3

**AUTHOR PROOF; self-audit and exact replay completed.** This is a proof of
emptiness of the specified d=4 chart system at m=2, not an unrestricted JC2
proof. The new argument replaces the n-dependent coefficient eliminations by
two elementary weighted-leading-form lemmas. No first-gap implication is left
as a conjectured reduction in the proof below.

## 1. Exact system and normalization

We use the supplied audited m=2 parameterization of F; the high-row
reduction needed here is proved directly below over C(r). Normalize the nonzero chart constants c and lambda_0 to one
as follows. Choose mu,nu!=0 with mu*nu=c and lambda_0*nu=mu
(equivalently mu^2=c*lambda_0). Set r_old=mu*r, w_old=nu*w and scale F,G
by mu^(-8), mu^(-4n). The leading forms become H^2,H^n for
H=r(r-w)^3, the descent divisor rw+c becomes c(rw+1), and the new scalar
is kappa*mu^(1-8-4n)*nu^2, nonzero exactly when the old scalar is nonzero.
Translate
w_old=w+r. This has determinant one and carries the right side to

    J(F,G)=-kappa*(r+w).

In the following display a,b,d,e,f,g,h are independent complex constants:

    A=-r*w^3+(a*r-1)*w^2+(b*r^2+d*r+a)*w
           +e*r^3+f*r^2+g*r+h,
    B=r*W*w^2+(r*Y-(a*r-1)*W)*w+U,   F=A^2+B,
    deg W<=4, deg Y<=5, deg U<=7.

The shift is a bijection on the original 26 parameters. Indeed its A map is
(a,b,d,e,f,g,h)_old ->
(a,b+2a,d-2,e+b+a,f+d-1,g+a,h)_new;
W_new=W_old, Y_new=Y_old-r*W_old, and
U_new=U_old+r*K_old+r^3*W_old. All indicated degree budgets are preserved.
There is no claim that this proof coordinate change preserves the literal
descent ring; descent has already been used to give the displayed exhaustive
parameterization and its fixed coefficients.

Modulo an arbitrary polynomial in F, all high-row solutions are

    G=P_n+sum_(j<n, j odd) lambda_j*P_j,
    P_j=[F^(j/2)]_+ at w=infinity, leading root -r*w^3.

Here the projections may initially be regarded simply as elements of
C[r,r^(-1)][w]. Their separate polynomiality and descent are not needed:
the given combination G is already a polynomial by hypothesis. To prove
exhaustiveness directly, if a rational-coefficient polynomial difference has
highest w-row g_k(r)*w^k, its highest Jacobian row is
2r*(k*g_k-3r*g_k')*w^(k+5). This row must vanish. A nonzero rational solution
exists precisely when k=3j, and is a constant multiple of r^j. Subtract the
corresponding P_j and descend. Every P_j has Jacobian w-degree at most four
because its omitted tail starts at w^(-1). This proves the form, including
the constant row, without assuming the general-m root-projection theorem.
All coefficient denominators are powers of the fixed r, never parameters.

Every lambda_j is retained, including zero. The shift commutes with the
positive projection: a negative Laurent series in w_old remains a negative
Laurent series after w_old=w+r. Thus the displayed formula remains valid in
these proof coordinates. No target translation or deletion of an odd mode is
needed below.

## 2. Lemma S: a square leading face

Give r,w weights (a_w,b_w), with a_w>0, b_w>=0, and put
D=a_w+3*b_w>0. Suppose wt(A)<=D and wt(B)<=2D. Set r=s^a_w,
w=s^b_w*v. Write the weight-2D part of F as s^(2D)*H(v).
Its degree in v is six and its leading coefficient is one, because the
coefficient of r^2*w^6 is fixed and B has w-degree at most two.

Every P_j has weight at most jD. To see this without a genericity assumption,
expand F^(j/2) around its fixed top w-term r^2*w^6. All normalized lower
terms have weight at most zero. Taking the nonnegative w-powers cannot
increase weight. The weight-jD part at the highest v-power is (-v^3)^j,
so it is nonzero. Thus the top part of G is s^(nD)*K(v), with deg K=3n;
all lower odd modes and the retained even powers have lower weight.

If (n+2)D-a_w-b_w exceeds wt(r+w), the leading Jacobian must vanish.
The coordinate determinant of (s,v)->(r,w) is a_w*s^(a_w+b_w-1), giving

    2H*K'-nH'*K=0.

Consequently (K^2/H^n)'=0 in C(v), so K^2=c*H^n with c!=0. Since n is
odd, every root multiplicity of H is even: H is a polynomial square.
This reasoning includes every repeated-root and zero-coefficient stratum.

We repeatedly use the following elementary consequence. If M is a negative
monic cubic and deg V<=2, and M^2+V is a square, then V=0. Choose its
negative monic cubic root Q. If Q-M is nonzero, (Q-M)(Q+M)=V has degree
at least three, impossible. Hence Q=M.

## 3. Lemma T: a squarefree cubic excludes a nonconstant remainder

Here a_w,b_w are positive. Suppose the weight-D part of A is
s^D*M(v), where M is a cubic with three distinct roots. Suppose B is
nonconstant, has weight L with 0<L<2D, and leading part s^L*V(v).
Because deg_w B<=2, V is a nonzero polynomial of degree at most two.
For n=2h+1 put k=h+1 and q=kL-D.

The first binomial term which can have a negative w-power is

    binom(n/2,k)*B^k/A.

Earlier terms are polynomials. Later terms have weights
nD-j(2D-L), strictly smaller because L<2D. The highest weighted part of
the negative tail N_n is therefore

    binom(n/2,k)*s^q*R(v)/M(v),
    R=rem_(M)(V^k), deg R<3.

This weighted-leading/projection interchange is justified termwise in the
formal Laurent expansion at v=infinity. The fixed w-leading coefficient of
A is -r, so its inverse is expanded around -r*w^3. All normalized lower
terms have nonpositive weight; at weight zero they sum to the rational
Laurent expansion of 1/M(v). Negative-w projection is exactly negative-v
projection at this weight. Lower-weight coefficients cannot enter it.
There are finitely many binomial indices above any fixed weight because
2D-L>0. Thus no divergent interchange or unproved fraction-field descent is
being used. Polynomial division gives the finite remainder R.

For every lower odd index j=2h_j+1, its tail has weight at most
(h_j+1)L-D<q. Since J(F,F^(j/2))=0, the leading part of the full residual
J(F,G)=-J(F,N_n+sum lambda_j N_j) is exactly

    -(2/a_w)*binom(n/2,k)*s^(D+kL-a_w-b_w)
       *[D*M*R'-kL*M'*R].                         (T)

The bracket is a polynomial of degree at most four. Modulo M it is
-kL*M'*V^k. Since M is squarefree, gcd(M,M')=1; if this bracket vanished,
M would divide V^k and therefore V. That is impossible for nonzero V of
degree at most two. Formula (T) is consequently nonzero in every such
stratum. If its weight D+kL-a_w-b_w exceeds wt(r+w), the requested
Jacobian identity is impossible.

If B is constant, every P_j is a polynomial in A, so J(F,G)=0 directly.
This covers the alternative excluded by L>0, without saturation.

## 4. Uniform reduction to degree two in r

Write W_i,Y_i,U_i for the coefficients of r^i in W,Y,U. Apply Lemma S in
the following order; each row assumes only the preceding conclusions.
The displayed H has degree six in v. The rightmost column follows from
the cubic-square consequence in Lemma S.

| Weights (r,w) | H(v) | Forced coefficients |
|---|---|---|
| (6,5) | v^6+U7 | U7=0 |
| (5,4) | v^6+Y5*v | Y5=0 |
| (4,3) | v^6+W4*v^2 | W4=0 |
| (3,2) | (-v^3+e)^2+U6 | U6=0 |

If e!=0, use Lemma T with weights (3,2), D=9 and M=-v^3+e. After these
four reductions, wt(B)<18. For nonconstant B its residual weight is
4+kL>3=wt(r+w). This contradicts the full equation. Constant B gives
J=0. Thus e=0, with the e=0 stratum retained from the start.

Continue:

| Weights (r,w) | H(v) | Forced coefficients |
|---|---|---|
| (5,3) | v^6+Y4*v | Y4=0 |
| (2,1) | (-v^3+b*v)^2+W3*v^2+U5 | W3=U5=0 |

If b!=0, M=-v^3+b*v has three distinct roots. Lemma T has D=5,
wt(B)<10, and residual weight 2+kL>2. Hence b=0.

Continue:

| Weights (r,w) | H(v) | Forced coefficients |
|---|---|---|
| (5,2) | v^6+Y3*v | Y3=0 |
| (3,1) | (-v^3+f)^2+U4 | U4=0 |

If f!=0, use M=-v^3+f, weights (3,1), D=6 and wt(B)<12. For
nonconstant B, L>=1 and k>=2, so its residual weight 2+kL>=4 exceeds
wt(r+w)=3. Hence f=0.

Finally:

| Weights (r,w) | H(v) | Forced coefficients |
|---|---|---|
| (4,1) | v^6+W2*v^2 | W2=0 |
| (5,1) | v^6+Y2*v | Y2=0 |
| (6,1) | v^6+U3 | U3=0 |
| (1,0) | M(v)^2+W1*v^2+(Y1-a*W1)*v+U2 | W1=Y1=U2=0 |

Here in the last row M(v)=-v^3+a*v^2+d*v+g. Lemma S allows b_w=0;
its leading Jacobian weight n+1 exceeds the right side's weight one.
Every other use of Lemma S also satisfies its strict weight inequality
already at n=3, and hence for every larger n.

We have proved, uniformly and with all remaining parameters unrestricted,

    A=r*M(w)+N(w),  M=-w^3+a*w^2+d*w+g, N=-w^2+a*w+h,
    B=r*B1(w)+B0(w),
    B1=z*w^2+(Y0-a*z)*w+U1,  B0=z*w+U0.

In particular W=z is constant. We do not need to assume z!=0. If B1=0,
its coefficients force z=Y0=U1=0 and B=B0 is constant, already excluded.
Thus B1 is a nonzero polynomial of degree at most two. This preserves the
entire z=0 stratum instead of dividing by z prematurely.

## 5. Rational completion and all odd degrees

Complete the square over C(w):

    s=M*r+T,  T=N+B1/(2M),
    D=B0-N*B1/M-B1^2/(4M^2),  F=s^2+D.

This is used only to deduce necessary rational identities, not polynomial
descent. By the weight-(1,0) root projection, G has degree n in r and
leading coefficient M^n. It becomes a degree-n polynomial in s with
leading coefficient one and coefficients in C(w). The full Jacobian is

    2s*G_w-D'*G_s
       =-kappa*s/M^2+kappa*(T/M^2-w/M).              (Q)

Coefficient induction in s gives the exhaustive even and odd parts. The
even part is a constant polynomial in s^2+D plus H0(w), with

    H0'=-kappa/(2M^2).

The odd part is the sum, for j=0,...,h, of arbitrary constant multiples
of the polynomial parts in s of (s^2+D)^(j+1/2), with the top multiplier
one. Hence

    D'*R_h(D)=kappa*(w/M-T/M^2),                    (O)
    R_h(D)=sum_(j=0)^h delta_(2j+1)*binom(j+1/2,j)*D^j,
    delta_n=1.

In particular its leading coefficient binom(n/2,h) is nonzero. Every
lower odd constant remains arbitrary, including zero.

A rational derivative has zero residue at every finite pole. At a simple
root alpha of M, the residue of 1/M^2 is -M''(alpha)/M'(alpha)^3. If M
has three distinct roots, its nonzero linear polynomial M'' cannot vanish
at all three. If M has a double root and a distinct simple root, writing
M=-(w-alpha)^2*(w-beta) gives M''(beta)=-4*(beta-alpha)!=0.
Thus the rational primitive forced by (Q) requires a triple root:

    M=-(w-alpha)^3.

Let v=w-alpha and b0=ord_(v=0) B1. Since B1 is nonzero and has degree
at most two, b0 is exactly one of 0,1,2. Write its leading coefficient
there as beta!=0. The unique leading pole of D is

    D=-(beta^2/4)*v^(-(6-2b0)) + lower pole order.

The two sides of (O) have respective, nonzero-leading-coefficient pole
orders

    (n+1)*(3-b0)+1,    9-b0.

Equality would require n*(3-b0)=5. Among odd integers n>=3 and
b0 in {0,1,2}, this occurs only for n=5,b0=2. All other cases contradict
(O). In particular n=9 has pole pairs (31,9),(21,8),(11,7).

## 6. The sole equality case n=5,b0=2

Now B1=z*v^2 with z!=0. Expanding the fixed descended coefficients after
M=-(w-alpha)^3 gives a=3alpha and

    N=-v^2+alpha*v+H,  B0=z*v+C,
    T=-v^2+alpha*v+H-z/(2v),
    D=d0+z*H/v-z^2/(4v^2),  d0=C+z*alpha.

Put t=1/v and R(D)=(15/8)D^2+(3/2)delta3*D+delta1.
Equation (O), after division by -t^2, is exactly

    (z*H-z^2*t/2)*R(d0+z*H*t-z^2*t^2/4)
      =kappa*(1+alpha*t-t^2+alpha*t^3+H*t^4-z*t^5/2).

The t^5 coefficient gives kappa=15*z^5/128. Substituting this value, the
t^4 coefficient gives (15/32)*z^5*H=0, so H=0. The constant coefficient
then gives kappa=0. This contradicts the original nonzero scalar. Neither
delta3 nor delta1 was restricted.

**Conclusion of the proof candidate:** there is no solution of the exact
normalized d=4, m=2 chart system for any odd n>=3 with kappa!=0. Invertible
normalization transports this to all originally nonzero c,lambda_0.

## 7. Scope and dependency audit

The proof uses the full high-row normal form, all five residual rows through
the full Jacobian identity, polynomiality of the given G, and the explicit
descended A,B parameterization. Separate polynomiality or descent of every
projection P_j is unnecessary; the rational high-row induction above suffices. It does not infer that four positive
rows alone suffice. It does not set R2 or R1 to zero at n>=5. It retains all
odd constants, the z=0 stratum, constant B, every zero e/b/f branch, and all
cubic root multiplicities. No generic saturation is used. The squarefree
lemma is applied only on its named nonzero e, b or f branch; those constants
are then forced to zero.

The new proof is independent of the old fixed-case elimination chains, but
its formulas and conclusions must agree with their exact reproducers at
n=3,5,7. The finite checks test these identities and the n=9 instance; the
universal statement rests on the written lemmas and degree/pole arguments.
The only prior structural input is the audited m=2 parameterization, whose
complete coefficient system was replayed in this run. No independent external
review or repository promotion of this new proof is asserted. The system exclusion concerns only the (32,16n) chart family;
general m and original unrestricted JC2 remain open.


## Self-review checkpoint (21:41 UTC)
The high-row reduction was rederived over C(r), removing dependence on the
more general AUTHOR PROOF root-projection lemma. Individual projections need
not be assumed polynomial: all the weighted arguments work in the finite
Laurent coefficient ring, while the actual G is polynomial. The weighted
leading/negative projection interchange has been checked both by a formal
bounded-weight argument and by direct differentiated n=3,5,7,9 examples on
all three squarefree branches. The e=0, b=0 and f=0 degenerations of those
examples have zero proposed leading obstruction, as required.

The complete fixed-case certificates have replayed: the n=3 script checks
all 180 coefficient equations and the bidirectional F parameterization;
the n=5,n=7 script completed its entire 144-record certificate. These are
independent checks of consistency with the earlier certificates, not the
basis of the new uniform deduction.


## Prediction P8: finite exact recurrence and complete control replay
For j=1,3,5,7 and ell=1,...,5, computing the first eleven tail coefficients
of F^(j/2) predicts t_ell^(j+2)=sum_(i=0)^6 f_i*t_(ell+i)^(j).
This checks N_(j+2)={F*N_j}_- with all six independent A/B coefficient
symbols, including the j=7 to n=9 step. Named controls are predicted to
retain exactly their supplied defects: max lacks the H^2 coefficient,
near-Keller has J11=486r^4, extreme has nonzero row 2 at both roots, and
the n=5 witness has J=5r^2/8 with R2=r^2. The cubic residue, squarefree
zero strata, and n=5 exceptional coefficient identities have now passed.


## Final verification and frozen result (21:46 UTC)

**RESULT: uniform system exclusion proved in this author proof. FIRST
UNSUPPORTED INFERENCE: none found in the self-audit. Independent review has
not been performed or claimed.**

The final run `python3 -B check_candidate.py` exited successfully with
164 counted exact identity checks, additional support/degree/zero-stratum
assertions, and the included supplied rational-suffix checks. It checks:

* generic direct residuals against all five tails at n=1,3,5,7,9;
* the exact tail recurrence, on five coefficients, through the n=9 step;
* every weighted F face and its full remaining coefficient budgets;
* direct differentiated leading residuals on all three squarefree branches
  for n=3,5,7,9, including the zero-parameter degenerations;
* the abstract remainder congruence, even/odd recurrences with all constants,
  cubic residue identities, all pole strata, and the n=5 equality case;
* all named hostile controls, their complete relevant descent conditions,
  both extreme-control roots, and the admissible n=5 R2=r^2 witness.

The supplied complete `solve_chart_system.py --all` and
`solve_higher.py --all` also exited successfully in this run, reproducing the
n=3,5,7 certificates. The n=9 test additionally generated all five generic
numerators and their exact direct Jacobian, with every lower odd mode
available. The n=9 pole pairs are (31,9),(21,8),(11,7).

The scratch-only `probe_nine.py` expansion was exploratory evidence and is
not a premise of the uniform proof. The n-dependent coefficient chain was
superseded by Lemmas S and T. The final proof strengthens initial prediction
P2: only B1!=0 and deg B1<=2 are needed, so W=0 remains covered. Predictions
P6 and P7 passed exactly. P8 passed on all twenty stated recurrence entries.

Universal quantification is carried by the written weight, squarefree-root,
and pole arguments. The bounded computations certify the stated polynomial
identities at their explicit scopes. All output has remained in the requested
scratch directory; no repository file or Git state was changed, and no model
or agent was invoked. The run stayed within the 55-minute bound.
