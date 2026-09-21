# Independent audit: SF source-forcing continuation

Date: 21 September 2026. Reviewer: fresh Luna audit.

## Frozen input and scope

The audit was reconstructed after the packet was published.  The final
review base is `main@6c361e6b00b3c7f0f0a738265f7d7a61f2806144` (also
`origin/main` at the final refresh).  The packet's four mathematical notes
were unchanged from the assignment base `bfdf7a23`; its later checkpoint
update only records the published status and exact handoff.  The pre-existing
unrelated worktree changes were preserved:

    scripts/README.md
    scripts/gate.py
    research/frontier-prompts-20260921/R1-TUBE/slack-one-445e31a3-astra/review-luna-full-8037da93/
    research/r24-common-prefix/global-prefix-verification.json

The reviewed packet blobs and SHA-256 values at the final base are:

| file | Git blob | SHA-256 |
|---|---|---|
| `checkpoint.md` | `093a5eab57b5930158fd1f50b818e00311be111a` | `2888cbb94fa6433178587c810ae582105269079c05349edfa077e0e511c0cf5f` |
| `handoff.md` | `0e7d673361ed70e037442b7e4e92263a0ddf3748` | `bc031c9a3db298ca9518f82f70fc7f680a4e6bce414648ed0c1bbba9453a4b0e` |
| `01-collar-coefficients-and-trace-kernel.md` | `4cabcd388a4a3fdbd9ed38429c130c5f030f32c7` | `de295277dc661b42185236f77c902ef35809895ac7a98b6ceececf80740319ff` |
| `02-source-translation-and-target-descent.md` | `a707dd48227da593f75f647d6f9ab9c2b7675a64` | `15d132b40b44e79d610a9735240c48784a795da6dacfe2e761adb7016e16a124` |
| `03-cyclic-chart-source-guard.md` | `3b6143c938fcfa225fad71b865382964ff50ff7d` | `96e5f31cd0d81d3b9b0dc2bfda5d5e9bebafdeddbca4417f42ffdd9659d2d550` |
| `04-puiseux-resonance-coefficient.md` | `fc8ce5d265ea45fefe23219ed845741d970a5358` | `2665b61290a5c50c40a710b7afbfb4f59092e73c13150c5cc2908f4e01e6cb53` |
| `check_sf.py` | `c2057a7f2e107491137183bbe6af0a0e0559a9fd` | `353765a2d5c02945363d9a128187e454f2d981db3bb201b48ff54b4566486311` |

The directly used external inputs were read at their literal files: AP's
simple-pole reduction (blob `63b07a522caf59e6aba3f217734ab0e8c97a7146`),
the reviewed A0 algebraic trace/kernel packet (blob
`e4b81450ba115df3bc3d39889b0341d3f64fc940`), its review (blob
`74f90275ec601cf48120aa5a4110f1619dfef533`), and the incoming chart claim
`R1-embedding-E-in-Y/02-result.md` (blob
`573706a21bfc5f6e89ec652bebf0b94db2ff3a23`).

The supplied checker was replayed twice with Python 3.14.6 and SymPy 1.14.0;
both JSON and stdout were byte-identical.  It returned
`PASS_AUTHOR_FINITE_CONTROLS_ONLY` with 2,810 assertions.  This differs from
the packet's Python 3.13.5 receipt only in interpreter version and is not a
mathematical discrepancy.  The independent oracle in this directory has Git
blob `d2f6441b96298758d42dbd80c690f08cc8336e18` and SHA-256
`ef397329821dd82e6c1ee8cc1b9e6ccd65eb2c3a51d8fc1b97149b72054cd602`; it
returned `PASS_INDEPENDENT_SF_ORACLE` with 9,581 finite checks (the exact
category counts are printed by the script).  It uses Laurent exponent
arithmetic, a roots-of-unity local trace rule and direct coefficient
selection, rather than the author's multiplication-matrix checker.

The finite oracles do not test the A0 source adapter, universal chart
existence, trace regularity, source coverage, or JC2.

## Verdict summary

| scope | verdict | first unsupported bridge |
|---|---|---|
| CK | `PASS-WITH-SCOPE` | none under the reviewed A0/AP source hypotheses |
| ST | `PASS-WITH-SCOPE` | none for the source-preservation dichotomy; target descent remains conditional |
| CG | `PASS-WITH-SCOPE` as a guard | incoming global etale/free-cover assertion for `q>1` |
| PC | `PASS-WITH-SCOPE` | none under simultaneous original-Keller and polynomial-chart hypotheses |

No replacement proof is needed for CK, ST or PC.  CG's repair is to retain
the branched retained-line model and remove only the false global-etale/free
claim; it does not repair the incoming chart programme by itself.

## CK — codifferent and trace-kernel class

**VERDICT: PASS-WITH-SCOPE.**

**REVIEWED SCOPE:** the class formula in `01-collar-coefficients-and-trace-kernel.md`
under its Section 1 hypotheses: one missing prime, a legal original
coordinate with `v_M(x)=-1`, the AP collar expansion, the reviewed A0
algebraic trace-image/cohomology theorem, and the actual-source codifferent
adapter.

**FIRST BAD BRIDGE:** none inside this scope.

The low-power codifferent step is correctly normalized.  At the missing DVR,
the tame different has exponent `a-1`, so `x^r` is in the codifferent for
`0 <= r <= a-1`; at every other height-one prime it is regular and the actual
source map is etale.  The reviewed A0 finite-flat/reflexive argument is the
needed codimension-two adapter.  Therefore `T_r=Tr(x^r)` is in `R`, and
`b_r=x^r-T_r/mu` is in the trace kernel.  This uses the field trace and the
unique-missing-prime hypothesis; it does not assert the `r=a` case.

The primitive construction has the right sign.  With
`lambda_r=-kappa*x^r*y dx`, one has `d lambda_r=x^r dP wedge dQ`.
Choosing `H_{r,U}=T_r/mu` gives `d(H_r(P,Q)dQ)=(T_r/mu)dP wedge dQ`,
so `d beta_r=b_r dP wedge dQ`.  Tracing the coefficients in the Keller
coframe gives a closed `T`-valued one-form.  The connecting-map convention in
the reviewed A0 input is exactly `delta[theta]=[b]` when
`d beta=b dP wedge dQ`; no sign reversal is needed here.

The collar residue is also correct:

    lambda_r = kappa * sum_j c_j(s)t^(j-r-2) dt,
    Res_M(lambda_r) = kappa*c_(r+1).

Because `d beta_r` is regular at the generic missing divisor, the residue is
constant along that divisor; the target primitive is regular and contributes
no residue.  The trace of a logarithmic differential has factor `f`, not
`a*f`.  In the local model `U=t^a`, the `a` conjugates send `dt/t` to
itself and `dt/t=dU/(aU)`, so their total is `dU/U`; a residue-field trace
of degree `f` then gives `f dU/U`.  This is the field trace of a differential,
not the trace of the integral function `t^0`, and is the exact distinction
needed in (CK).  The independent oracle replays this cancellation for
`a=1,...,12` and `f=1,...,7` and rejects the `a*f` mutation.

Finally, the A0 identification of the logarithmic class gives
`[theta_r]=kappa*f*c_(r+1)[dlog d]`, hence (CK).  This last sentence is a
dependency on the reviewed A0 theorem, not a new proof of that theorem.

**CONDITIONAL SUFFIX THAT SURVIVES:** the first nonzero collar coefficient
indeed produces the explicit nonzero class
`[x^(m-1)-Tr(x^(m-1))/mu]=kappa*f*c_m*eta_D`.  It is an obstruction class,
not an annihilation or regularity result.

**UNNECESSARY DEPENDENCIES:** no analytic intersection-complex
identification is used by this calculation.  The A0 algebraic trace-image
and connecting-map theorem, and the AP source/codifferent hypotheses, are
necessary for the stated source application.

**NON-CLAIMS:** this does not prove that the class vanishes, that the
detecting trace is regular, or that every source has this one-prime/simple-pole
form.

**REOPENING CONDITION:** supply a source-global Keller relation that
annihilates this class or forces the corresponding trace regularity.

## ST — source translation versus target descent

**VERDICT: PASS-WITH-SCOPE.**

**REVIEWED SCOPE:** `02-source-translation-and-target-descent.md` in the
same one-missing/simple-pole sector, with the AP expansion and `m` satisfying
`2 <= m <= a`.

**FIRST BAD BRIDGE:** none for the stated dichotomy or the conditional
target consumer.

The collar polynomial is exactly

    Z=x^(a+1)y-sum_(j=2)^a c_j*x^(a+1-j),

and the identity `y=sum c_j t^j+t^(a+1)Z` gives
`L=C(t,Z)`.  Since the residue of `Z` is nonconstant over `C`, it is
transcendental over `C`; consequently every nonzero polynomial in `Z` has
`t`-order zero and distinct `t`-orders cannot cancel.  This is the required
Gauss valuation argument and does not silently set the target residue degree
`f` equal to one.  The unique-missing-prime normality argument then puts `Z`
in `S`.

For `delta=partial_x`,

    delta(Z)=sum_j j*c_j*t^(j-a)+(a+1)tZ.

The lowest exponent is `m-a` with nonzero coefficient `m*c_m`.  If `m<a`,
`delta Z` is not in the missing DVR, so `delta(S)` is not contained in `S`.
If `m=a`, the displayed derivation
`-t^2 partial_t+(a*c_a+(a+1)tZ)partial_Z` preserves the Gauss valuation
ring.  Since `delta` is the original polynomial derivative, it also maps
`S` into `B` and is regular at every retained height-one prime; normality
gives `delta(S) subset S`.  Thus the iff threshold is correct under the
unique-missing-prime hypothesis.

When `m=a`, restriction of the original `partial_x` is locally nilpotent,
but there is no slice in `S`: every solution of `partial_x g=1` in `B` is
`x+h(y)`, and `h(y)` is regular at `M`, so its simple pole cannot cancel.

The target statement is kept strictly separate.  If, additionally,
`delta(R) subset R`, Rentschler's characteristic-zero triangularization gives
target coordinates `u,v` with `delta u=0`; then `u(P,Q)=H(y)` and the
constant Jacobian forces `H` affine and `v(P,Q)=c*x+G(y)`, hence inversion.
This is a conditional consumer.  `delta(S) subset S`, an action on the
missing curve, and regularity of a source volume form do not imply
`delta(R) subset R`.  The supplied non-Keller controls correctly separate
these claims, and the averaging control correctly shows that finite trace
averaging need not preserve local nilpotence.

**CONDITIONAL SUFFIX THAT SURVIVES:** the LND/no-slice conclusion and the
Rentschler consumer remain valid as stated, but the packet supplies no target
descent.

**UNNECESSARY DEPENDENCIES:** no cyclic chart or trace-kernel cohomology is
needed for ST.  The non-Keller controls are falsification controls, not proof
inputs.

**NON-CLAIMS:** ST does not give `delta(R) subset R`, a slice in the
normalization, universal simple-pole coordinates, or trace regularity.

**REOPENING CONDITION:** prove target preservation from an additional
Keller-specific global relation, or consume the explicit CK class by another
source argument.

## CG — retained cyclic chart ramification

**VERDICT: PASS-WITH-SCOPE for the guard; FAIL WITH SCOPE for the incoming
global-etale assertion.**

**REVIEWED SCOPE:** `03-cyclic-chart-source-guard.md` versus Part A.2 of
`R1-embedding-E-in-Y/02-result.md`.

On the retained open source, the base change `x=w^q` is literally

    Spec C[w,y] -> Spec C[x,y],   (w,y) |-> (w^q,y),

with determinant `q*w^(q-1)`.  For `q>1` it is ramified along the retained
line `w=0`, and the `mu_q` action fixes that whole line.  The retained chart
is already smooth and normal, so subsequent normalization cannot remove this
ramification.  The independent oracle checks the determinant, boundary
ramification and punctured etale locus for `q=1,...,15`.

The exact incoming assertion invalidated is A.2's statement that the
normalization after this base change is a connected **global etale**
`mu_q`-cover of `Y` with free action “since `Y` is smooth,” together with
any downstream source-Euler, free-action, or all-fibres-reduced conclusion
that relies on that assertion.  Smoothness of `Y` does not make a finite
base change etale.  The obstruction is on the original retained line, not a
missing boundary component.

The guard does **not** invalidate the punctured map `w!=0`, a local chart at a
chosen infinity component, the direct Jacobian computation for `theta`, or
the polynomial-descent condition when those are proved on their own
hypotheses.  It also does not prove `q=1`, does not rule out the central-line
configuration by itself, and does not transfer a branched replacement's Euler
data to the original source.  The claims about affine-bundle/gluing data
after deleting components need a separate quotient and boundary audit.

**FIRST BAD BRIDGE:** “base change and normalize gives a connected etale
free cover over all of `Y`” for `q>1`.

**CONDITIONAL SUFFIX THAT SURVIVES:** the direct substitution and any
localized chart calculation that explicitly excludes `w=0`.

**REOPENING CONDITION:** replace the global cover step by a branched-cover
calculation retaining the ramification divisor and prove each required
source/Euler/boundary statement on that corrected object.

## PC — resonant Puiseux coefficient

**VERDICT: PASS-WITH-SCOPE.**

**REVIEWED SCOPE:** `04-puiseux-resonance-coefficient.md` under both explicit
hypotheses: the original `P,Q` are polynomial Keller with constant Jacobian,
and the displayed pullbacks `Pi_1=P composed with theta`, `Pi_2=Q composed
with theta` lie in `C[u,c]` across `u=0`.

**FIRST BAD BRIDGE:** none in this conditional lemma.

On the entire original plane,

    alpha=(P/kappa)dQ,  lambda=-y dx,

have the same derivative `dx wedge dy`.  Polynomial de Rham exactness gives
`alpha-lambda=dG` for `G in C[x,y]`.  Pulling back, `theta^*alpha` is regular
because both `Pi_i` are polynomial.  Also `G composed with theta` is a finite
Laurent polynomial in `u` with polynomial `c` coefficients, and the `du`
coefficient of its differential has no `u^-1` term: differentiating a
`u^0` term gives zero.

Directly,

    theta^*(-y dx)=q*u^(a-1)*(c-beta(1/u))du,

so the coefficient `b_k` contributes to the transverse residue precisely
when `a-1-k=-1`, i.e. `k=a`, with residue `-q*b_a`.  Therefore `q*b_a=0`
and `b_a=0` in characteristic zero.  The sign is immaterial to the
vanishing, and the independent oracle checks the exact selector for all
`q,a=1,...,12` together with derivative-residue mutations.

**CONDITIONAL SUFFIX THAT SURVIVES:** the all-index elimination `b_a=0`
can be imposed before a chart search satisfying both polynomialities.

**UNNECESSARY DEPENDENCIES:** no global cyclic-etale assertion, quotient
Euler characteristic, or BGV classification is used.

**NON-CLAIMS:** polynomiality only on `u!=0`, the monomial Jacobian alone,
or a rational chart descent is insufficient.  PC does not prove chart
existence, `q=1`, vanishing of the other `b_k`, trace regularity, or source
coverage.

**REOPENING CONDITION:** establish a valid chart/source adapter and then
derive a contradiction from the remaining coefficients without replacing the
original source.

## Integrated frontier

The four scoped claims are mathematically useful and survive independent
finite checks, but none supplies the universal Route-A producer.  After CK
and ST, the first unresolved load-bearing implication is a genuinely
Keller-specific source-global mechanism that either annihilates the explicit
nonzero class in CK, proves target-ring descent, or forces regularity of the
detecting trace.  PC only removes one chart coefficient, and CG removes a
false global-etale shortcut.  Universal simple-pole coverage, arbitrary chart
coverage, source coverage outside this sector, trace regularity and JC2 remain
OPEN.

No authoritative PLAN/graph/ledger file was edited, no status was promoted,
and no commit or push was made by this audit.
