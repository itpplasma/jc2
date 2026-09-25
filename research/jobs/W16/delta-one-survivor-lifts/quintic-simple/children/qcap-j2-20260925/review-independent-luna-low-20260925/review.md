# Independent review: quintic-simple Q cap and J2 root gate

**Disposition: Q-cap PASS; stated uniform J2 gate needs correction.** The
asymptotic coefficient argument correctly proves that, under R1, R2, and the
literal P-side `H^P_(p-2)` cap, the Q-side `H^Q_(q-2)` top cancellation is
automatic. The first invalid bridge is the displayed J2 right-hand side: it
omits a factor `h-1` from `[z]B^(h-1)`. Thus the `F2` and gate as printed are
not the exact same-pair J2 condition when `h>2`. The correction preserves the
same root divisibility exponents and the same unresolved status.

## Frozen inputs and scope

Audited the packet against its `freeze.json`, the reviewed R2/P-cap result and
review, the two-root first-row result, and the cited delta-one and resonant
simple-root hostile controls. The freeze hashes for all mathematical inputs
and artifacts match the files in this workspace; the base commit recorded by
the freeze is `c8d7a6242c18bb60aed82d528b612e6ab1519f2f`, and its worktree patch
digest is retained in `provenance.json`. Current workspace HEAD has advanced;
review uses the explicit frozen hashes, not that later HEAD.

The scope remains conditional on the selected `q_chart=1,n=3,beta=s`
carrier, `rho=(s-a)^5(s-b)` with `a!=b`, even `d>=4`, coprime `h,k>=2`,
`p=dh`, `q=dk`, unchanged marked coordinate `s`, and one same pair with
`kappa!=0`. No root is identified with `s=0`. Nothing here admits the chart or
transfers the claim to an actual source.

## Uniform Q-cap calculation

Let `r=k/h=q/p` and denote the infinity expansions as in the packet. From
`H^P_(p-2)`, the coefficient of degree `3p-1` in
`s^4 A2-(p-1)s^2 A1+binom(p,2)A0` is
`alpha*binom(p,2)*(a2-2*a1+a0)`, so `a2=2a1-a0`. Therefore, with
`e=a1-a0`,

```text
A1/A0 = p*s^-2*(1+e/s+O(s^-2)),
A2/A0 = binom(p,2)*s^-4*(1+2e/s+O(s^-2)).
```

R1 gives `B1/B0=r*A1/A0=q*s^-2*(1+e/s+O(s^-2))`. Substituting in R2 gives

```text
B2/B0 = [r*binom(p,2)+binom(r,2)*p^2]*s^-4*(1+2e/s+O(s^-2))
       = binom(q,2)*s^-4*(1+2e/s+O(s^-2)),
```

because `r*binom(p,2)+binom(r,2)*p^2=binom(rp,2)=binom(q,2)`.
For `B0=beta*s^(3q)*(1+b0/s+...)`, R1 also gives `b1-b0=e`.
The coefficient cancellation in `H^Q_(q-2)` requires the relative next
coefficient of `B2` to be `2*b1-b0=b0+2e`, exactly what the R2 expansion
supplies. This proof uses only expansions at infinity and is uniform in the
stated parameters.

For `k<h`, the reviewed parameterization is consistent: writing
`C=A1^2/A0` and `A2=((h-k)/(2h))*C+rho^((p-q)/2)K`, the singular `C/A0`
terms cancel in R2 and yield `B2=(k*beta/(h*alpha))*K`. The next coefficient
of `K` adjusts both P and Q second top caps together. The earlier R2 review
supports the polynomial/root and leading-coefficient claims of that
parameterization. No step supplies the globally determined `G2` or the
remaining rows.

## Correct J2 equation and both root orders

Use the exact coefficient law

```text
E_m = h*kappa*[z^(m-1)]B^(h-1).
```
At `m=2`, the right side is
`h*kappa*(h-1)*B0^(h-2)*B1`, since
`[z]B^(h-1)=(h-1)B0^(h-2)B1`. The packet instead displays
`h*kappa*B0^(h-2)*B1`; this agrees only in the special case `h=2`.

With the exact RHS, define

```text
F2_correct = N2 - h*kappa*(h-1)*B0^(h-2)*B1.
```
For `A0=alpha*rho^(p/2)` and `W=rho^((w-2)/2)`, direct differentiation
still gives

```text
(w-2)A0'G2-p*A0*G2' = -p*A0*W*(G2/W)'.
```
Thus J2 implies
`(G2/W)'=F2_correct/(p*A0*W)`. At `a`, the orders of `(A0,W)` are
`(5p/2,5(w-2)/2)`; at `b`, they are `(p/2,(w-2)/2)`. Since polynomial `G2`
allows poles of `G2/W` of order at most `ord(W)`, its derivative allows at
most `ord(W)+1`. Therefore the corrected exact necessary gate is

```text
(s-a)^(5p/2-1) * (s-b)^(p/2-1) divides F2_correct.
```

Both orders and exponents are correct. The packet's divisibility exponents
remain valid after replacing its `F2` by `F2_correct`. This is only a
necessary condition; it does not prove the forced `G2` satisfies J2, nor a
contradiction. For `h=2`, the printed and corrected versions coincide; for
the full scope `h>2`, the omitted scalar changes the polynomial being tested.

## Hostile controls and verifier

The unbounded delta-one control is explicitly a `kappa=0` control, so it
cannot witness or refute the retained nonzero-J condition. The reviewed
resonant simple-root prefix control is for a different one-root profile; its
own review confirms that the chosen extension passes the first off-line
support test but then fails a later global power coefficient and a Jacobian
coefficient. Neither transfers to this quintic-simple two-root branch.

Ran the requested `verify_qcap.py`: it passes its exact SymPy sample
`(d,h,k,a,b)=(4,3,2,2,5)` and mutated-`K` control. This verifies only that
sample's R2 and four stated literal top membership rows. Since its sample has
`h=3`, it does not check J2 and does not detect the missing factor in that
separate displayed equation; the verifier is not evidence for uniformity.

## Review boundary

No defect was found in the uniform P/Q top-cap coupling. Correct the J2 RHS
and `F2` definition by inserting `(h-1)` before using the proposed root gate.
The first unresolved bridge remains whether the `G2` forced by the same full
power array satisfies corrected J2, followed by all later `R_m`, `J_m`, lower
literal membership rows, ordinary-`t` endpoints, and actual chart/source
admission. No full pair, uniform obstruction, W16 promotion, or JC2 conclusion
follows.
