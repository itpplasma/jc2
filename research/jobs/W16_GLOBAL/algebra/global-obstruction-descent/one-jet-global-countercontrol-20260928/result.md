# A full polynomial Keller control with ONE first-jet module generator

28 September 2026. AUTHOR ARGUMENT / SCOPED CLOSING-INFERENCE NO-GO.
Independent mathematical review pending. This is not a proof or refutation of JC2.
Read base: d29c49d5e3f111e47b4b7a4b1206a396dafbc344.
Consumer: W16_SCOPE_ASSEMBLY; target U3.
Existing owner: W16_GLOBAL/algebra/global-obstruction-descent.

## 0. What the test addresses

The preceding plane theorem gives S=B+B*a+B*b and identifies its conductor
with the hypersurface Jacobian ideal. The missing step is not algebra/module
generation but elimination of a nonunit conductor on a PLANE source.

Here the known three-dimensional polynomial Keller counterexample has the
stronger identity S=B+B*a, with a ONE first target derivative of a primitive
source coordinate. The whole source is finite over B, with an explicit monic
quadratic generator; the conductor is radical and equals the full hypersurface
Jacobian ideal, indeed two of its partial derivatives suffice. Yet B is not
normal and the original map is not invertible.

This does not invalidate the preceding plane normalization theorems. It rejects
only the proposed dimension-free inference from these algebraic properties to
invertibility. Dimension three is an essential, openly retained difference.
No additional plane-source exclusion, W16 closure or graph promotion is claimed.
The underlying map is published work, not a newly discovered counterexample.
The additional reconstruction certificates below were derived in this pass;
no claim about their literature priority is made.

Globality accounting:
- kind: theorem
- claim: A complete polynomial A3 Keller map satisfies one-first-jet linear module generation, a monic quadratic normalization certificate, and radical conductor equal to its hypersurface Jacobian ideal, without invertibility.
- quantifiers: Exact whole polynomial rings and identities, with no deleted source points, finite-jet replacement, or coefficient cutoff.
- gain: Test the strengthened module/conductor closing inference at a full polynomial Keller source, not only at a local node or a variable-Jacobian plane control.
- failure: Any incorrect reconstruction, field identification, conductor localization, or suppressed dimension change defeats the stated no-go. No plane theorem is retired by this control.

## 1. Fixed published map and source fields

Work in S=C[x,y,z]. Define the already published map [T]

    U=(1+xy)^3*z+y^2*(1+xy)*(4+3xy),
    V=y+3x*(1+xy)^2*z+3xy^2*(4+3xy),
    W=2x-3x^2*y-x^3*z.                                      (1)

Its complete source Jacobian is -2. Thus the outputs are algebraically
independent, R=C[U,V,W] is a polynomial subring, and the inverse Jacobian
matrix defines polynomial target derivations D_U,D_V,D_W on all of S.
Put K=Frac(R), L=Frac(S), B=R[x], and a=D_U(x).
This B is the primitive-projection ring, not the Keller-lift ring in docs/target.md.

Retain the preceding primitive-relation notation

    D=27U^2W^2-18UVW+16U+V^3W-V^2,
    H(T)=D*T^3+(4-3VW)*T-2W,
    Delta=H_T(x).                                           (2)

The relation H(x)=0 and the field argument are recalled, not assumed from
numerical agreement. For v=y+1/x in L,

    f(v)=W*v^3-2v^2+Vv-2U=0, f'(v)=2/x,
    x=2/f'(v), y=v-1/x, z=(2x-3x^2y-W)/x^3.                 (3)

The polynomial f is primitive and irreducible over K: its equation is linear
in U with nonzero constant coefficient, so the polynomial quotient is a domain;
Gauss's lemma applies. The rational inverse formulas in (3), substituted back
modulo f, reconstruct the same source. Thus [L:K]=3. If x belonged to K,
f'(v)=2/x would give the degree-three element v a quadratic relation over K.
Therefore x is primitive, K(x)=L, by the tower law. H is its degree-three
primitive irreducible relation. Its coefficient content is one because W and
4-3VW are coprime. Consequently B=C[T,U,V,W]/(H).

Section 2 proves finiteness on the ENTIRE source; no localization in (3) is
used as a substitute for that proof.

## 2. An explicit monic quadratic over B, with no variable denominator

Every coefficient introduced next lies in B. Define

    r0=(D*x^2+4-3VW)/2,
    r1=(D*x-3V*r0)/2,
    c=3r0*(1+Vx)-4,
    m=3*(r1+r0*V),
    ell=3r1+V*(3r0+1)-9r0*U*x.                             (4)

On the unchanged source, exact polynomial substitution gives

    r0=2-3xy-x^2z, r1=-3y-xz,
    c=2+x*m, c*y+ell=0,
    x*y^2=(Vx-1)*y+V-3Ux.                                 (5)

Use c=2+x*m and c*y=-ell, without dividing by x or c:

    2y^2=c*y^2-x*m*y^2
         =[-ell-m*(Vx-1)]*y-m*(V-3Ux).

Set

    q=(-ell-m*(Vx-1))/2, p=-m*(V-3Ux)/2.

Then the whole source satisfies the MONIC relation

    y^2=q*y+p.                                             (6)

Moreover the original U equation and r1=-3y-xz give

    z=U+3r1*y+(3r1*x+5)*y^2+(r1*x^2+2x)*y^3.

Reducing by (6) yields

    z=z0+z1*y,
    z0=U+(3r1*x+5)*p+(r1*x^2+2x)*q*p,
    z1=3r1+(3r1*x+5)*q+(r1*x^2+2x)*(q^2+p).                (7)

Thus

    S=B[y]=B+B*y.                                          (8)

This proves finite module generation and integrality globally, not merely
finite fibres or a fraction-field equality. All denominators in (4)-(7) are
nonzero constants. Since Frac(B)=L and S is normal, S is the normalization
of B. Its finite normalization morphism is unramified because Omega(S/R)=0
and Omega(S/B) is a quotient. None of these claims says S is finite over R.

## 3. Replace y by ONE actual first target derivative

Compute the cofactor of the complete Jacobian in (1):

    a=D_U(x)
      =x^3*(3x^3*y*z+9x^2*y^2+3x^2*z+3xy-4)
      =j1*y+j0,
    j1=-3x^4*r0, j0=-x^3*(3r0-2).                          (9)

The coefficient j1 is not a unit. It must NOT be inverted silently.
Instead define genuine B-polynomials

    beta=-m^4*(1+Vx)/64,
    theta=(c^4-4c^3-8c^2+64c-112)/64.

Equations (4)-(5) give the exact identity

    beta*j1=(c-2)^4*(c+4)/64=1+c*theta.                    (10)

Multiply (9) by beta and use c*y=-ell. The variable denominator disappears
by a polynomial Bezout calculation, not by local cancellation:

    y=beta*a+theta*ell-beta*j0.                             (11)

Insert (11) into (7), and use (8). We have proved on the entire source

    S=B+B*a = R[x]+R[x]*D_U(x).                            (12)

This is a MODULE equality with one first derivative, not only algebra
adjoining and not a statement holding away from a divisor. It is stronger
than the raw generator bound in the current plane normalization interface,
but occurs here in dimension three.

## 4. The complete conductor is also the hypersurface Jacobian ideal

Let cnd=(B:S). We prove its equality without identifying normalization over
B with normalization over R.

First, the open subsets D(Delta) and D(D) cover Spec(B). Indeed D=Delta=0
would give 4-3VW=0 and H=-2W=0, an impossibility. On D(Delta), the presentation
H(T)=0 is etale over the regular target, hence B[1/Delta] is normal. The finite
birational normalization is an isomorphism there.

On D(D), B is finite free of rank three over R[1/D], with monic relation H/D.
By (8) its normalization S[1/D] is finite over that same target. It remains
etale because the full source determinant is -2. Its trace pairing is perfect:

    (S[1/D])^vee=S[1/D],
    (B[1/D])^vee=(D/Delta)*B[1/D].

The second identity is the monogenic trace-dual formula. It can be proved by
the coefficient functional on powers 1,x,x^2: Tr(g/(H/D)'(x)) extracts the
x^2 coefficient and gives a perfect anti-triangular pairing. Testing z*S
against the dual of B, using B*S=S, proves

    cnd[1/D]=(Delta/D)*S[1/D]=Delta*S[1/D].

The two opens therefore give the global conductor

    cnd=Delta*S.                                           (13)

Differentiate H(x,U,V,W)=0 with the polynomial target derivations:

    H_U=-Delta*D_U(x),
    H_V=-Delta*D_V(x), H_W=-Delta*D_W(x).

By (12)-(13),

    cnd=(H_T,H_U)*B=(H_T,H_U,H_V,H_W)*B.                   (14)

This is the WHOLE ideal in B, including any finite or higher-codimension
contributions, not only its extension to S.

The conductor is radical. Direct substitution gives Delta=-2E, where

    E=9x^6*y^2*z^2+54x^5*y^3*z+18x^5*y*z^2
      +81x^4*y^4+72x^4*y^2*z+9x^4*z^2
      +54x^3*y^3-6x^3*y*z-63x^2*y^2-15x^2*z+3xy-2.

As a polynomial in z its leading coefficient is 9x^4*(xy+1)^2 and its
coefficient content is one: x is excluded by E(0,y,z)=-2; xy+1 is excluded
by the nonzero restriction 9x^2*z-41. Its z-discriminant is

    27x^4*(8xy+11),

not a square in C(x,y). Thus E is irreducible over C and (13) is radical
in S. Its contraction, the same conductor in B, is radical as well.
This property still does not make the conductor a unit.

## 5. Noninvertibility and failed derivative descent remain visible

Two distinct rational source points are

    p1=(1,-4/3,5), p2=(1,2/3,-1).

They have identical target and primitive-coordinate data:

    F(p1)=F(p2)=(-5/27,1/3,1), x(p1)=x(p2)=1,

but

    y(p1)=-4/3, y(p2)=2/3,
    a(p1)=3, a(p2)=-3.                                    (15)

Therefore y and a do not belong to B, S is not B, and F is not injective.
At both points Delta=0. A third source point (-2,7/6,19/8) maps to the same
target but has x=-2 and a=0. Its Delta is -9. This is a source-polynomial
collision, not a numerical near-collision.

In particular (12), finite unramified normalization, (14), a radical principal
conductor, normal factorial polynomial source, constant units, and a complete
constant-Jacobian map can coexist with noninvertibility. Any closing argument
using only these dimension-free properties is invalid. This is not a disproof
of the plane-specific implication, nor of either plane normalization theorem.
The failure is exactly membership of a in B, despite the explicit polynomial
reconstruction of the larger source using a.

## 6. Relevance to the remaining W16 work

The previous packets progressively reduced the normalization generator count.
This test shows that reducing the count again is not, by itself, eliminating
hypothetical plane Keller sources. The missing statement must use genuinely
plane-specific information or another source-wide argument; neither is supplied
here. One must not infer a bound on the original map's field degree from the
number of module generators of S over the birational intermediate ring B.

The proof of S=B+B*a is not copied from a general projection theorem. It is the
explicit all-source certificate (4)-(11), tested independently of the plane
incidence argument. No graph, queue, or prior proof scope is changed. No new
R/B terminal exclusion and no W16 or JC2 closure are claimed.

## 7. Checks and sources

verify.py checks complete source identities, the monic quadratic and Bezout
steps, the polynomial z reconstruction, the primitive field relation and its
reverse map, the conductor open cover, discriminants and irreducibility inputs.
Rational fibre tests additionally compute the original Jacobian inverse directly.
The four processes are local symbolic computation, not AI agents or mathematical
reviewers. The first development run needed expansion before a symbolic product
substitution in the abstract certificate checker; the formula did not change.

[T] Terence Tao, A digestion of the Jacobian conjecture counterexample,
21 July 2026, equation (1) and its determinant/collision verification.
https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/
Read scope: published polynomial map and construction. The map and its
noninvertibility are already known; no attribution of them to this work.

Stacks Project, Section 49.9 (0BTC), trace/different context; the needed
monogenic trace pairing and conductor argument are reconstructed in section 4.
https://stacks.math.columbia.edu/tag/0BTC

Existing source packet: primitive-projection-divisor-20260927/result.md,
blob 2d8fe9d7e73ab37fb6decc963c2693407f11cdec. Its primitive relation and
field reconstruction are rechecked here. The plane three-generator baseline is
linear-first-jet-module-20260928/result.md, blob
77402ede7e2db9ae4206a00387dee18173b3dddb. No BGV or PDF theorem is imported.
