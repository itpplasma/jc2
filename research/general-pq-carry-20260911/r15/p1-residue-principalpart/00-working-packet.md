# R15-P1 original-source residue/principal-part working packet

2026-09-16. Assigned branch: `worker/r15-p1-residue-principalpart-20260916`.
Evidence discipline: AUTHOR-PROOF, NEGATIVE CONTROL, CONDITIONAL and OPEN remain distinct. No independent review or terminal theorem is claimed by this startup checkpoint.

## Terminal claim

For every actual polynomial Keller pair P,Q in C[x,y], J(P,Q)=kappa!=0, in the specified prepared sector, prove C(x,y)=C(P,Q), then construct polynomial A(U,V),B(U,V) and verify all four inverse identities. A statement about a curve with a slice is not by itself a theorem about the polynomial plane.

## Provenance and access

The assigned branch starts at the current C0 integration head `55515c490756ad1c0de3b97f4c98963570351c85`, whose status records reconciled main `2918f53dd669cb0c0dabb99a2375e3bd8958d2f0` and preserves the relevant R14 worker parents. The GitHub branches collection and current R14/R15 refs were fetched through the authorized connector. Shell `git ls-remote` failed with DNS/exit 128; there is no local full checkout or successful shell fetch to claim. Only this assigned branch is writable.

Current R14 pins, independently resolved from refs:

- P1: `47883e8100dfb765a3f5799d71ea57018c9d0a67`.
- P2: `f6176582959f98af00eb45a2a3be2e765b3fa282`.
- C0: `55515c490756ad1c0de3b97f4c98963570351c85`.
- X1: `d0ee708e578ef963c3f1d3625a84df4c7a64df63`.
- HC1: `90d6a6ee02a6c31e7edfdaae216076705be4d583`.
- X2: `a4a52d98d2058675f488e89827dcbbd79e2d388f`.
- R15-X1 observed at `91dbf042c59ce5249a099450fe1a2b29a2fee9d3`; its contents are not consumed by this lane.

Consumed mathematical reads, paths relative to `research/general-pq-carry-20260911/`:

1. `r14/p1-complex-completion/02-fixed-P-native-obstructions.md` and `STATUS.md`, at P1's pin.
2. `r14/p2-native-multichart/02-same-source-punctures.md` and `STATUS.md`, at P2's pin.
3. C0's current reviewed integration in `r14/c0-terminal-contract/STATUS.md`.
4. R12-01 `39e33fe4faa96de370ff17f57253df5a8c3da988`, `r12/01-unified-stable-lattice/02-exact-different-growth.md`, the field setup, Theorem 6 and completed formula (2).
5. R12-11 `20d499d0a1655e2452a81d5213d5244e279df5b6`, `r12/11-place-fibre-cancellation/01-global-correction-and-effective-different.md`, the original chart adapter and differential descent formulae (1)-(18).

Operational repository instructions were read separately. No R9-R13 archive sweep was made. R12-09 and the reviewed R12-05 will be read only when their specific fallbacks are consumed.

## Established interface

Let R=C[x,y], L=Frac(R), K=C(P), S=K tensor_{C[P]}R, q=Q and delta=J(P,-)/kappa. Then delta(S) is contained in S and Omega_{S/K}=S dq. In the original L let N be the integral closure of K[q]. The actual affine generic fibre U=Spec S is an open in C=Spec N, with finite missing set T. After the one specified geometric field extension k/K, the individual-place principal-parts map S_k/N_k -> direct sum_{v in T_k} PP(s_v) is an isomorphism. It is not an aggregate trace or a change of source field.

## First calculation and falsifier

P1's obstruction is the residue of the actual differential omega_P satisfying dH=J(P,H) omega_P. At a finite-q missing place, the assumed Keller identity makes kappa omega_P=dq regular. Therefore no principal-part coefficient of that source differential is nonzero there.

The next calculation tests whether a higher-coefficient functional can annihilate every unrestricted native Jacobian column despite this. The predicted local cokernel is one-dimensional, represented ONLY by the residue: d(s^{-j})=-j s^{-j-1}ds for all j>=1. The original-source principal-parts surjectivity must be used to test columns at one place without losing others over the same target value.

This prediction does not say endpoint-restricted global polynomial subspaces are unrestricted. A contradiction involving those marks needs an additional proved identity on that subspace. We will not insert that identity as a hypothesis and call it a producer.

## Controls and pivots

Retain composed-shear automorphisms, unbounded exact-pole cancellation, distinct same-value punctures, unramified missing punctures, and the rational-mate control P=x+x^2y, Q=xy/P. The latter is NOT a polynomial Keller pair. A failed local higher-jet mechanism will be committed before the finite-P Brieskorn and rational-eigenfunction pivots. Every claimed universal calculation must have an unbounded proof, with finite exact tests used only as calibrations.
