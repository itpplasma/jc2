# Exceptional-root coefficient test for the collision pencil

26 September 2026. Consumer `W16_SCOPE_ASSEMBLY`. This continues the full
same-pair endpoint test; it does not prove the collision scheme empty.

Keep `m=deg_y(P)`, `n=deg_y(Q)`, `d=gcd(m,n)`, `m=d m0`, `n=d n0`,
and `a=alpha rho^m0`, `b=beta rho^n0` as in
`luna-followup-20260926/result.md`. At a root `c0` of `rho` of multiplicity
`e`, put `A=A_(m-1)` and `B=B_(n-1)`. The next exact same-pair row is

```text
(n-1)a' B + n b A' - m a B' - (m-1)b' A = 0.
```

This row has a small exceptional-root consequence that depends on the
actual orders, not merely on the generic ratio of the leading terms. If
`m0 e=1<n0 e`, then `a'(c0) != 0` and `b'(c0)=0`; evaluating the row
forces `B(c0)=0` (here `n>1`). Symmetrically, if `n0 e=1<m0 e`, it
forces `A(c0)=0` (here `m>1`). If both orders are one, necessarily
`m0=n0=e=1` and `m=n=d`; evaluation
instead gives the relation
`(n-1)a'(c0)B(c0)=(m-1)b'(c0)A(c0)`.
When both leading orders exceed one, every term in this row vanishes at
`c0`, so it imposes no value constraint on `A(c0),B(c0)`.

These are necessary restrictions on the actual coefficient arrays at each
root of `rho`. They do not determine the saturated exceptional fibres of
the off-diagonal scheme: higher coefficient rows and all projective
endpoints remain, including simultaneous escape of `s,t` and every
root-of-unity leading ratio. Thus the proposed implication from generic
properness or constant norm to an empty collision fibre still fails its
falsifier. A further step must propagate all coefficient rows at the
exceptional root and prove rank zero (or produce a genuinely empty fibre);
this calculation supplies neither.

No cover/source transfer, alternate pair, finite-search conclusion, or
injective-line conclusion is used.
