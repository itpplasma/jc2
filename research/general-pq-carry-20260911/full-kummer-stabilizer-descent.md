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

## 4. Boundary

The theorem does not prove the exact identity between the formal Magnus tail
and a rational Kummer element, its plane-field membership, or its stabilizer.
The endpoint/finite-regularity controls in
`kummer-endpoint-descent-countercontrol.md` show why those premises cannot be
silently inferred from two proper-power endpoint symbols. Replay:

    check_full_kummer_stabilizer_descent.py
