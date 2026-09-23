# Second global leading-integral obstruction on the first-free carrier

23 September 2026. AUTHOR-PROOF, pending fresh independent review.
Frozen source base: `196400005f1c3a90423ea1fbe422fc7690f8f1d0`.
Owner: f_hostile_deformation_low. No universal row-8c admission claim.

## Contract, consumer, and closest control

Use the SAME original polynomial ring C[x,y], with

    t=xy, B=x^(m+1)y^m, x=B/t^m, y=t^(m+1)/B, m>=2,
    E: B=c+ts, M: s=ell+tw, c nonzero.

Suppose the ACTUAL original polynomials P,Q satisfy J_xy(P,Q)=kappa,
kappa nonzero. The chart identity is

    P_t Q_B−P_B Q_t=−kappa/B.

The reviewed first-leading-integral theorem is
`../row8c-nonmonomial-poleone-max/proof.md`, with its independent
`review-luna/review.md`. The exact support/marked-chart contract and
closest arbitrary-tail control are in
`../row8c-multichart-support-low/proof.md` and its scoped review.
Those results are preserved. This theorem adds the next coefficient
of the SAME full global identity, without imposing any later-layer
or mate-degree bound. Its consumer is exclusion of literal first-free
outputs whose second leading integral fails. It supplies no source
adapter to other key-polynomial stages.

## 1. Every inverse-series coefficient supplies a primitive

Write P=t^(-r)a(B)+t^(-r+1)b(B)+..., r>0. Set u=a^(1/r),
K=C(B,u), and choose Z=P^(1/r)=u/t+O(1). Formal inversion over K gives

    t=sum_(n>=1) v_n(B) Z^(-n),
    v_1=u, v_2=b u²/(r a).                              (1)

Indeed expansion of the root gives Z=u/t+u b/(r a)+O(t),
which yields the displayed v_2. Later P layers do not enter it.
Original polynomiality of Q gives a Laurent expansion bounded above
in Z, with every coefficient q_j in K. The global Jacobian equation,
using P=Z^r and partial B differentiation at fixed Z, becomes

    r Z^(r−1) Z_t (partial_B Q at fixed Z)=−kappa/B.

Since 1/Z_t=t_Z, the EXACT formal identity is

    partial_B Q at fixed Z
      =−(kappa/(rB)) Z^(1−r) t_Z
      =(kappa/r) sum_(n>=1) n v_n/B Z^(-r−n).           (2)

Consequently

    q_(-r−n)'=(kappa n/r) v_n/B.

Thus **for every n>=1, v_n dB/B has a primitive in K**. In particular
v_2 dB/B must be algebraically exact. This condition is independent
of all P layers after b and of the degree of Q. Constants or higher
Z powers in Q cannot cancel the derivative of this particular
coefficient. No claim that an arbitrary formal mate terminates is used.

Equivalently for n=2 there must be R in C(B) satisfying

    R'+(2a'/(ra))R=b/(r a B).                           (3)

To see this, the cyclic group of K/C(B) acts on u² by a character;
project any primitive of u² b/(raB) onto that character. Its character
space is u² C(B), even if this character is trivial or the extension
has degree less than r. Differentiating u²R yields (3). This supplies
a necessary differential test, not a sufficient condition for a mate.

## 2. An exact second-layer classification at the reviewed surviving face

Specialize m=2,c=1, with first layer

    r=6, a=B⁶(B−1)⁴.

Original polynomiality at t exponent −5 makes b a polynomial divisible
by B³. The marked E pole bound two forces ord_1(b)>=3: the term
at this layer has E order ord_1(b)−5, and different t layers cannot
cancel its s monomial. Therefore necessarily

    b=B³(B−1)³ h(B), h in C[B].                         (4)

For ell=0, this layer also obeys M-regularity for every h, since its
M order is at least −5+2*3=1. Other layers remain subject to the full
original-polynomial and marked conditions.

Choose w³=B−1. Then u=B w² is a sixth root of a, and K=C(w):
u/B=w² and w=(B−1)/(u/B). Formula (1) gives

    v_2=h(B)w/(6B),
    omega_2=v_2 dB/B=h(B)w dB/(6B²).                   (5)

At any of the three points B=0, w³=−1, B is a local parameter and
w'=w/[3(B−1)]. The residue is exactly

    Res(omega_2)=w(0)/6 * (h'(0)−h(0)/3).              (6)

An exact meromorphic differential has zero residue at every place.
Thus an actual Keller mate forces

    **3h'(0)=h(0).**                                    (GI2)

This is also sufficient for this DIFFERENTIAL TEST. If h_0=h(0) and
GI2 holds, write h=h_0(1+B/3)+B²H(B). Direct differentiation gives

    d(w⁴/B)=w(1+B/3)dB/B².

The remaining differential is w H(B)dB/6, which in the w coordinate
is the polynomial differential w³ H(w³+1)dw/2. It has a polynomial
primitive. Adding h_0 w⁴/(6B) provides a primitive for (5) in C(w).
This proves the exact iff classification without a guessed cutoff.

**All-degree exclusion.** Every actual original polynomial output with
this first layer and next layer (4) for which 3h'(0)!=h(0) has NO
polynomial Keller mate, regardless of all later P terms or mate degree.
The first reviewed GI test passes for this a, so this is a strictly
stronger coefficient obstruction on the same source carrier.

## 3. The former GI-surviving control fails GI2

For the reviewed control S=x(1−B)+(x²y)³(B−1)² and P=S²−y,

    a=B⁶(B−1)⁴, b=−2B⁴(B−1)³, h=−2B.

Hence v_2=−w/3 and

    omega_2=−w³/(w³+1) dw.

At w=−1 its residue is 1/3, nonzero. Thus the entire class of original
outputs sharing these TWO leading layers has no polynomial mate.
This is stronger than simply checking the displayed Q or the source
line of P: arbitrary subsequent terms, including terms changing the
source-line normal jet, cannot repair the obstruction.

For comparison, the first differential is u dB/B=3w⁴dw and has
primitive 3w⁵/5. The distinction between the two coefficient tests
is therefore exact and visible in this rational normalization.

## 4. Cancellation freedom: GI2 does not give admission

The correction

    delta P=(3/2)x⁴ y(B−1)⁴

changes only the second D0 layer, replacing h=−2B by

    h_new=−(B+3)/2.

Indeed delta b=(3/2)B³(B−1)⁴. The new h satisfies GI2, and
h_new(1)=−2 equals the old h(1). On E the correction has order −1,
so it preserves the E leading part of pole two. On M with ell=0 it
has order +3, preserving the retained restriction and M-regularity.
Its D0 order is −5, preserving the first leading layer.

The corresponding second differential has the explicit primitive

    −w⁴/(4B).

This correction preserves the named leading/marked data and passes
both leading-integral tests. It is NOT a Keller pair or a claim of a
mate: no other global coefficients have been solved. In particular,
GI2 alone neither excludes every allowable h nor produces a pole-one
coordinate. The remaining global problem is to control the subsequent
inverse coefficients or derive a different exact source implication.
Do not replace that problem by unbounded finite-jet scans.

## Evidence and limits

`check.py` verifies the exact original control's first two Laurent
layers, the correction and its E/M orders, and the inverse-series
coefficient. Its independent differential oracle works in the rational
w normalization: it computes the explicit failed residue, verifies
the first primitive and corrected second primitive by differentiation,
and checks the symbolic residue formula with independent coefficients.
The class-wide conclusion rests on (2) and the residue proof, not the
finite examples. No universal inversion, arbitrary row-8c admission,
or dimension-free assertion is made. The argument uses an actual
two-variable Jacobian identity and its one-dimensional residue field;
it does not assert inversion of the three-dimensional Keller control.
