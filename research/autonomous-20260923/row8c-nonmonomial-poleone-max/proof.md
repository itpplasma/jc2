# A global leading-integral obstruction at the first nonmonomial stage

23 September 2026. AUTHOR-PROOF, awaiting fresh independent Luna review.
Owner: row8c_nonmonomial_poleone_max. No authority files are changed.

## Claim and scope

This is a necessary theorem for an ACTUAL polynomial Keller pair, followed
by an all-degree exclusion of its visible single-root leading faces. It
does not prove universal nonmonomial row-8c admission.

Use the first-free-stage carrier isolated in
`../row8c-nonmonomial-poleone-low/proof.md`:

    t=xy, B=x^(m+1)y^m, x=B/t^m, y=t^(m+1)/B, m>=2,
    E: B=c+ts, c!=0,       M: s=ell+tw.

These are rational charts of the SAME original C[x,y]. The predecessor
D0 has t-order one and B transcendental. E and M are successive ordinary
free boundary blowups; their volume orders are one and two. The input
polynomials are never replaced by arbitrary Laurent or formal functions.

**Theorem GI (global leading integral).** Suppose P,Q are original
polynomials and J_xy(P,Q)=kappa in C*. Suppose P has positive pole r at
D0, and write its exact finite Laurent expression as

    P(B/t^m,t^(m+1)/B)=t^(-r)a(B)+higher t powers.

Then a is a polynomial divisible by B^ceil(r/m), and the differential

    a(B)^(1/r) dB/B                                      (GI)

has a primitive in C(B,a(B)^(1/r)). Equivalently there is a rational
function R(B) satisfying

    R' + a'/(r a) R = 1/B.                               (ODE)

Writing N=deg a, every such R has limit r/N at infinity. A finite pole
of R can occur only at a root z of a whose multiplicity n_z is divisible
by r, and then its pole order is exactly n_z/r. At each nonzero root of
a where R has no pole, R has a simple zero. These statements give a
finite exact rational-function test, with a proved ansatz rather than
an experimental degree cutoff.

**Corollary V (visible first-free faces).** Suppose, in addition, that
the D0-leading face contains a monomial nonzero on the complete source
line y=0. Then r=mD for an integer D>=1, and ord_0(a)=D. Suppose the
chosen nonzero c is a root of a whose multiplicity n_c is NOT divisible
by r. An actual polynomial Keller mate forces a DIFFERENT nonzero root
of a with multiplicity divisible by r. In particular

    a(B)=alpha B^D(B-c)^n, alpha!=0, n>0

is impossible whenever r=mD and r does not divide n, regardless of all
lower t terms of P and regardless of the degree of Q.

If this visible leading face itself contributes the pole p>0 at E,
then n_c=r-p. When r>p it is not divisible by r, so the same conclusion
applies and

    deg a >= D+2r-p,
    deg_y P >= 2mr-mp,
    deg_(x,y) P >= (4m^2+2m+1)D-(2m+1)p.                (DB)

For the visible line-degree/E-pole pair D=p, the last bound is
deg P>=4m^2 p. Thus a literal visible (2,3) pair in this subcase has
degrees at least (8m^2,12m^2). These are necessary lower bounds, not an
exclusion of every pair above them.

Removed hypothesis relative to a finite coefficient search: there is no
cutoff on either output, and no assumption on the lower coefficients.
New information beyond the closest formal/nonstub controls is exactness
of an algebraic differential on the WHOLE predecessor residue curve,
forced by the GLOBAL constant Jacobian. The consumer is a classification
of the first nonmonomial source faces. A required additional root is a
root of the actual leading polynomial; it is NOT yet a constructed
dicritical component or an extra missing prime.

## 1. The original polynomial subring and the exact Keller equation

An original monomial x^i y^j becomes t^k B^n, where

    k=(m+1)j-mi, n=i-j,
    i=k+(m+1)n, j=k+mn.

For k=-r<0, nonnegative i,j therefore force n>=ceil(r/m).
This proves the polynomial/divisibility assertion for a. If the face
has a y^0 monomial, then r=mD and that monomial has B exponent D;
every other monomial on the same face has larger B exponent. Hence
ord_0(a)=D, with no cancellation of its nonzero visible coefficient.

Direct differentiation on the rational chart gives

    dx wedge dy=-dt wedge dB/B.

Consequently the actual Keller identity, for A(t,B)=P and C(t,B)=Q in
the displayed original subring, is

    A_t C_B-A_B C_t=-kappa/B.                             (1)

This identity on the full rational function field is the indispensable
input. Neither its restriction to a source line nor a finite jet at M
is used in its place.

## 2. The decisive Laurent coefficient is an algebraic primitive

Put u=a(B)^(1/r), K=C(B,u), and expand at t=0 over K. There is a unique
choice

    Z=A^(1/r)=u t^-1(1+O(t)).

Formal inversion gives t=u Z^-1+O(Z^-2). Every coefficient in these
series belongs to K: extraction of the indicated root and recursive
inversion use only field operations and nonzero integer divisions.
Since the original Q is a finite Laurent polynomial in t with rational
B coefficients, substitution gives a Laurent series bounded above,

    C=sum_(j<=j0) q_j(B) Z^j, q_j in K.

Here and below B differentiation on K is the unique extension of d/dB.
In coordinates (Z,B), the chain rule in (1) reads

    r Z^(r-1) Z_t (partial_B C at fixed Z)=-kappa/B.

As Z_t=-Z^2/u (1+O(Z^-1)), this gives

    partial_B C at fixed Z
      = (kappa/r)(u/B) Z^(-r-1)+O(Z^(-r-2)).              (2)

In particular q_j'=0 for j>-r-1, while

    q_(-r-1)'=(kappa/r)u/B.

Thus (r/kappa)q_(-r-1) is the asserted primitive IN K. The argument
extracts a coefficient from the exact global equation. It is not a
formal-existence claim or a claim that a formal series terminates.

The extension K/C(B) is cyclic: if its degree is d, its automorphisms
send u to the d scalar multiples zeta u. Project a primitive onto the
same character as u by the finite character average. Differentiation
commutes with this average, so the projected primitive still has
derivative u/B. The corresponding character space is u C(B), hence
the projected primitive is uR for some R in C(B). Differentiating uR
proves (ODE). Conversely (ODE) makes uR a primitive, so the two tests
are equivalent. The degree-one extension case is included.

## 3. Exact poles of the rational primitive

At a finite root z of a of multiplicity n, write h=B-z. If R has a
pole of order k, the first term of the left side of (ODE) is

    (-k+n/r) R_lead h^(-k-1).

The right side has no such pole: it is regular when z!=0 and has only
a simple pole when z=0. Therefore k=n/r, so r divides n. No pole can
occur away from the roots of a, since the derivative would then have
an uncancelled pole of one greater order.

At a nonzero root z where R has no pole, a nonzero value of R would
produce a simple pole in the left side. Thus R vanishes. If its zero
has order k>=1, the first term has coefficient k+n/r, which is
nonzero. The right side is a unit at z, so k=1.

At B=0, ord_0(a)=n_0>0. If R has no pole, it must have nonzero value
R(0)=r/n_0. Finally, if R~b B^d at infinity, d is an integer. For d>0,
the leading coefficient d+N/r is positive and cannot cancel. For d<0
the entire left side is O(B^-2). Both cases contradict 1/B. Therefore
d=0 and R(infinity)=r/N.

For a specified a, all possibilities are consequently contained in

    R=r/N + sum_(z: r|n_z) sum_(k=1)^(n_z/r)
                     c_(z,k)/(B-z)^k.                   (3)

Substitution into (ODE) and clearing denominators is a finite linear
identity over the splitting field of a. It decides this necessary
condition exactly. Existence in (3) does not imply existence of Q.

## 4. The visible-face exclusion and degree bounds

For a visible face, n_0=D and r=mD, so r does not divide n_0 when
m>=2. If n_c is also not divisible by r, R has no poles at either
0 or c, and it has a simple zero at c. A rational function tending to
the nonzero constant r/N at infinity and having a zero must have a
finite pole. Section 3 puts that pole at a different nonzero root of
a, of multiplicity a positive multiple of r. This proves V and the
single-root exclusion.

More generally, if all nonzero roots except c are absent, the test for
a=alpha B^D(B-c)^n is exact: it has a primitive if and only if r|D or
r|n. Necessity is the no-pole argument. If r|D, expand
B^(D/r-1) as a polynomial in B-c and integrate each power times
(B-c)^(n/r); all integration denominators are positive. If r|n,
expand (B-c)^(n/r) as a polynomial in B and integrate against
B^(D/r-1), again with positive nonzero denominators. This verifies
sufficiency for the DIFFERENTIAL TEST only.

At the first free E, substitution B=c+ts gives the leading t-layer
value n_c-r. Terms from different t-layers cannot cancel this valuation
identically as polynomials in s: at a common resulting t exponent,
their s powers are different. Thus the assertion that this layer
itself realizes the exact E pole p means n_c=r-p.

If r>p, the new root supplied by V has multiplicity at least r. Thus
N>=D+(r-p)+r. The top B^N term on this D0 face corresponds to the
actual original monomial with

    i=(m+1)N-r, j=mN-r.

It is nonzero by definition of N, so deg_y P>=j and deg P>=i+j.
Substitution of the lower bound for N proves (DB). These are lower
bounds in the ORIGINAL (x,y), without a rational-coordinate transfer.

## 5. A surviving first-free control for the limit of this test

The new leading-integral condition still does not produce a coordinate.
Here is one original-polynomial control satisfying BOTH leading tests,
the same E/M poles and nodal M restriction, and even J=1 on the whole
original coordinate line y=0. It is not a global Keller pair.

Take m=2, c=1, ell=0 and put

    B=x^3 y^2, W=x^2 y,
    G=x(1-B), H=W^3(B-1)^2, S=G+H,
    P=S^2-y, Q=S^3+S-(3/2)xy.

On D0, W=B/t and

    S=t^-3 B^3(B-1)^2 + t^-2 B(1-B).

Thus P has r=6 and a=B^6(B-1)^4, while Q has r=9 and
a=B^9(B-1)^6. In both cases u=B(B-1)^(2/3), and an exact primitive
is (3/5)(B-1)^(5/3). Equivalently

    R=(3/5)(B-1)/B

satisfies both (ODE)s. The necessary extra integral-multiplicity factor
is at B=0; these leading faces are invisible on y=0, so V does not
exclude them.

At E, B=1+ts and

    S=t^-1(-Bs+B^3s^2).

Hence P,Q have exact E poles (2,3) with square/cube principal parts
of s(s-1). At the SAME M, s=tw, so

    S=-Bw+B^3 t w^2, y=t^3/B,
    (P,Q)|M=(w^2,-w^3-w).

Both are regular along M's entire affine part. This is the immersed
nodal degree-(2,3) parametrization. The marked valuations still satisfy
v_E(x)=v_M(x)=-2 and v_E(y)=v_M(y)=3. The reviewed coordinate-pole
lemma from `../row8c-stub-producer-low/proof.md`, Section 3, therefore
forbids a global polynomial coordinate of pole one at either valuation.

On y=0, S=x and S_y=0, so direct differentiation gives J(P,Q)=1
there. On the OTHER complete line x=0, it gives J(P,Q)=1-3y/2.
The Jacobian is therefore nonconstant. This is an exact control for
the insufficiency of the leading-integral tests plus the displayed
source/line data, not a Keller counterexample or a row-8c realization.
It does not claim transverse index three at M or the actual cover.

## 6. Evidence, dimension, and the remaining bridge

The proof is algebraic and all-degree. `check.py` verifies the original
chart Jacobian, actual automorphism and mutated controls, the two ODE
identities, and the displayed control's actual polynomial valuations
and line Jacobians. An independent rational parametrization of
u^2=B(B-1) detects a nonzero residue for the forbidden r=4,
a=B^2(B-1)^2 example; this checks failure of exactness without using
the pole ansatz. For the surviving test, B=z^3+1 turns its differential
into 3z^4 dz, independently confirming the displayed primitive.
No finite search is used as a universal proof.

This argument uses a two-variable Keller equation and a one-variable
residue field. It makes no claim that a single coefficient condition
implies inversion, nor any dimension-free coordinate-production claim.
In particular it does not invert the actual three-dimensional map in
`docs/control-normalization.md`; that control has no asserted
two-function identity (1) on this original plane carrier.

The first remaining gap is to control the allowed extra
integral-multiplicity root or the line-invisible/extra-cancelled leading
layers using the SAME global Keller pair and its actual boundary or
covering. The explicit control shows that repeating the leading test
alone cannot fill that gap. Later nonmonomial stages are not classified.
The reviewed adjacent-coordinate theorem survives unchanged once a
global pole-one coordinate is actually produced. No unrestricted
row-8c admission or JC2 conclusion is claimed.
