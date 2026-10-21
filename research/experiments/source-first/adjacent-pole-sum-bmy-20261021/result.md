# Source and target logarithmic BMY comparison

Read base: d049f3e744e17f74bf5d9bbdcf51e023feeeb16d.
Worker reconstruction; no independent review or promotion.
Controller HEAD observed at completion: 92041799c9c0187cd2b2717a67204052fff36579.
The intervening PLAN update adds the sharp noncoprime image-singularity
restriction; it does not change this packet's hypotheses or computations.

**VERIFIED — BEFORE/AFTER: unchanged.** The surviving hypothetical class is
the full noninvertible plane Keller class in PLAN.md sections 2–4, with
S=C[x,y], both polynomial outputs, the same nonzero constant Jacobian and
the actual full normalization. No missing index e=1 is discarded.

**HYPOTHESIS — Tested producer.** Applying logarithmic BMY, or the
classification of open surfaces of logarithmic Kodaira dimension below two,
to BOTH complements forces a bound on the adjacent pole sum at a fixed mixed
missing prime, or on the infinity compensation Theta of the source pencil.
The first issue is whether the source inequality supplies information beyond
the target inequality and multiplicativity under the actual finite étale cover.

**VERIFIED — Nearest failure.** The target-only packet
`research/coord-20260922/w4r1-bmy-target-slack-oracle/proof.md` never used the
source plane. `docs/obstructions.md:111–149` supplies an upper bound on a
boundary self-intersection but lacks the needed lower bound; the Parshin
packet reduces the marked-coordinate equations to principal divisors.

**VERIFIED — Verdict: OPEN.** No adjacent-pole-sum or Theta bound is proved.
The unweighted second BMY inequality is redundant on the finite model and
weaker on a common smooth resolution. This is a scoped obstruction, not a
refutation of logarithmic surface theory or fractional-boundary variants.

## 1. Both complements, with the actual source retained

**VERIFIED — Setup.** Write C=S_F, Gamma=(F^{-1}C)_red, V=A2_target minus C,
U=A2_source minus Gamma. For the hypothetical Keller pair, F|U:U->V is a
finite étale cover of degree mu: properness holds off C by definition, and
the SAME constant Jacobian gives étaleness on the WHOLE affine source.
The normalization A of C[P,Q] in C(x,y), and its retained and missing primes,
are kept throughout. Merely deleting C does not create an extra source.

**VERIFIED — Source plane information.** If f defines the reduced C, then
f(P,Q) is reduced: étale pullback preserves reducedness locally. Put
delta=deg Gamma=deg f(P,Q). Thus delta<=deg(f) max(deg P,deg Q).
The repository's primary-checked JEL93-T15 also gives
delta<=deg P deg Q-mu. Neither bound determines the infinitely near
multiplicities of Gamma union the source infinity line. Source Euler
additivity and covering multiplicativity give exactly

    e(V)=1-chi(C), e(U)=mu e(V),
    chi(Gamma)=1-mu(1-chi(C)).                         (1)

If Gamma_i has normalized completion of genus g_i with r_i punctures,
and b_p counts ALL affine branches at a singular point of the reduced union,

    chi(Gamma)=sum_i(2-2g_i-r_i)-sum_p(b_p-1).          (2)

There is no justified inference that the Gamma_i are rational just because
the target components are rational. The actual source germs over affine
points are étale pullbacks of the target germs; omitted sheets and their
escape points must still be counted in the completion. In particular, no
ramification index greater than one is assumed at a missing prime.

## 2. One compatible compactification comparison

**VERIFIED — Finite model.** Choose ONE SNC completion (W,D) of V, resolving
C union target infinity. Normalize W in the ACTUAL field C(x,y), obtaining
pi:Z->W. This is the full normalization, not a selected subcover. Set
B=(pi^{-1}D)_red. This model dominates the original full normalization
over the affine target and agrees away from the resolution centers; over
V it is U. All retained curves over C, all missing
primes, all curves over infinity and all subsequent exceptional curves are
included in B. Étaleness over V implies that all branch divisors lie in D.

**VERIFIED — Log Hurwitz, including index one.** Along a prime T over a
component D_i, with normal index e_T>=1, ordinary Hurwitz contributes e_T-1
and the reduced boundary contributes 1. Their sum is e_T. Consequently

    K_Z+B=pi^*(K_W+D),
    (K_Z+B)^2=mu (K_W+D)^2.                          (3)

The local finite covers of the complement of an SNC divisor are toroidal:
the local punctured group is Z or Z^2, its finite-index subgroups give
monomial covers, and their normal extensions are toric. Thus (Z,B) is lc.
Resolving its toroidal singularities with ALL boundary components is log
crepant; call that smooth model T. This also explains why quotient
corrections of the complete pair do not supply a hidden Euler contribution:
the singular points lie in the coefficient-one boundary, not in U.

**VERIFIED — Common source model.** Take a common smooth resolution T' of
T and the source-plane completion, then resolve the selected pencil there.
It contains the strict transforms of every actual E and W in one original
source frame. If a boundary blowup has reduced boundary multiplicity k=1
or 2, its log canonical correction is (2-k) times the exceptional curve.
Hence, for rho:T'->T and f=pi composed with the resolution map,

    K_T'+B_T'=f^*(K_W+D)+A_ex,
    (K_T'+B_T')^2=mu (K_W+D)^2+A_ex^2,
    A_ex effective and rho-exceptional, A_ex^2<=0.     (4)

Here f is generically finite, not necessarily finite; A_ex is not the
normalization algebra A. Projection kills the cross term and the
exceptional intersection form is negative definite. No unrelated model's
pole data are inserted into this fixed comparison.

**VERIFIED — BMY actually read.** Langer, math/0012180v1, Theorem 0.1,
states the raw-square inequality for a projective lc boundary pair when a
multiple of its log canonical divisor is effective. For a smooth reduced
SNC completion the orbifold Euler number is the Euler number of its open
part. Therefore, whenever the required effectivity holds, BOTH sides read

    (K_W+D)^2 <= 3 e(V),
    mu (K_W+D)^2 <= 3 mu e(V)              on Z or T,
    mu (K_W+D)^2+A_ex^2 <= 3 mu e(V)       on T'.     (5)

The second is identical to the first; the third is implied by it. The
original source plane has now entered the construction and (1), but has
not supplied a new inequality. Langer Corollary 3.7 independently checks
the finite-model Euler proportionality.

**VERIFIED — Invariant formulation, with proof of proportionality.** Log
Kodaira dimension is preserved by this finite étale cover. Log volume is
also multiplicative:

    kappa_bar(U)=kappa_bar(V), vol_log(U)=mu vol_log(V). (6)

Indeed, use (3) on the toroidal model; boundary blowups preserve logarithmic
pluricanonical sections (an allowed exceptional pole over a point gives no
new rational section by normality). Finite pullback preserves Iitaka
dimension: after passing to a Galois closure, symmetric products/norms of
sections give the descent and algebraicity of the section fields. For a
big divisor the rank-mu coherent sheaf pi_*O_Z is bounded between direct
sums O_W(-H)^mu and O_W(H)^mu for a fixed sufficiently ample H. The leading
quadratic section asymptotics are thus mu times those downstairs; the
non-big volumes are zero. This proves the volume assertion without
replacing a raw square on a blowup by a volume. The familiar positive-part
BMY version is recorded RECALLED in literature.md; (5) alone proves the
redundancy asserted here, so that stronger version is not a premise.

## 3. What the plane equation does and does not control

**VERIFIED — Explicit plane formula.** Resolve Gamma union L_source from
P2_source by point blowups. Let m_b be the multiplicity of the REDUCED
boundary at each center, not the multiplicity of f(P,Q) with arbitrary
scheme weights. In the orthogonal total-exceptional basis,

    (K+B)^2=(delta-2)^2-sum_b(m_b-2)^2.               (7)

This follows at every step from K_new=beta^*K_old+E and
B_new=beta^*B_old-(m_b-1)E. It also holds with extra pencil-resolution
centers, where m_b=1 or 2. When BMY applies, it gives

    sum_b(m_b-2)^2 >= (delta-2)^2-3mu(1-chi(C)).      (8)

This is a LOWER bound on the total correction, not the upper control on
infinity complexity sought in this task. Equations (1),(2) and the degree
bounds do not determine that correction. Rationality of target components
does not determine it either; affine branch identifications and infinity
contacts remain. The curve Gamma in (7) is not the generic level curve
aP+bQ=c whose infinity delta enters Theta. A bridge between their marked
resolution data is an additional unproved assertion, not a substitution.

**VERIFIED — The marked missing prime is not isolated by adjunction.** For
a smooth boundary component E on this same model,

    (K+B).E=2g(E)-2+(B-E).E.                         (9)

Its self-intersection cancels. Neither (5) nor (9) supplies a lower bound
on E^2 or an upper bound on the adjacent weighted x-pole sum. Blowing up a
smooth boundary point on E reduces E^2 by one while preserving log
Kodaira dimension and volume; this only refutes a model-independent bound.
A bound on a specified minimal model is not refuted by that observation.

## 4. Exact controls, before any universal inference

**VERIFIED — Full non-Keller pairs, separately.** Put s=x-y^2 and retain

    G0:   P=s+s^2 y, Q=y, mu=2, J=1+2sy;
    polar:P=s+s^2 y, Q=y-sy^2+3y^4/2, mu=8,
          J=1-3s^2y^2+6y^3+12sy^4.                 (10)

Both have the SAME smooth full normalizer with charts (s,y) and (t,g),
s=1/t, y=t^2 g-t. Its only missing curve is t=0, mapping isomorphically
to Q=0 with e=1. For polar, integrality follows from the degree-eight
equation (y+3y^4/2-Q)^2+y(y+3y^4/2-Q)-P y^3=0 with constant leading
coefficient 9/4; its linear dependence on P and coprime coefficients
prove irreducibility by Gauss. For G0 use ys^2+s-P=0. These certify the
full normalizations as in the polar packet, rather than an anonymous cover.
The residue Jacobians at E are -1 and -2; globally both have zeros in U.
At y=1 the polar critical equation is 3s^2-12s-7=0, coprime to Q=5/2-s.
G0 has the critical point (s,y)=(1,-1/2), also in U. Thus the FIRST failed
Keller-dependent premise is étaleness of F|U, before (3) is invoked.

**VERIFIED — Every log-complement term on the controls.** Both target
nonproper sets are the coordinate line Q=0, so V=A1 times C*, e(V)=0,
kappa_bar(V)=-infinity. On P2_target, K+D=-H has raw square 1 and is
not pseudoeffective; BMY is inapplicable. For G0, Gamma={y=0}, so source
terms are identical. For polar, set w=sy-1-3y^3/2. Then Q=-yw and

    U={(y,w):y w !=0}, s=(w+1+3y^3/2)/y,

are exact inverse charts. Thus U=(C*)^2, e(U)=0, kappa_bar(U)=0,
vol_log(U)=0, whereas V has kappa_bar=-infinity. Euler scaling (1) happens
to hold with chi(Gamma)=1 on BOTH controls; it does not certify étaleness.
On each prior fixed map/pencil model, E=B3 has (M,a,E^2)=(1,1,-1),
only neighbor B2, adjacent x sum -1 and adjacent y sum 1; both principal
divisor equations hold. check.py replays those rows from the frozen JSONs,
without claiming to reconstruct that packet's entire blowup resolution.

**VERIFIED — Polar resolution and its negative part.** In the fixed
sheared frame Gamma has degree four and equation
y(1-xy+5y^3/2)=0. At [1:0:0], with u=y/x,v=1/x, the whole boundary is
uv(v^3-uv+5u^3/2)=0. Blow up once (multiplicity 4). Its two exceptional
points have three distinct tangent directions each (multiplicity 3), so
one further blowup at each resolves the boundary. Formula (7) gives
4-4-1-1=-2. In basis (H,E1_total,E2,E3), the strict infinity and y=0
lines have classes (1,-1,-1,0) and (1,-1,0,-1). They are disjoint (-1)
curves whose sum is K+B=(2,-2,-1,-1). Hence its positive part is zero,
negative part square is -2, and log volume is zero. No general-type
inequality is applied to this kappa_bar=0 control. These plane completions
may be dominated by one common map/pencil resolution; extra boundary
blowups change raw squares by (4), without changing the listed invariants.

**VERIFIED — Positive calibration and mutations.** For a genuinely
log-general-type étale cover, use (x,y)->(x^2,y^2) after deleting {0,1}
on each target axis and {0,1,-1} on each source axis. This is a calibration
with an explicitly chosen boundary, not a Keller nonproper set. On P1xP1
the target log square is 2, Euler number 1, BMY slack 1. The source values
are 8,4,4 and degree 4: every term scales exactly. Six mutations reject
wrong degree scaling, the wrong resolution sign, a false polar étale
claim, BMY without effectivity, a false global Keller claim and e=2 at E.

**VERIFIED — Automorphisms and Theta.** For arbitrary m,k>=2,
P=x+y^m, Q=y+P^k has J=1 and inverse
y=Q-P^k, x=P-(Q-P^k)^m. Thus S_F is EMPTY: the nonproper-complement test
is vacuous. Both U and V are A2, kappa_bar=-infinity, log volume 0,
Euler number 1; on P2 the raw square is 4, so BMY again cannot be used.
The level curve Q=P+c is A1 of degree d=mk, with one infinity branch,
Delta_inf=(d-1)(d-2)/2 and Theta=d(d-3)+1, unbounded with d. Lawful
coordinates (P,Q) reduce its degree to one. This disproves only an absolute
bound for all coordinate embeddings, not a bound premised on missing E.
The prior fixed-pencil Theta values G0=9 and polar=6 are inherited, not
recomputed here; inverse shear gives -1 and 0 in that packet. They are
not combined with a different frame's pole data.

**VERIFIED — Three-variable calibration.** The checker retains all three
original outputs of docs/control-normalization.md and reconstructs J=-2.
The nonproper-complement cover there is a cover of THREEFOLDS. Covering
Euler multiplicativity and the logarithmic ramification formula still
make sense, but no surface c1^2<=3c2 inequality, plane formula (7), or
surface intersection number E^2 is applicable. No BMY exclusion of that
map is asserted.

## 5. Low logarithmic Kodaira dimension and the remaining implication

**VERIFIED — Scope of the classification input.** The primary-read
Miyanishi–Sugie Lemma 1.3 and its added-in-proof statement give affine
ruledness for smooth affine surfaces with kappa_bar=-infinity. This
supplies an A1 cylinder, not a bound on the marked infinity of our fixed
pencil. Both sides of an étale cover have the same dimension by (6).
G0 and genuine automorphisms already inhabit this case, with the respective
vacuity/étaleness caveats above. Kuramoto's primary-read corollary says
that an irreducible affine-plane curve complement with P4=P6=0 is
A1 times C*. Its hypotheses cannot be supplied from rationality of the
removed curve alone. The broader kappa_bar=0 classification and the
kappa_bar=1 C*-fibration theorem remain RECALLED here, with no use in an
exclusion; exact read depth and failures are in literature.md.

**HYPOTHESIS — FIRST unproved implication left.** The simultaneous global
polynomial Keller hypotheses must force a new constraint on the SOURCE
resolution multiplicities/contact data, marked by the actual E, that
controls sum_(D adjacent E) v_D(x) or the generic-pencil Theta beyond
(1)–(9). Neither rational target components, étale log proportionality,
nor the low-kappa classification produces that marked constraint here.
In particular we have not proved kappa_bar(V)<2 in general, a C* fibration
for every complement, or a genus bound for all components of Gamma.

**VERIFIED — Archive and continuation.** Live and c63b7036 graphs were
searched before any possible exclusion claim; none is made. The archived
w4r1 source-BMY and w4r2 interpolated-local-cost packets were read via
git show, not just the named target-only checkpoint. They already record
Euler cancellation and, in the fractional-boundary setting, the positive
fold contribution Lhat=(b-a)^2. Those packets are author/scoped evidence,
not reviewed new exclusions; this run does not promote them. The present
unweighted proportionality argument does NOT retire their unresolved
higher-cost local-sign problem. See archive-audit.json for hashes and
matched graph nodes. Recommended next step: park the unweighted two-copy
BMY producer; reopen only with a stated source-forced marked inequality
or a genuinely new fractional-boundary sign input, not a larger census.

**VERIFIED — Execution limits and traced failures.** check.py passes 72
exact checks with six rejected mutations. Its first failure was line 77:
SymPy gcd accepts two polynomials, and the third positional polynomial
was not another gcd input. Nested gcds repair the oracle with the same
mathematical assertion. Failed literature fetches and two mistyped skill
paths are recorded in literature.md, not interpreted as mathematical
evidence. No finite search, agent/model delegation, cluster job, GUI,
commit or shared-state edit was performed. Independent review remains
the controller's responsibility. BEFORE/AFTER remains unchanged.
