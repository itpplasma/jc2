# Independent audit: source time-degree and missing-sheet budget

19 September 2026. Scoped independent proof audit of
`R30_TIME_DEGREE_MISSING_SHEET_BUDGET`. This review does not edit `PLAN.md` or
the proof graph and does not review the q=3 lanes.

## Verdict

**PASS WITH SCOPE.** The pole-divisor/field-degree bridge, the original-plane
surjectivity step, the strict grouped finite-end budget, the Riemann--Hurwitz
accounting, and the degree-one inverse consumer are correct under the stated
hypotheses. The result is an exact conditional interface, not a source-uniform
JC2 obstruction.

`REVIEWED SCOPE:` Sections 1--6 of the candidate, including the projective
valuation adapter and the named exact controls.

`FIRST BAD BRIDGE:` None inside that chain. The first unsupported mission-level
implication is the universal source conclusion `I_P != (1)` or `nu(P)=1`.

`REPLACEMENT ARGUMENT:` No mathematical replacement is needed; the only repair
is the explicit Chevalley/etale-openness and generic-base-change sentence
recorded below.

`CONDITIONAL SUFFIX:` The Section 7 source-uniform target/nonvanishing consumer
and any positive native-pencil output remain conditional.

## Frozen inputs

The reviewed committed base is `HEAD=4ce3a379499a7f3567a2849493c18c2b62cb7974`;
the candidate was introduced at `2cb7b1cea3dbaf59888e266a3f7ceda262959640`.
The candidate and load-bearing named inputs have these SHA-256 digests:

| input | SHA-256 |
|---|---|
| `time-pole-degree-and-missing-sheet-budget-20260919.md` | `884a8b3571f79983303e9787d056f6e5b3dc6fcd97d3e7e7f7a52bbf6961a8ac` |
| `resonant-separable-and-global-cutoff-20260919.md` | `63fa8f2ac4c9dedac14da237180b920efbe531b9ba580ae0365253b084c514` |
| `check_resonant_global_boundary.py` | `7d22140cc42cb47f5e422db2eb7b3745129a30f12c53cd5c367daab1ab510361` |
| `target-annihilator-and-specialization-20260919.md` | `d596395b24c88e82776e6103866ff5d7e865b53ae153c57b5bad735fabfae66c` |
| `check_target_class_certificates.py` | `edb01d761cd68015dfdce4f5f40aca558952ba3054ca4b8f5e951b46b5803233` |
| `target_class_certificates.py` (imported) | `75dddf0f36658fd324e17854b53fbcf379040a4f0495327c795ea8ae64fe3e87` |
| `native_mate_pencil.py` (imported) | `68f062d7190c07ba2c562905bdb5eb7dc5f22fb437830b84d53f94e999ec5d8a` |
| `check_resonant_obstruction_compiler.py` (imported) | `1c1e227666423a79d7f99444d8d1045fde5701b21c405f84205d36826cbbd266` |
| `smooth-family-global-mate-obstruction-20260919.md` | `7f91497f41864fc5665642f20f4d9466f8a7db38dd3acfa725a78d4aa79a929c` |
| `check_global_mate_descent_family.py` | `d9d502ad87fd72418aaf570139d061edc526d9e72aceae54d974e0e0aa7cdab3` |
| `keller-fiber-degree-obstruction-20260909.md` | `27c02866eb14efabea732a188af24a5ddd36e090daf4e027f3dbe7aa1517ba56` |

At the start of review the only pre-existing worktree patch was an unrelated
`PLAN.md` edit, with binary patch digest
`ab37e676c203c5f61a950bc29b11d09cef1b9757475cea9c2d6ad4473a0b270b`; it was
preserved and excluded from the mathematical input.

## Audit evidence

1. On a smooth geometrically integral generic fibre, geometric integrality
   makes the constant field of `L/K` equal to `K`. Hence the kernel of the
   nonzero derivation `delta=J(P,-)` is `K`, and `delta R=1` gives
   `dR=eta`. In characteristic zero a pole of `R` of order `m` gives a pole
   of `dR` of order `m+1`, while a regular `R` has regular differential.
   Thus `(R)_infinity=E` and the degree of the map `R:Cbar -> P1` is
   `deg(E)=nu`; for `R=Q/kappa` this is exactly
   `[C(x,y):C(P,Q)]=nu`. No polynomial-degree or guessed-mate-degree
   substitution occurs.

2. For a polynomial Keller pair, nonzero constant Jacobian gives an etale,
   quasi-finite, dominant map. If a target curve had a dense open omitted,
   a component of `h(P,Q)=0` would map quasi-finitely and dominantly onto
   that curve, contradicting the omission. Together with Chevalley
   constructibility (and, in fact, etale openness), this makes the image
   cofinite in the target plane. The finite complement does not meet the
   geometric generic `P`-line,
   so `Q:X_(Kbar)->A1_(Kbar)` is surjective; etaleness is inherited.

3. For every finite value `a`, the proper degree-`nu` map `Cbar -> P1` has
   at least one unramified point over `a` in the affine fibre. Consequently
   the boundary contributions satisfy
   `sum_{R(beta)=a} e_beta <= nu-1`, including all conjugate branches.
   Removing the pole fibre and applying Riemann--Hurwitz gives
   `sum_(B_fin)(e_beta-1)=nu+2g+b_p-2`, hence the displayed bound by
   `b_f*(nu-2)`. In particular the `nu=2` exclusion and the `B_fin=empty`
   degree-one conclusion follow exactly.

4. In the one projective chart, `eta=-sigma^(D-3)d sigma/F` and
   `ord(d sigma)=ord(sigma)-1` give
   `ord(eta)=-c-1`, so `c<0` has finite local degree `-c` and must obey the
   strict budget. The branch/critical-curve distinction in the candidate is
   correct; `I_primary` cannot be substituted without a separate transport
   proof.

5. If the field degree is one, a denominator factor `h(P,Q)` would map a
   source curve into the finite target set `{h=A=0}`, contradicting
   quasi-finiteness. Both inverse coordinates are therefore polynomial, and
   algebraic independence supplies all four inverse identities. The consumer
   remains conditional on having an actually reconstructed polynomial mate.

Independent replay of the named controls passed:

* `python3 research/r30-general-polar-rules/check_resonant_global_boundary.py`:
  `PASS exact controls` (5 compatible separable truncations, 9 incompatible
  rows, mixed/b=1/residue controls, 19 projective branch controls).
* `python3 research/r30-general-polar-rules/check_target_class_certificates.py`:
  `PASS_EXACT_CONTROLS` (7 synthetic, 5 minor-ratio, 3 native-source, 9
  specialization, and 3 explicit scope-rejection cases).
* `python3 research/r30-general-polar-rules/check_global_mate_descent_family.py`:
  `PASS smooth-family local/global mate controls` (70 Laurent systems and the
  displayed resonant descent controls).

These finite checks validate the advertised controls only; they do not prove
the generic-curve normalization or any all-source statement.

## First unsupported bridge and scoped repair

There is no invalid load-bearing implication inside the reviewed curve/plane
chain. The first unsupported bridge for the project mission is the stated
uniform conclusion that every remaining admissible minimal-RNS source either
has `I_P != (1)` or, on the polynomial-compatible locus, has `nu(P)=1`.
Neither the budget nor the controls prove this source coverage or uniform
target nonvanishing. The `I_P` consumer additionally remains conditional on
the upstream native-pencil/source theorem.

One exact expository repair should be retained when the candidate is next
edited: after the curve-image argument, explicitly say that Chevalley (or
etale openness) makes the image/coimage constructible (respectively open), so
“no omitted dense open on any curve” implies a finite complement; then state
that this cofinite open survives base change to the generic `P`-line. Also
state once that `ker(delta)=K` uses geometric integrality. These additions
make already-valid hypotheses visible and add no new theorem.

## Non-claims and reopening condition

This review does not promote a source-uniform budget violation, nonexactness,
nonzero target torsion, degree collapse, or JC2. The curve-only surjective
etale controls remain genuine limits, and the positive-genus family remains a
control rather than a plane Keller pair. Reopen the unresolved route only with
an actual source-to-generic-curve construction plus a proof of uniform budget
failure/target nonvanishing, or an actual degree-one polynomial mate and its
four verified inverse identities.
