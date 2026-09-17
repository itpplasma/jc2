# R12-09 continuation: finite-normalization attachment and canonical obstruction

Date: 2026-09-16
Branch: `worker/r12-09-euler-pencil-20260916`
Evidence: AUTHOR PROOF; standard commutative-algebra inputs stated explicitly; independent review pending. This is an exclusion theorem for normalization classes, not unrestricted JC2.

## 1. The canonical finite normalization is finite FREE over the target

Let

    R=C[P,Q] ~= C[r,s],
    K=Frac(R),
    L=C(x,y),
    A=integral closure of R in L,
    X=Spec A,
    U=Spec C[x,y]=A2.

The extension L/K has degree mu. Since R is excellent, A is finite over R. If a in A, then a is integral over R and therefore also integral over C[x,y]; because C[x,y] is integrally closed in L, a belongs to C[x,y]. Hence

    R subset A subset C[x,y].                                    (1)

The Keller map U->Spec R is quasi-finite. The induced birational map U->X is therefore a quasi-finite birational morphism to the normal scheme X, hence an open immersion by Zariski Main. Thus

    U open X,   X\U=:D.                                          (2)

Normality in dimension two implies Cohen--Macaulay. Localizing R at a maximal ideal and A at a maximal ideal above it, any regular parameter pair of the regular local ring R_m is a system of parameters of A_n and hence an A_n-regular sequence. Therefore A is maximal Cohen--Macaulay as an R-module. Auslander--Buchsbaum gives projective dimension zero. Quillen--Suslin then gives

    A ~= R^mu as an R-module.                                    (3)

So the canonical finite normalization

    pi:X -> A2_target

is finite flat of degree mu. This supplies a canonical finite-free algebra for the monodromy/different data; it does NOT supply stability under the lifted target derivations.

## 2. The boundary freely generates the divisor class group

Let B_1,...,B_r be the codimension-one irreducible components of D. There may also be a codimension-two part, which does not enter Weil divisor localization. The localization exact sequence for the normal affine surface X is

    O(X)^* -> O(U)^* -> direct_sum_j Z[B_j]
       -> Cl(X) -> Cl(U) -> 0.                                   (4)

By (1), every unit of A is a unit in C[x,y], so

    O(X)^*=C^*=O(U)^*.

Also Cl(U)=0. Hence (4) becomes the canonical isomorphism

    Cl(X) ~= direct_sum_(j=1)^r Z[B_j].                           (5)

In particular the boundary classes are linearly independent. There is no hidden principal relation among them.

This explains why merely knowing that U=A2 does not force D empty: a proper affine extension can store exactly the missing divisor classes in Cl(X). Any terminal argument must use the finite map, the ramification/canonical coefficients, or the Keller derivations in addition to the open immersion.

## 3. The canonical class is exactly the effective boundary different

At the generic point of B_j, choose a parameter u on X and a transverse target parameter z so that, after an etale extension of the local rings,

    z = unit * u^(e_j),                                         (6)

where e_j is the transverse ramification index of pi. The target two-form `dP wedge dQ` has pullback order e_j-1 along B_j. On U the Keller identity is

    pi^*(dP wedge dQ)=kappa dx wedge dy,

and `dx wedge dy` has no affine zero or pole. Therefore a canonical divisor of X is

    K_X = sum_j (e_j-1) B_j.                                    (7)

Equivalently, the rank-one reflexive canonical module has class

    [omega_X] = sum_j (e_j-1)[B_j] in Cl(X).                     (8)

The scalar permutation index of note 05 is the pushforward/residue-degree shadow of (7); the full local cyclotomic blocks of note 02 attach to these same boundary primes.

R12-08 proves at its AUTHOR-PROOF scope that a Keller nonautomorphism has at least one missing boundary prime with e_j>=2. At that scope, (5)-(8) therefore give

    K_X != 0 in Cl(X).                                           (9)

This is stronger than the numerical statement that the finite different is positive: it remembers the independent boundary-prime coordinates of the canonical class.

## 4. Consequences: several entire normalization classes are excluded

### Theorem 4.1 (factorial/torsion-canonical exclusion)

If X is factorial, or more generally if the canonical class [omega_X] is torsion in Cl(X), then the Keller map is a polynomial automorphism.

Proof. If D is nonempty for a nonautomorphism, (7) has a positive coefficient by the R12-08 ramification theorem. In the free group (5), a nonzero vector with nonnegative integer coordinates is neither zero nor torsion. Contradiction. Therefore the nonproper boundary is empty; the finite normalization equals the Keller open, so the original map is finite etale. Since A2 has no nontrivial connected finite etale covers, its degree is one, and the polynomial inverse follows. QED.

### Corollary 4.2 (complete-intersection and monogenic exclusion)

A hypothetical Keller nonautomorphism cannot have A a complete-intersection C-algebra with trivial canonical module. In particular A cannot be monogenic over R.

Proof. A normal affine complete intersection has free canonical module (adjunction for a complete intersection in affine space). Thus [omega_X]=0, and Theorem 4.1 applies.

If A=R[z]/(f) with f monic, then X is the affine hypersurface

    f(P,Q,z)=0 in A3,

so its canonical module is free. Hence the monogenic case is impossible for a nonautomorphism. QED.

This is useful because a primitive element of L/K is not enough: a bad Keller map would force the INTEGRAL normalization order to be genuinely nonmonogenic.

### Corollary 4.3

A counterexample requires simultaneously

    r>=1,
    Cl(X) ~= Z^r,
    [omega_X]=(e_1-1,...,e_r-1) != 0.                            (10)

Thus any argument that identifies the canonical normalization as factorial, canonical-torsion, hypersurface, or an absolute complete intersection closes that case immediately.

## 5. Why this still does not close unrestricted JC2

Finite flatness alone does not force Cl(X)=0 or [omega_X] torsion. Viewing an invertible A-module as an R-module only shows that its underlying R-module is free by Quillen--Suslin; the norm line bundle lands in Pic(A2)=0 but does not make the original line bundle torsion. Likewise normality gives Cohen--Macaulayness, not Gorensteinness or complete-intersection structure.

So the tempting inference

    finite free over C[P,Q] => trivial canonical class

is FALSE and is blacklisted here.

The exact remaining character-attachment question is now sharper: can the finite-flat rational surface X, with open U=A2 and free boundary class group (5), realize the nonzero effective canonical vector (10) together with the Chau common-infinity geometry and the two commuting Keller derivations? Scalar Euler characteristic and scalar inertia index do not answer this.

## 6. Interaction with R12-11

R12-11 proves that on a generic coordinate fibre, a finite full-rank lattice stable under the lifted `d/dq` is equivalent to zero finite different. The algebra A in this note is the canonical global finite-free candidate, but the lifted Keller derivations need not preserve A: at a ramified boundary `z=u^e`, the lifted transverse derivation contains `u^(1-e) d/du`. Thus

    A finite-free over R

does NOT provide the missing stable lattice. If either target derivation were proved to preserve A, R12-11 would immediately force the corresponding ramification to vanish.

That is the next extension problem; no stability is assumed here.
