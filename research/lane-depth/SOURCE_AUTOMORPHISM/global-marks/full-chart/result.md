# Exact action of a high-tail shear on the full marked chart

25 September 2026. **AUTHOR-PROOF; independent review not performed.** This is
only a local formal-chart statement for the named upper-shear subgroup.

## Theorem

Work over `C`, with `m>=2`, `c!=0`, and the literal chart

```text
t=xy,                 B=x^(m+1)y^m,
x=B/t^m,               y=t^(m+1)/B,
E: B=c+t*s,            M: s=ell+t*w.
```

In the `M` chart, regard `ell,w` as coefficient parameters and expand
`t`-adically, so `B=c+ell*t+w*t^2` is a unit. Let

```text
h(y)=a_N*y^N+O(y^(N+1)),   a_N!=0,   N>=N0>=2,
phi_h(x,y)=(x+h(y),y),
L=(m+1)*N+m.
```

Precompose both components of any source pair by `phi_h` and compute the
marked chart again in the same frame, with
`t'=x'y`, `B'=(x')^(m+1)y^m`, `s'=(B'-c)/t'`, and
`w'=(s'-ell)/t'`. Then, writing `O_t` for t-adic order with coefficients in
`C[ell,w]`,

```text
t'/t - 1 = a_N*c^(-N-1)*t^L + O_t(t^(L+1)),
B' - B   = (m+1)*a_N*c^(-N)*t^L + O_t(t^(L+1)),
s' - s   = (m+1)*a_N*c^(-N)*t^(L-1) + O_t(t^L),
w' - w   = (m+1)*a_N*c^(-N)*t^(L-2) + O_t(t^(L-1)).
```

All four displayed leading coefficients are nonzero. In particular, among
the full chart coordinates the first changed coefficient is the coefficient
of `t^(L-2)` in `w`; it changes by `(m+1)*a_N*c^(-N)`. The full formal-chart
stabilizer inside `y^N0*C[y]` is therefore exactly `{0}`. Nevertheless, for
every finite chart-jet order `K`, a nonzero monomial shear `h=a_N*y^N` can be
chosen to preserve the complete `(t,B,s,w)` K-jet: it suffices that
`L-2>=K+1`, or equivalently `(m+1)*N+m-2>=K+1`.

## Exact calculation

Set `epsilon=h(y)/x`. Substitution of the chart inverse gives the exact
relations

```text
epsilon = sum_(n>=N) a_n*t^((m+1)n+m)/B^(n+1),
t' = t*(1+epsilon),
B' = B*(1+epsilon)^(m+1).
```

Here the sum is finite when `h` is polynomial. Since `B=c+ell*t+w*t^2` is a
unit,

```text
epsilon = a_N*t^L/B^(N+1) + O_t(t^(L+m+1))
        = a_N*c^(-N-1)*t^L + O_t(t^(L+1)).
```

The definitions of `s'` and `w'` give the exact difference identities

```text
s' - s =
  [ B*((1+epsilon)^(m+1)-1) - t*s*epsilon ]/[t*(1+epsilon)],

w' - w = [ (s'-s)/t - w*epsilon ]/(1+epsilon).
```

Expanding the binomial to first order, the numerator in the first identity
has leading term `(m+1)*B*epsilon`; its other linear term has order `L+1`
and its nonlinear terms have order at least `2L`. Division by `t` gives the
stated leading term for `s'-s`. In the second identity `(s'-s)/t` has order
`L-2`, while `w*epsilon` has order `L`; its denominator is a unit with
constant term one. This gives the stated leading term for `w'-w`. Expanding
`B` at `t=0` gives the displayed constants. Since `m+1`, `a_N`, and `c`
are nonzero over `C`, no cancellation is possible at those orders.

For any nonzero `h` in `y^N0*C[y]`, let `N` be its actual least exponent.
Then `epsilon` has positive t-adic order and the first displayed term is
nonzero. Thus even `t'/t` differs as a full formal series (and `w'` differs
at the earlier chart order `L-2`); this proves triviality of the subgroup
stabilizer. For a finite `K`-jet, choose `N` so that `L-2>=K+1`. This makes
`w'-w` zero modulo `t^(K+1)` and the other three changes have still higher
order. This argument permits arbitrarily high finite agreement, not equality
of the complete formal chart.

## Controls, consumer, and boundary

**Closest reviewed controls.** The reviewed `SOURCE_MARKED_SHEAR_SUBGROUP`
proof and review give the four order bounds `L`, `L`, `L-1`, `L-2` and hence
finite-jet preservation; the calculation here identifies their sharp first
coefficients for a shear of exact order `N`. The reviewed
`SOURCE_AUTO_SHORT_MARKED_RESIDUES` result classifies the named D0/E/M residue
stabilizer as upper shears `x->x+h(y)`, `h(0)=0`, including nonidentity
examples. That is consistent: residue preservation tests only the named
residue parameters, while this theorem shows every nonzero high-tail member
changes a higher coefficient of the full formal chart. The reviewed
`SOURCE_AUTO_JOINT_REMAINDER_NORMALIZATION` packet likewise promises only a
finite chart cutoff for its common normalizing shear.

**Exact consumer:** the open `SOURCE_AUTOMORPHISM` node, whose target is a
legal all-word source normalization with a strictly decreasing whole-pair
invariant and preservation of all required marks.

**First gap:** the consuming normalization has not specified whether the
entire formal E/M chart is a required mark or only the named residues or a
finite jet. If the entire chart is required pointwise, this high-tail
subgroup has no nonidentity legal element. If only finitely many coefficients
are required, nonidentity shears remain available at sufficiently high
order. The next source-normalization step must define the actual global mark
set and a legal selection/termination invariant; this local result supplies
neither.

**Falsifier:** under the stated hypotheses, a claimed nonzero stabilizing
`h` would have to cancel the explicitly nonzero leading `w'-w` coefficient.
There are no exceptional `ell` or `w` values. `h=0` is the only stabilizer;
`c=0` lies outside this unit chart, and if the written index is only a lower
cutoff, replace it by the actual least exponent of `h`.

This does not classify the full polynomial-automorphism stabilizer, transport
any unlisted global marking, construct a Keller source, prove a terminating
normalization, or imply a JC2 result.
