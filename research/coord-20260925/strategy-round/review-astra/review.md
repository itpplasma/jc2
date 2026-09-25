# Independent falsification review — 25 September 2026

Completed falsification review; no mathematical status or promotion is asserted.
Frozen research base: `b0a75568590c51ad77e8bad553e75a6602b5c758`.
Observed checkout: `490f88f015aad3475733061899fe82cf9deac4d6`.
The five untracked round inputs were frozen in this order: admission card,
synthesis, Astra response, Fable response, Opus response.
SHA-256 of their concatenated `git diff --no-index --binary /dev/null FILE`
patches: `176cc04e96548cfc56680d974b405722ea4977e8049b0d59fe1bb5022b0e32c2`.
Synthesis SHA-256: `0adb39052b78112706b185a07db715a17ad1d7038da6e6ba895f4324a6bc6235`.
Scope: C1, C2, and the surviving but deferred C3 diagnostic; retired proposals
are not reopened. Controls below distinguish a failed discriminator from a
counterexample to the much narrower degree-eleven source-exclusion statement.

## C1 — Opus M1, full-end battery

**VERDICT: FAILS B1 (control given).** Scope: the proposed QHS/GEN/EMB
discriminator, not the still-untested universal assertion for the R4 passport.

| Control | B1 value and failing step |
|---|---|
| H1 | The regular domain is `C* x C`, with `H_1=Z`; the plane-acyclicity premise fails. No full-end invariant was computed for H1 in the proposal. |
| H2 | No link, peripheral representation, or surface exists in the ledger; QHS/GEN/EMB are undefined, not false. |
| H3 | After the target shear, the Kummer map is `(t,s)->(t,s^n/n)`: `Sigma=S^3`, the missing knot is an unknot, `H_1(Sigma)=0`, and its exterior is a solid torus. All three tests pass; `(y/x,-x^2/2)` gives the analogous two-sheeted unknot cover. |
| H4 | Its sole missing prime is unramified; purity rules out its realization. It supplies no end on which to evaluate the battery. |

An exact two-knot, degree-eleven control removes the one-knot objection:
`T(x,y)=(x^10/y, y^2/x^9)`, `J(T)=11`, on its maximal regular domain `(C*)^2`.
Put `x=a^2 b`, `y=a^9 b^10`; then `T=(a^11,b^11)` and the finite normalizer
is `A^2_(a,b)/mu_11`, with action `(a,b)->(zeta a,zeta^(-2)b)`.
Its end is the lens-space link of the cyclic quotient `1/11(1,9)`.
The two omitted coordinate curves give the two Heegaard core knots:
`H_1(Sigma)=Z/11`, either core generates, and
`Sigma minus N(K_1 union K_2)=T^2 x I` embeds as a Hopf-link exterior in `S^3`.
Thus **QHS=true, GEN=true, EMB=true**, including the specified `H_1=Z^2`.
Both outputs have affine poles; this is a rational control, not a Keller source.
Its cyclic passport is not R4's `S_11` passport, so it does not refute the
R4-specific quantified claim. It does refute separation by this battery alone.

**B2/B3.** QHS is a rank/determinant test; GEN is the Smith-form test that
adjoining the two peripheral columns annihilates an abelian presentation.
The JSJ embedding test retains additional topology and is not thereby retired.
Plane acyclicity is genuinely used to derive the full core-rank theorem, but
that rank assertion is absent from M1's three rejection predicates: citing
its failure on H3 or the control above does not make QHS/GEN/EMB fail.
Reinstating the full core lattice needs finite singularity data, undermining
the claimed infinity-only computation. Passing Budney's necessary piece test
also does not establish an embedding of the entire exterior.
**B4.** The R4 exclusion is strictly scoped; no target equivalence follows.
**First unsupported inference:** applying Budney to every R4 end requires
the actual embedding `Sigma minus N(K_E union K_E') -> S^3`, with a proved
gluing construction through singular `Y`; neither the passport nor the cited
Seifert theorem supplies that embedding.

## C2 — Favre–Jonsson normal form and volume

**VERDICT: REDUCES (ramification/discrepancy and an already-consumed local
volume identity).** This verdict concerns the submitted germ/centre attack;
it does not assert that every future use of the global classification reduces.

| Control | B1 value and failing step |
|---|---|
| H1 | Exact `J=24`, residue `xQ=6` at `x=0`; logarithmic change-of-volume identities remain valid. A polynomial substitution on all `S` is absent. |
| H2 | `(e_1,e_2)=(2,3)`, different orders `(1,2)` and `v(D_b)=(1,4)` already satisfy the codimension-one identities. A global iterate/eigenvaluation is undefined. |
| H3 | Exact `J=1` for both families; the Kummer missing divisor has `A=n=e`, `d(F,v)=0`. The discrepancy identity is unchanged; the poles of `(xy-1)/y^n` and `y/x` prevent whole-plane polynomial substitution. |
| H4 | No iterated map or eigenvaluation is defined. Its sign equations cannot test the asserted common compactification; purity separately invalidates a source realization. |

**Divisorial degree error.** FJ 2011, pp.218–220, identifies `lambda` with
the transverse index `e`, not the degree of `F|E*`. The latter is the residue
degree `f`; the valuation degree inequality is `ef <= mu`. In the submitted
regime `e=lambda=mu`, it gives **`f=1`**, and for an iterate `e=lambda^n, f=1`.
Thus job 3's phrase “`F~(E*)=E*` of degree `lambda`” inserts a false premise.
Also, `A(nu*)=0` puts a divisorial eigenvaluation at an end of `V_1`:
FJ Theorem 4.3 explicitly requires `A(nu*)<0` and has no Keller case here.

An exact compatible divisorial germ is
`G(u,w)=(u^2 w,2w)`, `omega=(du/u) wedge (dw/w^2)`:
`G*omega=omega`, `e=2`, `f=1`, and the other boundary branch `w=0` contracts
to the fixed point. In the rational plane coordinates `x=1/u, y=u/w`, this
is `(P,Q)=(x^3 y,1/(2x^2))`, with `J=1` and field degree 2.
Its `u=0` valuation has `v(y)=1`, so it is **not** in a tight plane boundary.
It refutes the proposed local obstruction, not the full tight-divisorial package.

**The stronger centre control.** For a single rational pair take
`F(x,y)=(y^5,(y^10-x-1/y)/(5y^4))`. Here `J=1`, `mu=5`, and
`(y^5 Q)|_(y=0)=-1/5`. On the tight compactification `X=P^2`, its only
boundary prime contracts to `p=[0:1:0]`, where, in `u=1/y, v=x/y`,
`G(u,v)=(5u^6/D,5u/D)`, `D=1-vu^9-u^11`, and `omega=u^(-3) du wedge dv`.
This germ is holomorphic, rigid and superattracting, with
`det DG=125u^15/D^3` and `G*omega=omega`.
On the **same source**, the missing-divisor chart
`y=s, x=s^10-5t s^4-1/s` gives `F=(s^5,t)` and
`dx wedge dy=5s^4 ds wedge dt`: hence `A(v)=e=5`, `d(F,v)=0`.
Its centre is the indeterminacy point `q=[1:0:0]`, not `p`.
Thus a tight model's every-prime contraction, the fixed-germ volume identity,
and a positive-discrepancy missing centre coexist exactly. A theorem about
generic boundary primes does not control valuations centred at their closed points.
The germ exponent 6 is not being identified with a polynomial map's global
`lambda_1`; this control does not instantiate the complete polynomial FJ package.

**B2/B3.** The source equation supplies the local volume identity, but after
passing to it polynomiality is no longer used to couple `q` to `p`.
The infinite-singular calculation is already in the cited archive:
`git show c63b7036:research/keller-iteration-discrepancy-20260909.md`,
section “The local-normal-form repair also stops exactly”, equations (9)–(11).
It obtains `c=(lambda-1)r`, `a=kappa/lambda`, a constant volume unit, and
explicit compatibility; job 5 repeats it. Polynomial Hénon automorphisms
also prevent any exclusion based merely on this attracting germ.
The still-unprovided input is a restriction from the **entire polynomial
endomorphism** on the point-centred escaping branches, beyond these identities.
**B4.** Divisorial exclusion is narrower than JC2; excluding both remaining
regimes gives target-level coverage. Replacing the missing step by “no
positive-skewness zero-thinness eigenvaluation” invokes FJ Proposition 2.8's
counterexample criterion without a new attack; that proposition alone does
not establish a converse covering the entire infinitely singular residual.
**First unsupported inference:** treating the invariant divisor's map as
degree `lambda` requires the actual residue-field inclusion
`C(E*) -> C(E*)`, whose degree the same hypotheses instead force to be one.

## C3 — Retained-meridian filling, deferred

**VERDICT: FAILS B1 (control given).** Scope: trivial filling as a source
discriminator; the stronger exclusion restricted to actual R4 covers is unresolved.

| Control | B1 value and failing step |
|---|---|
| H1 | Filling the actual retained curves gives `Pi_fill=pi_1(C* x C)=Z`; filling the pole line would be illegal. |
| H2 | The valuation ledger has no complement group or retained peripheral words, so `Pi_fill` is undefined. |
| H3 | Both stated maximal regular sources have `Pi_fill=Z`; the missing affine pole cannot be filled. |
| H4 | No geometric filling exists; purity excludes the proposed unramified degree-two realization. |

The mandatory H5 defeats the diagnostic exactly. With `h=1+xy`, put
`a=h^3 z+y^2 h(4+3xy)`,
`b=y+3x h^2 z+3xy^2(4+3xy)`, `c=2x-3x^2 y-x^3 z`.
On `V={2a-b+3c=5}`, the pair `(a,c):V->A^2` is étale of generic degree 3
and nonproper, while **`Pi_fill=pi_1(V)=1`**, with constant units and `chi(V)=4`.
For a direct topological check, projection to `(x,y)` is an isomorphism off
the three disjoint hyperbolas `1+xy=t_i x`, where `2t_i^3-3t_i^2-3=0`;
one simple modification centre on each adds a line and kills its meridian.
Those meridians normally generate the complement group, giving the stated
filling value. The supplied H5 exact-check script was replayed successfully.
H5 has degree 3 and is not in `C_R4`; no degree-eleven cover is claimed here.

**B2/B3.** The actual subgroup quotient with its peripheral words is more
than generic monodromy, and source simple connectivity is genuinely used.
It simply has value one on a nonplane source too. H5's nonzero `H_2` never
enters C3, so citing plane acyclicity elsewhere cannot repair this test.
**B4.** The Keller-source exclusion for R4 is weaker than JC2. The proposed
assertion about every marked cover quantifies over nonplane sources as well;
its being a sufficient condition does not make it a consequence of JC2.
**First unsupported inference:** universal nontriviality of `Pi_fill` on
`C_R4` needs an actual exhaustive family of complement presentations with
the based retained-meridian inclusions, which the inertia passport does not give.

## Closing assessment

**Zero mechanisms receive SURVIVES B1-B4 as submitted.** This does not
disprove the R4-specific assertions or the tight-divisorial Keller exclusion.
The remaining questions rank: first the concrete R4 end enumeration, then a
new global coupling for the corrected divisorial dynamics; C3 remains gated
by the missing actual peripheral system. No theorem or state promotion is proposed.

The additional controls sharpen these scopes. Vitushkin's three-sheeted
simplicial realization defeats topology alone; its nonalgebraic branch set
does not instantiate the algebraic core theorem (local Orevkov calibration,
§1.1). [Dubouloz–Palka v2, Theorems A–C and §1](https://arxiv.org/html/1701.01425v2)
give iteratable nonproper étale maps on pseudo-planes with `chi=1` and
`pi_1=Z/k`; their covers `x^r y=z^k-1` have `pi_1=1`, `chi=k`.
Thus neither iteration, Euler characteristic one, nor simple connectivity
alone separates a plane. [Orevkov's infinity examples](https://www.math.univ-toulouse.fr/~orevkov/jci_abstract.html)
likewise preserve local holomorphic/meromorphic infinity data and an immersed
`S^3`; that immersion is not the embedded actual plane end required by EMB.
No uncomputed full-end battery value is asserted for either literature control.

**Single next executable falsifier:** for `D'=(t^4,t^6+t)`, derive the actual
infinity-link presentation and enumerate `S_11` peripheral representations
satisfying M1(a)–(d), seeking one cover passing QHS, GEN and a certified EMB.
Here `v(t)^2-u(t)^3=t^2(2t^5+1)`, so its affine intersection number with the
cusp is 7, within the proposed carrier's infinity-type range. Cross-check
the link presentation independently; passing the Budney piece test alone
is not an EMB certificate.

All new algebraic identities were checked over `Q` by bounded SymPy calls
under `timeout 120`; changing the companion's scalar changed the Jacobian
as expected. FJ read depth: published 2011 text, §§1.3–1.5, 2, 3 and 4;
SHA-256 `30400b3a1e1df8e99b8a4461546d9a32cd5aec4715038125ef7f9443e17ea874`.
The five frozen round-input hashes were unchanged at the final input check.
The ten inspected control/topology source files match the frozen base.
H5 script SHA-256: `6a92368dcfa09d8c50ada10ee6e85ddfcc27db9f46d3cfc7cada1f1b4f8c1677`.
