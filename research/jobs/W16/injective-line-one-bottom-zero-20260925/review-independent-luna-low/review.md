# Independent review: injective-line closure of the W16 branch

**VERDICT: PASS WITH SCOPE.** The frozen packet gives an injective restriction of the same polynomial Keller map to the actual affine source line `t=0`. Gwoździewicz Theorem 1.1 applies with its stated hypotheses. The resulting automorphy contradicts `P,Q in I subset T` because `s=1/u` is not in `T=C[u,c]`. No invalid bridge was found in this one-bottom-zero stratum.

## Frozen inputs and provenance

The candidate base is `107132bda1cfc9f85fab2b3e7a4468c36c4b3212`, equal to checkout `HEAD` during review. Candidate result SHA-256 is `e61cc4acc768ae8e2b57edb368d80bd035d2b303e121b2145b75a95ae87d307c`; its single-file patch SHA-256 is `ddff4480c8f5eefcb1ad2abe2db0c645c11d5d57ed287834e0826100b204862a`. Both match the candidate `freeze.json`. All input hashes listed there were checked and match, including the coefficient packet and its prior review, the q=1 chart result and review, `docs/literature-statements.yaml`, and the primary PDF. The complete hash record is in `provenance.json`.

## Reconstruction of the bridge

The selected chart specification gives the common function field and rings

```text
S=C[s,t],  T=C[u,c],  u=1/s,  c=s^3*t+s,
I=S intersect T=C[t,st,s^2*t,c].
```

The earlier one-bottom-zero packet concerns one unchanged pair `P,Q in I` with `J_(s,t)(P,Q)=kappa in C*`. Its exact constant Jacobian row in the orientation `a_0=0` yields `a_1=alpha in C*` and `b_0=beta*s+gamma_0` with `beta in C*`. Therefore, on the literal source line `L=V(t) subset Spec S`,

```text
(P,Q)(s,0)=(0,beta*s+gamma_0).
```

This is injective on `L`: equality of the second coordinates forces equality of `s`, since `beta` is nonzero. This is a line in the original source plane with parameter `s`; it is not the chart divisor `uc=1`.

The primary PDF states Theorem 1.1 for a polynomial map `H:k^2 -> k^2` over algebraically closed `k` of characteristic zero, with `Jac H in k*`, injective restriction to one line, and concludes that `H` is a polynomial automorphism. Taking `k=C`, `H=(P,Q)`, and `L=V(t)` meets those hypotheses exactly. Hence `C[P,Q]=S`.

Since `P,Q in I subset T`, this would imply `S=C[P,Q] subset T`, in particular `s in T`. But in the common field `s=u^{-1}`. The element `u` is a nonunit in the polynomial ring `C[u,c]`, so its inverse is not a polynomial there. Contradiction.

## Scope

This excludes only the stated one-bottom-zero orientation (and its reviewed output-swap counterpart) under the selected actual q=1, n=3, `beta(s)=s` carrier and reviewed `[3,1]`, `delta=1` profile. It does not close the `c2 != 0` branch, other profiles or charts, q>1, W16 generally, or JC2. No full coefficient-array existence or elimination is needed once the one-bottom-zero constant row supplies the source line.
