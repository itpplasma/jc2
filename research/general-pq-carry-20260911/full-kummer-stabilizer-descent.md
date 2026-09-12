# Full-element Kummer stabilizer descent

12 September 2026. AUTHOR PROOF / EXACT CONDITIONAL REPAIR; independent review
pending. Original unrestricted JC2 remains OPEN.

This removes the unnecessary finite-polynomial restriction from the
common-power descent consumer. It applies directly to a complete rational or
Laurent Kummer element, but it does not construct that element from the formal
Magnus tail.

## 1. Stabilizer theorem

Let `N=2c`, let `Y` be transcendental over `C`, and put `A=Y^N`. For any
`T(Y) in C(Y)`, define

    H_T={zeta in mu_N : T(zeta*Y)=T(Y)}.

This is a subgroup of the cyclic group `mu_N`, hence `H_T=mu_g` for a unique
divisor `g|N`. Galois correspondence for `C(Y)/C(A)` gives

    C(A,T)=C(Y)^(H_T)=C(Y^g).                         (1)

The statement uses the exact rational function `T`, not a truncated Laurent
expansion. If `T` is a finite Laurent polynomial with nonzero coefficients and
support `E` (after combining equal residues modulo `N`), then

    g=gcd(N,E).                                        (2)

For a general rational tail, `H_T` must instead be computed by the exact deck
equalities in the definition; a finite list of displayed Laurent coefficients
does not determine it.

## 2. Plane descent consumer

Suppose `A` and the complete retained element `T` both lie in an original
plane fraction field `L_orig=Frac(C[x,y])`. Equation (1) gives `Y^g` in
`C(A,T)`, hence in `L_orig`. Since it satisfies the monic equation

    (Y^g)^(N/g)-A=0,

normality of `C[x,y]` gives `Y^g in C[x,y]`. Any strict degree/composition
consumer can then be applied to this descended root.

For the actual route, the needed premise is therefore exactly

    T(Y)=B+S_- is an identified element of C(Y),
    T(Y) in Frac(C[x,y]),
    and the required stabilizer is nontrivial enough to yield strict descent.

This is stronger and more faithful than assuming a finite polynomial `P_c(Y)`
is automatically the same object as `B+S_-`.

## 3. Source-equivariant character condition

Let `tau` be a source-root action commuting with the Kummer deck action. The
weakest exact condition for field membership is the vanishing of every
nontrivial Fourier projection

    Pi_j(T)=(1/N) sum_(k=0)^(N-1) zeta^(-j*k) sigma^k(T)=0,
    1<=j<N.                                           (3)

A uniform sufficient formulation is the vanishing of the corresponding
simultaneous source/Kummer eigenspaces after imposing the exact pole budgets at
both endpoints and at every affine discriminant/vertical divisor. One selected
endpoint branch or one source character does not suffice.

The condition is genuinely stronger than source invariance alone. In the
source chart `x=z^2`, `w=z*t`, the action `(z,t)->(-z,-t)` fixes

    T=w+Y^6,

while the separate Kummer deck action `Y->iY` gives

    Pi_0(T)=w,  Pi_2(T)=Y^6 != 0.

The auxiliary and source covers still remain distinct from the Keller-sheet
normalization.

## 4. Smallest two-ended annihilation hypothesis

The exact replacement for the informal phrase "the two endpoints kill the
Kummer characters" is a condition on the projections, not on one displayed
branch of `T`. Let `K` be the source-invariant coefficient field and let `C`
be a geometrically integral proper normal model of the Kummer curve over `K`.
For every `1<=j<N`, require

    Pi_j(T) is regular at every affine divisor of C,
    and regular at every point of both endpoint fibres.       (4)

Equivalently, after the exact rational element has been identified, the
simultaneous source-invariant/Kummer-character pole-budget space

    V_j = { f : sigma(f)=zeta^j f,
            f has no affine pole and no pole at either end }

must be zero. This is the smallest direct hypothesis used by the annihilation
argument. Indeed, properness gives `Pi_j(T) in H^0(C,O_C)=K`, while `sigma`
fixes `K`; for `j!=0`, the equality `sigma(Pi_j(T))=zeta^j Pi_j(T)` then
forces `Pi_j(T)=0`. Source covariance is useful because it makes each
`Pi_j(T)` lie in the source-invariant sector and transports the endpoint test,
but it does not itself imply `V_j=0`.

The endpoint clause must be deck-complete: regularity of the negative tail on
one chosen Kummer branch is not regularity of `Pi_j(T)` at the endpoint fibre.
Likewise, affine discriminant/vertical pole cancellation cannot be omitted.

### Exact hostile regular-on-affine family

For `N>=2`, `1<=m<N`, `d>=1`, and `L>=0`, put

    Y^N=x^(Nd)+1,
    Q_L(v)=sum_(ell=0)^L binom(-m/N,ell)v^ell,
    T=Y^m*x^(NdL)*Q_L(x^(-Nd)).                           (5)

This is a polynomial in `x,Y`, so it has no affine poles. On the selected
infinity branch, with `u=x^(-1)` and
`Y=x^d(1+u^(Nd))^(1/N)`, the exact binomial remainder is

    T=x^(NdL+dm)
      -binom(-m/N,L+1)x^(-d(N-m))
      +O(x^(-d(2N-m))).                                   (6)

The omitted tail is an infinite Laurent series. At `x=0` the same polynomial
function is regular, and the endpoint symbols of the radicand are `1` and
`x^(Nd)`, both `N`th powers. Taking any source chart `x=z^beta` and the
commuting lift that fixes `Y` makes `T` source invariant. Nevertheless
`sigma(T)=zeta^m T`, so `Pi_m(T)=T!=0`. For example, with
`(N,m,d,L)=(4,1,2,3)`,

    T=Y*(x^24-x^16/4+5*x^8/32-15/128),
    T=x^26-(195/2048)x^(-6)+O(x^(-14))

at infinity. Thus endpoint symbols, source covariance, and even affine
regularity do not force character annihilation; what fails is deck-complete
endpoint regularity after subtracting a single selected-sheet polynomial part.

### Exact rational-tail pole control

If affine pole cancellation is dropped, the simpler rational function

    R(Y)=Y/(1-Y^N)^M,       M>=1,                         (7)

has `sigma(R)=zeta R`, is regular at `Y=0`, and has the infinite Laurent
expansion `R=(-1)^M Y^(1-NM)+O(Y^(1-N(M+1)))` at infinity. It still has nontrivial
Fourier projection `Pi_1(R)=R`, with poles at `Y^N=1`. This is a genuine
rational Laurent tail, not a formal truncation, and shows that the affine
part of (4) is logically independent of the two endpoint tests.

## 5. Boundary

The theorem does not prove the exact identity between the formal Magnus tail
and a rational Kummer element, its plane-field membership, or its stabilizer.
The endpoint/finite-regularity controls in
`kummer-endpoint-descent-countercontrol.md` show why those premises cannot be
silently inferred from two proper-power endpoint symbols. Replay:

    check_full_kummer_stabilizer_descent.py
