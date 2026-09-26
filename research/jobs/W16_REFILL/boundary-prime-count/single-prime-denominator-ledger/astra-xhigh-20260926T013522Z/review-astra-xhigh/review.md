VERDICT: **PASS for candidate 1; PASS for candidate 2.**

REVIEWED SCOPE: Independent mathematical audit of the two immutable snapshots in
`/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-5/review-derivations/`,
at base `8d79d4c75b1371c08145689836c485408e20c8ab`. The snapshot hashes match
the supplied freeze. Later author metadata or edits are outside this review.
Requested reviewer configuration: gpt-6-astra, xhigh. No other agents used.

FIRST BAD BRIDGE: **None in the stated mathematical claims.** The details below
justify the compressed coefficient-field and module-localization steps; they
require no additional hypotheses and do not change either statement.

| Theorem or explicitly scoped claim | Snapshot lines | Verdict |
|---|---:|---|
| C1.1: normalization-preserving target fields are exactly logarithmic fields; they preserve the singleton prime | 38–94 | PASS |
| C1.2: stabilizer restriction and constant-direction consequences | 96–124 | PASS |
| C1.3: formal translation does not preserve the fixed normalization family | 151–165 | PASS |
| C1.4: complete-boundary logarithmic identities, with repeated images counted once | 176–193 | PASS |
| C2.1: finite jet modules, exact reflexive hulls and clearing ideals, target contraction | 33–50, 108–139 | PASS |
| C2.2: integral primitive valuation-one witness and its all-order derivative valuations | 56–67, 71–106 | PASS |
| C2.3: strict global chains, exhaustion, zero intersection, radicals, and stable-module obstruction | 49–67, 140–147 | PASS |
| C2.4: transport of source-element valuations to finite covers | 149–155 | PASS |
| C2.5: damping preserves the finite normalization but supplies no integrality producer | 157–174 | PASS |
| C2.6: the singleton scalar ledger is formally compatible | 176–201 | PASS, only as a scalar ledger |

EVIDENCE:

Use the contract's notation throughout: `R=C[P,Q]`, `S=C[x,y]`,
`K=Frac(R)`, `L=Frac(S)`, and `A` the normalization of `R` in `L`.
The literal inclusions are `R ⊂ A ⊂ S ⊂ L`. The target is `Spec(R)`;
the source is the given open `X=Spec(S) ⊂ Y=Spec(A)`. Its entire complement
is `V(p)`. These are the candidates' explicit carrier hypotheses, not a
conclusion inferred from an anonymous cover or selected chart.

`J(P,Q)≠0` makes `P,Q` algebraically independent and `L/K` finite separable.
The finite normalization `A` is a noetherian normal domain with fraction
field `L`; finiteness follows for finite extensions of finite-type complex
domains. Integrality and normality of `S` give `A⊂S`. The two displayed
Keller derivations preserve `S` and `R`. Their commutator annihilates `K`,
so it annihilates `L` by separability. None of this asserts preservation of
`A` by either derivation.

The inherited assertion `e>1` is valid. If the degree is one, `A=R` and the
singleton boundary ideal is principal, impossible for a nonempty boundary
of this affine-plane open: a principal boundary equation would restrict to
a unit of `S`, hence a nonzero complex constant, so could not define a
boundary. For degree greater than one, the reviewed continuation proves
existence of a ramified height-one prime by removing the finitely many
singular/non-etale target images under a supposition of no such prime.
The remaining connected finite etale cover of `C^2` minus finitely many
points has degree one, a contradiction. The Keller map is etale on `X`,
so the ramified prime is missing, and under the singleton assumption is
`p`. This argument uses the actual normalization, not cover ramification.
The relevant result and independent review were read at the stated base.

**The coefficient fields and the two local frames.**

Let `B=R_(h)`, `O=A_p`, with residue fields `F` and `ell`. Their normalized
valuation relation is `v(r)=e ord_h(r)` on `K*`. The extension `ell/F` is
finite separable; no residue degree is assumed to be one. Choose a constant
linear target coordinate `z=V` whose residue is nonconstant on `h=0`,
and a complementary constant coordinate `U`. Then `F/C(z)` is finite
separable. Equivalently `h_U` is a unit in `B`: irreducibility of `h`
and characteristic zero prevent `h` from dividing its nonzero `U` derivative.
Thus `(h,z)` is a local differential frame, although it need not be a
global polynomial coordinate system.

There are compatible coefficient fields containing the actual `C(z)`:
every denominator in `C(z)` is a unit in both DVRs; separable algebraic
residue elements lift uniquely, with their specified residues, by Hensel's
lemma. Lifting a primitive residue generator first in the target completion
and then in the source completion constructs compatible copies of `F` and
`ell`, algebraic over `C(z)`. Consequently

`Bhat=F[[h]]`, `Ohat=ell[[t]]`, and `h=u(t,z)t^e`, with `u` a unit.

Write `T=partial_t`, killing `ell`, and `Z` for coefficientwise extension
of `d/dz` to `ell((t))`, with `Z(t)=0`. Separability makes `Z` well-defined;
it preserves `ell[[t]]`. The *target* lifts fixing respectively `z` and
`h` are different operators:

`partial_h = t^(1-e)/(e u+t T(u)) · T`,
`partial_z|_h = Z - t Z(u)/(e u+t T(u)) · T`.

The denominator has nonzero constant term `e u(0,z)`. These formulas follow
by applying the operators to `h=u t^e` and `z`; uniqueness of derivation
extension along the finite separable field extension identifies their
restrictions to the original `L` with the actual lifts. Computation in the
completion therefore does not replace the source field. Derivations need
not preserve the original DVR in order for these bounded-pole continuous
extensions to exist. Faithful completion contracts the valuation conditions.

Alternatively write `U=H(t,z)` in the same completion. Since
`T(h)=h_U T(H)` and `h_U` is a unit, `v(T(H))=e-1`. Hence

`D=delta_U=H_t^(-1) T`, `delta_V=Z-(H_z/H_t) T`.

`H,H_z` are integral. This proves candidate 2's adapted formula without
assuming a coordinate-line image or a trivial residue extension. A constant
invertible target change preserves `R` and the span of all mixed differential
operators of order at most `N`; it also preserves the original source `S`.
In candidate 1, `u_t,u_z` mean the coefficientwise derivatives `T(u),Z(u)`,
not application of the target operator fixing `h` to `u`.

**Candidate 1: necessity, sufficiency, and the other claims.**

For `D0=b partial_P+c partial_Q` with `b,c∈R`, write its lift as
`D=D0(h) partial_h+D0(z) partial_z|_h`. Both coefficients are integral
at `p`. If `h` does not divide `D0(h)`, that coefficient is a target-DVR
unit and has source valuation zero. The normal term in `D(t)` has order
`1-e`; the tangential term has order at least one. They cannot cancel.
To test an element of `A` directly, choose `a∈p` of valuation one and write
`a=a_1 t+O(t^2)`, `a_1∈ell*`. Then `partial_h(a)` has valuation `1-e`,
whereas `partial_z|_h(a)` has valuation at least one. Thus `D(a)∉A`.
Such an `a` exists since generators of `p` generate the maximal ideal of
`A_p`; at least one has valuation one.

If `D0(h)∈hR`, its valuation is at least `e`. The normal coefficient of
`D` is then in `t Ohat`; its coefficientwise part is regular. Consequently
`D(O)⊂O` and `D(pO)⊂pO`. At every other height-one prime `q` of `A`, the
point lies in `X`; the polynomial source derivation preserves `S` and its
localizations, so it is regular there. For `a∈A`, `D(a)` lies in every
height-one localization of `A`, hence in `A` by normality. For `a∈p` it
also has positive `p`-valuation, hence belongs to `p`. This proves all
three equivalences in C1.1, including the global sufficiency. Singular
closed points create no further obstruction to this function-by-function
extension argument. No global smoothness of `Y` is used.

The constant-direction consequences follow because a nonzero constant
derivative of `h` has smaller total degree and cannot be a multiple of `h`.
After a linear target change, annihilation by that direction says
`h∈C[V]`; irreducibility over `C` makes it a scalar multiple of `V-c`.
Thus every nonzero constant direction is transverse to a nonlinear image
and has exact pole order `e-1`, in the stated DVR sense. Both coordinate
lifts cannot preserve `A`. This does not exclude an affine-line image.

A source automorphism preserving literal `R` preserves `A` by transporting
monic equations and using its inverse. It preserves the specified open `X`,
so fixes the singleton boundary and its contracted target ideal. The cited
faithful-stabilizer theorem gives the claimed embedding into `Aut(R,(h))`.
Its reviewed fixed-point argument applies to source automorphisms in the
kernel, which have finite order as `K`-automorphisms of `L`. The singleton
assumption adds only boundary fixation. No claim that every field deck
transformation preserves `S`, that the stabilizer is finite, or that the
Keller derivations generate its flows is needed. Faithfulness is entirely
unnecessary for C1.1 and for candidate 2.

For an unramified missing prime (`e=1`), the same formulas show automatic
DVR regularity; preserving its maximal ideal still requires `h|D0(h)`.
Applying this at every missing prime and using regularity at all retained
primes proves C1.4. For distinct irreducible image equations, reduction of
`D0(product h_i)` modulo each `h_i` proves equivalence to the individual
divisibilities. Repeated images are counted once. Intersections or singular
points of image curves introduce no extra condition here. For an empty
product the corresponding condition is vacuous. Dropping ramification from
the singleton three-way equivalence would be false, as its own control shows.

Finally `(t^e+s)^(1/e)` is integral over `C[h,z][[s]]` because its `e`th
power is `h+s`. Its coefficient of `s^n` has order `1-en` and nonzero
binomial coefficient for every `n≥0` when `e≥2`. It therefore does not
belong to `C[t,z][[s]]`. Integrality in the larger coefficient-series ring
does not establish preservation of the fixed normalization family. This
control is valid within its stated finite-cover scope, not as a Keller source.

**Candidate 2: the primitive witness and cancellation at every order.**

Because `A` is finite over the noetherian ring `R`, `p` is finite over `R`.
Also `(R\{0})^(-1)A=L`: the localization is a finite-dimensional domain
over `K`, hence a field with fraction field `L`. A nonzero ideal of that
field is the field, so the `K`-span of `p` is all of `L`. Choose finite
`R`-generators `b_i` of `p`. Their minimum valuation is one, since they
also generate `pA_p`. Their valuation-one initial forms define a nonzero
`C`-linear map from the space of constant coefficient vectors into `ell`.
Its kernel is a proper linear subspace.

For each pair of distinct `K`-embeddings `sigma,tau` of `L` into a normal
closure, the equation `sum c_i(sigma(b_i)-tau(b_i))=0` cuts out another
proper complex linear subspace: otherwise the embeddings would agree on
the generators, hence on their `K`-span `L`. Finitely many proper subspaces
cannot cover `C^m`. A coefficient vector outside their union gives
`theta=sum c_i b_i∈p` with `v(theta)=1`, integral over `R`, and with all
`[L:K]` conjugate values distinct. Thus `L=K(theta)`. This is primitivity
as a field element, not the much stronger unsupported assertion `A=R[theta]`.

In the adapted frame put `H_t^(-1)=a_0 t^(1-e)+O(t^(2-e))` and
`theta=b_0 t+O(t^2)`, with `a_0,b_0∈ell*`. Since `T` kills `ell`, if a
Laurent series has leading term `c t^m` with `m≠0`, its `D` derivative
has leading term `m a_0 c t^(m-e)`. Higher terms cannot reach this order.
Induction therefore yields exactly

`in_v(D^N theta)=b_0 a_0^N product_(j=0)^(N-1)(1-je) t^(1-Ne)`.

Every factor is nonzero for every integer `e≥2`, and the empty product
handles `N=0`. Derivatives of nonconstant units and all higher coefficients
contribute only at higher orders; they cannot cancel the displayed term.
This proves the sharp valuation simultaneously for all orders. Each
derivative is still in the original `S` because `D` is a constant linear
combination of polynomial Keller derivations. Nothing asserts local
nilpotence of `D` or a uniform degree bound on these source polynomials.

For an arbitrary integral series, `T` has valuation at least zero unless
it vanishes, so either lifted target operator has derivative valuation at
least `1-e`. For a series of negative valuation `m`, `T` has valuation
at least `m-1`, and `Z` at least `m`; the two operators therefore give
valuation at least `m-e`. These are lower bounds, not equality assertions
that ignore cancellation. If an intermediate derivative becomes integral
or zero, the integral bound or infinite valuation still implies the next
required bound. Induction proves `v(delta_P^i delta_Q^j(a))≥1-Ne` for
every `a∈A` and every `1≤i+j≤N`. The order-zero terms are also above this
bound. Multiplication by `A` and addition cannot lower it. Since `D^N`
is a constant combination of mixed derivatives and its value on `theta`
attains the bound, `(J_N)_p=t^(1-Ne)A_p` exactly.

**Finite generation, duals, retained primes, and exact ideals.**

For finite `R`-generators `a_k` of `A`, Leibniz's rule expands each mixed
derivative of `sum r_k a_k` as an `R`-linear combination of derivatives
`delta_P^i delta_Q^j(a_k)` of no higher total order. Their finite list
generates `J_N` over `A`. Thus `J_N` is finite over both `A` and `R` and
is a fractional rank-one module in `L`; a common denominator for the
finite list exists. Including order zero gives `A⊂J_N`, in particular `1`.
Every generator and every jet belongs to `S`.

At a retained height-one prime `q≠p`, the open immersion identifies
`A_q` with the corresponding source local ring. Hence all jets are regular
there and `(J_N)_q=A_q`. This uses every retained prime, including primes
over `h=0`; no localization discards the retained source zero line or a
cover's apparent ramification locus.

The double dual is taken over `A`. A finite module over a noetherian ring
is finitely presented, so `Hom_A(M,A)_q=Hom_(A_q)(M_q,A_q)`, and the same
holds for its dual. For a fractional rank-one `M`, the dual identifies
with `(A:M)` by multiplication in `L`. At a height-one DVR, `M_q` is
free of rank one, so `(M**)_q=M_q`. Conversely, if `f∈intersection M_q`
and `g∈(A:M)`, then `gf∈intersection A_q=A`; thus `f∈M**`. This proves
the intersection formula and the dual-localization step used here.

Since `X` is the given normal affine open, its height-one points are
exactly those of `Y` other than `p`, and
`S=intersection_(q≠p, ht q=1) A_q` inside `L`. Applying the preceding
intersection formula now gives `J_N**={f∈S:v(f)≥1-Ne}=F_(Ne-1)`.
In particular the hull remains inside `S`. This neither identifies `J_N`
with its hull nor suppresses possible codimension-two defects in `J_N`.

For `a∈A`, products `aJ_N` are already regular at every retained prime.
The sharp minimum at `p` makes `aJ_N⊂A` equivalent, by normality, to
`v(a)≥Ne-1`. Thus `I_N=A∩p^(Ne-1)A_p`, with the exponent interpreted as
a symbolic power as in the candidate. For nonzero `r∈R`, valuation
restriction gives `v(r)=e ord_h(r)`; therefore the necessary and sufficient
target order is `ceil((Ne-1)/e)=N`, including `N=1` for every `e≥2`.
Consequently `I_N∩R=h^N R` exactly. There is no extra retained-prime
clearing condition because the original products already lie in `S`.

Strictness is global, not only a comparison of formal stalks. For every
integer `m≥0`, `theta^m` has valuation `m`, so belongs to `p^(m)` but not
`p^(m+1)` (with `p^(0)=A`). In particular the ideals with exponents
`Ne-1` strictly decrease. Also `D^(N+1)theta` belongs to `J_(N+1)` and
has valuation below the bound defining `J_N**`, proving strict increase
of the hulls. Every nonzero element of `A` has finite valuation, so
`intersection_N I_N=0`. Every element of `S` has finite valuation or is
zero, so it enters some `F_(Ne-1)` and `union_N J_N**=S`. These arguments
hold for all positive `N`, without a finite-degree cutoff.

For `m≥1`, `p^m⊂p^(m)⊂p`, hence `sqrt(p^(m))=p`. The complement
condition gives `pS=S`; otherwise a source prime containing `pS` would map
into the deleted boundary. Therefore `p^(m)S=S`. This unit-ideal identity
does not make `p^(m)` principal or invertible over `A`.

A finite `R`-submodule of `L` has a common lower valuation bound: take the
minimum valuation of finitely many generators, since `v(R)≥0`. Stability
under `D` and containment of `theta` would put all `D^N theta` in that
module, contradicting `1-Ne→-infinity`. Likewise a fixed nonzero `a∈A`
fails to clear the orbit once `N>(v(a)+1)/e`. The assertion is specifically
about submodules containing this witness, not the absence of all finite
stable modules: `R` itself is stable under the original target lifts.

In a finite characteristic-zero cover field `L'/L`, extend `D` uniquely.
The already-existing elements `D^N theta` remain elements of `L`; if
`w|_L=bv`, their valuations become `b(1-Ne)` immediately. This transports
the elementwise statement only. Neither ideal identities nor absence of
extra retained ramification is asserted for the normalization in `L'`.
The actual index `e`, residue degree, and chart/Kummer degree remain distinct.

Finally, multiplying either original lift by `h` gives valuation at least
`e+(1-e)=1` on every element of `A`. Source regularity and normality imply
`h delta_P(A), h delta_Q(A)⊂p`. Thus these damped operators do preserve
the finite `R`-module `A` and its ideal `p`. Their changed frame has
determinant multiplied by `h^2`, and their bracket is
`h h_P delta_Q-h h_Q delta_P`. This valid stability statement provides
neither stability under the original frame nor reciprocal integrality.

**Controls, scalar ledger, and dependency scope.**

I independently inverted the differential matrix of the local model
`U=t^e(1+t)+w^(2f), V=w^f`, testing `e=2,3,4`, residue degrees `f=1,2`,
and orders `0,...,4` on `theta=t(1+w)`. The inverse yields the predicted
valuations and leading coefficients, while `2V delta_U+delta_V` has zero
normal coefficient and `h delta_U(t)` has order one. Pure-model controls
`U=t^e` check the unramified and resonant-generator termination mutations.
All **112 exact assertions passed** using SymPy 1.14.0. The nonconstant unit
and nontrivial residue extension test more than the pure monomial frame.
This is an independent local formula oracle, not a global Keller example
or the proof for all orders. The review does not certify the authors'
reported 48/1,976 test counts or later unfrozen control-script versions.

The formal scalar ledger in C2.6 is internally consistent: the displayed
ramification/residue contributions over each target curve sum to `mu=e+1`;
the assigned classes cancel in each target pullback and in `H-qM`; and the
norm quotient has exactly the stated degree at the generic target-infinity
divisor. The nonzero positive multiples of the boundary class in `Z m` also
meet the stated nonprincipality constraints. This checks only the explicitly
formal divisor/rank witness. It constructs no finite cover, monic equations,
source polynomial pair, or joint realization with the separate local controls.

REPLACEMENT ARGUMENT: **None required.** The expansions above supply details
for valid compressed steps; no failed implication has been silently replaced.

CONDITIONAL SUFFIX THAT SURVIVES: Both main theorems and their explicitly
scoped consequences survive in full. If both coordinate lifts preserved `A`,
C1.1 would contradict nonconstant `h`; the candidates do not supply that
premise. A finite stable module containing `theta` would contradict C2.2;
the actual finite normalization is not stable under that undamped operator.

UNNECESSARY DEPENDENCIES: Neither main theorem needs stabilizer faithfulness,
a Kummer cover, a common chart frame, a chart-root equation, a class-group
calculation, a norm/discriminant ledger, or any finite coefficient search.
They use the actual normal finite `A`, the stated complete source open,
separable residue fields, and the original regular Keller derivations.
The open's affine-plane unit property and the reviewed ramification argument
are used to infer `e>1`; if ramification is supplied directly, that inference
can be omitted. The deck argument contributes only the separate C1.2 corollary.

NON-CLAIMS: **No JC2 exclusion, no lower bound of two boundary primes, and no
new incompatibility of an actual source follow.** Unbounded derivative poles
at the omitted divisor are consistent with every derivative being a source
polynomial. The result refutes a proposed bounded-denominator/stabilization
producer; it does not force that producer to exist. Nor does it prove `A=S`,
local nilpotence, reciprocal integrality, or existence of a singleton source.

REOPENING CONDITION: An exclusion requires a genuinely additional same-source
implication, such as a transverse target field whose lift is independently
proved to preserve `A`, an independently forced finite stable module containing
this `theta`, or a different source-global restriction incompatible with the
identified logarithmic module or filtration. Nonstabilization by itself is
not that input. Further finite orders or scalar-ledger rewrites do not provide it.

Only this review and its provenance were authored. No candidate, shared proof
state, queue, rule, script, commit, push, other agent, or remote host was changed
or used. All cited local mathematical inputs were read from the exact base;
their blob and content hashes, read scope, and the candidate patch digests are
recorded in `provenance.json`.
