# Independent review: corrected J2 gate on one quintic-simple slice

25 September 2026. **Verdict: PASS WITH SCOPE.** The fixed first/R2/top-cap/J1
assignment has no polynomial `G2` satisfying the corrected J2 equation. This
is a one-slice obstruction and does not exclude other assignments or the full
quintic-simple profile.

## Frozen input and exact slice

I reviewed the candidate frozen at base commit
`b0a75568590c51ad77e8bad553e75a6602b5c758`. Its result and verifier hashes
match `freeze.json`; the `candidate.patch` SHA256 matches the frozen worktree
patch digest. All nine frozen input hashes also match. The candidate verifier
ran successfully.

Use the stated assignment

```text
rho=(s-2)^5(s-5), d=4, h=3, k=2,
p=12, q=8, w=6, D=18, lambda=1,
A0=rho^6, B0=rho^4, G0=rho^3,
A1=12(s-2)^15(s-5)^3 s^16,
K=42s^20+1260s^19,
A2=A1^2/(6A0)+rho^2 K,
B1=(2/3)rho^-2 A1, B2=(2/3)K.
```

The roots are distinct and neither is the marked point `s=0`. Exact coefficient
substitution gives `R1=R2=0`; the inherited exact verifier passes the stated
four top P/Q cap rows and its mutated-`K` negative control. This confirms the
same coefficients are being used in the subsequent J1/J2 calculation.

## J1 and corrected J2 check

With the candidate's
`Z=(2(s-2)+3)/(27(s-2)^4)` and
`G1=(w/p)rho^((w-p)/2)A1+G0 Z`, direct substitution in the J1 left side
gives

```text
E1 = h*kappa*B0^(h-1),   kappa=-2.
```

Thus the assignment has nonzero Jacobian constant. The corrected coefficient
is
`h*kappa*[z]B^(h-1)=h(h-1)kappa B0^(h-2)B1`; here it equals
`-12 B0 B1`. Direct extraction from the B jet agrees. The earlier expression
without `(h-1)` would be `-6 B0 B1` and is not used.

Using this corrected right side, exact expansion yields

```text
ord_(s=2)(F2_correct)=14,
ord_(s=5)(F2_correct)=2.
```

The leading coefficients are respectively
`-208735410585600` and
`120271149091422557830810546875000`, confirming both orders are exact.
For `W=rho^((w-2)/2)=rho^2`, J2 requires
`(G2/W)'=F2_correct/(p A0 W)`. If `G2` is polynomial, the derivative on the
left has pole order at most `ord_root(W)+1`; hence the right side requires
`ord_root(F2_correct) >= ord_root(A0)-1`. The resulting bounds are `29` at
`s=2` and `5` at `s=5`, while the actual orders are `14` and `2`. Both fail,
so no polynomial `G2` satisfies J2 for this fixed assignment.

The candidate's normalized identity is consistent with this calculation:
under R1, J1 and `p+q+w-2=hq`, the corrected residual is `M'+T M` after
division by `A0 G0`, and integrating the J2 differential equation gives
`G2=(G0/p)M+C W`. This is only the J2 solution family; it does not make that
value equal to the power-row coefficient.

## Conditional high-row coupling and boundary

For a completed common-power array, `D+2=p+q=20`, and the `z^20` coefficient
of `B^h-A^k` is the polynomial `G2`. Reversing the finite arrays identifies
it with `[u^(w-2)](Bvee^h-Avee^k)`, where `w-2=4`. The generic coefficient
identity checked by the verifier is correct. Thus any completion of this
exact prefix would still need a polynomial `G2`, which the J2 gate rules out.
This is a conditional coupling statement; the missing bottom coefficients
are not constructed here.

Boundary: one exact nonzero-`kappa` assignment only. The bottom ordinary-`t`
endpoints, remaining H rows, other first/R2/top-cap assignments, other
profiles, and source/chart admission remain open. No full pair, profile-wide
obstruction, W16, or JC2 conclusion follows. I did not use the superseded
uncorrected J2 right side as evidence.
