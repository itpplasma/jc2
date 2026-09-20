# Independent Luna review: finite E transport and boundary flat core

20 September 2026. **PASS WITH SCOPE.** This review covers packets 01 and 02
of the E continuation lane. It is a reconstruction of the finite bounded-step,
projection-monodromy and flat-core statements; it is not an E closure or a
JC2 proof.

Frozen repository base: `fe743bdbe865ca93f0efe7206696dda5482b2a51`.
Reviewed packet hashes:

    research/frontier-parallel-20260920/C0/e-residue-transport-20260920/01-finite-order-transport-and-polynomialization.md
      730ac6a21793dd41648639cef49409305c4ed954db7f67406bc6274ac2e0a724
    research/frontier-parallel-20260920/C0/e-residue-transport-20260920/02-boundary-monodromy-and-complete-flat-core.md
      b8143be108c8ec94fbf486d125527fbe60f8c527326f8b80bbc685ec39fdb8f8

The independent exact controls are in
`research/frontier-parallel-20260920/C0/e-residue-transport-20260920/check_finite_transport_and_monodromy.py`
(SHA-256
`fde8ef4507b1084da61acd3954b3ef4fc85c7b765f73272bcbf44d3eec597ba3`).

    PYTHONDONTWRITEBYTECODE=1 python3 research/frontier-parallel-20260920/C0/e-residue-transport-20260920/check_finite_transport_and_monodromy.py
    PASS: independent finite-transport, polynomialization, and flat-core controls

## Packet 01: finite bounded transport

The divisor bookkeeping is correct under the packet's actual-source
hypotheses: all zeros of `dq` lie on the complete removed boundary, so
`div(dq)=Z-E-Sigma` with the stated multiplicities. The bounds for `F` and
`Acal` give differentials with pole order at most `e_b` at a finite omitted
point and no forbidden pole at a q-pole. The value algebra
`V=k[T]/(Delta)` is kept separate from the source field trace and from the
finite normalization.

The local identity

    (D0 f)dq = delta_z(f dq) - d_C(f delta_z q)

has the correct sign. Comparing the complete principal parts gives
`pp_b(a dq)=-delta(alpha_b)pp_b(f dq)`, including the unramified case
`e_b=1`. Curve residue duality says these prescribed principal parts are
realizable exactly when their total residue vanishes. This proves the scalar
criterion `Lambda(f)=0`, the holomorphic torsor of choices, and the residue
update `rho(g)=nabla(rho(f))`. The q-pole valuation check prevents a hidden
condition at infinity.

The finite stopping theorem is also sound. Differentiating the trace
pairings produces the triangular array
`tau((nabla^j T)(nabla^l r))`; the boundary row
`tau((nabla^j T)r)=0` is equivalent to all step conditions up to the stated
length. A plateau in the cyclic span `H_n` makes it connection-stable, so the
perpendicular `K_flat` is stable and the cutoff `d-2` is exact rather than a
search cap.

The polynomialization formula

    F_j=sum_l binom(j,l)s^(j-l)(P)f_l,
    A_j=sum_l binom(j,l)s^(j-l)(P)a_l

is the correct finite Leibniz correction. The ordinary derivatives of `s`
are essential; direct multiplication would leave `s' f_j`. A single `s` can
clear a finite chain, and multiplication by nonzero `s` does not change the
vanishing of the finite trace conditions. The packet correctly makes no
infinite-chain or source-global denominator claim. The checker independently
replays the Pascal identity for a nontrivial two-step chain.

## Packet 02: actual boundary projection and flat core

For a fixed target direction `t=u+lambda v`, polynomial normalization maps
each boundary component finitely to the t-line. The quoted
Pirola--Schlesinger finite-exception projection theorem, under the packet's
explicit irreducible/reduced plane-curve hypotheses, supplies full symmetric
monodromy after a finite deletion of directions. The existing cofinite
irreducible-fibre direction adapter remains an inherited hypothesis; this
review does not reprove it.

The moving-fold calculation is valid:

    d/dlambda (A(w(lambda))+lambda B(w(lambda)))=B(w(lambda))

at a critical root. It separates critical-value functions on a finite
algebraic root-label cover. Thus one simple fold on each nonlinear component
can be made private, while all singular/unramified boundary points remain in
the complete record. A based path to such a fold gives a transposition in one
block and identity in the others. Projection onto each symmetric factor and
conjugation inside the actual based monodromy image then gives the embedded
product `product_i S_(n_i)`. The infinity permutation is retained as the
inverse ordered finite-meridian word; it is not confused with the source
fibre or mapping-class monodromy.

After splitting the value polynomial, a connection-stable subspace has a
constant reduced-row-echelon basis because the split idempotents are
horizontal and the constant field is `C`. The symmetric factors force every
stable flat residue vector to be constant on each component block: a
within-block difference would pair nontrivially with two distinct roots.
The remaining two trace hyperplanes are exactly the affine centroid matrix
`M_D`, yielding

    K_flat = k tensor_C ker_C(M_D).

The centroid calculation uses only polynomial division
`q_i=a_i p_i+R_i` and Newton sums below degree `n_i`; it does not assume equal
centroids or identify value monodromy with source monodromy.

The residue-surjectivity adapter is valid at its stated complete-boundary
scope. If a function in `L(E)` has constant jets at all finite omitted
points, `dh/dq` is regular on the complete curve, hence constant; therefore
the preimage is `span{1,q}`. Serre-dual residue pairing then identifies the
dual of the evaluation cokernel, and dualizing the constant-jet inclusion
gives the two balance equations. This proves onto-ness rather than merely
necessary balances. The source trace and value trace remain distinct.

The literal localized two-component control is correctly treated as a
nonplane control. With `D1,D2` as displayed, the independent derivation on
`y^2=D1D2` verifies `D0 f=Dq a`, while the source trace has opposite
component residues. It demonstrates that full product value monodromy and a
nonzero indefinitely transportable trace do not by themselves contradict
the bounded transport mechanism.

## Scope and first unsupported bridge

The packets establish a finite, exact transport calculus and a complete
value-side flat-core classification under their explicit source,
normalization, projection and literature inputs. The first unsupported
implication is still source-global: a hypothetical polynomial Keller plane
has not been shown to supply the required bounded step for a nonzero
obstructed class, nor to force the actual image `rho(Fcal)` into a subspace
with no flat/nonflat survivor. The localized two-component control confirms
that curve-level monodromy, residue balances and arbitrary finite chains are
insufficient.

No status is promoted for `R30_E_GENERIC_KELLER_COMPATIBILITY` or the terminal
E chain. The three monodromies (value, source-fibre and mapping-class) and the
two traces (source and value) must remain separate in later applications.
