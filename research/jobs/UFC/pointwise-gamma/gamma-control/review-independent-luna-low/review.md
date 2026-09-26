# Independent review: rational pointwise-Gamma control

**Verdict: PASS WITH SCOPE.** The exact rational full-J identity and the generic-fiber differential divisor are correct. In the displayed birational chart the complete boundary-order ledger has mixed residual signs and the stated aggregate. This is a rational non-source control only; it gives no sign conclusion for actual polynomial Keller sources and no `UFC_SIGN` or JC2 conclusion.

## Freeze and inputs

The candidate states base commit `89c38626386f21f571971dd9279c9006487d414e`; that commit exists and is the checkout `HEAD`. The candidate file did not exist at that base. No submitted `candidate.patch` or `freeze.json` is present, so there was no author-supplied digest manifest to compare. I computed a reproducible added-file diff against `/dev/null` and checked the current candidate and controlling inputs directly:

- `result.md`: SHA-256 `caad3f77397337a6704bd905c39714a6e75e06bca799d66075b3a7a32b5a4511`.
- Added-file diff of `result.md` against the pinned base (synthesized for this review): `4eb77e229e8936ca9c9d46b1cf00cc1cbe3ef134e6536719a0dbe45a10212450`.
- Pinned-base `docs/proof-graph.yaml`: `31fa4a9379e75efb36349582f5e355134d2d2a41695687f2feb8521efa201d23`.
- Pinned-base `docs/queue/ufc.yaml`: `e01706e4431f3bf10ea78ce3142b39866deabfbc3d999553142094dc74913a71`.
- Pinned-base `docs/target.md`: `046d40ba65c8de058c3b7ae94ad42e2cd50832f05aa188f58bbde9930abda8ab`.

The graph's reviewed complete-fiber identity is `Gamma_A^tot=2g_A-2-k_{D_0}(D_0 dot A)`. The queue explicitly asks for an exact rational full-J mixed-sign control and labels it a control, not a source theorem.

## Independent derivation

Put `g(s)=s^2(s-1)^2`, so

`g'(s)=2s(s-1)(2s-1)=4s^3-6s^2+2s`.

On the chart `y=s`, `x=tg'(s)+s^{-1}`, the inverse on the birational open set is

`t=(xy-1)/(y g'(y))`.

Thus `P=t` and `Q=t^3+g(s)`. Directly,

`dx wedge dy = (g'(s)dt + (t g''(s)-s^{-2})ds) wedge ds = g'(s)dt wedge ds`,

while `dP wedge dQ = dt wedge (3t^2dt+g'(s)ds)=g'(s)dt wedge ds`.

This proves `dP wedge dQ=dx wedge dy`, hence the rational-function Jacobian is exactly `1` in `Q(x,y)`. Equivalently `P_x=1/(y g'(y))`, `Q_x=3P^2P_x`, and `Q_y=3P^2P_y+g'(y)`, so `P_xQ_y-P_yQ_x=P_xg'(y)=1`.

For fixed generic `p`, the normalized fiber is `A: t=p` with parameter `s` on `P^1`; `q_A=p^3+g(s)` and `dq_A=g'(s)ds`. The roots `0,1,1/2` of `g'` are simple, hence each has order `+1`. At infinity set `u=1/s`; then

`g'(s)ds = (4u^-3-6u^-2+2u^-1)(-u^-2du)`,

which has order `-5` at `u=0`. Therefore

`div_A(dq_A)=[0]+[1]+[1/2]-5[infinity]`, with degree `-2`, as required for `K_{P^1}`.

The boundary-order interpretation is visible on the parameter chart: the relative form `dP wedge dQ` has coefficients `+1,+1,+1,-5` on the four sections `s=0,1,1/2,infinity`, respectively, and each section meets `A` transversely once. Marking `D_0=(s=0)` leaves the residual orders `0,+1,+1,-5` at those four points. Thus the displayed pointwise ledger is:

| `z` on `A` | `ord_z(dq_A)` | `k_{D_0}I_z(D_0,A)` | residual `Gamma_A(z)` |
|---|---:|---:|---:|
| `0` | `1` | `1` | `0` |
| `1` | `1` | `0` | `1` |
| `1/2` | `1` | `0` | `1` |
| `infinity` | `-5` | `0` | `-5` |

The residual has both signs. Its sum is `-3`, and

`-3 = -2 - 1 = 2g_A-2-k_{D_0}(D_0 dot A)`

because `g_A=0`, `k_{D_0}=1`, and `D_0 dot A=1`. This is exactly the reviewed aggregate, with no omitted point of the normalized fiber.

## Poles, indeterminacy, and scope

In original coordinates the denominator is `y g'(y)=2y^2(y-1)(2y-1)`. Generically along `y=0`, `P` has a pole of order two and `Q` a pole of order six; generically along `y=1` and `y=1/2`, they have poles of orders one and three. At `(x,y)=(1,1)` and `(2,1/2)`, numerator and denominator of `P` both vanish, so the rational map is indeterminate there. In the chart these are exactly the contracted `t`-fibers at `s=1` and `s=1/2`, where `x=1/s` is independent of `t`. At `s=0`, the chart has `x` pole `s^{-1}` although `P=t,Q=t^3` stay finite; this is a source-infinity boundary section. These failures prevent a polynomial extension on all of `A^2`.

**First gap for any source transfer:** no global polynomial extension across these affine pole/indeterminacy loci is supplied. The positive residual terms at `s=1,1/2` are terms in this rational chart's boundary ledger; they cannot be declared the ledger of an actual polynomial Keller source. The result correctly identifies this missing source hypothesis and does not infer that a pointwise sign theorem for actual sources is false. No graph, queue, or PLAN state was changed.
