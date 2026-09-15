# R7 structural theorem: a universal ten-dimensional high-coordinate fiber

**AUTHOR PROOF**, unreviewed. This is a theorem about a coordinate
SECTION and a relative module presentation, NOT a proof that the full
A_d is Artinian uniformly. It belongs to the Hilbert-Betti worker.
Branch: `worker/r7-resj-hilbert-betti-gpt-6-astra-pro-20260915`.
Initial base 6227898; earlier checkpoints through a6c13fe were integrated
by the controller. Worker branch recreated from main 5d318ba for this
continuation. No main/max or other worker file is changed.

    TERMINAL CLAIM: a structural explanation of finite colength, or
      decisive refutations and a proved viable replacement structure.
    ESTABLISHED: R5's exact residual presentation, all zero strata,
      both roots; the d=4 full algebra is not CI, ACI, level or
      Gorenstein (companion note). T9 supplies exact d=8 spanning
      in weights 50,51,52,53 at main bc99dc6, inherited by 5d318ba.
    FIRST GAP: origin support of the annihilator of the relative
      ten-generator module over K[q1,...,q_(d-4)]. Relative finiteness
      is not absolute finite colength.
    FALSIFIER: a failed scalar identity/unit assertion, a missing
      section monomial, or a component above the section bound.
    FORBIDDEN: confuse the section with A_d, relative finite with
      finite-dimensional, or constant generator count with flatness.
    CHECK: original-square expansion in the section; symbolic
      coefficients over Q(w); shifted-polynomial sign certificates;
      exact finite graded spaces. No characteristic-zero Groebner basis.

## 1. Exact fixed-degree coordinate sections

Write u=q_(d-3), v=q_(d-2), and

    C_d = A_d/(q1,...,q_(d-4)),    wt(u,v,c)=(d-3,d-2,d).

The following are exact over Q(sqrt(3d)), hence at both embeddings:

    d              5    6    7    8    9    10
    length(C_d)   30   21   15   13   11    10
    top weight    15   18   17   20   21    24.

These are NOT the colengths of the full A_d. Construct
q=y^d+u*y^3+v*y^2+c from the outset, expand the ORIGINAL square equation,
and compute every residual homogeneous space until d consecutive zero
weights occur. That stopping rule proves all later components zero.
For d=8 the entire section Hilbert series is

    1+t^5+t^6+t^8+t^10+t^11+t^12+t^13+t^14+t^15+t^16+t^18+t^20.  (1)

The exact d=8 calculation, including an independent original-square
oracle, took 0.16 s. It never constructs the full seven-variable
polynomials. The d=9 length 11 is a hostile test: the stabilized
length-ten claim does NOT extend to d=9.

## 2. Uniform structure theorem, every d>=10

**Theorem 1.** For every integer d>=10 and both leading roots, C_d is
isomorphic, by a weight-preserving nonzero rescaling of c, to

    K[u,v,c]/(c^2,u^3,u^2*v,u*v^2,u*v*c,v^2*c,v^3+u^2*c).       (2)

It has length 10, basis

    1, u, v, c, u^2, u*v, v^2, u*c, v*c, u^2*c,                 (3)

and top weight 3d-6. Its socle has basis u*v, v*c, u^2*c,
of weights 2d-5, 2d-2, 3d-6. Its type is 3; it is neither level nor
Gorenstein. Its minimal graded resolution over K[u,v,c] has ranks
(1,7,9,3), with shifts

    F1: 2d and 3d-j for j=4,5,6,7,8,9;
    F2: 4d-j for j=4,5,6,8,9,10,11, and 4d-7 twice;
    F3: 5d-10, 5d-7, 6d-11.                                    (4)

These are invariants of C_d, NOT the resolution of A_d.

### Proof: exact symbolic coefficients and an all-d unit certificate

Put w^2=3d and lambda=3/[4(3-2w)]. Work at either root
w=+/-sqrt(3d), componentwise when the original root algebra splits.
Introduce an independent bookkeeping variable T and derivation

    D = d*T*d/dT + y*d/dy.

Set q=T+u*y^3+v*y^2+c. In this section, b has weight 2d-1 and vanishes
for d>=9: no monomial in weights d-3,d-2,d has that weight. For d>=10,
A's coefficient polynomials have ordinary degree at most two, since
3(d-3)>2d. Consequently its full descended form is

    A=lambda*T^2+T*(a_u*u*y^3+a_v*v*y^2+a_c*c)
      +a_uu*u^2*y^6+a_uv*u*v*y^5+a_vv*v^2*y^4
      +a_uc*u*c*y^3+a_vc*v*c*y^2-c^2/4.                          (5)

Here mu1=-a_vc*v*c^2/3 and mu0=b=0. The expanded original residual is

    E=6A^2-4A*D(A)-3A*q^2+3c*A*q+3q^4/8-3c*q^3/4-3mu1*y^2*q. (6)

All eight scalars in (5) have this exact constructive definition.
Starting with A=lambda*T^2, add the eight displayed terms in order.
For their coefficient weights
r=d-3,d-2,d,2d-6,2d-5,2d-4,2d-3,2d-2, divide the negative current
coefficient of T^3*y^j (first three terms) or T^2*y^j (next five) by
((2(6-8d)+4r)*lambda-3). Finally append -c^2/4 and use mu1 above.
These are R5's descending scalar pivots, all units at both roots.
The construction defines rational functions of w, with d=w^2/3.

The T^4 and T^3 coefficients vanish. The T^2 part is eta_d*c^2,
with eta_d the R5 unit. Modulo c^2, the T part is exactly

    rho1*u^3*y^9 + rho2*u^2*v*y^8 + rho3*u*v^2*y^7
      +(rho4*v^3+rho5*u^2*c)*y^6
      +rho6*u*v*c*y^5 + rho7*v^2*c*y^4.                         (7)

Every rho_i is nonzero at both roots for all d>=10. The symbolic
checker reconstructs their complete rational expressions. Apart from
nonzero constants and powers of w, w^2-9 and w^2-6, their numerator
factors respectively are

    5w-12;
    10w^4-54w^3+159w^2-210w+18;
    10w^4-54w^3+141w^2-168w+27;
    5w^2-12w+3;
    10w^4-54w^3+153w^2-198w+54;
    20w^6-168w^5+684w^4-1608w^3+2223w^2-1638w+432;
    5w^4-27w^3+66w^2-75w+27.                                   (8)

Their denominators factor into nonzero constants, w-2 and the
positive-definite quadratics w^2-3w+a (a=3,6,9), w^2-2w+a (a=2,3),
and 2w^2-6w+a (a=9,15). Here is an exact sign certificate that does not
rely on approximate roots: substitute w=z+5 and w=-z-5 in the reduced
numerator AND denominator of each rho_i. In all 28 polynomials every
nonzero coefficient has the same sign, and the constant coefficient
is nonzero. These finite polynomial identities over Q are checked
exactly. Therefore none vanishes for |w|>=5, which covers both roots
for d>=10. The analogous eta certificate agrees with R5's unit theorem.

After T=y^d, the seven terms in (7) occupy powers d+4,...,d+9,
strictly greater than the maximum quartic y-power 12 for d>=10.
They therefore have no collision with the T^0 terms. Other cubic
terms are multiples of c^2. The T^0 part has ordinary degree four
in u,v,c. Hence the complete residual ideal contains c^2 and the six
cubic relations in (7), including v^3+theta*u^2*c with
 theta=rho5/rho4 a unit. Conversely those seven generators kill
EVERY ordinary quartic monomial, and so kill every remaining residual
coefficient. Thus the two ideals are equal, not just equal up to radical.
Rescaling c by theta gives (2).

The relations reduce every monomial to (3). Independence follows by
ordinary degree: degree two has only c^2 as a relation; in degree three,
after c^2-multiples are removed, the six displayed independent cubics
leave the single class u^2*c. All quartics vanish. Multiplication on
(3) gives the stated socle. Minimal generators give F1, the socle gives
F3 by the three-variable Koszul complex, and the exact Hilbert numerator
gives F2. This proves the uniform theorem and (4). QED.

## 3. A relative module theorem, not an unjustified induction

**Corollary 2.** For every d>=10, A_d is generated, minimally as a
graded module over B_d=K[q1,...,q_(d-4)], by the ten lifts (3).

Proof. Reduce a homogeneous class modulo (q1,...,q_(d-4)) using (3).
The remainder is sum q_i*a_i with strictly lower-weight a_i. Induction
on weight proves generation over B_d without presupposing finite
generation or flatness. Minimality follows by reducing any generating
set modulo the homogeneous maximal ideal of B_d. QED.

This gives constant-size relative generators despite increasing d.
It does NOT prove finite K-dimension: the unresolved step is the
support of this ten-generator module, equivalently origin-primaryness
of its Fitting annihilator. The existing R6 finiteness over K[b,c]
is not replaced by a weaker dimension estimate; the new information
is the explicit universal high-coordinate fiber and its generators.

One proposed flat induction is impossible already at the first step.
Over a common algebraically closed coefficient field, A_4 is local
Artinian of length 66, while A_5 has exact length 338. A finite flat
A_4-module is free, hence has K-dimension divisible by 66. It cannot
be A_5. A recursive resolution must retain nonflat parameter relations,
not presume a free tower A_4 -> A_5 -> ... .

## 4. Exact d=8 finite colength from the finished four-weight window

**Lemma 3 (any positively graded quotient).** Suppose
A/(x1,...,xr) has top weight B, wt(x_i)<=h, and
A_M,...,A_(M+h-1)=0 for M>B. Then A_T=0 for all T>=M.
For T>B the section equality gives A_T=sum x_i*A_(T-wt(x_i)).
Induction from the stated window proves the assertion.

Apply (1), with x_i=q_i for i=1,...,4: B=20 and h=4. T9's committed
`controller-uniform/cas-pipeline/t9-resj/t9-vp-d8full-21750755.run.txt`
at bc99dc6 records full row ranks at weights 50,51,52,53:
13686,14910,16256,17662, respectively, modulo 4611686018427388081.
The nonzero minors give exact spanning at both roots by T9's already
proved specialization lemma. Lemma 3 therefore proves A_8,T=0 for
EVERY T>=50. No additional large ranks at 54,...,57 are needed.

A separate short-Koszul lower bound, proved in the Hilbert-window
continuation, and T9's complete modular Hilbert table imply that
A_8 has EXACT colength 43133 and top weight 49. The proof uses the
injective cofactor minor at weight 32; it does not promote a modular
rank deficiency without a characteristic-zero upper rank bound.
Only the top socle component has dimension 468. The weight-48 socle
has dimension at least 906-468=438 (only q1 can have nonzero image
there), so the full type is at least 906 and A_8 is not level.

## Controls, coordination and first gap

The exact section checks include d=7, d=8 and the d=9 nonstable fiber.
The symbolic proof covers every d>=10 and both roots, including the
split root algebras. No nonzero free coefficient is inverted.
Read the newly integrated apolarity and Groebner-degeneration workers
at 5d318ba: their quadratic-transfer/determinant modules are compatible
with, but distinct from, the high-coordinate fiber theorem here.
Uniform finite colength of the FULL A_d remains OPEN. The next viable
structure is proved, not only guessed: a fixed length-ten nonlevel
fiber and its ten-generator relative module. Its low-coefficient
annihilator relations are the first unsupported step of a uniform
induction. The corrected-system-to-JC2 contract is not changed.
