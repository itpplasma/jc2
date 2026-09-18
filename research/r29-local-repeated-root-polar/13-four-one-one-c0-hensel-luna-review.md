# Independent Luna Max review — R29 `[4,1,1]` `C0=0` filter

18 September 2026. **INDEPENDENT-PASS WITH EXPLICIT SCOPE.** Frozen base
`4a9c0aebdf862b4d857f2036549f6eff8b7edb4a`; candidate note/checker hashes
`4ffa6a132f8ecf4994f02f95f0da3efeb8fa30848819f8b4aee70a198b747545` and
`b6ab45c0ef9a5f02654987b5049d8e67c4d3923c9e148c100b4f60d5e7cca47f`.

The checker reruns successfully:

```text
PASS R29 [4,1,1] C0=0 position-honest Hensel chart
contact fingerprints: {2: (8,9), 3: (12,18), 4: (16,45),
5: (20,84), 6: (24,153), 7: (28,254)}
Q characteristic-zero legal system: [-1]:
```

The literal position-honest quadratic-cofactor family is reconstructed with
no source translation. The `v=s*w` chart restores the omitted
`s=v^2*z` chart-at-infinity branch, and `C1=2*b*rho, D0=b*rho^2` covers the
whole discriminant locus without dividing by `rho`. The `rho=0` branch is
separately bounded; the Hensel derivative is
`H_w(0,-rho)=-2*b*rho`. The required `I>=24` implies `nu>=17`, hence the
necessary system `P2=...=P7=0` on the legal divisor
`b*rho*e*(d^2-4e)*(rho^2-a)!=0`.

The expanded auxiliary equation is correct, and characteristic-zero `msolve`
output `[-1]` means no solution in the algebraic closure. The earlier
`C0=b^2/(4e)` branch is covered by the reviewed R29 note-04/06 controls,
including the `d=0`/`d!=0` split and bound `I<=14`; the earlier failure was
specifically the omitted `C0=0` chart. The only prose repair made after the
first review clarified that the `rho=0` total `I=9` is counted using the
`G=0` branches in the successive charts.

This is **EXACT-COMPUTATION-SCOPED** and independently reviewed for the
position-honest `[4,1,1]` `C0=0` chart in the normalized q=3, ell=0, r=2
packet-13 cell. It does not by itself claim unrestricted JC2 or any other
passport.
