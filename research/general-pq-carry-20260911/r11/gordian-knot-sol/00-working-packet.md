# R11 Sol Gordian-knot working packet

Date: 2026-09-16.
Branch: `worker/r11-gordian-knot-sol-20260916`.
Base main at start: `a193e0c5d630d84994d939c7e5daba4eb4915003`.
Evidence: working packet only. New results on this branch are AUTHOR PROOF until independent review/controller promotion.
Decision: INVENT NEW PATH while keeping H9/H10 as exact fallbacks.

## TERMINAL CLAIM

Prove unrestricted JC2 over C: for every polynomial Keller pair `P,Q` with `J(P,Q)=kappa != 0`, construct polynomial inverse coordinates and all four inverse identities. On the audited assembly path it suffices to close (i) universal H9 positive-contact full-source incidence and (ii) universal H10 all-strata source nonmembership. Preferred target: one deeper theorem killing both.

## ESTABLISHED INPUTS USED

Only the following are treated as established at their recorded scopes: reviewed front end/H6 marked Laurent atlas/translated U1 infrastructure from the active proof graph. R10-03/R10-08 radial H9 routing has an independent PASS but is still pending controller freeze/promotion; when used below it is explicitly a supplied terminal-contact interface. R10-07, R10-04, R10-09, R10-05 and R10-11 are research inputs to reconstruct, not promoted premises.

At a supplied terminal radial positive contact for the SAME actual Keller pair, R10-07 derives integers `D,H>0`, `c=H/D`, `R-H=(m+n)D`, and the original-plane polynomial

    K = D/(H*kappa) * (m*P*Q_x - n*Q*P_x) - y

with `K != 0`, `deg_x K >= 1`, and terminal radial order strictly below that of `y`. The zero branch and `K in C[y]` branch are excluded by author proofs on R10-07. The Euler field is triangular on the terminal radial filtration, but formal correction has no proved polynomial descent.

R10-09 proves, after collapse, an invertible all-m moment transform in which only `I_1,I_2` carry the affine source and the remaining sourced difficulty is essentially `I_1` after the one-root reduction.

R10-05 proves the criterion: a finite full-rank `C(P)[Q]`-lattice stable under `delta=J(P,-)/kappa=d/dQ` implies JC2; equivalently vanishing of the generic-fibre normalization different is equivalent to the four inverse identities.

## NEW SYNTHESIS TO TEST

Define global derivations

    dP = (Q_y*d/dx - Q_x*d/dy)/kappa,
    dQ = (-P_y*d/dx + P_x*d/dy)/kappa,
    V  = m*P*dP + n*Q*dQ.

Then `dP(P)=1,dP(Q)=0,dQ(P)=0,dQ(Q)=1`, and the expected exact Lie algebra is

    [dP,dQ]=0,
    [V,dP]=-m*dP,
    [V,dQ]=-n*dQ.

At terminal contact, writing

    A=(m*P*Q_x-n*Q*P_x)/kappa = c*(y+K),
    B=(m*P*Q_y-n*Q*P_y)/kappa,

one has `V=B*d/dx-A*d/dy` and `(V+c)y=-c*K`.

A second expected exact structure is a global polynomial `S` with `S_x=K` such that

    V = (m+n+c)*x*d/dx - c*y*d/dy
        + c*(S_y*d/dx - S_x*d/dy).

This makes the terminal problem a conformally Hamiltonian Poincare-Dulac/homological-descent problem. I will first prove this exactly, then test whether the polynomial key `K`, the final H10 moment, and the normalization different are three realizations of the same obstruction.

## FIRST GAP

The sharp current H9 gap is not existence of a formal negative-weight eigenfunction: the terminal radial homological operator constructs one. The gap is why that formal correction must terminate/descend to a polynomial, or why its nontermination contradicts the complete source marks.

The sharp H10 gap is not unexplained kernel rank: R10-04 removes the extra-kernel sector. It is maximal-rank source compatibility on the complete marked minor charts, equivalently the final sourced moment/mark condition.

## FALSIFIERS

- R9-02 descended non-Keller positive-contact control: kills support/contact/global-defect-only arguments.
- R10-02 nonclosed projected-image control: kills project-first/eliminate-first arguments.
- Polynomial automorphisms: kill any purported obstruction that is nonzero for genuine Keller automorphisms.
- R10-05 rational-mate controls: kill unsupported integral-closure/stable-lattice inference.
- Formal correction without literal source descent: not a polynomial theorem.
- Existence of a negative formal V-eigenfunction alone is not contradiction.

## FORBIDDEN INFERENCES

No generic-rank => all-strata; no injective map => associated-graded strictness; no local Laurent regularity => plane-polynomial descent; no ordinary de Rham source class; no finite additive C[P]-module universal obstruction; no one-place-at-infinity shortcut; no finite family => universal theorem.

## PRIMARY ROUTE

1. Prove the global Lie/conformal-Hamiltonian normal form exactly.
2. Derive the complete differential system satisfied by `K` using the Lie algebra.
3. Seek a well-founded key-polynomial descent from `K` (x-degree / radial filtration / source semigroup).
4. In parallel, reinterpret the same system on the generic P-fibre and attempt to construct a finite full-rank `C(P)[Q]`-lattice stable under `dQ`.
5. Compare the trace/determinant of that connection with R10-09's final `I_1` moment.

## FALLBACK A

If key descent fails, use the conformally Hamiltonian normal form to classify the terminal polynomial vector field or its invariant curves; attempt to show the H9 terminal infinity singularity is incompatible with two algebraically independent positive-weight eigenpolynomials with unit Jacobian.

## FALLBACK B

If one-shot unification fails, close H9 by full-source key/Poisson incidence, then continue to H10 using the R10-04 minor cover plus R10-09 moment adjoint. Do not stop after H9.

## NEXT EXECUTABLE STEP

Prove and checkpoint the global Lie algebra, polynomial potential `S`, conformally Hamiltonian normal form, and the exact homological operator identity. Then derive consequences for `K` and search for an integer descent measure.