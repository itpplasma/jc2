# No regular bracket pair with an affine-separated first coordinate

22 September 2026. **AUTHOR-PROOF; independent review required.**
Author: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
Start pin: `08cd5b15e16ce2ead2d14c17cf7a79fda9b77767`.
Pre-write refresh: `0dd51d4ca81e2820c3aa1071427fe3afff118790`.
This adds a different obstruction to the previous time-form theorem. It
changes no reviewed files, plan, graph or authoritative status.

## 1. Exact theorem

Fix a!=0, p(v)=v(v-a), and the smooth surface

    B_a=C[x,v,w]/(x^2 w-p(v)),
    {x,v}=x^2, {x,w}=2v-a, {v,w}=2xw.

**Theorem AS.** Suppose F in B_a has an expression in its ACTUAL function
field C(x,v) of the form

    F=A(x) H(v)+B(x),
    A,B in C(x), H in C(v).                           (1.1)

Then there is no G in B_a with {F,G} a nonzero constant.

There is no degree, denominator, root-multiplicity or support bound in
(1.1). The variables x,v are the displayed surface generators, not new
rational coordinates chosen independently of the carrier. No assertion is
made that an arbitrary regular function has form (1.1).

A stronger elementary statement supplies the proof: if F of this form
has restriction degree at least two on BOTH retained lines

    L_0={x=v=0}, L_a={x=0,v=a},

then F has an actual critical point on the smooth surface. The only
import for converting this statement to Theorem AS is the independently
reviewed retained-line theorem in `boundary-line-obstruction.md` and
`review-boundary-astra/review.md`. The variable-leading time-form theorem
is NOT a dependency of this proof.

## 2. Rational separation reduces to an exact Laurent expression

If A=0 or H is constant, F is a function of x alone. Its restriction to
either line is constant, already excluded by the retained-line theorem.
Assume A!=0 and H nonconstant. Regularity on the open surface

    D(x)=Spec C[x,x^-1,v]

first forces H to be a polynomial: a finite pole of H(v) cannot be
cancelled by B(x) for general x. It next forces A and B to be Laurent
polynomials in x. At a hypothetical pole alpha!=0, the most polar
coefficient in A(x)H(v)+B(x) would be a nonzero constant combination of
H(v) and 1; their linear independence makes cancellation impossible.

If A has no pole at zero, regularity along both retained lines also forces
B to have no pole there. Then F belongs to C[x,v], and its line
restrictions are constant. Thus in the remaining case write uniquely

    A=x^-m C(x),  m>=1,  C in C[x], C(0)!=0.           (2.1)

The curves v=0,w=0 and v=a,w=0 are actual affine x-lines on the surface.
Restriction to them shows that A H(0)+B and A H(a)+B are polynomials in x.
Their difference is A(H(0)-H(a)). Since A has a genuine pole at zero,
H(0)=H(a). Replace H by H-H(0) and B by B+A H(0). We now have exactly

    F=x^-m C(x) H(v)+B(x),
    H(0)=H(a)=0,  B in C[x].                          (2.2)

Let s_0,s_a be the multiplicities of these two roots of H. At L_r, r=0,a,
the other factor v-r' in p(v) is a unit, and

    v-r=x^2 w/(v-r').                                (2.3)

Therefore the order of the first term in (2.2) along L_r is 2s_r-m.
Regularity implies 2s_r>=m. If the inequality is strict, F|L_r=B(0) is
constant. If equality holds, its restriction is

    F|L_r=B(0)+lambda_r w^(s_r), lambda_r!=0.          (2.4)

Consequently BOTH line degrees can be at least two only if

    m=2s,  s_0=s_a=s>=2.                             (2.5)

These are actual local-ring calculations; no cancelled denominator is
called a regular function without checking its order.

## 3. Assume no critical points and force the additive part to be linear

We prove that (2.5) is incompatible with F being a submersion.
At every point with x!=0,v=0,w=0, the coordinates (x,v) are regular and
H(0)=H'(0)=0, so

    dF=B'(x) dx.

Thus B'(x) cannot vanish for x!=0. At the retained point (x,v,w)=(0,0,0),
use the regular coordinates (x,w). Formula (2.3) and (2.5) give

    x^-m C(x)H(v)=w^s times a regular unit

near that point. Since s>=2, its differential vanishes there. Hence
B'(0)!=0 as well. A polynomial with no complex zero is a nonzero constant,
so submersivity forces

    B(x)=b x+d, b!=0.                                (3.1)

This argument also gives a critical point immediately if B' is zero or
has a root: take the appropriate point of v=w=0, including the retained
point when the root is zero.

## 4. Finite roots of C must all be multiple

Put A=C/x^m as in (2.1). All roots of C are nonzero. If alpha is a SIMPLE
root of C, then A(alpha)=0 and A'(alpha)!=0. Along the affine fibre x=alpha,

    F_v=0,   F_x=A'(alpha) H(v)+b.

The nonconstant complex polynomial H is surjective. Choose v_0 with
H(v_0)=-b/A'(alpha) and set w_0=p(v_0)/alpha^2. This is an actual point
of the smooth surface at which both derivatives vanish. Therefore, under
the assumption of no critical points,

    every root of C has multiplicity at least two.    (4.1)

A constant C is not excluded by this step; the next step handles it too.

## 5. A nonzero critical value forces an impossible coefficient polynomial

The polynomial H has at least two distinct roots, each repeated by (2.5).
It must have a NONZERO critical value. Here is an elementary verification,
without classifying two-critical-value polynomials. If H has degree d and
r>=2 distinct roots of multiplicities e_i, then the total multiplicity
of H' at those roots is sum(e_i-1)=d-r. Since deg H'=d-1, it has another
root beta with H(beta)!=0. Set

    t_*=H(beta)!=0, H'(beta)=0.

On the curve v=beta, x!=0, a critical point of F is precisely a zero of

    b+t_* A'(x).                                     (5.1)

If (5.1) has no zero in C*, it is a nonzero Laurent monomial. Its smallest
Laurent exponent is -m-1, with coefficient -m t_* C(0). Therefore it must
be exactly that term. Integrating in C[x,x^-1] gives

    A(x)=C(0)x^-m-(b/t_*)x+e,
    C(x)=C(0)+e x^m-(b/t_*)x^(m+1).                  (5.2)

No integration constant depending on v occurs: this is an identity of
univariate Laurent polynomials. Only this one nonzero critical value is
needed. If others exist, (5.1) would force them to have the same value.

But (5.2) cannot satisfy (4.1). It has degree m+1, nonzero constant term,
and derivative

    C'(x)=x^(m-1)[m e-(m+1)(b/t_*)x].                 (5.3)

If e=0, C' has no nonzero root, so all roots of C are simple. If e!=0,
C' has exactly one nonzero root, and its multiplicity is ONE. If every
root of C were multiple, there could consequently be only one root,
of multiplicity at most two. That would make deg C<=2, whereas m>=4
by (2.5). Contradiction.

Thus either (4.1) fails and Section 4 constructs a critical point, or
(5.1) has a nonzero root alpha. In the latter case the point

    (x,v,w)=(alpha,beta,p(beta)/alpha^2)

is critical, again on the actual smooth surface. This proves the stronger
critical-point assertion.

## 6. Regular-pair exclusion and exact scope

A regular pair with nonzero constant bracket makes F a submersion. The
reviewed retained-line theorem also requires F to have degree at least two
on both L_0 and L_a. Sections 2--5 show that these two requirements cannot
hold simultaneously for any F of form (1.1). This proves Theorem AS.

The conclusion remains valid if a polynomial TARGET automorphism puts
either output into (1.1): its outputs remain in B_a with a constant nonzero
bracket. There is no universal producer of such a target automorphism.

The theorem covers arbitrary C(x), H(v) and B(x) satisfying regularity,
including arbitrarily high nonzero root multiplicities of C and leading
coefficients vanishing at the distinguished fibre in the normal form.
For example, for every s>=2 and R>=1,

    F=x+(x-1)^R w^s

has a critical point and cannot be a member of a regular bracket pair.
For R>2s this family lies outside the finite-leading-root multiplicity
criterion of `variable-leading-onset.md`. More generally, arbitrary
H divisible by p(v)^s with exact order s at 0 and a, arbitrary C with
C(0)!=0, and arbitrary B in C[x] are covered; the resulting function is
regular because H/p^s is a polynomial.

This proof supplies no no-RATIONAL-mate claim: x itself has the rational
mate v/x^2. Accordingly the field-trace transfer used in the time-form
packet must not be applied to this result. For the reviewed cubic decoder,
it excludes regular repairs descending to B_a with a separated output,
not arbitrary non-descended plane mates.

## 7. Hostile controls and checks

The two-root input is indispensable. On the actual ordinary plane,

    f(s,t)=s+s^2 t^3

has no critical point: f_t=3s^2t^2=0 forces s=0 or t=0, and then f_s=1.
Its separated t-polynomial has only the critical value zero. The nonzero
critical-value step above does not apply. This is not a Keller pair, but
it falsifies any proposed dimension-free separated-submersion shortcut.

The exact field pair x,v/x^2 distinguishes regular from rational mates.
The earlier simultaneous boundary control has line degrees (2,3) and
unit boundary Jacobian but lacks the full bracket-one identity. No
finite boundary jet, moment vanishing, or gluing of unrelated sources is
used in Theorem AS. The original C3 map has no role as a plane surface
with these two retained lines, and its determinant/collisions are preserved.

`check_affine_separated.py` uses direct plane-chart gradients, a separate
surface-coordinate test, and an exact polynomial remainder certificate
for a high-multiplicity example. It also checks the one-root control and
the rational-mate distinction. Those are author calculations, not an
independent review and not a degree cutoff proving the theorem.

The remaining arbitrary-pair problem is genuinely mixed dependence of x
and v, not the affine-separated class. No unrestricted JC2 conclusion or
normalization of arbitrary pairs into (1.1) is asserted.

## Execution receipt and publication pin

Pre-publication main: `05c8145873a7fc817f45626c2fcaa463ab98da32`.
The two intervening commits were compared: they modify the triad work
and its planning records, not these F dependencies.
`python3 check_affine_separated.py` passed under Python 3.13.5 / SymPy 1.14.0.
Checker SHA-256: `00c9d58351ded51a965ab65992e1e3ad732dbedbf93e2573ca096424e2439e3b`.
The unchanged `check_exact.py` and `check_boundary.py` were replayed
and passed, including the actual C3 determinant/collisions and joint
retained-line countercontrol. No independent review is claimed.
Immediate pre-commit refresh: `2330d08d16b937eab8a1c3e476253474b8afa75c`,
which adds only the separate variable-leading theorem and checker. That
new theorem is not used as a dependency here.
