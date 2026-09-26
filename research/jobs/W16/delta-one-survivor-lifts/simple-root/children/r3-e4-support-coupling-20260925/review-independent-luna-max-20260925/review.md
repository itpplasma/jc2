# Independent Luna Max review: R3/E4 support coupling

**Disposition: FAIL as stated.** The exact m=3 coefficient calculations and
the support-row determination of `A4(a)` are correct in the stated
root-Taylor scope. The claimed exclusion of `ord_a(A1)=m+2` for every
`m>=6` drops an `A3(a)G0'` term at the boundary `m=6`. The displayed rows
prove that exclusion for `m>=7`; they leave the `m=6` branch unresolved.
This is a defect in the proposed narrowing, not a counterexample to the full
same-array system.

## Frozen inputs and reproduction

The target freeze names base commit
`a2439b1f3295be1737734ebc637f3e85ab535f2e`; that commit exists. Every frozen
input and output hash matched, including `candidate.patch`, whose digest also
matches `worktree_patch_sha256`. Checkout HEAD during this review was
`1e0db1fc619bca03d36108f88b1373222bbe8de7`. The exact command
`python3 research/jobs/W16/delta-one-survivor-lifts/simple-root/children/r3-e4-support-coupling-20260925/verify_coupling.py`
exited 0. Its `m>=6` test fixes `A3=0`, which is the omitted case identified
below.

## m=3 root coefficients and support row

With `p=12`, `w=8`, `A0=alpha*x^6`, `B0=beta*x^9`, `G0=gamma*x^4`,
`A1=c1*x^4+...`, and `G1=g2*x^2+...`,
`g2=2*gamma*c1/(3*alpha)`. Direct extraction from the exact rows gives

```text
E2[x^5] = 36*alpha*g20 + 4*gamma*c1^2/alpha - 24*gamma*c2,
E3[x^3] = 24*c1*g20 - 4*gamma*c1*c2/alpha - 36*gamma*a30,
E4[x]   = 12*c2*g20 - 12*gamma*c1*a30/alpha.
```

These equations have the stated solution
`c2=c1^2/(3*alpha)`, `g20=gamma*c1^2/(9*alpha^2)`, and
`a30=c1^3/(27*alpha^2)`. Substitution into the exact R3 formula gives
`B3[x^3]=35*beta*c1^3/(144*alpha^3)`. In `E4[x^3]`, the `(i,j)=(4,0)`
term contributes `-32*gamma*A4(a)`. The support equation therefore solves
for `A4(a)`; with the other unused local coefficients set to zero it gives
the value displayed in the result. It does not force `gamma=0`.

For the other m=3 survivor, `ord(A1)>=5` or `A1=0`, the stated E2[x^5]
and E4[x] equations force `c2=g20=0`, and E3[x^3] then forces `a30=0`.
These are local necessary-row calculations only. They neither supply a full
array nor test literal membership.

## Uniform valuation cut and the m=6 boundary

Using the previously reviewed `ord(A1)>=m+2` or `A1=0` and
`ord(A2)>=2`, the E2 coefficient at `x^(m+2)` correctly forces
`c_{2,2}=0`. For `m>=5`, E2 at `x^(m+3)` then correctly forces
`c_{2,3}=0`. In the branch `ord(A1)=m+2`, put
`c1=[x^(m+2)]A1!=0` and
`g3=gamma*(m+1)*c1/(2*m*alpha)`. E2 at `x^(m+4)` correctly gives

```text
(2m-5)*(-2*(m+1)*gamma*c_{2,4}+(m-1)*c1*g3)=0,
```

so `c_{2,4}=(m-1)*c1^2/(4*m*alpha)!=0`.

For `m>=7`, the `A3*G0'` term in E3 starts at order `x^m`, above `x^6`.
Thus E3[x^6] is exactly `2*(5-2m)*c_{2,4}*g3=0`, a contradiction.
At `m=6`, however, `G0=gamma*x^7`, `p=24`, and `w=14`, so the
`(i,j)=(3,0)` term of E3 contributes at order six. Since the E3 right side
`2*kappa*B2` starts at order ten after `c_{2,2}=c_{2,3}=0`, the exact row is

```text
E3[x^6] = -14*c_{2,4}*g3 - 147*gamma*A3(a) = 0,
```

not just `-14*c_{2,4}*g3=0`. It determines
`A3(a)=-2*c_{2,4}*g3/(21*gamma)`, a nonzero value compatible with this
coefficient equation. No earlier displayed row fixes `A3(a)`. The verifier
sets the fourth entry of its `m>=6` `Atest` to zero, suppressing this term.
Consequently the packet does not establish the exclusion at `m=6`.

The `A1=0` branch is correctly left open: then `B1=0` and
`G1=(eta/sigma)*G0`; E2's same low coefficients force
`c_{2,2}=c_{2,3}=0` in the stated range, but the `v=m+2` contradiction
does not apply. For `m>=7`, the supported conclusion is therefore
`ord(A1)>=m+3` or `A1=0`; at `m=6` these rows leave `ord(A1)=8` unresolved.

The auxiliary m=4 split also needs one omitted row to justify the verifier's
`A3=0` specialization: after `c_{2,2}=0`, E3[x^4] forces `A3(a)=0`.
That repairs the E4[x^2] reduction there, but the verifier itself does not
derive it.

## Scope

All calculations retain arbitrary marked `a`; `x=s-a` is local Taylor
notation. The valid conclusions concern only the same polynomial arrays in
the selected `q_chart=1,n=3,beta=s`, `h=2,k=3`, even `d=2m>=6` carrier.
No membership rows, full-array termination, chart/source admission, or W16
conclusion is established. To retain the uniform narrowing, the packet needs
a new exact argument controlling `A3(a)` at `m=6`; otherwise state the
valuation exclusion only for `m>=7` and leave that boundary branch open.
