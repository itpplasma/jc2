# Independent Luna MAX proof audit: weighted-Wronskian rigidity

Requested reviewer provenance: **gpt-6-luna, MAX reasoning**. Serving identity
was not independently queried. This is a proof audit of the frozen conditional
theorem, not a promotion of the open W16 or JC2 status.

## Verdict

**PASS WITH SCOPE** for the all-degree theorem and the complete pure-power
consequence. The result is conditional on the actual-source equation
`n P Q_x - m P_x Q = c(y)` in a monic source frame. The first producer
`W in C[y]` for an arbitrary hypothetical noninverse remains unproved; the
candidate correctly supplies an actual Keller automorphism for which `W`
depends on `x`.

One wording clarification is advisable in the zero-parameter discussion:
when `G` is allowed to have coefficients in `C[y]`, its parameter space is
not literally a finite-dimensional variety. The stated positive-dimensional
conclusion is valid: for `d>=2`, even the subfamily with `G in C[x]` is an
affine family of dimension `d-1`. An exact replacement is given below.

## Frozen inputs

The candidate is frozen at base `013371f5291c403b805660458b49615d14faf659`;
that commit resolves in the repository. Candidate/result SHA-256 is
`e33c70debcca17885c8bd4e22db1567df8a2e08b2e4e0949070c329fe7cd8929`; its
addition-patch SHA-256 is
`faec9f115d047f16f35cb20f2fd8b81eab8bc6bdbb6f22633186e4af0b912a23`.
All six paths and hashes recorded by `freeze.json`, including the verifier,
contract, graph, and local 2025 PDF, recomputed exactly. The 2025 paper is
non-load-bearing here; no theorem from it is used in this review.

## Proof reconstruction

**Depression.** If the coefficients of `x^(n-1)` and `x^(m-1)` are `a(y)`
and `b(y)`, the coefficient of `x^(n+m-2)` in `W` is `m a-n b`. It must
vanish because `W=c(y)`, so `b=m a/n`. The common source change
`x_old=x-a(y)/n` removes both terms, has polynomial inverse and determinant
one, and changes `W` only by composition with the source change. Thus it
preserves `c(y)`, both x-degrees, and the Keller Jacobian. This is a legal
change of the actual polynomial source, not a cover-coordinate replacement.

**Infinitesimal rigidity.** Work over any characteristic-zero field `F` with
depressed monic `P,Q in F[x]`, degrees `n,m>=2`, and `W=c in F*`. A common
factor would divide `W`, so `P,Q` are coprime. Put `w=n+m-1` and
`H=P^m/Q^n`. At infinity,
`P Q=x^(w+1)(1+O(x^-2))`, `H=1+O(x^-2)`, and
`H_x/H=-c/(P Q)`. Formal integration gives
`log H=(c/w)x^-w+O(x^(-w-2))`.

For any variations `deg p<=n-2`, `deg q<=m-2` with `delta W=0`, set
`D=delta log H=m p/P-n q/Q`. Then `D=O(x^-2)`. Differentiating
`H_x/H=-W/(PQ)` in the variation gives
`D_x=c(pQ+Pq)/(PQ)^2=O(x^(-w-3))`, since `deg(pQ+Pq)<=w-1`.
The integration constant in `D` is zero from `D=O(x^-2)`, hence
`D=O(x^(-w-2))`. But

    delta H/H_x = -P Q D/c = (n P q-m Q p)/c

is a polynomial in `x` and is `O(x^-1)` at infinity. It is therefore zero.
Coprimality and the strict degree bounds then force `p=q=0`. This fills the
formal-order bridge; no finite-rank test or cutoff is being used.

**Euler variation and Jacobian.** Over `F=C(y)`, the variations
`p=w c P_y+c'(xP_x-nP)` and
`q=w c Q_y+c'(xQ_x-mQ)` have the required strict degree bounds because the
pairs are depressed and monic. The `y`-variation contributes `w c c'` to
`delta W`; the normalized x-scaling contributes `-w c c'`, so `delta W=0`.
Rigidity yields
`w c P_y=c'(nP-xP_x)` and
`w c Q_y=c'(mQ-xQ_x)`. Substitution into the source Jacobian gives
`J_xy(P,Q)=-c'/w` with the stated convention
`P_x Q_y-P_y Q_x`. This is an identity in the original polynomial ring.

For a nonzero lower coefficient `A_i(y)` at x-exponent `n-i` or `m-i`,
coefficient comparison in the same identities gives
`w c A_i'=i c'A_i`. Thus `A_i^w/c^i` is a nonzero constant. If `c` has a
root of multiplicity `r`, then `w | i r`. Since `2<=i<=max(n,m)<w`, all
root multiplicities of `c` are divisible by
`ell=w/gcd(w,i)>=2`; over `C`, `c=gamma h^ell`. At least one such lower
coefficient is nonzero when `c!=0`, since `P=x^n,Q=x^m` would give `c=0`.
Thus nonconstant `c` has no simple zero. If `J` were a nonzero constant,
`c'=-wJ` would make `c` linear with a simple zero, a contradiction. If
`c` is constant nonzero, the identity instead gives `J=0`.

When `c=0`, the equation says `(Q^n/P^m)_x=0`; monicity gives
`Q^n=P^m`. With `d=gcd(n,m)`, unique factorization and monicity give
`P=G^(n/d), Q=G^(m/d)`, with `G` a monic degree-`d` polynomial over
`C[y]`; its coefficients lie in `C[y]` by integrality and normality of
`C[y]`. Hence `J=0`. The nonzero-c tangent argument is not applied to this
fiber.

**Pure-power formal consequence.** Let `R_0=Q-C^m`. Since `P=C^n`, the
Wronskian is exactly
`n C^(n-1)(C (R_0)_x-m C_x R_0)`. Under
`R_0=y x^(1-n)+O(x^-n)`, this has Laurent expansion
`-n w y+O(x^-1)`. It is also a polynomial in `x`; therefore it is exactly
`-n w y`, a nonzero linear polynomial with a simple zero, forbidden by the
proper-power conclusion. No degree bound, gcd restriction, or truncation of
the Wronskian is used.

If instead `R_0=O(x^-n)`, the same exact identity is `O(x^-1)` and polynomial,
so `W=0`. The common-power classification above gives
`C=G^(1/d), P=G^(n/d), Q=G^(m/d)` for depressed monic degree `d` `G`.
For `d>=2`, the constant-coefficient choices `G in C[x]` already form a
`C^(d-1)` subfamily; allowing coefficients in `C[y]` only enlarges it.
Thus the zero fiber is positive-dimensional and nonzero-parameter rigidity
does not prove finiteness of the whole family. Suggested wording:
“Already the subfamily with `G in C[x]` is a `(d-1)`-dimensional affine
family; the full polynomial-coefficient family is larger.”

## Scope, edge cases, and controls

The hypotheses `n,m>=2` are essential to the strict variation degrees and to
the exclusion. The candidate's boundary control `P=x, Q=x^3+y` has
`J=1` and `W=-3y`, so the conclusion does not extend to a degree-one
component. The automorphism `P=x^2+y, Q=P^2+x` has `J=-1` but
`W=2y-6x^2`; it confirms Kellerness alone does not supply `W in C[y]` in
a preselected frame.

The bounded verifier passed its exact proper-power, source-change, tangent,
zero-W, and boundary controls. Those computations are corroboration only;
the universal assertions above follow from the formal proof. The candidate
proves neither a source selector forcing `W in C[y]`, nor a W16 terminal,
nor JC2. The complete primitive W16 R/B complement and unrestricted JC2
remain open.
