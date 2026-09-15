# R8-6 continuation: the actual Keller extension has an alternating section

**Status.** AUTHOR PROOF, independent review pending. Work over `C` at the reviewed H5 scope and assume the COMPLETE marked pair `(F,G)` is a Keller pair with `J(F,G)=kappa!=0` in family A or B. Family A means `n=4m-1`, `m>=2`; family B means `2n=5m-1`, odd `m>=3`. Consume the actual terminal contact supplied by reviewed H9, the contact-cover theorem of `r8-h10-contact-monodromy-gpt-6-astra-pro-20260916.md`, and the actual-pair valuation theorem V4 in `r8-h9-contact-degree-budget-gpt-6-astra-pro-20260916.md`. No whole contact factorization is assumed.

The terminal H10 claim (nonexistence of `(F,G)`) remains OPEN. The result below is a necessary condition on any surviving candidate.

## Working packet

TERMINAL CLAIM: exclude the full same-coefficient A/B system (18).
ESTABLISHED: the terminal contact is an initial form of the SAME complete pair; in A its contact data are `(E,W,p,D)=(4,3,1,1)`, in B `(5,3,1,1)`; the angular residue map has degree `N=4m` or `N=5m` and geometric monodromy `A_N`.
FIRST GAP AFTER THIS NOTE: turn the large alternating section into a contradiction with a global degree/ramification bound for the marked Keller extension.
FALSIFIER: a residue field smaller than the contact angular field, a nonnormal residue extension in the Galois closure, or a misuse of an auxiliary contact inverse in place of the actual Keller field.
FORBIDDEN: auxiliary contact degree = Keller degree; `mu` divides a degree gcd; nonsolvable contact monodromy alone implies no Keller pair.
CHECK: `check_r8_h10_keller_galois_section.py`; exact contact calibrations and all-index arithmetic only, no Groebner basis.

## 1. The actual residue extension

Put

    K = C(F,G),          L = C(x,y),          mu=[L:K].

At the actual terminal contact let `v` be the divisorial valuation of `L` selected by the complete H9 Newton chain, normalized as in V4. Since `D=1`, its restriction `v0=v|K` is the primitive target monomial valuation

    v0(F)=-m,            v0(G)=-n.

The residue fields are

    kappa(v0)=C(s),      kappa(v)=C(X),                    (1)

where

    s = phi(X)=X P(X)^n/Q(X)^m.                            (2)

This is an assertion about the ACTUAL pair, not about adjoining formal contact coordinates. V4 proves it from the complete initial form: the residue of `G^m/F^n` is the reduced angular quotient (or its reciprocal), and the residue degree equals the rational-map degree.

For A and B respectively,

    N=[C(X):C(s)] = 4m,   5m.                              (3)

The contact note proves that the normal closure of (1) over `C(s)` has group `A_N`. Its proof retains every contact coefficient stratum: in A the contact is unique after scaling; in B all three roots of the exact cubic are retained. Both primary A roots are external H5 data and are also retained.

The elementary fundamental inequality already gives

    mu >= N.                                                (4)

We now retain the *group*, not only the degree.

## 2. Alternating section theorem

Let `M/K` be the Galois closure of the ACTUAL Keller extension `L/K`, and put

    Gamma = Gal(M/K).

Choose a valuation `w` of `M` extending the actual contact valuation `v`. Let `D_w` and `I_w` be its decomposition and inertia groups.

**Theorem 1 (alternating section).** There is a canonical surjection from a subquotient of `Gamma` onto `A_N`; explicitly

    D_w/I_w = Gal(kappa(w)/C(s))  --->>  A_N.              (5)

Consequently

    |Gamma| is divisible by |A_N|=N!/2,                   (6)
    [M:K] >= N!/2,                                        (7)

and the Galois closure of the Keller extension is nonsolvable.

**Proof.** Finite Galois valuation theory gives that `kappa(w)/kappa(v0)` is finite Galois and

    D_w/I_w ~= Gal(kappa(w)/kappa(v0)).                    (8)

The inclusion `L subset M` and the choice `w|L=v` embed `kappa(v)=C(X)` into `kappa(w)`. Because the extension in (8) is normal, `kappa(w)` contains the normal closure of `C(X)/C(s)`. The latter has Galois group `A_N` by the contact theorem. Restriction from the Galois extension `kappa(w)/C(s)` to that normal subextension is surjective. This is (5).

A quotient order divides the order of `D_w`, which divides `|Gamma|`; Lagrange gives (6), hence (7). Since `A_N` is nonabelian simple for `N>=5` and is a quotient of a subgroup of `Gamma`, `Gamma` cannot be solvable. Here `N>=8` in A and `N>=15` in B. QED.

Nothing in the proof identifies `M` with the auxiliary contact splitting field. The contact group enters only through the residue extension of the actual valuation (1).

## 3. The minimal-degree boundary

**Corollary 2.** If a surviving marked Keller pair has the smallest geometric degree allowed by (4), namely `mu=N`, then the Galois group of its normal closure is

    Gamma = A_N  or  S_N.                                 (9)

**Proof.** The natural action of `Gamma` on the `N` embeddings of `L/K` is faithful and transitive, hence `Gamma` is a subgroup of `S_N`. Theorem 1 gives

    |Gamma| >= N!/2.

Therefore `[S_N:Gamma]<=2`. The only index-one subgroup is `S_N`; the unique index-two subgroup is `A_N`. QED.

Thus the lowest possible geometric-degree survivor is already maximally non-solvable. This is a boundary theorem, not a contradiction: `A_N` and `S_N` are legitimate transitive groups.

## 4. Exact family consequences

For A:

    N=4m,  mu>=4m,  [M:K] >= (4m)!/2.                    (10)

For B:

    N=5m,  mu>=5m,  [M:K] >= (5m)!/2.                    (11)

At the requested calibrations this reads

    (m,n)=(2,7): N=8,  [M:K]>=20160;
    (m,n)=(3,7): N=15, [M:K]>=15!/2=653837184000.         (12)

These are lower bounds for the GALOIS CLOSURE degree. They do not replace the much smaller geometric degree `mu`.

A radical, cyclic, metabelian, or any solvable construction of the full inverse field is therefore impossible on a genuine A/B survivor. This strengthens the rational/cyclic/algebraic-one-base exclusions without assuming any whole contact representation.

## 5. Boundary and next consumer

The theorem does not by itself exclude A or B. A finite separable extension of degree `mu>=N` may have a nonsolvable Galois closure with an `A_N` section. The next useful target is therefore global and quantitative: prove from the complete marked polygon, the opposite endpoint, or generic-fibre geometry either

    mu < N,

or, more realistically, a ramification/decomposition theorem incompatible with an `A_N` residue section. The selected-defect transport on the R8-5 branch gives a second exact datum on the SAME contact valuation and is the natural next input.

No claim is made that `mu` divides `gcd(deg F,deg G)`, and no finite calibration is promoted to all `m`.
