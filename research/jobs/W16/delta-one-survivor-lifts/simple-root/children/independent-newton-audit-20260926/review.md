# Independent Luna review: simple-root Newton-support exclusion

26 September 2026. Reviewer: **gpt-6-luna**, spawned independently for this
capsule. This review reconstructs the proof from the frozen candidate and the
listed exact-system source; it does not rely on the prior Astra verdict.

## Verdict

**PASS, conditional on the stated local same-array hypotheses.** No first bad
bridge found in the full finite-array identities, Newton-support argument,
single translation, polynomial extension, or residue contradiction. The
argument accommodates arbitrary nonzero local units and both fibre
alternatives. It does not depend on an `A_1` valuation.

The source specialization at an actual simple root has, for `x=s-a`,
`r_source=c x^m` with `c≠0` and `S=x`. It therefore supplies leading orders
`ν=mh`, `μ=mk`, and `ρ=mL+1`, with nonzero leading coefficients. Higher
terms of the local units fall within the theorem's stated `O(x^(e+1))`
allowance. The proof keeps the same `P,Q` and their full arrays throughout.

For `r>1/2`, the right side of `R` is strictly above the common weight of
`B^h` and `A^k`, since `Dr+ρ−hμ=D(r−1/2)>0`. In `E`, the forcing is above
the possible left-side weight by `r`. Weighted Euler identities therefore
give the stated ratio relation. The UFD step is valid because all three
initial forms are monic in `x` after scalar normalization; the exponent
relations and `gcd(ρ,m)=1` give a common monic power with linear base
`T=x+f(z)`. Weighted homogeneity forces `f=bz^n`; a nontrivial extra face
and `r>1/2` imply `n=1,r=1`.

The shift `x=y-bz` preserves `R,E` exactly. It removes the full lowest face,
so the new finite support has maximum below one; if that maximum exceeded
one-half, the same argument would force it to equal one. Thus after at most
one shift, every term satisfies the support bounds, including the boundary
`r=1/2` case. The substitution `y=Yz^2` then extends the unchanged `P,Q`
to `C[Y,z]`.

The polynomial one-form `P dQ−κs dt` is closed and has a polynomial
primitive. On `Y=0`, its exact differential has zero residue; the
polynomial differential from `P̃ dQ̃` also has zero residue. The remaining
residue is `−κb`, so `b=0`. The two fibre restrictions then lie in
`C[z]∩C[z⁻¹]=C`, forcing both `t`-derivatives to vanish on `s=a`, contrary
to `κ≠0`.

## Scope and limitations

This is a conditional exclusion for the dispatched simple-root profile. It
does not establish source/chart admission, cover multiple-only roots, or
transfer to `δ≥2` or `q>1`. No exact pair or broader W16 conclusion follows.
The decisive mathematical falsifier would be a same-array counterexample to
the support lemma or an error in the simple-root source-to-leading-array
adapter.

## Checks and frozen inputs

I ran the required command
`python3 scripts/proof_context.py job W16/delta-one-survivor-lifts/simple-root`;
it returned state `narrowed` and identified this candidate and its evidence.
I also checked the frozen bytes with `sha256sum`. I did **not** run the
candidate's bounded SymPy verifier; this verdict is a manual proof audit,
not an oracle result.

The frozen candidate's `result.md` hash is
`9b0a79e49bc47af15ae5da7c16d8888f959a1e1952d6137c388078056acd6977`;
the exact-system source
`research/jobs/W16/strict-delta-one/strict-membership/result.md` hashes to
`7c80b8270331c9b4573b4feb77665400b50f4b26564fa9b39ce0f3c2c27ccc39`.
The frozen base is `8d79d4c75b1371c08145689836c485408e20c8ab` and the patch
hash is `7685fb11f028b54131eaec6fbc40fecc423b54843b0b8c03972f262b157b13ac`.

The prior Astra review records candidate hash
`37f87684d0fd629396da7876f4379ef0ba160d11947938f2f2317bb2e70e2470`,
which differs from the frozen output hash above. This review directly audited
the frozen output hash `9b0a…6977`; it can serve as a fresh independent Luna
review of that exact candidate. No commit or promotion was performed.
