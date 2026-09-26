# Independent review: simple-root delta-one survivor lifts

Status: **PASS WITH SCOPE**

Reviewed the frozen candidate for `W16/delta-one-survivor-lifts/simple-root` at base `a49fa8585de6c2513b23cbd4e6d954533e34fe73`. The base exists and is an ancestor of the observed checkout `bb3bd1a3ab9a2deb78917c37715110999ae7828f`. Candidate patch SHA-256 is `2ae4af554f0288d88550d2e15bddb6038f1a433bfd10ecefecda1ed1f3cbb994`; result SHA-256 is `bb1d9c221c7e6ddb7da25e76da73f9488287fb39ee136fc807bc7bfe3ed8b00f`, matching the packet freeze.

## Algebra audit

The R1 parameterization is correct. Since `D>=28`, the coefficient of `z` in `B^h-lambda*A^k` vanishes. Dividing R1 by `B_0^h=lambda*A_0^k` yields `B_1/B_0=(k/h)A_1/A_0`. The exact Jacobian row E1, together with the reviewed forced ODE, yields `G_1/G_0=(w/p)A_1/A_0+eta/sigma`. This uses the same pair's arrays and does not introduce independent first corrections.

For `x=s-a`, `ord(A_0)=mh`, `ord(B_0)=mk`, and `ord(G_0)=mL+1`. If `v=ord_a(A_1)`, polynomiality of B1 gives `v+m(k-h)>=0`. In G1, the X1 contribution has order `v+mL+1-mh`; the forced `eta/sigma` term is regular after multiplication by G0 and cannot cancel a negative-order term. Thus `v>=m(h-L)-1`. Polynomiality of A1 gives `v>=0`, so the asserted combined bound

```text
v >= max(0, m(h-k), m(h-L)-1)
```

is valid, including A1=0 under the stated infinity convention. The full first membership degree bounds retain the marked variable `s`; the argument does not silently replace it by `x`.

The Wronskian specialization is also consistent with the cited vertical-content criterion in its frozen scope. Here epsilon=1 and `ord_a(Xi_0)=1`; a content root would require order at least 2, so Xi1(a) is nonzero and Omega(a,z) has exact order D. At this non-content fibre neither output is identically zero. If `k r_A != h r_B`, the leading Wronskian term has order `r_A+r_B-1`, forcing the restricted degrees to sum to one. If resonant, the leading term cancels; exact order D implies `r_A+r_B<=D`, and coprimality gives `r_A=hn`, `r_B=kn`, hence `n<=d-1`. These are necessary fibre restrictions, not an exclusion.

The stated R2/E2 rows, full power identity, every Jacobian coefficient, and all literal H-membership rows have the correct same-array scope. The first-row assignment is explicitly only a compatibility check and does not pretend to solve those remaining equations. I found no sign, degree, or source-coordinate gap in the claims reviewed.

## Boundary

Pass applies only to the conditional selected `q_chart=1,n=3,beta=s` simple-root profile after the imported source-degree filter, with even `d>=6`, one unchanged pair and nonzero constant Jacobian. The nonresonant and resonant fibre cases remain open against the full R/J/H system. This review does not establish all-degree elimination, chart admission, other-chart transfer, source admission, universal W16 coverage, or JC2.
