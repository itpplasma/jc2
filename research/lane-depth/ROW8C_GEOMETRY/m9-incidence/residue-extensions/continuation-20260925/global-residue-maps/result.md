# Simultaneous retained m=9 residue map and source-infinity control

25 September 2026. **NARROWED; exact curve control survives, source bridge open.**
The same-prime case passes a simultaneous residue-map and source-chart
valuation test, including every point over target infinity. The control is
stronger than an RH-only profile because it supplies one pair of meromorphic
source coordinates with the two required marked valuation pairs and chart
centers. It is still not an actual Keller source: polynomial membership of the
two target coordinates in the source coordinate ring and the surface Jacobian
identity are not certified. No source-compatible restriction deciding
`B_0=B_1` follows from the reviewed data.

## Frozen claim and established source data

Work only in the literal distinct-image split-chart m=9 sector. The reviewed
retained adapter gives distinct simple roots `alpha_0 in Z_0`, `alpha_1 in
Z_1`, and points `b_i` on retained primes with
`e_{b_i}(q_{B_i})=3`. At each source chart

```text
x = D_i/t^2,  y = t^3/D_i,  D_i = 1 + i t + t^2 w,
dx wedge dy = -t^2 D_i^(-1) dt wedge dw,
M_i = (t=0),  s=i+t w.
```

If `B_0=B_1=B`, the single normalization `C~` therefore has two distinct
points `b_0,b_1` satisfying

```text
ord_b0(x)=ord_b1(x)=-2,   ord_b0(y)=ord_b1(y)=3,
ord_b0(xy)=ord_b1(xy)=1,
s(b_0)=0, s(b_1)=1,
e_b0(q_B)=e_b1(q_B)=3.
```

The generic source form on the retained prime has order zero; the order two
above is the local chart order on the crossing surface germ, not a generic
coefficient of that retained prime. The reviewed boundary-neighbor estimate
`epsilon_B >= 4` does not apply to this retained prime.

The exact m=9 target normalization is
`nu_3(z)=(z^2,z^3+z)`. Consequently a full residue map `q_B:C~ -> P^1_z`
must restrict the two target coordinates to `q_B^2` and
`q_B^3+q_B` on `C~`; at the marked points their differences from the target
values have order three. No global expression for `q_B`, `x`, or `y` on the
same normalization is fixed by the reviewed adapter.

## One-map simultaneous control, with all infinity terms

Put `Delta=alpha_1-alpha_0 != 0` and take `C~=P^1_u` with

```text
q(u) = alpha_0 + Delta*u^3/(u^3+1).
```

At `u=0`, `q-alpha_0` has order three. With `v=1/u`,
`q-alpha_1 = -Delta*v^3/(1+v^3)`, so `u=infinity` has index three over
`alpha_1`. The derivative is `3 Delta u^2/(1+u^3)^2`; its only finite
critical point away from poles is `0`, and the local calculation at infinity
accounts for the other critical point. The three roots `c^3=-1` are simple
poles, each with local degree one. Hence the complete ramification table is:

| Target value | Source points | Indices | Ramification contribution |
|---|---|---:|---:|
| `alpha_0` | `0` (one point in the fiber) | `3` | `2` |
| `alpha_1` | `infinity` (one point in the fiber) | `3` | `2` |
| target infinity | `c^3=-1` (three points) | `1,1,1` | `0` |
| every other finite value | three points | `1,1,1` | `0` |

Thus `R_q=4=2*3-2`; the infinity fiber is fully listed and contributes
zero. The restriction
`P=q^2`, `Q=q^3+q` has exactly the prescribed target-curve image and local
orders at both marks.

To test the source-chart orders simultaneously, use the following meromorphic
coordinate control on the same `P^1_u`:

```text
x(u) = (u^10+1)/(u^2 (u^3+1)^2),
y(u) = [u^3/(u^3+1)^2] * [1 + u^2/(2(u+1)^3)].
```

At `u=0`, `x=u^(-2)(1+O(u^3))`, `y=u^3(1+O(u^2))`; hence
`t=xy=u(1+O(u^2))` and
`s=(x^3 y^2-1)/(xy)=O(u)`. This gives the `M_0` chart center `s=0`
and finite chart coordinate `w=s/t`, as well as orders `(-2,3)`. At
infinity, with `v=1/u`,

```text
x=v^(-2)(1-2v^3+O(v^6)),
y=v^3(1+v/2+O(v^2)),
t=xy=v(1+v/2+O(v^2)),
x^3 y^2=1+v+O(v^2),
s=(x^3 y^2-1)/(xy)=1+O(v).
```

This gives the `M_1` chart center `s=1`, finite chart coordinate
`w=(s-1)/t`, and the same orders `(-2,3)`. The source-coordinate pole
divisors are explicit: `x` has order-two poles at `0`, `infinity`, and each
`c^3=-1`; `y` has order-two poles at the two roots `c^3=-1`, `c != -1`,
and an order-five pole at `u=-1`, with no pole at either marked point. The
extra factor in `y` has a pole only at `u=-1`, already one of the three roots
of `u^3=-1`. Therefore
both source coordinates are regular on
`P^1 \ {0,infinity,c:c^3=-1}`, and all poles of `q` occur at the three
listed source-infinity points. In the putative finite-normalizer curve
`P^1 \ {c^3=-1}`, the two marked points remain present while the original
source open omits them, exactly as the retained adapter permits.

This is an exact simultaneous curve-and-valuation control, not a realization
of the m=9 source. It has not established that `q^2` and `q^3+q` belong to the
subring `C[x(u),y(u)]`, nor that these curve functions extend to a pair of
surface polynomials with `dP wedge dQ=dx wedge dy`. It therefore does not
falsify a stronger source theorem. It does show that the known two chart
valuations, the same-prime index-three requirements, and the complete
residue-map infinity ledger have no contradiction by themselves.

## First missing bridge and next test

The first unsupported implication is:

```text
two prescribed boundary germs + q_B:P^1 -> P^1
  => a restriction on the global rational functions x,y,P,Q
     strong enough to exclude B_0=B_1.
```

The frozen evidence supplies local expansions of `x,y` at each `b_i`, the
finite map `q_B`, branch support over the source boundary, and the full
Jacobian order on each local surface chart. It supplies no shared pole
divisors for `x,y` on `C~`, no degree relation between those pole divisors
and `delta_B`, and no coefficient-level equations transporting
`dP wedge dQ=dx wedge dy` between the two distinct marked charts and the
points over target infinity. The curve control above keeps these unknowns
visible instead of silently replacing them by RH data.

**Concrete next test:** for a single retained prime, choose a projective
normalization parameter and derive the complete principal divisors of
`x|C~` and `y|C~` from the actual source-line-at-infinity resolution. At each
marked point impose the exact `M_i` chart expansions through the first
coefficient that determines `s-i`; at every pole of `q_B`, impose the
source-boundary pole orders of `x,y`. Then test whether the resulting
functions `q_B^2` and `q_B^3+q_B` lie in the image of the original polynomial
coordinate ring and whether their transverse lifts satisfy the full surface
Jacobian identity. A theorem from that simultaneous divisor/coefficient
system could decide same versus distinct primes; a target-only RH budget
cannot.

## Provenance and limits

Reviewed inputs used, with SHA-256 of the exact local files read:

| Input | SHA-256 |
|---|---|
| `result-retained-classification-20260924.md` | `78a65a399702ef25b98bb8c6026a161e746a906bbb774d398543be605c025915` |
| `result-etale-branching-20260924.md` | `91dacb80d0eee900eb1289e8e1c29ce7359cb013f6a7dc732aa60a76e65363a1` |
| `source-boundary-rh/result.md` | `114d91760fa98b0dd04fc3da5788311eb78e9fa1e3bd976ef56986918e08b702` |
| `source-boundary-rh/review-luna-max/review.md` | `5c4ce4cac65ced94c84464f8fb25174b6ad2bd364c8b19d4ab0bb5da74058097` |
| `m9-prime-admission-astra/result.md` | `46909cf122436491fcd7717b83d3225fa974494bf41645dc767dcd7948d4e877` |
| `m9-prime-admission-astra/review-luna-low/review.md` | `e479ddfd1925d47665c942505c5060b53f8104e9c06bafbd98680897f2dbb73d` |

The source-chart formulas and marked-index adapter are reviewed. The
meromorphic `x,y` control and same-prime rational map are newly derived here;
they are not actual-source evidence. Consumer: `NORMALIZER_DIVISOR_BRIDGE`.
No parent claim is closed, and no m=9 or JC2 conclusion follows.
