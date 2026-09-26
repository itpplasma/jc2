# Independent Luna review: normalized sextic eigenpair exclusion

**VERDICT: PASS.** No unsupported bridge remains in the all-degree exclusion
for the exact normalized field. The conclusion is conditional on the separate
source-field reduction and excludes only the selected normalized field.

## Freeze and reviewed scope

The candidate, freeze, and jump-start inputs match their recorded SHA-256
values at review base `aa6cc7cd65e00568413750542a7ab5ff5b660eee`. Scope is the
rational Fisher adapter, the weighted derivation argument, the constant field
of its finite extension, and the weight-two/three Jacobian contradiction.
No JC2 or broader chart claim is included.

**FIRST BAD BRIDGE:** None in this normalized-field scope. Source admission
and the separate source-field reduction remain external hypotheses.

## Reconstruction

The adapter identities give `V(r)=p`, `V(p)=5p-6r+6r^2`, and
`J(r,p)=3/2`, together with the stated rational inverse for `t`. The
nonzero Jacobian proves algebraic independence; `L=K(x)`, with
`x^2=1/(r-1)`, and the odd valuation at `r-1` proves this is a quadratic
extension.

For `D=E+delta`, the unique representation `A(r,H)+qB(r,H)` follows from
`q^2=4r^3+H`. In `delta(g)`, the `q` part forces `A_r=0`; if `B != 0` has
`r` degree `n`, the remaining part has leading term
`(4n+6)B_n(H)r^(n+2)`. Thus `ker(delta)=C[H]` and
`im(delta) intersect C[H]={0}`. Weighted degree and the next-component
argument classify polynomial Darboux eigenfunctions as `cH^n`, with
cofactor `6n`; coprime numerator and denominator then give `K^D=C`.

Differentiating the monic minimal polynomial proves `L^V=C`: the
differentiated relation has degree below the minimal polynomial, so all
coefficient derivatives vanish; the coefficients lie in `C`, which is
algebraically closed. The adapter gives the stated `H6`, including
`H6(0,t)=3t+1/2`. The argument uses the injective inclusion
`C[x,t] -> L`, so polynomial data on `x=0` are not lost.

For nonzero `F2,F3 in L` with weights 2 and 3,
`F2^3/F3^2 in L^V=C^*`. Differentiating that relation yields
`dF2 wedge dF3=0`, contradicting a nonzero Jacobian. A zero member also
cannot give nonzero Jacobian.

## Boundary

**REPLACEMENT ARGUMENT:** None needed.

**CONDITIONAL SUFFIX THAT SURVIVES:** Once the source reduction admits the
same pair in this normalized field with weights 2 and 3, its ratio is
constant, contradicting nonzero Jacobian.

**UNNECESSARY DEPENDENCIES:** The optional irreducibility claim for `H6`
is not needed for the pair contradiction.

**NON-CLAIMS:** This does not verify source-field classification, source
admission, other charts, quartic exclusion, q>1, or unrestricted JC2.

The contradiction applies to the same source pair after the stated affine
coordinate changes, provided the separate source reduction admits that pair
in this normalized field with weights 2 and 3 and nonzero Jacobian. The
source-field classification and broader chart coverage are not part of this
review.

**REOPENING CONDITION:** Reopen if an adapter identity, the kernel/image
lemma, finite-extension constant-field argument, or source-ratio implication
fails under the exact hypotheses recorded in the candidate.
