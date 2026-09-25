# Quintic-simple: the next Q cap follows from the P cap

25 September 2026. **Exact finite-prefix narrowing only.** Keep
`rho=(s-a)^5(s-b)`, `a!=b`, `delta=b-a`, even `d>=4`, coprime `h,k>=2`,
`p=dh`, `q=dk`, `w=d(hk-h-k)+2`, `D=d(h+k)-2`, the original coordinate
`s`, and one same pair with `kappa!=0`. The roots and full endpoint conditions
remain in the system.

## Uniform cap coupling

Use the reviewed R2 identity, derived directly from the `z^2` coefficient of
`B^h-lambda*A^k= z^D G` (here `D>2`):

```text
B2/B0 = (k/h)*(A2/A0) + binom(k/h,2)*(A1/A0)^2.
```

Write the leading and next coefficients at infinity as

```text
A0 = alpha*s^(3p)*(1+a0/s+O(s^-2)),
A1 = p*alpha*s^(3p-2)*(1+a1/s+O(s^-2)),
A2 = binom(p,2)*alpha*s^(3p-4)*(1+a2/s+O(s^-2)).
```

The literal `H^P_(p-2)` row is
`deg(s^4*A2-(p-1)*s^2*A1+binom(p,2)*A0)<=3p-2`. Its `s^(3p-1)`
coefficient forces `a2=2*a1-a0`. Also `R1` gives
`B1/B0=(k/h)*(A1/A0)`. Put `r=k/h=q/p` and
`e=a1-a0`. Then

```text
A1/A0 = p*s^-2*(1+e/s+O(s^-2)),
A2/A0 = binom(p,2)*s^-4*(1+2*e/s+O(s^-2)),
B1/B0 = q*s^-2*(1+e/s+O(s^-2)).
```

Substitution in R2 gives
`B2/B0=binom(q,2)*s^-4*(1+2*e/s+O(s^-2))`, using
`r*binom(p,2)+binom(r,2)*p^2=binom(q,2)`. If
`B0=beta*s^(3q)*(1+b0/s+O(s^-2))`, the Q-side row
`H^Q_(q-2)` requires the second coefficient of `B2` to be
`2*b1-b0`, where `b1=b0+e` follows from R1. That is exactly the
coefficient supplied by R2. Thus the P and Q second top caps are compatible
for every admissible `d,h,k,a,b`; the Q cap gives no new obstruction at this
order. This comparison never identifies either root with `s=0`.

For `k<h`, the same identity can be written directly as
`A2=((h-k)/(2h))*A1^2/A0+rho^((p-q)/2)*K`,
`B2=(k*beta/(h*alpha))*K`. It follows by exact coefficient extraction,
without importing a formula from another profile. The free next coefficient
of `K` that meets `H^P_(p-2)` is precisely the one meeting
`H^Q_(q-2)`.

## Exact sample and control

`verify_qcap.py` constructs the admissible sample
`(d,h,k,a,b)=(4,3,2,2,5)` with `rho=(s-2)^5*(s-5)`, `p=12`, `q=8`,
`w=6`, `D=18`, `A0=rho^6`, `B0=rho^4`, and
`A1=12*(s-2)^15*(s-5)^3*s^16`. It sets
`A2=(1/6)*A1^2/A0+rho^2*K`, `B2=(2/3)*K`, with
`K=42*s^20+1260*s^19`. Exact expansion verifies R2 and the literal
`H_(p-1), H_(p-2), H_(q-1), H_(q-2)` rows directly. The control changes
the coefficient of `s^19` in `K` by one: R2 still holds, while both second
H rows acquire a negative `u` power. Both marked roots remain distinct and
the membership coordinate remains `s`.

This sample checks only the R2/top-cap algebra. It is not a nonzero-J full
array witness and makes no endpoint claim. The exact-system requirement
`kappa!=0` is retained in the next row below; the zero-J control is not used.

## First remaining coupling

The next Jacobian row is

```text
(w-2)*A0'*G2 - p*A0*G2'
 +(w-1)*A1'*G1 -(p-1)*A1*G1'
 +w*A2'*G0 -(p-2)*A2*G0'
 = h*kappa*B0^(h-2)*B1.
```

With `W=rho^((w-2)/2)`, its first two terms in `G2` combine as
`-p*A0*W*(G2/W)'`. But `G2` is fixed by the same full power array:
`G2=[z^(D+2)](B^h-lambda*A^k)`, where `D+2=p+q`; it is not an
independent correction. More explicitly, put

```text
N2=(w-1)*A1'*G1-(p-1)*A1*G1' + w*A2'*G0-(p-2)*A2*G0',
F2=N2-h*kappa*B0^(h-2)*B1.
```

For a polynomial `G2`, the rational function `G2/W` can have poles at the
marked roots of order at most `ord(W)`. Since `J2` says
`(G2/W)'=F2/(p*A0*W)`, its numerator must therefore satisfy the exact
necessary root divisibility

```text
(s-a)^(5p/2-1) * (s-b)^(p/2-1) divides F2.
```

This is a coupled two-root J2 gate on the same `A1,A2,G0,G1,B0,B1`; it is
not yet a contradiction. The P/Q cap identity above does not establish that
the globally forced `G2` solves `J2`. The remaining `R_m`, `J_m`, all lower
`H^P_j,H^Q_j`, the ordinary-t endpoints, and actual chart/source admission
remain unresolved. No full pair, uniform obstruction, or W16/JC2 conclusion
follows.

The nearest hostile controls do not transfer: the exact unbounded
delta-one control satisfies all power and membership rows but has
`kappa=0`; the reviewed resonant simple-root prefix control passes its first
off-line support test but fails a later global power row and a Jacobian row.
Neither addresses this quintic-simple two-root branch.

## Provenance

The uniform coefficient comparison above is symbolic and exact. The adjacent
verifier uses exact SymPy rational arithmetic on one two-root sample and a
mutated next-coefficient negative control. Its sample is an arithmetic oracle,
not a uniform proof or an independent review. Input hashes and the base commit
are in `freeze.json`. No shared state, queue, proof graph, or plan file was
changed.
