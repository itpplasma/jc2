# Chunk 3: relative de Rham / Hamiltonian cokernel

2026-09-16. Status: OPEN discovery packet.

Current main re-fetched: `4e547206fa4cb54efb3dbe521851959da1bd8575`.

Relevant sibling refresh: `worker/r12-01-unified-stable-lattice-20260916` is now six commits ahead of main. Its new `02-exact-different-growth.md` proves at author-proof field scope that derivative-lattice growth is exactly `r * length Diff`; its `03-integral-stable-order-theorem.md` proves a finite algebra carrying `d/dq` and generically etale is etale. Neither supplies the universal lattice/finite-growth producer.

Repository code search found no files explicitly named/containing `Gauss-Manin` or `relative de Rham`, so the route below is not a textual duplicate on current main. This is not a claim of mathematical novelty outside the repository.

## CHUNK DECISION

**INVENT NEW PATH** from the two-variable Hamiltonian frame itself.

## NEXT EXECUTABLE TARGET

Prove directly, using polynomial de Rham exactness on `A^2`, that the transverse derivation `partial_P` acts bijectively on the Hamiltonian cokernel

    H_Q := C[x,y] / partial_Q(C[x,y]).

Then identify `H_Q tensor_{C[P]} C(P)` with the relative algebraic de Rham `H^1` of the generic P-fibre, and ask whether H6/U1/H9/H10 imply a finite regular-singular lattice for this Gauss-Manin connection. If so, bijectivity may force the relative cohomology to vanish.

## PREDICTED ELEMENTARY THEOREM

Let `D_P,D_Q` be the commuting Keller frame. Since `dP,dQ` are a polynomial basis of one-forms and `H^1_dR(A^2)=H^2_dR(A^2)=0`, the induced map

    D_P : A/D_Q A -> A/D_Q A

should be both injective and surjective.

- Injectivity prediction: if `D_P f=D_Q g`, then `g dP+f dQ` is closed, hence exact, forcing `f=D_Q h`.
- Surjectivity prediction: every `f dP wedge dQ` is exact, so `f=D_P b-D_Q a`, hence `[f]=D_P[b]`.

The symmetric statement with P,Q exchanged should also hold.

## FALSIFIERS

1. A sign error in the differential decomposition.
2. A polynomial automorphism fixture where the quotient action fails the claimed bijection.
3. A non-Keller pair with nonconstant Jacobian: the basis property must be absent, so the theorem must not be accidentally generalized there.
4. A nonzero relative H1 example for a polynomial submersion showing that bijectivity alone does NOT imply vanishing; this will be retained as a route boundary.

## PRIMARY FOLLOW-UP

If the theorem holds, study finite `C[P]` connection lattices inside/quotients of `H_Q`. A finite nonzero regular-singular connection on `A^1_P` cannot be both globally nonsingular and have its connection operator bijective without a polynomial horizontal section; make that statement exact or falsify it. The missing producer would then become a concrete H9/H10 regularity theorem at infinity.

## FORBIDDEN INFERENCES

- bijective connection on a module => module zero, without finiteness/regularity;
- finite-dimensional generic fibre => finite `C[P]` module;
- regular singular after arbitrary rational gauge => same integral/polynomial lattice;
- `P` submersion => generic fibre genus zero;
- relative de Rham vanishing => different vanishing without proving the geometry/normalization bridge.
