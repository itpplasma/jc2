# Independent audit: Moskowicz W16 source-degree filter

25 September 2026. **PASS WITH SCOPE.** The source arithmetic and the
reviewed queue cutoffs are valid for literal source polynomials in the stated
common source frame. No mathematical bridge fails within that scope. This
review changes no canonical queue, proof graph, or promotion state.

## Frozen reading and theorem statements

I read the primary PDF `literature/moskowicz-2018-variation-on-magnus-v2.pdf`
at SHA-256
`4790578517ab09c7b36ce408271489c21fd8b1a6b2a64ee0dd5cb643236227e9`.
The article assumes characteristic zero and an endomorphism of `k[x,y]`
with invertible Jacobian. In its notation, for `p=a_n(x)y^n+...` and
`q=c_r(x)y^r+...`,

```text
A=gcd(n,deg_x(a_n)), C=gcd(r,deg_x(c_r)),
u=deg_x(a_n), v=deg_x(c_r).
```

Theorem 2.7 (printed p. 5) says that `A` or `C` in `{1,4} union Primes`
implies automorphism, without the extra hypotheses of Theorem 2.4. Theorem
2.6 (p. 5) assumes `uv != 0`, `u/A=v/C`, and `n/A=r/C`; with those
equalities it gives automorphism if `A` or `C` is in that set or
`gcd(A,C)` is 1 or 2. Theorem 1.1 (p. 1) says that the gcd of the total
degrees in `{1,8} union Primes union 2*Primes` implies automorphism.

The theorem formulations in the candidate agree with the PDF. The primary
PDF hash matches the requested SHA-256.

## Independent arithmetic reconstruction

For the terminal q=1 source pair after the legal target shears, write

```text
p=deg_t(P)=d*h, q=deg_t(Q)=d*k, gcd(h,k)=1, h,k>=2,
lc_t(P)=alpha*rho(s)^h, lc_t(Q)=gamma*rho(s)^k,
R=deg_s(rho), G=gcd(d,R), gcd(d,0)=d.
```

The leading coefficient degrees are `u=hR`, `v=kR`, while
`A=gcd(dh,hR)=hG` and `C=gcd(dk,kR)=kG`. Also
`gcd(A,C)=G`. For `R>0`,

```text
n/A=r/C=d/G,   u/A=v/C=R/G,   u,v>0.
```

Thus Theorem 2.6 covers every such profile with `G=1` or `2`. If `G>=3`,
then `A,C` are composite and at least 6, and `gcd(A,C)` is neither 1 nor
2; neither Theorem 2.6 nor 2.7 applies. This is the precise residual of
these two theorems in the nonconstant case.

For constant `rho`, `u=v=0`, so Theorem 2.6 is unavailable. If `d>=3`,
`A=dh` and `C=dk` are composite and at least 6, so Theorem 2.7 adds no
coverage. For `d=1` or `2`, use the invertible source-coordinate
precomposition `(s,t)->(s,t+s^L)`, where `L` is prime and exceeds the
degrees in `s` of every coefficient of both outputs. The constant leading
coefficients give exact total degrees `Lp=Ldh` and `Lq=Ldk`: every lower
`t`-coefficient contributes total degree `<L*p` or `<L*q`. Their gcd is
`Ld`, since `gcd(h,k)=1`. It is prime for `d=1`, and twice a prime for
`d=2`; Theorem 1.1 applies. The shear has Jacobian one and an explicit
polynomial inverse, so automorphy of the precomposed map implies automorphy
of the original map.

For literal `deg_t(P)=2`, independently of a terminal profile,
`A=gcd(2,deg_s(lc_t(P)))` is either 1 or 2, including a constant leading
coefficient. Both values lie in `{1,4} union Primes`; Theorem 2.7 alone
settles every exact nonzero-J source pair with that partial degree. In
particular, profile parameter `d=2` must not be mistaken for literal
partial degree 2: when `p=dh`, the partial degree is `2h`.

The fixed profile `d=2,h=2,k=3,rho=s^3(s-1)` has
`R=4,G=2,A=4,C=6`, so both Theorem 2.7 and Theorem 2.6 apply as claimed.

## Admitted-intersection obstruction

For an actually admitted W16 chart, use the actual source frame and chart
map: the source coordinate `x` pulls back to `w^q=u^{-q}`, where
`u=1/w`, and the outputs' chart pullbacks lie in the chart polynomial ring
`T=C[u,c]`. If the source map were an automorphism, then
`C[P,Q]=C[x,y]`; hence its chart pullback would put `u^{-q}` in `T`,
which is impossible. This uses actual chart admission and both outputs in
the same admitted intersection. It is valid for every admitted `q,e,beta`
and one actual missing prime. The frozen shared-linear-frame result supports
the actual source frame; it does not assert a frame-stabilizing source
automorphism. This obstruction proves no monic reciprocal equation and
does not identify q>1 chart fields with the source field.

## Queue application audit

I compared the proposal with the W16 queue snapshot at the candidate's exact
base, `c1feaf2b07555dfc8c2b5c1da993b1c67edcf508`, and with the cited result
dossiers. The checkout's currently modified `docs/queue/w16.yaml` was not
substituted for that frozen queue.

The fixed source-family dispositions are correct:

- `strict-delta-one/exact-profile-delta1` and `strict-delayed/nonpower-rigidity`
  have actual source factor `s^3(s-1)`, `d=2`, hence `G=2`; their literal
  partial degrees are `(4,6)` when `h=2,k=3`. They are already automorphisms
  under the source hypotheses. Keep their exact arrays and zero-J controls
  as algebraic evidence, but they are not new source-exclusion targets.
- `strict-one-certificate` has `d=2`, `rho=s^3`, arbitrary `h` and
  `k=m*h+1`, so `G=1` and literal degrees `(2h,2k)`. Its entire nonzero-J
  source family is covered. The formal second-order deformation question is
  not answered by Moskowicz and may remain an algebraic question; it no
  longer supplies a W16 source-exclusion consumer.
- The fixed `exact-saturation-certificate`, `nilpotence-power-transfer`,
  `source-row-elimination-block`, and `sparse-product-power` profile is
  likewise `d=2,R=4,G=2`. The source exclusion is covered. The stated CAS
  outcomes contain no explicit power-membership or unit certificate and no
  point; timeout and bounded search results remain undecided. The 49-variable
  kappa ideal and its 50-variable polynomial extension are explicitly
  equivalent in the cited sidecar; either count is not a new theorem.
- The q=1 low-beta constant- and nonconstant-common-factor follow-ups really
  have literal partial degrees `(2,3)`, so Theorem 2.7 covers their source
  hypotheses directly. Their conclusions remain conditional on their
  admitted q=1 chart class and do not select such a chart for every source.

The unbounded-family cutoffs also check out. In `strict-membership`, the
reviewed `[3,1]` ODE shape gives source common factor
`rho=c*S_ode^(d/2)` with `deg(S_ode)=4`, so `R=2d`, `G=d`; even `d=2` is
covered, leaving even `d>=4`. The nonsquare ODE profiles of degrees 1, 3,
and 5 give `R=d*deg(S_ode)/2`, `G=d/2`, leaving even `d>=6`. The
degree-6 nonsquare profiles give `R=3d`, `G=d`, leaving even `d>=4`.
For the square-resonance branch `rho=eta^d` with `deg(eta)=0,2,3`, one has
`G=d`, leaving `d>=3`. These are cutoffs for candidate source profiles,
not assertions that an ODE survivor extends to a source pair. In particular,
`S_ode` is an ODE polynomial, not the source ring `S`.

For the remaining strict-delayed, strict-source-obstruction, and all-row
tasks, the base queue quantifies over unbounded source profiles; the
proposed `G>=3` restriction is a sound input filter when a task has an
actual q=1 source pair in the common frame. The named d=2 first-forcing and
strict-tail examples are covered; zero-J controls remain hostile controls,
not nonzero-J pairs. For chart-coverage, inverse-assembly, and normalization
tasks, retain the candidate's narrower wording: the arithmetic is only an
input when a literal same-source q=1 profile has been established. It gives
no q>1 source-degree transfer, no general integrality result, and no
universal missing-boundary obstruction beyond the admitted-intersection
argument above.

## Scope and verdict

**First invalid mathematical bridge: none found.** The source-degree filter
and queue dispositions pass with the restrictions above. No queue or graph
promotion is implied. The current CAS sidecar remains an undecided exact
ideal question; it is not evidence for source existence or exclusion.

## Freeze

Exact hashes and base identifiers for the PDF, candidate packet, queue
snapshot, and source dossiers audited here are recorded in the adjacent
`freeze-provenance.json`.
