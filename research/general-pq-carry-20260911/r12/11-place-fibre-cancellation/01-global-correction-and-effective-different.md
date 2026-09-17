# Global correction descent and the effective finite-different theorem

2026-09-16. Author: GPT-6 Astra Pro.
Status: AUTHOR PROOF, independent review pending. H9/H10 remain OPEN.
Base: 4e547206fa4cb54efb3dbe521851959da1bd8575.

This note gives a positive global consequence of Astra-B's correction: after the actual chart ramification is removed, its finite-value contribution is an effective divisor on the ORIGINAL generic fibre. Its degree is computed exactly and cannot cancel. The note does NOT prove that this effective divisor vanishes for every terminal marked configuration.

## 1. Rings, curves, and the exact source

First work on one smooth projective connected curve Y over an algebraically closed characteristic-zero field k. Its function field contains the nonconstant functions t,G and the restrictions of F_delta. The curve is a normalized component of a generic F fibre. Assume the complete rational differential identity induced by the source

    J_(delta,t)(F,G)=c*t^p,  c!=0, p an integer,
    dG=c*t^p/F_delta*dt.                                      (1)

The differential identity follows by eliminating d(delta) from dF=0; it uses the WHOLE Jacobian, not its initial part. Assume F_delta is nonzero in this function field.

For original polynomial Keller data, put K=C(P), take its algebraic closure k, and let X be the smooth projective model of the geometric generic P fibre. Section 8 proves that X is connected. The actual R10/004 source adapter is

    x=A0(t)+delta*t^R,  y=t^(-H), H>=1,
    F=P(x,y), G=Q(x,y), J(P,Q)=kappa!=0.                       (2)

Recentring delta by a constant can be absorbed into A0. Its source constants and derivative are EXACTLY

    c=-H*kappa, p=R-H-1, F_delta=t^R*P_x.                     (3)

Let pi:Y->X be one connected normalized component of the cover t^H=1/y. Write h=deg(pi) and ell_s=e_s(pi). Do not replace h by H without proving that this particular geometric cover is connected of degree H. Do not identify this chart cover with the Keller cover X->P^1_Q. They are different maps.

If P_x=0, the Keller equation already forces P to be affine-linear in y and Q to be affine-linear in x with a polynomial y term, hence gives an automorphism. In the nontrivial case P_x and the generic-fibre function y are nonconstant/nonzero as needed for (2)-(3).

Every v_s below is the normalized discrete valuation on Y. Every v_x below is on X. For a differential f(s) ds, ord_s means v_s(f). In particular ord_s(dt) is NOT in general v_s(t)-1 when t has a finite nonzero value. At a pole v_s(t)=-b<0, characteristic zero does give ord_s(dt)=-b-1.

These geometric curves are not the universal, possibly nonreduced, coefficient scheme. The separate literal-ring result is in note 02.

## 2. The correction is a principal rational divisor

At the fixed local place of the question, retain the initial labels m,E,W and v_s(delta)=a>0, v_s(t)=-b<0. Then

    D_s=bW-aE,
    epsilon_s=v_s(F_delta)-[a(mE-1)-bmW],
    C_s=(m-1/E)D_s-epsilon_s.

Expanding, with NO dominance or cancellation hypothesis, proves

    C_s=-(W/E)b-v_s(F_delta)
       =(W/E)v_s(t)-v_s(F_delta).                            (4)

For fixed positive integers E,W on this ONE function field, extend the right side of (4) to every place of Y and set

    Theta=t^W/F_delta^E,
    Cdiv=(W/E)div(t)-div(F_delta)=(1/E)div(Theta).             (5)

Thus

    sum_s C_s=0.                                            (6)

Over a non-algebraically-closed constant field, insert the closed-point residue degrees in this sum. Its vanishing is not coefficientwise vanishing. Nor may one use a different W/E at each root and still call the resulting sum one principal divisor.

More precisely, for a finite map pi and an original place x, the norm formula is

    sum_(s|x) [k(s):k(x)] C_s
      =(1/E) v_x Norm_(k(Y)/k(X))(Theta).                    (7)

No Galois hypothesis is used. All places over x occur.

## 3. Polynomial source descent descends the correction itself

For the actual adapter (2), put

    Xi=y^(ER-W)/P_x^(EH) in k(X)^*.

Negative exponents are interpreted in the function field, not as asserted polynomial coefficients. Equations (2)-(3) give the exact identity

    Theta^H=pi^*(Xi).                                      (8)

Indeed Theta=t^(W-ER)/P_x^E and t^H=y^(-1). Consequently the original-fibre rational divisor

    Cbar=((ER-W)/(EH))*div_X(y)-div_X(P_x)                   (9)

satisfies

    Cdiv=pi^*(Cbar), C_s=ell_s*Cbar_x,
    pi_*Cdiv=h*Cbar, (Norm Theta)^H=Xi^h.                   (10)

This is actual place/fibre descent, not an identification of unrelated angular roots. It also gives the congruence EH*C_s/ell_s in Z.

The underlying source relation F_delta=t^R P_x is a polynomial/Laurent identity over the literal source coefficient algebra. Equation (8) is used in a function field only AFTER selecting an actual geometric source fibre; no inference back to scheme-theoretic nonmembership is made. The identity can be cleared of its displayed denominators when a ring identity is required.

This is the extra restriction supplied by the complete original source map that is absent from a freely chosen Laurent contact pair: the corrections are the pullback of the explicitly prescribed divisor (9), not independently assignable numbers.

## 4. The effective divisor: remove chart ramification, not the correction

Assume more generally that pi:Y->X is a finite map of smooth projective curves and that G=Q composed with pi, with (1). Write

    beta_s=C_s+(p-W/E)v_s(t)+ord_s(dt).                     (11)

Equations (1) and (4) give beta_s=ord_s(dG). Pullback of a differential through a tame map gives

    beta_s=ell_s*ord_x(dQ)+(ell_s-1), x=pi(s).               (12)

This can be proved in local parameters: a base parameter is a unit times s^ell_s; its derivative has order ell_s-1. It is not an assumption of unramifiedness.

At a place with Q(x) finite, define the CORRECTION EXCESS

    r_s=C_s+(p-W/E)v_s(t)+ord_s(dt)-(ell_s-1).               (13)

Let e_x(Q)=ord_x(Q-Q(x)). Since Q is nonconstant, e_x(Q)>=1 and

    r_s=ell_s*(e_x(Q)-1).                                  (14)

In particular r_s is a NONNEGATIVE INTEGER divisible by ell_s. All chart places over the same original place give the same quotient r_s/ell_s.

At a t-pole, formula (13) becomes the direct repair of the old place/different bridge:

    Z=(p+1)E-W,
    j_s=-bZ/E+C_s,
    r_s=C_s-bZ/E-ell_s,
    e_x(Q)-1=(C_s-bZ/E)/ell_s-1.                           (15)

Equation (15) is used ONLY when Q(x) is finite. There is no assumption C_s=0. A finite unramified original place has C_s=bZ/E+ell_s, and a finite ramified original place has

    C_s>=bZ/E+2ell_s.                                      (16)

In particular positive Z does not by itself identify a pole place.

For completeness, at a Q-pole equation (13) is negative, namely -ell_s(e_x(Q)+1). Such points must NOT be included in a finite-different sum. The all-place version adds 2 max(0,-v_s(G)) to (13). Equivalently, for ramification divisors,

    R_G=R_pi+pi^*R_Q.                                      (17)

There is also the all-place equality

    R_G=R_t+(p-W/E)div(t)+Cdiv+2(G)_infinity-2(t)_infinity. (18)

These formulas retain finite t branch points, t=0, t=infinity, and every chart index. They supply the transition rule when different source charts are used: it is the common differential dG, hence (13)/(17), which is invariant. Bare C_s values with changed E,W are not invariant.

## 5. Global noncancellation and the exact total

Let N be the integral closure of k[Q] in k(X). It is a finite free k[Q]-algebra of rank d=deg(Q:X->P^1), and Spec N is X with the Q-poles removed. Let D_fin be its different divisor. In characteristic zero its local coefficient at a finite place x is

    length_(N_x) Omega_(N/k[Q],x)=e_x(Q)-1.

By (14), the divisor on Y

    R_fin^corrected=sum_(G(s) finite) r_s [s]

satisfies the EXACT identities

    R_fin^corrected=pi^*(D_fin),
    (1/h)pi_*R_fin^corrected=D_fin.                        (19)

Thus its coefficients cannot cancel. This is the positive global theorem: the signed correction Cdiv has a canonical source-adjusted, cover-corrected effective finite part.

For an original polynomial Keller pair, Q is unramified at every affine point of the generic P fibre. Indeed its differential is a basis there, because dP wedge dQ=kappa dx wedge dy. Therefore D_fin is supported entirely at ORIGINAL boundary places where Q has a finite value. Chart ramification over an affine point is removed by (13); it is not a boundary obstruction.

Let g be the genus of X and r_infinity the number of its Q-poles, counting geometric places, not pole orders. Riemann-Hurwitz gives total ramification 2g-2+2d. The ramification over infinity is d-r_infinity. Subtracting it yields

    deg D_fin=2g-2+d+r_infinity,
    sum_(G(s) finite) r_s=h*(2g-2+d+r_infinity).             (20)

Hence

    (1/h)sum r_s >= d-1 >= 0.                              (21)

If closed points rather than geometric points are used, weight by their residue degrees. Over a splitting constant extension, the weighted and geometric counts agree.

For an integral k[Q] basis of N, let Delta(Q) be the trace discriminant. It is defined up to a nonzero constant. Its finite orders are the sums of the corresponding different lengths, so

    deg_Q Delta=deg D_fin=(1/h)sum r_s.                     (22)

There is no cancellation between the finite different summands. The principal-divisor relation (6), by contrast, includes negative terms and poles that (19) does not.

## 6. A terminal degree-one consumer, and what a nonautomorphism must do

Define the fully accounted correction budget

    Bcorr=(1/h) sum_(G(s) finite)
       [C_s+(p-W/E)v_s(t)+ord_s(dt)-(ell_s-1)].              (23)

Only finitely many summands are nonzero. Theorems (19)-(21) show that Bcorr is a nonnegative integer.

**Degree-one consumer.** If the COMPLETE source/mark system supplies Bcorr<1 (in particular Bcorr<=0), then d=1, g=0, and r_infinity=1. For a polynomial Keller map this gives all four polynomial inverse identities by section 8.

Proof. Bcorr=0 and (20) imply 2g+d+r_infinity=2. Since g>=0 and d,r_infinity>=1, only g=0,d=r_infinity=1 is possible. No cancellation or favourable infinity sign is assumed. QED.

An equivalent placewise sufficient hypothesis is r_s<=0 at EVERY finite-Q place. At a t-pole this is C_s<=bZ/E+ell_s, but every other finite-Q place must also be included via (13). A single selected root is insufficient.

Conversely, a hypothetical Keller nonautomorphism has d>1 and therefore Bcorr>=d-1>0. It MUST have an original finite-value boundary place with positive different. At every chart place over that point r_s>=ell_s. If such a place is a t-pole, its correction must meet the explicit excess threshold (16). This is a universal necessary global consequence, not another sign correction.

The next note proves that Bcorr=0 is also equivalent to existence of a finite full-rank k[Q]-lattice stable under d/dQ. It gives a literal-ring discriminant-ideal test for an attempted producer of that lattice.

## 7. Exact controls: the totals are not secretly zero

### 7.1 The full Astra-B cancellation family

For a>=1, take

    F=delta^2*t^(2a+2)+t^2,
    G=delta^3*t^(3a+3)+(3/2)delta*t^(a+3),
    J(F,G)=-3*t^(a+4).

Put A=delta*t^(a+1). The generic fibre is the conic A^2+t^2=c0 and

    G=(3c0*A-A^3)/2, F_delta=2A*t^(a+1),
    E=1, W=a+1, Cdiv=-div(2A).

At its two t-poles C_s=1, D_s=1, epsilon_s=0, j_s=-3, not -4. At the two points A=0, t!=0, C_s=-1. There is no correction at t=0. Thus the complete Cdiv has degree zero.

Nevertheless Q=G has degree six on the conic, two poles of order three, and finite ramification index four at EACH of the two t=0 points. Therefore deg D_fin=6. This also follows directly from dG=(3/2)t^2 dA, since dA has a simple zero at t=0. It verifies (20) with g=0,d=6,r_infinity=2. The global sum is consistent and nonzero; this family does not satisfy the original polynomial descent and all terminal marks.

### 7.2 A genuine polynomial automorphism with nonzero corrections

Take

    P=(x+y^n)^2+y, Q=x+y^n, J(P,Q)=-1,
    x=delta*t^R, y=t^2, R>2n.

The chart source is -2*t^(R+1). On the generic fibre Q^2+t^2=c0,

    F_delta=2Q*t^R, Cdiv=-div(2Q)  (E=1,W=R).

C_s=1 at each t-pole, despite genuine original polynomiality. This example is NOT an admissible terminal m,n>1 H6 pair and is not used to refute a theorem with those additional marks.

The quadratic chart has finite ramification degree two over the original Q-line. Omitting ell_s-1 incorrectly reports positive original different. Subtracting it gives r_s=0 at every finite point, as required for the automorphism. The negative-power chart y=t^(-H) is checked separately in the regression code.

## 8. Original-fibre connectedness and the four inverse identities

These are standard facts, but their scope matters for (20).

**Generic connectedness from the Keller equation.** Let K' be the relative algebraic closure of C(P) in C(x,y). Let A0 be the normalization of C[P] in K'. It is finite over C[P] and embeds in C[x,y], because its elements are integral over C[P] and C[x,y] is integrally closed. The normal affine curve Spec A0 is dominated by A^2. Restricting to a line on which a nonconstant coordinate remains nonconstant gives a nonconstant map from P^1 to its smooth projective completion. Riemann-Hurwitz forces that completion to have genus zero. Every unit of A0 is a unit in C[x,y], hence a constant. A smooth affine rational curve over C with only constant units is P^1 minus one point. Thus A0=C[R0] for a polynomial R0 in C[x,y], and P=h0(R0) for a nonconstant polynomial h0. But

    kappa=J(P,Q)=h0'(R0) J(R0,Q)

forces h0' to be a nonzero constant. Hence K'=C(P). In characteristic zero this makes the generic fibre geometrically integral. Its smoothness follows from the Keller equation. This proves the connectedness used above without assuming the conjecture.

**Birational Keller implies the polynomial inverse.** If d=1, put A=C[P,Q] and B=C[x,y]; their fraction fields agree. Write x=f(P,Q)/g(P,Q) with coprime f,g in C[r,s]. If an irreducible b in B divides g(P,Q), it also divides f(P,Q). The image of the irreducible curve b=0 lies in the finite common zero set of the coprime f,g, hence is one point (r0,s0). Thus b divides both P-r0 and Q-s0, which by the product rule makes b divide J(P,Q), a contradiction. Therefore g(P,Q) is a unit and x belongs to A. The same argument applies to y. Write x=g1(P,Q), y=g2(P,Q). Substitution proves the two source inverse identities; injectivity of C[r,s]->C[x,y], following from J!=0, proves P(g1,g2)=r and Q(g1,g2)=s. No properness hypothesis survives.

## 9. Exact remaining obligation

The complete terminal marks have NOT been shown to force Bcorr<1, r_s=0, or the stable lattice of note 02. In particular (6) is NOT that bound, because its summation domain and signs differ from (23). Nor does the sign of the initial defect Z provide the missing estimate.

This delivery supplies a global necessary distribution law, a noncancellation theorem on the correct finite normalization, and a degree-one consumer. It does not claim an unconditional alternative A, B or C excluding every terminal marked system, or a literal universal H9/H10 saturation certificate. The unresolved producer is now the precise upper bound (23), with every original finite-value boundary place retained.

## Sources and checking

Repository sources, all at the base pin: Astra-B 00e and 01; core 05 and 06a; R10/01-h9-global-defect notes 001-005, especially the actual source map (37)-(38) of 004. The false unguarded core-05 balance is NOT used.

Standard curve foundations: Stacks Project, 53.12, tag 0C1B (different lengths and Riemann-Hurwitz), and 42.18, tag 02RS (principal divisors and norms). These are the only external curve formulas consumed; the source-specific identities above are derived here.

Checker: check_place_fibre.py. The 215 exact assertions test full Jacobians and independently parameterized differentials/divisors, including residue-degree weights, ramified chart covers, both source-chart orientations, the rational-mate control and nonreduced algebra. Tests are regression evidence, not independent review or a proof of the missing universal upper bound.
