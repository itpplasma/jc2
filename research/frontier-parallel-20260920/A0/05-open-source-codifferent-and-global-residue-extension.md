# A0-05 — Explicit open-source adapter, polynomial codifferent, and global residue extension

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. Historical novelty: **NOVELTY-UNRESOLVED**.

A0-04 is frozen at commit `960c4d094956e18c360c61300573358e44c906f0`, blob
`402becf8c1033b6ed7dc973e8c8abe028646f79b`. Main at
`eb411d67e7ce7e0c0bf0b397c77ff9cdd0d77e77` records two scoped Luna reviews
of its local differential-hull calculation, with an explicit request to prove
the quasi-finite/open-localization adapter. Those are recorded reviews, not
reviews executed by this author. The present packet supplies that adapter and
then develops a genuinely global quotient. Pre-write main:
`c5ae7ee234081691982b232fa9fae36a1237cb63`; the intervening comparison only
adds other B0/E-SPECIAL packets. No shared dashboard is edited.

## 1. Quantified setup and results

For EVERY polynomial Keller pair P,Q in B=C[x,y], J(P,Q)=1, put

    A=C[P,Q]=C[U,V], K=Frac(A), L=Frac(B),
    Cbar=integral closure of A in L,
    D_A=A<partial_U,partial_V>.

D_A acts on B by the commuting inverse-Jacobian lifts D_U,D_V of A0-04.
All rings below live in this one L. Write H=D_A Cbar, and define the
codifferent lattice and the height-one saturation INSIDE THE SOURCE by

    Cbar^vee={z in L : Tr(z Cbar) subset A},
    H^[1]={b in B : b/1 in H tensor_A A_(h) for every height-one h in A},
    M^[1]=B/H^[1].                                               (1.1)

These are additive modules. Neither H nor H^[1] is asserted to be a ring,
and M^[1] is not a B-module. The saturation is not being called a reflexive
hull of a finite A-module: no such finiteness is assumed.

**Theorem OS (the actual source adapter).** The canonical morphism
Spec(B)->Spec(Cbar) is an open immersion, and Cbar is finite over A.
For R=A_(h), S=Cbar tensor_A R and T=B tensor_A R, choose an affine linear
ell in x,y with v_i(ell)=-max(0,-v_i(x),-v_i(y)) at every prime of S.
Then a=1/ell lies in S and

    T=S[1/a].                                                   (OS)

A prime of S is missing precisely when a has positive valuation there.
After target-DVR completion the SAME T becomes the product of the integral
DVRs on retained factors and the full fraction fields on missing factors.

**Theorem CD (polynomial dualizing lattice).** There are actual inclusions

    Cbar subset Cbar^vee subset B,                               (CD1)

and multiplication induces an isomorphism

    Cbar^vee tensor_Cbar B -> B.                                 (CD2)

Thus the finite-normalizer dualizing lattice has an explicit original-source
adapter. This does NOT say Tr(B) subset A: the tensor operation allows source
multipliers, whereas the defining trace test for Cbar^vee only allows Cbar.

**Theorem GE (global residue extension).** H^[1] is a D_A-submodule of B,
Tr(H^[1])=A, and

    Cbar^vee subset H^[1],
    (D_A Cbar^vee)^[1]=H^[1].                                   (GE1)

At every target height-one prime,

    (H^[1])_(h)=H_(h).                                          (GE2)

Consequently A0-04's entire normal residue calculation, including every
missing residue degree and its nonzero M1 class, is unchanged in M^[1].
The global M^[1] has neither a nonzero D_A-submodule nor a nonzero D_A-quotient
supported on finitely many closed points. It is therefore the unique such
extension of its IDENTIFIED restriction off finitely many points. This last
uniqueness requires an actual algebraic identification on a common open set;
an anonymous list of local ramification indices is not such an identification.

With the unshifted de Rham complex in degrees 0,1,2,

    H^1_dR(H^[1])=0,
    H^1_dR(M^[1]) ~= H^2_dR(H^[1]),
    H^2_dR(M^[1])=0.                                            (GE3)

The right side in the middle formula is NOT proved zero. It belongs entirely
to the trace-zero summand of H^[1]. A0 remains OPEN.

## 2. Proof of OS: no omitted quasi-finite or normalization step

The nonzero Jacobian makes P,Q algebraically independent. For example a
minimal algebraic relation differentiates to a nontrivial dependence of dP
and dQ in characteristic zero, contrary to dP wedge dQ=dx wedge dy.
Since L and K have the same transcendence degree and L is finitely generated
over K, L/K is finite; characteristic zero makes it separable.

The algebra A->B has its literal presentation

    C[U,V][X,Y]/(P(X,Y)-U,Q(X,Y)-V),

whose determinant of derivatives with respect to X,Y is 1. The Jacobian
criterion for an etale presentation therefore makes this map etale.
It is finitely presented, quasi-finite and separated. In particular, no
source curve is contracted.

The normalization Cbar is finite by the finite-separable-normalization theorem
for a normal Noetherian domain (Stacks 032L). If c belongs to Cbar, its monic
A-equation is also a monic B-equation, and c lies in Frac(B). The normality of
B proves c in B. Thus the relative normalization of Spec(A) in Spec(B) is
EXACTLY Spec(Cbar), not some chosen finite compactification.

Apply Stacks Lemma 37.43.2 (Section 02LQ): a quasi-finite separated morphism
maps by an open immersion into this relative normalization. Its hypotheses
have all just been verified on the literal source. Finiteness of Cbar/A was
proved separately; the lemma is not being used to assert that B is finite.
This gives the canonical actual factorization

    Spec(B) open in Spec(Cbar) -> Spec(A).

Now localize at h. S is finite normal over the DVR R, hence a semilocal
Dedekind domain with fraction field L. Its finitely many DVR valuations are
v_i. Put a_i=max(0,-v_i(x),-v_i(y)). Avoiding finitely many proper C-linear
cancellation subspaces in the coefficients of ell=gamma+alpha*x+beta*y
ensures v_i(ell)=-a_i for every i, including all a_i=0 primes. This uses the
actual valuations, not highest weighted terms.

For a=1/ell, v_i(a)=a_i>=0. Also v_i(ax),v_i(ay)>=0. Intersecting the DVRs
of the normal one-dimensional S gives a,ax,ay in S. Since Cbar subset B,
S subset T. Since 1/a=ell belongs to T, S[1/a] subset T. Conversely
x=(ax)/a,y=(ay)/a belong to S[1/a], so T=R[x,y] subset S[1/a]. This proves
(OS) without any source-degree bound or finite generation of T over R.

This equality also identifies the open set scheme-theoretically as D(a).
A prime q_i is retained if and only if x,y are regular in S_(q_i): in that
case a_i=0 and a is a unit there, so q_i belongs to D(a). A missing prime has
a_i>0. The definition is about ALL source generators; it would be wrong to
apply it to a localization of B with an extra polar inverse generator.

Because S is finite, target completion decomposes S tensor_R Rhat as the
product of all complete local normal DVRs S_i. The existence and normality of
these factors follow also from excellence of the finitely generated complex
algebras at hand. Base change of (OS) gives exactly

    T tensor_R Rhat = product_i S_i[1/a]
       = product_(retained i) S_i times product_(missing i) Frac(S_i).

Indeed a unit changes nothing on a retained factor, whereas positive
valuation makes its inverse invert a uniformizer on a missing factor. This
is the requested original-source/completion adapter. It includes e_i=1
missing primes and residue degrees greater than one, and preserves every
factor. No local cover has replaced the finite map.

## 3. Proof of CD: a genuine codifferent-to-polynomial adapter

The nondegenerate field trace identifies Cbar^vee with Hom_A(Cbar,A): extend
an A-linear map to K and use trace duality in the finite separable field L.
It is a finite A-module. Since products of elements integral over A have
integral trace, Cbar subset Cbar^vee.

Let z belong to Cbar^vee and let D be ANY height-one divisor of the original
source plane. Quasi-finiteness prevents D from being contracted, so its image
is dense in a target curve h=0. The open immersion identifies its DVR B_D
with a retained normalization DVR above A_(h). Etaleness of the source map
makes this retained extension unramified, with separable residue field.
After completing the target DVR its factor is finite etale; its trace pairing
on the integral lattice is perfect. Thus the local codifferent has exponent
zero on that factor. Localizing Hom_A(Cbar,A) and completing (both commute
with this finite-module dual) shows v_D(z)>=0.

This argument applies to EVERY source height-one D. Normality of B gives
B=intersection_D B_D inside L, hence z belongs to B. This proves (CD1).
Notice exactly where the global Keller hypothesis was used: retained DVRs
are etale at every source divisor, not just near one selected target h.

For (CD2), an open immersion is flat, so tensoring Cbar^vee subset L over
Cbar with B remains injective. Under L tensor_Cbar B=L its image is
Cbar^vee*B. By (CD1) this lies in B, and it contains B because 1 belongs to
Cbar^vee. Thus multiplication is an isomorphism onto B.

The standard quasi-finite dualizing-module formula identifies the left side
of (CD2) with omega_(B/A) when Cbar is used as the actual finite open
factorization. Hence (CD2) is also a literal dualizing-module adapter, not a
formal trace-dual analogy. No projective extension or line-bundle
principality is inferred.

## 4. Proof of GE1-GE2 and finite differential scope

H_(h) is stable under the localized target derivations: differentiating a
coefficient of A_(h) preserves that ring. Therefore every derivative of an
element satisfying the conditions in (1.1) again satisfies them, proving that
H^[1] is a D_A-submodule. H subset H^[1] is immediate.

At a fixed h, the definition gives H^[1] subset H_(h) inside B_(h), whence
(H^[1])_(h) subset H_(h). The reverse inclusion follows from H subset H^[1].
This proves (GE2), not merely an inclusion of selected normal classes.

Since Tr(H_(h))=A_(h) by A0-04, Tr(H^[1]) is in every A_(h). Normality of A
makes their intersection A. Conversely A subset H^[1] and normalized trace
is onto A, so Tr(H^[1])=A.

To place Cbar^vee in this saturation, use the completed calculation on each
branch of OS. After finite separable coefficient extension write h=t^e. The
codifferent there is t^(1-e)k'[[t]], while A0-04's differential hull is

    k'[[h]] plus direct_sum_(r=1)^(e-1) k'((h))*t^r.

The codifferent contains no negative integer h-power in its ordinary sector:
the first such term would be t^-e, below the allowed exponent 1-e. Every
nonordinary sector is already in the differential hull. For retained e=1
both lattices are integral. Thus the codifferent is contained in the hull
on every completed factor, and faithful flatness gives membership in H_(h).
Using (CD1) puts the element in B as well, hence in H^[1]. It follows that

    H subset D_A Cbar^vee subset H^[1].

Saturating proves (GE1). This does not claim the unsaturated two differential
hulls are equal; a finite-point difference has not been silently removed.

For precision about module size, we use one checked literature input:
Bavula, arXiv:2112.03177v1, Theorem 6(1), says that the polynomial source
with the inverse-Jacobian Weyl action of a characteristic-zero Jacobian map
is holonomic. Its field is C, its n is 2, its transformed generators are
P,Q, and its transformed derivatives (equation (2)) are exactly D_U,D_V.
Thus B here is that module. H, H^[1] and their quotients are consequently
holonomic, hence finitely generated over D_A; H^[1]/H is supported only at
finitely many closed points since it vanishes at the generic point of every
curve and is a coherent D-module. No finite generation over A follows or is
used. We import no numerical length bound, no cyclic generator in Cbar, and
no invertibility assertion from that paper.

## 5. Point-supported ambiguity is removed on the actual global quotient

Let N be a D_A-submodule of M^[1] supported on finitely many closed points.
For any n in N choose a source polynomial lift b. Its image at every
height-one prime is zero, so b belongs to H_(h) for every h. By definition
b is in H^[1], and n=0. Thus no such nonzero submodule exists.

There are also no nonzero point-supported QUOTIENTS. The original polynomial
coframe dP,dQ and elementary polynomial integration give

    B=D_U B+D_V B.                                               (5.1)

Explicitly, for b in B choose a polynomial 1-form beta with
 d beta=b dx wedge dy=b dP wedge dQ; write beta=p dP+q dQ with p,q in B.
Then b=D_U q-D_V p. Therefore every D_A-quotient N of B has

    N/(partial_U N+partial_V N)=0.                               (5.2)

Here is the relevant elementary point-module lemma. A nonzero module
supported at p has u=U-U(p) and v=V-V(p) locally nilpotent. For a vector m
with u^(N+1)m=0, subtract

    partial_u^N*((-1)^N u^N m/N!).

The remainder has smaller u-nilpotence order. Induction and the relation
u partial_u^j w=-j partial_u^(j-1)w for u w=0 give the unique decomposition
into polynomials in partial_u with coefficients in ker(u). Repeat with v,
which commutes with u,partial_u. The result is

    N_p = C[partial_u,partial_v] tensor_C W_p,
    W_p=ker(u) intersect ker(v).

A nonzero N_p has nonzero W_p. Its quotient by the two derivative images is
W_p, not zero. For a finite set of points, primary decomposition on the
cyclic A-modules and preservation of supports by the derivatives gives the
sum of these descriptions. This contradicts (5.2) for any nonzero
point-supported quotient of B, in particular of M^[1].

This proves both assertions without mistaking an unbounded torsion module
for an infinite differential-length module.

Uniqueness has a precise scope. Suppose two holonomic extensions have no
point-supported submodules or quotients and are IDENTIFIED over an open set
whose complement is finite. Each injects into the sheaf direct image of that
common restriction, since its restriction kernel would be point-supported.
Their intersection has point-supported quotients in both extensions. These
quotients vanish, hence the extensions coincide. This is NOT a claim that
formal generic data automatically supply the needed algebraic identification,
or that arbitrary boundary local systems are trivial.

## 6. Same-complex de Rham comparison: what source exactness really kills

For any D_A-module N use the complex

    N -> N dU plus N dV -> N dU wedge dV

with the usual commuting-derivative differentials. On B this is literally
the polynomial de Rham complex in the polynomial basis dP,dQ, so

    H^0_dR(B)=C, H^1_dR(B)=H^2_dR(B)=0.

The horizontal elements of H^[1] are exactly C, since it is a submodule of
B containing C. The torsion module M^[1] has no nonzero horizontal element:
such an m would define a D_A-map A->M^[1]. Its kernel is a differential
ideal. The only differential ideals in the polynomial ring A in
characteristic zero are 0 and A, by successive differentiation of a
minimal-degree nonzero polynomial. If m is nonzero the map is injective,
contradicting A-torsion of m.

Apply the long exact sequence to 0->H^[1]->B->M^[1]->0. These H^0 facts
and the source H^1,H^2 vanishings give exactly (GE3). In addition normalized
trace splits

    H^[1]=A direct_sum H^[1]_0,
    H^[1]_0=ker(Tr|H^[1]),

as D_A-modules. Thus H^2_dR(H^[1])=H^2_dR(H^[1]_0).

This is a comparison of the SAME source-derived complex, not an appeal to
unrelated local forms. Its conclusion is not the desired annihilation:
normal residue nonvanishing is compatible with H^2_dR(M^[1])=0. Normal and
tangential differentials occupy separate steps of the total complex.

For a fully exact algebraic control take

    N=(C[h,h^-1]/C[h]) tensor_C C[v].

The normal cokernel is C[v], detected by the h^-1 coefficient. The remaining
v-derivative has kernel C and is onto C[v]. Hence

    H^1_dR(N)=C, H^2_dR(N)=0,

although its normal residue sector is nonzero. This is a differential-module
control, not a polynomial Keller map. It rules out using (5.1) or top-degree
source exactness alone to erase A0-04's normal class.

## 7. Controls, exact first gap and Luna obligations

An automorphism has Cbar=A=B, Cbar^vee=B, H^[1]=B and M^[1]=0. No spurious
boundary class is introduced.

For the finite non-Keller map P=x^2,Q=y, the normalization is B but its
codifferent contains 1/(2x). Thus the conclusion Cbar^vee subset B genuinely
uses etaleness at EVERY source divisor. A finite-normalizer trace dual alone
does not give that polynomial inclusion.

For F_m=(x,xy^m+y), the local u=0 adapter OS holds and the local residue
sector is the one from A0-04. The global nonconstant Jacobian prevents
applying (CD1), the full D_A-action on B, or (GE3) as Keller results. The
localized exact-Keller control requires all inverse generators when identifying
its missing primes; the two-coordinate version of OS cannot be applied to it
unchanged. The P-only x+x^2y torsion example still has no supplied Keller
mate and is not the module (1.1).

The universal source/open-completion obligation flagged in main is now
proved explicitly in Section 2, subject to fresh review. The codifferent
source adapter and removal of finite-point ambiguity are additional results.
No all-source annihilation has been proved. In particular, (GE3) leaves the
trace-zero primitive problem

    H^2_dR(H^[1]_0) = ?

and the passage from a selected normal M1 residue to a global de Rham cycle
unresolved. A global cycle, even when present, is not contradicted merely by
source H^2(B)=0: the long exact sequence places it in H^2(H^[1]_0).
A0, C0 and both E parents remain open. No C0/E parent is imported here.

Finite independent Luna tasks:
OS-L1 verify the literal etale presentation and relative-normalization identity;
OS-L2 check the two inclusions T=S[1/a] and every retained/missing completed
factor, including e=1 missing primes;
CD-L1 check all-source-divisor polynomiality of the codifferent and flat
multiplication (CD2), rejecting P=x^2,Q=y;
GE-L1 verify the fractional-sector inclusion and height-one saturation identity;
GE-L2 check the imported Bavula action, without using A-finiteness or a
normalization-contained cyclic generator;
GE-L3 independently prove both point-submodule and point-quotient assertions,
including the nilpotence decomposition;
GE-L4 check all long-exact-sequence indices and the normal/tangential control.

No CAS, repository gate, Lean or fresh independent review was executed.

## 8. Primary sources and integration proposals

Primary HTML read on 20 September 2026:

* Stacks 032L, Lemma 10.161.8, https://stacks.math.columbia.edu/tag/032L :
  finite normalization for normal Noetherian A and finite separable L/K.
* Stacks 02LQ, Lemma 37.43.2,
  https://stacks.math.columbia.edu/tag/02LQ : the canonical open immersion
  into relative normalization for a quasi-finite separated morphism.
* Stacks 0BUK, definition (49.2.0.1) and Lemma 49.2.5,
  https://stacks.math.columbia.edu/tag/0BUK : quasi-finite dualizing module
  through a finite open factorization and flat base change. Section 3 gives
  our explicit embedding rather than inferring it from this formula alone.
* Stacks 0BTC, https://stacks.math.columbia.edu/tag/0BTC : different and
  codifferent language; the only local lattice used is the tame calculation
  already proved in A0-04.
* V. V. Bavula, 'Holonomic modules and 1-generation in the Jacobian
  Conjecture', arXiv:2112.03177v1, 6 December 2021,
  https://arxiv.org/html/2112.03177v1 , equation (2), Theorem 6(1) and its
  proof were read. This upgrades A0-04's abstract-only context to the exact
  holonomicity input needed in Section 4. Other claims are not imported.

The finite-normalization, duality, holonomicity and elementary point-module
facts are classical inputs/arguments. Historical novelty of their present
source-faithful combination is unresolved. Proposed children, initially
AUTHOR-PROOF: A0_CANONICAL_OPEN_COMPLETION_ADAPTER,
A0_POLYNOMIAL_CODIFFERENT_ADAPTER, A0_GLOBAL_RESIDUE_EXTENSION.
The first discharges the named adapter, not the terminal annihilation parent.
Shared literature and proof-graph changes are only proposed here because
those files are outside the authorized write scope.
