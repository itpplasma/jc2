# The ramification part of the complete boundary defect

2026-10-03. Author proof and source-dictionary reconstruction; independent
mathematical review NOT RUN. No canonical theorem promotion or JC2 completion.
Read base: `7dcd70f46911753896720f2d26113434ca90ac86`.

## 1. Exact inputs and unchanged source

Fix arbitrary P,Q in S=C[x,y] with J(P,Q)=kappa in C*. Put R=C[P,Q],
L=Frac(S), A=the integral closure of R in L, pi:Y=Spec(A)->Spec(R),
and X=Spec(S) open in Y. This is the original source, not a cyclic cover,
Laurent replacement, or new target ring. Retain every missing prime, including
unramified primes and distinct primes with the same target image.

We use the already recorded complete-boundary theorem at its precise scope:
Z=Y minus X is a finite union of height-one divisors; I is its radical ideal;
N=I+A D_P(I)+A D_Q(I) is a finite fractional A-module inside S; and T=N/I
has exact support Z. At a missing prime E with uniformizer t and normal index e,

    I_E=t A_E,   N_E=t^(1-e) A_E,
    T_E=t^(1-e) A_E/t A_E,   length(T_E)=e.             (1)

The two target translations act on L, not on T. No differential stability
of A, I, N, T, or the quotients below is assumed.

Source: `research/jobs/B0/whole-source-completion-sol-20261002/complete-boundary-ideal/sol-result.md`
and its `sol-review.md`, registered as B0_COMPLETE_BOUNDARY_DEFECT.

For the RNS application only, also use the same-centre clean-contact identity
and lower bound in
`research/jobs/B0/joint-factor-divisors/source-cross/consumer-lower-bound-20261001/result.md`
and its `review.md`. The current packet does not replace their review.

## 2. Separate the two cycles before comparing them

Define the actual submodule and quotient

    M_ram=I T=(I+I D_P(I)+I D_Q(I))/I,
    U=T/(I T).

There is the canonical exact sequence of finite A-modules

    0 -> M_ram -> T -> U -> 0.                         (2)

At EVERY missing height-one E, multiplication by the localized ideal (t) in
(1) gives

    (M_ram)_E = (t^(2-e) A_E+t A_E)/t A_E,
    length((M_ram)_E)=e-1,
    length(U_E)=1.                                    (3)

For e=1 the first quotient is zero. It is incorrect to write it as a
nonexistent negative-length quotient, or to discard U. Finite pushforward
multiplies these lengths by the actual residue degree f_E. Thus, at every
target component D,

    b_D := mult_D cyc_1(pi_*T)       = sum_(E over D) e_E f_E,
    u_D := mult_D cyc_1(pi_*U)       = sum_(E over D) f_E,
    k_D := mult_D cyc_1(pi_*M_ram)   = sum_(E over D) (e_E-1) f_E,
    b_D=k_D+u_D.                                      (4)

All sums here are over omitted primes only. This is an exact sequence and
cycle calculation, not a signed inequality. The complete missing-sheet
cycle and the ramification cycle are DIFFERENT objects.

## 3. No hidden codimension-two submodule in M_ram

The radical ideal I is the intersection of the height-one prime ideals of Z.
As a fractional ideal of the normal domain A it consequently satisfies

    I = intersection_(ht p=1) I_p inside L.            (5)

Indeed, integrality at every height-one prime gives membership in A by
normality; order at least one at every missing prime gives membership in I.
Hence a class n+I in N/I that vanishes at every height-one localization is
zero. A nonzero submodule of T cannot have support only in codimension two.
The same holds for its submodule M_ram. In particular,

    cyc_1(pi_*M_ram)=0  <=>  M_ram=0.                  (6)

The forward implication uses finiteness of pi and positivity of all residue
degrees, not cancellation between primes. This does not assert that U is
pure or free, and does not suppress possible codimension-two features of U.

## 4. An honest finite filtration, without a uniform bound

For every integer j>=0 the I-adic submodule I^j T satisfies

    length((I^j T)_E)=max(e_E-j,0).                    (7)

The successive layer has length one for j<e_E and zero otherwise. By (5),
I^m T is zero once m>=max_E e_E, and for nonempty Z this exponent is sharp.
This is a finite descending filtration of a fixed finite module; it is not
the unsupported stabilization of the earlier ascending radial lattices.

Its number of layers is source-dependent and potentially unbounded. It is
NOT a finite terminal classification, a uniform ramification bound, or a
reason why the first nontrivial layer I T vanishes. In particular,

    cyc_1(pi_*M_ram)
      = sum_(j>=1) cyc_1(pi_*(I^jT/I^(j+1)T)).          (8)

Finite-dimensionality, nilpotence, and finite filtration alone do not close
JC2. Replacing e by its unary I-adic filtration merely re-encodes e.

## 5. Exact dictionary to the B0 marked finite ramification

Now impose the existing minimum-RNS source hypotheses and use ONE common
clean generic target centre c. For each nonproper target component D_alpha,
let (p_alpha,q_alpha) be its polynomial normalization and

    d_alpha(c)=deg((q_alpha-c2)^r-beta^r(p_alpha-c1)^s).

The reviewed lower-bound packet establishes simultaneously

    d_alpha(c)>=r(s-1)m'_alpha>0,
    R_fin(c)=sum_alpha d_alpha(c) k_alpha,
    R_fin(c)>=(s-1)(mu-1)>0 for a counterexample.       (9)

Combining (4) with (9) gives the desired dictionary

    R_fin(c)=sum_alpha d_alpha(c)
                        mult_Dalpha cyc_1(pi_*M_ram). (10)

Equivalently it is the complete-defect weighted sum MINUS the reduced-
boundary weighted sum. It is not sum d_alpha b_alpha. For a clean centre,
(10) counts all finite transverse contacts, residue multiplicities, and
ramification indices. The target-infinity contribution is not silently put
into this finite quantity. The centre is chosen before all these identities;
there is no inference that recentering preserves a prescribed Laurent N.

A concrete finite vector-space version is also available. Write
C_c=(Q-c2)^r-beta^r(P-c1)^s in R. Choose c additionally to avoid the finite
exceptional locus of the tame local boundary models. Then

    W_c = M_ram / C_c M_ram,
    dim_C W_c = R_fin(c).                             (11)

Its support is finite because C_c has no boundary component, and at each
clean contact the finite tame local model splits into f_E branches with
length e_E-1 after restriction to the transverse cusp. Summing gives (11).
This is only a generic-centre assertion with the clean-contact premises;
it is NOT unrestricted specialization or an assertion about singular contacts.

## 6. The conditional terminal route, with no new descent after the sign

If M_ram=0 for every minimum RNS counterexample, (10) gives R_fin=0 and
contradicts (9). It suffices even to prove its codimension-one cycle zero,
by (6). One need not first rule out every unramified omitted prime separately.
At the common-source level, k_alpha=0 for every alpha also makes all generic
meridian permutations trivial; the reviewed target-line generation argument
then contradicts transitivity for mu>1.

Likewise a universal R_fin<=0 at precisely this minimum-source scope is
already contradictory. No additional N-descent or degree-decrease theorem
is required AFTER that universal contradiction. Descent is an alternative
way to establish the contradiction, not an extra conjunction.

This packet does NOT prove M_ram=0, W_c=0, or the upper sign. It supplies
an exact interface and conditional terminal argument. All four inverse
identities use the existing terminal theorem after noninverse sources are
excluded; they have not been constructed here for unrestricted P,Q.

## 6a. Unrestricted conditional terminal adapter by purity

There is also a classical, unrestricted terminal adapter; this is not a new
purity theorem. Suppose M_ram=0 for an arbitrary actual plane Keller source.
By (3) every omitted divisorial prime has e=1. All retained primes are
unramified because the original source map is etale. Residue extensions are
separable in characteristic zero. The finite normalization pi is therefore
unramified at every height-one point of Y.

Apply purity of branch locus to pi: A is normal and finite over regular R;
source and target local dimensions agree by integrality and going down.
Thus pi is etale everywhere, including points over possible codimension-two
branch loci. This is precisely the finite normal-source/regular-base case of
Stacks Project Lemma 58.21.4, tag 0BMB, whose hypotheses must not be replaced
by a singular target or a nonfinite map. The complex analytification is a
finite covering of simply connected C^2. Since A is a domain, its degree is
one. The already reviewed degree-one Keller terminal lemma gives the
polynomial inverse and all four identities.

Consequently M_ram=0, T=0, and mu=1 are equivalent on the ORIGINAL whole-plane
Keller source. A hypothetical boundary containing only unramified omissions
is not a separate universal obstruction to solve after M_ram vanishes. This
adapter is NOT valid for an arbitrary punctured-plane source, and does not
establish M_ram=0. The nilpotent I-action has not acquired a vanishing theorem.

Primary reference read on 2026-10-03: https://stacks.math.columbia.edu/tag/0BMB
(statement and proof, with the finite case in tag 0BJE). This packet imports
that classical result at its checked hypotheses rather than claiming to
reprove purity. Independent review of this adapter remains required.

## 7. Hostile controls and a failed trace/duality closure

For any n>=1 take the characteristic-zero punctured-plane Keller source

    P=1+x^(-n),  Q=-(x^(n+1)*y)/n.

Its full Jacobian in (x,y) is one, but P is not polynomial on all A2.
Set t=1/x, z=Q. Its finite normalization is A=C[t,z] over
R=C[1+t^n,z]; the missing divisor t=0 has e=n,f=1. Its modules are exactly
T=t^(1-n)A/tA and I T=(t^(2-n)A+tA)/tA. Thus every filtration length in
(7) occurs in a full-J model that drops ONLY the whole-plane extension
premise among the algebraic premises being tested. This is not a JC2
counterexample or a literal-RNS realization.

The tempting trace proof would equip nonzero W_c with endomorphisms
satisfying [d/dP,P]=1 and take traces. The missing endomorphism is not
supplied: derivatives neither preserve the boundary denominator I nor, in
general, C_c M_ram. For e>=3 on the displayed tame model, differentiating a leading
t^(2-e) term lowers its order by e and leaves the permitted numerator.
For e=2 that particular leading derivative is zero; the denominator I
still fails to be stable, so it still does not define the proposed action.
A finite vector space is not automatically a Weyl module.

Likewise Serre/Grothendieck duality on a smooth affine plane does not make
a finite-length module vanish: for R=C[u,v], R/(u,v) has a length-two
Koszul free resolution and Ext^2_R(R/(u,v),R)=C. Local Fitting/different
lengths and their duals are positive compatible data, not the missing
nonpositive allocation. These observations delimit the attempted mechanisms;
a new whole-source comparison map or vanishing premise must actually be proved.

## 8. Before/after, review, and remaining obligation

Before: T had length e; R_fin used e-1; their exact module relation was not
recorded in the current carrier packet. After: I T, T/I T, their full cycles,
purity, I-adic layers, and the clean-centre W_c dictionary are explicitly
constructed on the same source. No free parameter has been bounded and no
noninverse source has been excluded. The universal missing theorem is still
an actual whole-plane reason forcing M_ram=0 (or the equivalent marked upper
allocation at the minimum-source scope).

`verify.py` checks local matrices, residue multiplicities, contrasting cycles,
exact characteristic-zero controls, inverse controls, and the commutator
failure. Finite checks support the written identities; they do not certify
the universal theorem or count as independent mathematical review.
