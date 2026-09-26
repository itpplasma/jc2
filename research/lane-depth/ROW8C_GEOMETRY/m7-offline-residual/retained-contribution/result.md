# Retained contribution: exact stopping point

Scope: the frozen actual m=7 carrier in the parent `source-packet.md`. This
note asks whether off-line zeros of the cubic restrictions on an actual
`B -> Gamma_3` can be assigned to, or bounded by, retained-source divisor
contributions using an identity from the original Keller pair.

## Exact elimination

Write `c=lambda^2 (beta_1-beta_0) A`, so `c != 0` by the packet hypotheses.
In the target polynomial ring,

```text
g_1-g_0 = c (X-x_*),
Res_Y(g_0,g_1) = c^2 (X-x_*)^2.
```

The resultant is the square because the two monic quadratics differ by the
constant-in-`Y` term `c(X-x_*)`. Scheme-theoretically,
`(g_0,g_1)=(X-x_*, R(Y))`, where `R(Y)=g_0(x_*,Y)`; the common intersection
is entirely on the line. After restricting to the actual normalized prime,
put `Delta_B=P_B-x_*`, `h_i=g_i(P_B,Q_B)`. Then

```text
h_1-h_0=c Delta_B,
(h_i,Delta_B)=(R(Q_B),Delta_B),
(h_0,h_1)=(R(Q_B),Delta_B).
```

Thus at each point `b` the line-intersection multiplicity is exactly
`min(ord_b(Delta_B), ord_b(R(Q_B)))`, including repeated roots. This fixes
the shared zero scheme and its multiplicities on the line. It gives no
condition on an individual `h_i` zero with `Delta_B(b) != 0`. In particular,
the resultant eliminates common zeros of `h_0,h_1`; it does not eliminate
`Q_B` from one cubic restriction to produce an identity for that cubic's
off-line zeros.

## What the full source ledger says

The actual Keller pair and normalizer supply, with all local intersection
multiplicities,

```text
delta_B d_i = 3 I_{iB} + T_{iB},
T_{iB} = sum of every non-M_i term.
```

`T_{iB}` includes retained-source components, every other missing prime, and
all resolution-exceptional contacts. The reviewed leading-term cancellation
gives `d_i <= 6n-1`, hence for every sign of `a_B=v_B(xy)`,

```text
0 <= T_{iB} <= delta_B(6n-1)-3 I_{iB}.
```

This is a valid source-level bound, but it grows with `delta_B`. The source
capacity identity bounds only the weighted positive-sign aggregate
`sum_{a_B>0} a_B T_{iB} <= (6n-1)(C(P)-4)/(2n)`. It supplies no estimate for
`a_B<=0`, nor a chart upper bound on `C(P)`. No retained-source term can be
removed or canceled on the basis of these identities.

## Finding and first gap

No source-valid assignment or `delta_B`-independent bound of off-line cubic
zeros against retained-source contributions follows from the reviewed
identities. The target resultant and line ideal are exact but only constrain
the common intersection and the line scheme. The original source adds the
complete divisor ledger, the coefficient-three `M_i` term, the degree cap,
and the positive-`a_B` capacity estimate; none relates the off-line zero
divisor of `h_i` to the retained-source part of `T_{iB}` or bounds that part
for every actual `B` and every sign.

The first gap is precisely such a source incidence/degree identity: one must
derive from the same Keller pair and its actual normalizer a relation or
inequality controlling off-line zeros and all non-`M_i` terms, while retaining
their multiplicities and every `a_B` sign. The target-curve control in the
source packet rejects equation-only assignment, but is not an actual Keller
source, so it does not disprove a stronger source theorem. Disposition:
**open, no source counterexample, no residual bound obtained**.
