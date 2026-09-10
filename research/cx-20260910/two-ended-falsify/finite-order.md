# A finite coefficient order and the missing determinant contribution

10 September 2026. AUTHOR PROOF, independent review pending. Inputs were
refreshed through main cbd911a. Original unrestricted JC2 remains OPEN.
This note is for the controller continuing the full scalar-tail/descent
investigation. It does not reopen the retired resultant integer squeeze.

The conductor suggestion becomes precise after rescaling and taking the
source-root invariants. It gives an exact decomposition of the determinant
exponent, but includes an additional nonnegative term. An exact full-tail
control shows that this additional term can dominate the conductor.

## 1. The finite order

Retain the scalar-tail notation and hypotheses, including all permitted
Magnus constants and the signed-strip qualifications. Write

    L=beta-alpha, sigma=s/eta=z^L, x=z^beta, X=sigma^beta=x^L,
    n=beta*p, m=beta*q,
    U_j=sigma^j u_j=h_j(x), h_j in C[x], deg h_j<=j.

The exact-field input is C(s,u_2,...,u_n)=C(z). This is the coefficient
field, not the extension C(x,y)/C(P,Q) of the original Keller pair.

For a formal coefficient variable q, put

    H_(i,l)(U)=[q^(m-i+l)](1+sum_(j=2)^n U_j q^j)^((m-i)/n),

with a negative coefficient index interpreted as zero. Since only i divisible
by beta is allowed, the full scaled equations descend to the following
polynomials over C[X]:

    G_l(X,U)=sum_(i=beta*h) nu_i X^h H_(i,l)(U)
              -delta_(l,n-1) eta X^(p+q),  1<=l<=n-1.       (1)

Indeed multiply T_l-delta_(l,n-1)eta*sigma by sigma^(m+l).
Each Magnus term acquires sigma^i=X^(i/beta), and the last right side
acquires sigma^(m+n)=X^(p+q). No parameter is discarded.

Define the image ring

    R=C[X],    O=C[x^L,h_2(x),...,h_n(x)] subset B=C[x].     (2)

Then O is finite free of rank L over R, its fraction field is C(x), and
its full normalization is B. To check the field assertion, let F=C(X,h_j).
It is a subfield of C(x), which has degree L over C(X). Its compositum
with C(sigma) is C(sigma,U_j)=C(z), of degree L over C(sigma).
Base extension cannot increase degree, so [F:C(X)]>=L; hence F=C(x).
Finiteness follows because O is an R-submodule of the finite free module B.
Torsion freeness over the PID R gives freeness. Finally B is integral over
O and integrally closed in their common field, so it is the normalization.

This construction uses polynomiality of the h_j, not the upper degree bound.
It also applies to controls outside the admissible alpha,beta range whenever
these algebraic hypotheses hold.

Let Delta be det(dG_l/dU_j) evaluated on this component. The chain rule gives

    Delta=sigma^W det J,    W=(n-1)(m-1).                    (3)

Here the exponent is the difference between the sums of the row exponents
m+l and the column exponents j. The existing tail determinant identity and
Laurent-unit result therefore give

    Delta=gamma x^N, gamma!=0.                              (4)

The constant gamma absorbs the nonzero rational factor n^(m+n-2).
Equation (3) is a change of the tail equations, not an assertion that the
unscaled Laurent Jacobian is the different of an integral endpoint order.

## 2. The trace-dual identity

Take the trace in C(x)/C(X) and define the fractional R-lattice

    O^vee={f in C(x): Tr(f O) subset R}.

Then the following are finite nonnegative integers:

    d=dim_C(B/O),
    e=length_R(O/(Delta O^vee)).

The inclusion needed to define the second quotient is part of the proof
below. The exact identity is

    N=(L-1)+2d+e.                                          (5)

In particular, if the conductor of O in B is (x^c), then

    c<=N-L+1,    x^(N-L+1) C[x] subset O.                  (6)

These assertions require neither O to be Gorenstein nor the displayed
equations G_l to generate its full prime ideal.

### The determinant maps the trace dual into the order

In O tensor_R O let U and V denote the two sets of coefficient generators.
Polynomial subtraction gives a matrix D with

    G(U)-G(V)=D(U,V)(U-V).

The left side is zero. Multiplying by the adjugate shows that det D
annihilates every U_j-V_j. These differences generate the kernel of
multiplication O tensor_R O -> O. On the diagonal, det D becomes Delta.

For completeness, this implies Delta O^vee subset O as follows. For an
element a of O^vee, contract the first tensor factor against the R-linear
functional b -> Tr(ab). The contraction of det D lies in O. Over a
splitting field, an element annihilating all U_j-V_j is supported on the
diagonal pairs of embeddings. Its contraction is therefore a*Delta.
Faithfulness of field extension proves the claimed inclusion in O.

This is the usual Noether-different mechanism. Definitions and the
trace-dual interpretation are recorded in Stacks, Sections
[49.6](https://stacks.math.columbia.edu/tag/0BVK) and
[49.8](https://stacks.math.columbia.edu/tag/0BW0).
The argument here is independently written for the particular determinant;
no complete-intersection hypothesis is inserted at the endpoint.

### The conductor and the length computation

The normalization has trace dual

    B^vee=(L x^(L-1))^-1 B.

This can be checked on 1,x,...,x^(L-1) using that Tr(x^k) vanishes unless
L divides k. Since B^vee subset O^vee, the preceding inclusion gives

    (Delta/(L x^(L-1))) B subset O.

Thus this element lies in the conductor. It is a nonzero constant times
x^(N-L+1), proving (6), including N>=L-1. The conductor is supported
only at x=0, so the same holds for B/O. This also establishes the required
finite lengths and the monomial form of its conductor.

Choose an R-basis of O and the power basis of B. The determinant of their
inclusion matrix is a nonzero constant times X^d. The trace discriminant
of B has X-adic order L-1; the change of basis squares the inclusion
determinant. Therefore the trace discriminant of O has order

    L-1+2d.

If H is its trace Gram matrix, O^vee has coordinate lattice H^-1 R^L.
Multiplication by Delta has determinant Norm(Delta), of X-adic order N.
The lattice Delta O^vee contained in O consequently has colength
N-(L-1+2d). This is exactly e, proving (5).

For a Gorenstein curve order, the classical conductor identity gives c=2d.
Even then (5) reads N=(L-1)+c+e, not N=(L-1)+c unless e=0.
The familiar Jacobian-generation theorem applies to a finite flat local
complete-intersection presentation of the actual order; see
[Stacks 49.12](https://stacks.math.columbia.edu/tag/0BWB).
The displayed tail equations cannot be assumed to give such a presentation
of the selected component at the endpoint.

## 3. Exact controls for the extra term

The checker computes each determinant by differentiation, determines d and
c by additive-semigroup membership, and obtains e independently from a
trace Gram matrix and the matrix of multiplication by Delta.

| Order O, base R | Selected equations | N | d | c | e |
|---|---|---:|---:|---:|---:|
| C[x], C[X] with X=x | U(U-X^5)=0, U=0 | 5 | 0 | 0 | 5 |
| C[x^3,x^4], X=x^3 | U^3-X^4=0, U=x^4 | 8 | 3 | 6 | 0 |
| Same cusp order | (U^3-X^4)(U^3-2X^4)=0 | 20 | 3 | 6 | 12 |
| C[x^3,x^4,x^5], X=x^3 | U^2-XV=UV-X^3=0 | 8 | 2 | 3 | 2 |
| Full scalar-tail control below | Three scaled tail equations | 25 | 1 | 2 | 21 |

In the third row the additional branch contributes a factor with valuation
12. In the fourth row the displayed equations do not define the whole prime
ideal of the order, which is not Gorenstein. These examples distinguish
normalization defect from the contribution of the surrounding equations.
They are finite-order controls, not plane Keller counterexamples.

The last row uses the repository's exact full-tail Laurent control, with
v as its parameter and nu_8=-3/8. Set

    sigma=v^3, beta=2, x=v^2, X=x^3,
    U2=-2x^2, U3=x^5, U4=x^4, eta=-1/16.

Then O=C[x^2,x^3], and the scaled equations are

    D=U2^2-4U4,
    G1=-3 U3 D/16,
    G2=3D^2/128-3U2 U3^2/16-3X^4/8,
    G3=U3(3U2 D-2U3^2)/32+X^5/16.

Direct differentiation gives Delta=27x^25/1024. The decomposition is

    25=2+2+21.

This control has L=3>beta=2 and deg U3=5>3; it is outside the residual
sector and violates the strip degree bound at infinity. It tests the
different/conductor identification on a genuine full-tail branch, not
existence of an admissible JC2 branch. Its extra contribution cannot be
discarded merely because all scalar-tail equations are satisfied.

## 4. The original marked rows normalize the completed coefficient order

There is a direct use of original descent beyond coefficient characters.
Let f(x)=P(x,0) and g(x)=Q(x,0). Evaluation at the marked w=kappa gives

    Ahat(x,kappa)=X^p f(x), Bhat(x,kappa)=X^q g(x).

The coefficients of Ahat belong to O by definition; those of Bhat are
polynomials in X and U by the same expansion as (1). Hence

    f in X^-p O,    g in X^-q O.                            (7)

At (0,0), the nonzero original Jacobian implies at least one of
f'(0),g'(0) is nonzero. In the completed normalization C[[x]], that
function, after subtracting its constant, is a local parameter. Its
one-variable formal inverse recovers x. Consequently adjoining the two
original constant rows to the completed order gives exactly C[[x]].

This is a normalization statement for the coefficient order only. The
formal inverse used here is a one-variable parameter calculation, not a
polynomial inverse of (P,Q). Equation (7) identifies concrete divisions
by X that the marked descent data make available in the normalization;
it does not make those divisions legitimate inside O.

## 5. First unresolved step and scope

For L=1, O contains C[X]=C[x], so O=B, d=c=0, and (5) reduces to e=N.
Thus any argument intended to exclude every residual sector must address
the extra term even when the component is already normal. Studying only
its intrinsic conductor cannot settle these sectors.

More generally, at X=0 the displayed G equations specialize to the
zero-tail composition system. With g0=gcd(n,m), it contains all
depressed monic D of degree g0 through Abar=D^(n/g0). This is a family
of dimension g0-1. In the residual degrees this exceeds one. The full
scaled scheme is therefore not quasi-finite at this fiber, despite being
finite over the generic field. Removing that fiber's extra components or
passing to the selected finite order changes the equation presentation.
Its determinant contribution is not determined by the Kummer index.

The next mathematical issue is whether the full marked descent jets,
starting with (7), constrain the trace-dual quotient in (5) jointly with
the infinity data. No such constraint sufficient for exclusion is proved
here. The identity is a precise accounting of the missing term, not an
arithmetic contradiction or a new name for a completed proof.

This coefficient order is not the finite normalization of the original
target ring in C(x,y). No assertion about its conductor is transferred
to actual inverse sheets. The smooth finite-free three-variable control
in docs/control-normalization.md is compatible with these statements:
none asserts that smoothness, freeness, or a different calculation forces
degree one or removes the actual boundary.

## 6. Evidence and provenance

SymPy 1.14.0 was installed with uv in this directory's .venv. The existing
scalar-tail checker passed its reported 1374 assertions; its output is
scalar-tail-replay.json. The local check.py replays the calibration,
the entrywise scaled-tail chain rule, and five exact finite-order models;
evidence.json records the outputs and source digest. These are exact
self-checks, not independent review of the general argument.

SymPy's resultant call returned -1728v^5 on the ordered control input,
whereas the defining multiplication norm gives +1728v^5. The local
checker therefore uses the multiplication norm, independently of the
tail determinant. The newly pulled findings.md repeats the negative
sign in its calibration paragraph. This is a nonblocking orientation
issue for that packet's valuation conclusions; its files were not edited.

No external implementation or proof prose was imported. The trace-dual
and different definitions cited above are standard mathematical inputs;
the finite-order reduction, proofs specialized here, and scripts were
written locally. No historical novelty, independent audit, admissible
two-ended branch, residual exclusion, or JC2 solution is claimed.
