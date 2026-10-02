# Weyl worker B: no finite adjoint quotient and exact cutoff failures

Status: exact universal no-go for finite adjoint quotients; no vanishing
of the full operator quotient inferred. Fresh independent review required.

Frozen HEAD `a85f42fba21617d29fa86724766b9cb65f26665a`; full tracked HEAD
patch SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
All results concern the actual arbitrary Keller source unless a control
is explicitly marked as a localization. No source-degree bound is used.

## 1. The literal carrier and its four adjoint actions

Put `S=C[x,y]`, `R=C[P,Q]`, `J(P,Q)=kappa!=0`, and let D_P,D_Q be the
commuting polynomial inverse-Jacobian frame. Let `D=D(S)` and
`B=R<D_P,D_Q>`, the embedded target Weyl algebra. PBW in this frame gives

`D=direct_sum_(i,j>=0) S D_P^i D_Q^j`,
`B=direct_sum_(i,j>=0) R D_P^i D_Q^j`.

Thus the additive operator quotient `C=D/B` is a B-bimodule, identified
as a vector space with `M[u,v]`, where `M=S/R` and u,v mark frame orders.
If C is nonzero, it does NOT inherit a left or right D-module structure:
the proper unital subalgebra B is not a left or right ideal of D. For
example, left multiplication of its element 1 by any source coefficient
s outside B produces s outside B. Quotienting by a proper unital
subalgebra does not produce a module over the containing algebra.

On this literal B-bimodule the exact adjoint actions are

`ad P=-partial_u`, `ad Q=-partial_v`,
`ad D_P=D_P on M`, `ad D_Q=D_Q on M`.

All four commute as adjoint operators; the scalar Weyl commutators have
zero adjoint action. These actions are well-defined because R is preserved
by the inverse-Jacobian derivations. No trace or finite coefficient lattice
is needed for their construction.

## 2. No nonzero finite-dimensional adjoint-stable quotient exists

**Theorem.** Every finite-dimensional quotient of C whose kernel is
stable under the four adjoint actions is zero. In fact stability under
ad P alone is sufficient.

Proof. On M[u,v], `ad P=-partial_u` is locally nilpotent: every element
has finitely many u powers. It is also surjective: the preimage of
`sum m_ij u^i v^j` is `-sum m_ij u^(i+1)v^j/(i+1)`.

For any quotient V with ad-P-stable kernel, the induced operator remains
surjective and locally nilpotent. If V is finite-dimensional, choose a
basis and take the maximum of the nilpotence exponents for those finitely
many basis vectors; the operator is nilpotent. Surjectivity makes it
invertible. A nilpotent invertible operator on a finite-dimensional space
forces V=0. QED.

The same proof applies to D itself as an adjoint B-module, using S in place
of M. There is no nonzero finite-dimensional adjoint quotient of the full
operator algebra either. This is an unbounded-order obstruction, not an
assumed failure of local finiteness of a source Euler field.

It prevents the proposed extraction BEFORE any finite-dimensional trace
argument. A finite-dimensional quotient obtained by changing the action,
discarding generators, or restricting to a proper submodule is a different
carrier and does not contradict this theorem.

## 3. Operator-order cutoffs: a subspace is not a truncation quotient

The bounded frame-order subspace

`F_N C=M tensor span{u^i v^j : i+j<=N}`

is stable under all four adjoint actions: ad P,Q lower frame order, while
ad D_P,D_Q preserve it. But it is generally infinite-dimensional over C,
and is a submodule, not a quotient extracted from all of C.

The proposed finite-order truncation instead kills the tail

`H_N=M tensor span{u^i v^j : i+j>=N+1}`.

If M!=0, choose m!=0. Then `m u^(N+1)` is in H_N, while its ad P image
`-(N+1)m u^N` is not. Hence H_N is not adjoint-stable and the truncation
does not inherit even one of the required four actions. This argument
holds for every N>=0 and every actual nonzero operator quotient; it does
not require exhibiting a hypothetical noninverse Keller pair.

Left/right Weyl actions add an immediate separate obstruction: no
nonzero finite-dimensional unital B-module exists, since taking traces
in `[D_P,P]=1` would give `0=dim V`. An adjoint quotient is different:
its four operators commute, and its no-go is instead proved in §2.

## 4. Coefficient jets fail on EVERY actual source

At any source point a, the maximal-ideal jet quotient
`S/m_a^(N+1)` cannot carry the induced D_P action. Nonzero Jacobian gives
`ord_a(P-P(a))=1`, and

`D_P((P-P(a))^(N+1))=(N+1)(P-P(a))^N`.

The input lies in the jet ideal and the output does not. Thus the kernel
is not invariant. This works for every point, every N>=0, and every
arbitrary source degree. In particular passing to a finite reduced Keller
fiber also fails: `D_P(P-P(a))=1`.

This is a carrier failure, not a defect repaired by increasing the jet
order. The commuting dilation fields can preserve some ideals at their
zeros, but the common translation frame used by the Weyl algebra cannot.

## 5. Literal ordinary source degree is not preserved by the frame

The actual automorphism control, for arbitrary m>2, is

`P=x`, `Q=y+x^m`, `J=1`,
`D_P=partial_x-m x^(m-1)partial_y`, `D_Q=partial_y`.

For every positive N,

`D_P(y^N)=-mN x^(m-1)y^(N-1)`

has ordinary source degree `N+m-2>N`. Therefore EVERY fixed positive
ordinary polynomial-degree cutoff fails to be invariant, even for an
actual valid polynomial inverse pair. Here M=C=0: the control falsifies
the cutoff/stability producer, not the conclusion C=0.

The identity pair is an independent finite-jet control:
`partial_x(x^(N+1))=(N+1)x^N` violates the tail ideal. Increasing degree
and taking jet quotients fail in opposite directions, so they cannot be
interchanged as equivalent truncations.

For a general polynomial frame delta, the literal bound is
`deg(delta f)<=deg f+max(deg coefficients(delta))-1`. Its shift is not
uniformly zero. Frame PBW order and original Bernstein/source degree are
different filtrations; source coefficient closure must be proved on the
chosen carrier rather than inferred from a finite target-key initial ring.
The canonical key-algebra review preserves this distinction and supplies
no invariant whole-source finite cutoff.

## 6. Honest boundary localization control

On `S0=C[P,P^(-1),Q]`, with the identity coordinate frame, let
`D0=S0<D_P,D_Q>` and retain `B=C[P,Q]<D_P,D_Q>`. Then
`C0=(S0/R)[u,v]` is nonzero: the coefficient class P^(-1) is nonzero.
All PBW/adjoint formulas and the no-finite-quotient theorem apply exactly.
The explicit killed-tail witness is `P^(-1)u^(N+1)`.

This is a smooth open localization, not a Keller counterexample on A^2.
It has the nonconstant unit P and the nonzero de Rham class dP/P. Hence
it fails the full polynomial-plane/cohomological source rows. It shows
why no-finite-adjoint-quotient does not mean the infinite quotient is zero.

## 7. Hochschild scope and first unsupported bridge

The PBW four-commutator Weyl–Koszul cochain calculation can legitimately
reduce to DR(M): the polynomial u,v derivative complex contracts onto M,
and commutes with the coefficient derivations. The actual source gives
DR(M)=0 from the exact inclusion of the two polynomial de Rham complexes.
Thus total Hochschild-cohomology vanishing is consistent with this work.

It does not construct a finite quotient, and does not itself prove C=0.
Likewise centralizer or Lie-normalizer rigidity does not supply a finite
carrier. The first failed bridge in the proposed finite route is calling
C a D(S)-module, or asserting that a degree/order tail is invariant under
all actions. If these are corrected, §2 proves that the desired nonzero
finite-dimensional adjoint quotient cannot be extracted at all.

Return: preserve the infinite operator quotient and its exact growth
structure. Any vanishing theorem must use an additional actual-source
constraint that distinguishes it from nonzero acyclic operator carriers;
a finite-quotient trace contradiction is unavailable on this carrier.
