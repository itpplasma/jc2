# G1 global backup: common Q-fibre trace factorization

14 September 2026. **AUTHOR PROOF at the scoped obstruction statements below; independent mathematical review pending.** G1 and unrestricted JC2 remain **OPEN**. This is an independent backup lane and uses no r-collapse, B16 equality-order endgame, or GGV ODE result.

## Exact old gap

For the finite Magnus packet on the literal Kummer cover

```text
Y^p = P,
V = sum_{r=-p}^q a_r Y^(r+p),
N = floor(q/p)+2,
h = D_P^N(V),
```

regularity of `h` at one affine Kummer divisor over `P=0` kills every noncomposition mode and gives the reviewed scalar contradiction. What remains unsupported is the *producer* of that regularity.

The escaping divisor `E` and affine Kummer divisor `F` are different valuations:

- `E` is a valuation of `C(x,y)` outside the affine source, with generic finite nonconstant residues of `P,Q`;
- `F` is a valuation of `C(x,y)(Y)` over an affine component of `P=0`, with `v_F(Y)=1`, `v_F(P)=p`.

At the translated local model `A=C[[Y,t]]`, `E=(t)` and `F=(Y)`. The principal-part modules

```text
H_E = A[t^-1]/A,
M_F = A[Y^-1]/A
```

satisfy `Hom_A(H_E,M_F)=0`: the source is `t`-torsion and multiplication by `t` is injective on the target. Therefore ordinary local specialization does not exist. The implication

```text
boundary regularity => affine Kummer regularity
```

is **FALSE-AS-STATED**.

## Common global object

Set `k=C(z)` with `z=Q`, and let `C/k` be the smooth projective model of the generic `Q`-fibre with function field `L=C(x,y)`. Put `s=P-a`, adjoin `Y^p=s`, and let `C'` be the smooth projective model of `L(Y)/k`. Then there is a finite map

```text
pi : C' -> P^1_{Y,k}.
```

Because `P-a=0` is reduced on the affine source and the Keller identity makes `Q` nonconstant on each component, Eisenstein gives `[L(Y):L]=p`. Hence `L` and `k(Y)` are linearly disjoint over `k(s)` and

```text
[L(Y):k(Y)] = [L:k(s)] = mu,
deg(pi)=mu.
```

The Kummer degree `p` belongs to `C'->C`, not to `pi`. The affine Kummer places and the lifts of escaping places are now points on one complete curve `C'`.

## Global trace/residue theorem at this scope

For a rational differential `omega` on `P^1_Y`, every point `c` of `C'` above `b` satisfies

```text
ord_c(pi^* omega) = e_c ord_b(omega) + e_c - 1.
```

Thus all poles, ramification points, affine sheets and infinity terms are retained. Residues satisfy the complete fibre identity

```text
sum_{c|b} Tr_{k(c)/k(b)} Res_c(pi^* omega)
    = mu Res_b(omega).
```

For an arbitrary original-source observable `b in L`, define

```text
T_b(s,z) = Tr_{L/C(s,z)}(b).
```

Then

```text
Tr_pi(b pi^* omega) = T_b(Y^p,z) omega.
```

So every full source-weighted pushforward factors through the actual field trace. This is a genuine global map, not an `E->F` local specialization map. It does **not** by itself isolate a new boundary-to-affine component.

## Principal-parts obstruction class is zero

Write a nonzero detector as

```text
h = sum_{m=l}^u c_m Y^(m-Np).
```

Its complete polar tuple is the principal part of the globally defined rational function `pi^*h` on `C'`. Therefore the ordinary connecting map

```text
H^0(C', O(D)/O) -> H^1(C',O)
```

sends this complete tuple to zero. Imposing the detector's already satisfied infinity zero does not change this: the same global lift still exists.

Hence an ordinary principal-parts / Serre-duality obstruction built from the *complete detector polar tuple* supplies no new coefficient equation. This does not imply each local principal part vanishes; nonzero rational functions are the elementary counterexample.

## Higher-source-trace discriminator

For the existing rational Keller control

```text
r = x y^3 - y,
P0 = r^4+r,
Q0 = r^6 - 1/(2(4r^3+1)y^2),
```

`J(P0,Q0)=1`, but `Q0` is rational rather than polynomial. On the generic `Q0=z` fibre,

```text
w^2 = 2(4r^3+1)(r^6-z).
```

The complete normalized ramification bookkeeping gives genus `4` before Kummer base change and genus `25` after `Y^4=P0`. At each generic escaping value there is one missing point of index two and six ordinary affine sheets; the full fibre degree is eight. Thus any boundary-only residue comparison that drops the six affine sheets is false.

The second source trace is

```text
Tr(y^2) = (2 s^3 + (z-1)^2) / Gamma(s,z),
```

where

```text
Gamma = s^6 - 2 s^3 z^2 - 6 s^3 z + z^4 - 3 z^3 + 3 z^2 - z.
```

The reduced denominator of `Tr(y^4)` contains the additional genuine factor

```text
256 s^3 + 27,
```

corresponding to the critical values of `r^4+r`. Thus complete higher source traces detect global information hidden from the low trace. In the reviewed actual triple-root polynomial cubic scope, the all-`y`-poles theorem forbids these extra finite-target poles, so this distinguishes the rational control from that actual polynomial situation.

It still does not relate those trace poles to the finite-packet coefficients of `h`.

## Arrow audit

| Arrow | Status |
|---|---|
| residual setup -> finite packet and affine detector | QUOTED-CHECKED |
| residual setup -> escaping divisor `E` | QUOTED-CHECKED |
| boundary regularity -> affine Kummer regularity | FALSE-AS-STATED |
| complete polynomial pair -> common generic-Q curve `C'` | PROVED HERE |
| common curve -> complete all-sheet divisor/residue relation | PROVED HERE |
| full source-weighted pushforward -> field-trace factorization | PROVED HERE |
| complete detector principal parts -> ordinary obstruction class | PROVED HERE: class is zero |
| selected escaping terms -> complete fibre terms | FALSE-AS-STATED |
| actual cubic source-trace restriction -> exclusion of rational-control trace profile | PROVED HERE conditional on the reviewed cubic input |
| source-trace restrictions -> affine Kummer regularity of `h` | OPEN |
| affine Kummer regularity -> scalar contradiction | CONDITIONAL, reviewed consumer |

## Exact first remaining blocker

Construct a source-conditioned relation between the finite packet coefficients and the **complete polar parts of actual source traces** `T_b(s,z)`, or an equivalent non-pullback global class, which controls the affine detector after retaining:

1. ordinary affine sheets over boundary values;
2. every other missing point;
3. infinity contributions;
4. poles introduced by any meromorphic Kummer character weight.

The relation must use the attachment to the complete original polynomial `Q`, not merely the fact that `h` is a rational function on the common cover.

This is a scoped **Outcome C** for the tested global mechanism class, not a positive G1 bridge. It removes no live corner-machine dependency and does not alter G1/JC2 status.

## Verification checkpoint

The exported lane contained three independent replay scripts. Recorded results before branch integration were:

```text
primary exact checker: 645 assertions PASS
independent standard-library oracle: 1760 assertions PASS
higher-source-trace symbolic replay: PASS
```

These computations support the displayed exact controls only; the universal statements above rest on the written proofs. Independent mathematical review and repository gate integration remain pending.
