# Unramified removed components have residue degree one and no point correction

9 September 2026. PROVED HERE; complete author proof, independent review pending. This is a universal refinement for the ORIGINAL plane Keller embedding, not an assumption that all removed components are ramified and not a proof that the boundary vanishes. Historical priority is not certified.

## Theorem UR

Use the actual finite normalization A over R=C[P,Q], X=Spec A, open original source U=A^2, and boundary notation of normalization-boundary-budget.md. If a removed component Z_j has divisorial ramification index e_j=1, then:

1. pi is etale at EVERY point of Z_j, not just its generic point;
2. the polynomial map psi_j:A^1 -> D_j^nu=A^1 has degree f_j=1;
3. at every t, k_j(t)=ell_j(t)=1 and b_j(t)=0.

Thus every unramified removed component contributes exactly ONE to the global budget mu-1. All exceptional positive b_j(t) occur on RAMIFIED removed components. Unramified components still have to be counted; UR does not delete them.

## 1. The trace defect has no hidden isolated support on X

The trace inclusion has finite cokernel

    0 -> A -> A^vee -> Q_F -> 0,

where A and A^vee are finite locally free over the regular plane R. The depth argument in finite-boundary-carrier.md makes Q_F a pure one-dimensional R-module, unless it is zero. In particular it has no nonzero finite-dimensional submodule supported at a closed target point.

Regard it also as a finite A-module. It has no associated closed point: an element annihilated by a maximal ideal of A would generate a nonzero copy of its residue field C and hence a forbidden point-supported R-submodule. Since its support has dimension at most one under the finite map, all its associated primes are therefore height-one primes of A. Its support is the union of their closures. The tame codifferent computation shows that at such a prime q the cokernel is nonzero precisely when e_q>1. At points of the original source the map is etale. Consequently

    Supp_A(Q_F)=union_(j:e_j>1) Z_j.                      (UR1)

This is more precise than saying that its R-support is the target branch locus: several different points above a branch value must not be conflated.

The boundary-separation theorem at aefe0036 makes the Z_j pairwise disjoint. An unramified component Z_i consequently misses the ENTIRE support (UR1), including all special points of the ramified components.

## 2. Local trace perfection implies actual etaleness

Fix z in such an unramified Z_i and v=pi(z). Since (Q_F)_z=0, the trace map is perfect on the z-component of the finite algebra after completion at v. Here are the local steps.

The finite flat algebra A tensor_R Rhat_v splits into a product of finite local algebras, one for each point above v. Its idempotent summands are finite free over Rhat_v. The trace pairing is block diagonal for this product, since products of elements from different summands are zero. The summand associated to z has zero trace cokernel: localization at z kills Q_F, and every element inverted there is a unit in this completed local summand.

The finite-locally-free discriminant criterion (Stacks 0BJF) makes this summand finite etale over Rhat_v. The latter is complete local with algebraically closed residue field C, so its finite local etale summand is Rhat_v itself. Thus its rank and the local fiber length are one. Etaleness descends from faithful flat completion (or from vanishing of the finite differential module together with the already established flatness). Therefore pi is etale at z and

    ell_i(t)=1 for z=nu_i(t).                             (UR2)

This argument does not assert that pi is etale at every OTHER point above v. A ramified component may lie over the same target value, but it is a different local summand.

## 3. The tangent-cover degree collapses, not the original field degree

Near z the complex analytic map pi is a local biholomorphism. The germ of Z_i has only one normalization point, by the proved bijectivity of nu_i. Its image is one analytic branch of D_i at v. Normalizing these curve germs therefore gives a local isomorphism. In the diagram

    A^1 --psi_i--> D_i^nu=A^1 -> D_i,

this says k_i(t)=1 at EVERY t. Equivalently the derivative of the nonconstant polynomial psi_i has no complex zero. In characteristic zero it is a nonzero constant, so deg psi_i=f_i=1. Together with e_i=1 and (UR2), this gives b_i(t)=ell_i(t)-e_i k_i(t)=0 everywhere. QED.

One could also read k_i(t)=1 immediately from ell_i(t)>=e_i k_i(t), since ell_i(t)=e_i=1. The curve-normalization argument explains the geometric reason and keeps the residue-cover map separate from the full degree mu.

## 4. Refined fixed budget and the exact remaining obstruction

Write J_ram={j:e_j>1} and u=# {j:e_j=1}. Then the same original map satisfies

    mu-1=u+sum_(j in J_ram) e_j f_j
            +sum_(j in J_ram,t) b_j(t).                  (UR3)

Nothing here proves u=0 or J_ram empty. In particular, moving to a block quotient of a monodromy action does not automatically give a finite map from A^2 to its image: removed unramified components may still obstruct whole-fiber saturation. Their residue degrees and point corrections are now removed from that obstruction, but the components themselves are not.

The plane input is automatic finite flatness of the normal surface, purity of the trace cokernel, the separation of ALL boundary curves, and their A^1 normalization maps. None is silently assumed for arbitrary auxiliary surfaces. On the original three-variable control the removed component is ramified (e=2), so UR has no unramified component to which to apply; it is VACUOUS there, not a contradiction to that counterexample. The required general surface/curve hypotheses are not available in arbitrary dimension. This refinement does not remove the connection pole on the ramified component of that control.

Imported inputs are the proved normalization/carrier/boundary arguments in this repository, the finite locally free discriminant criterion, and elementary polynomial differentiation over C. No computation is needed for the universal assertion. No independent reviewer, formalization, or historical novelty audit is claimed.
