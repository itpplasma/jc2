# Independent review: Gwozdziewicz one-line consumer

Status: **PASS WITH SCOPE**

Reviewed the theorem-sized adapter at `research/jobs/W16/delta-one-survivor-lifts/simple-root/injective-line-consumer-20260925/result.md`, frozen by its adjacent `freeze.json`. The frozen result, patch, base simple-root result, and local primary PDF hashes are recorded in `provenance.sha256`. The simple-root result itself cites its earlier independent review of the strict Wronskian/content calculation; I read that review and the corresponding vertical-content source result/review for the scope of the reused fibre assertion.

## Independent bridge audit

The selected source is exactly `S=C[s,t]`, so `L_a=V(s-a)` is an actual affine source line, parametrized by its source coordinate `t`. No chart coordinate is substituted for `t` or `s` in the line argument. Restricting the unchanged polynomial pair `(P,Q)` to this line gives a polynomial map from that line to `C^2`; the cited theorem requires only that its restriction be injective and that the full source Jacobian be a nonzero constant.

The cited Gwozdziewicz Theorem 1.1, checked against the local arXiv v1 PDF, has exactly those hypotheses over an algebraically closed characteristic-zero field. Its conclusion is a polynomial automorphism of the affine source plane. The PDF’s proof straightens an embedded image of the line and applies Lemma 2.3; this is consistent with using an actual source line, not a curve in a compactification or a chart-boundary divisor.

The contradiction is literal. If `(P,Q)` is an automorphism, then `C[P,Q]=C[s,t]=S`. Since both outputs lie in `I=S intersect T`, they lie in `T=C[u,c]`, so `C[P,Q]` is contained in `T`; this would put `s` in `T`. In the selected embedding `u=1/s`, `c=s^3*t+s`, the element `s=1/u` is not in `C[u,c]` (it has a pole at `u=0` in the rational chart coordinates). Hence the automorphism conclusion is impossible under the selected carrier assumptions.

## Fibre-degree audit

The base simple-root result establishes that on `s=a`, both `A(a,z)` and `B(a,z)` are nonzero polynomials with positive finite orders `r_A,r_B` at `z=0`. It also establishes the specialized Wronskian `Omega(a,z)` has exact order `D=p+q-2`. If `k r_A-h r_B` is nonzero, the leading coefficient in the expansion

`Omega(a,z)=z^(r_A+r_B-1)((k r_A-h r_B)a_*b_*+O(z))`

is nonzero. Thus `r_A+r_B-1=D`; using `p+q=D+2` gives `(p-r_A)+(q-r_B)=1`. The expansions `P(a,t)=t^p A(a,1/t)` and `Q(a,t)=t^q B(a,1/t)` show these are their exact degrees as polynomials in the actual line parameter `t`. They are nonnegative integers, so one is one and the other zero. A degree-one coordinate restriction is affine with nonzero slope, and the paired map `t -> (P(a,t),Q(a,t))` is injective. Applying the line theorem therefore is valid.

The resonant case is correctly left open. There the leading Wronskian coefficient cancels, so the equality of orders does not follow; exact order only supplies the stated upper bound and common exponent. The packet explicitly limits the polynomial collision examples to a line-level degree-only control, and likewise limits the `E_0` example to one row. Neither is passed off as a full same-pair counterexample. The `V(t)` line is also a genuine source line, but no injectivity assertion for its restriction is made.

## Scope

Pass applies only to the nonresonant root-fibre alternative inside the frozen selected `q_chart=1,n=3,beta=s`, simple-root, even `d>=6` profile and its one unchanged pair, under the exact source and constant-J hypotheses. The literal chart-ring contradiction closes that alternative. The resonant alternative, full simple-root branch, full delta-one branch, W16, chart admission/transfer, and JC2 remain open. I found no invalid bridge in the claimed scoped exclusion.
