# Fibre and Euler constraints on the survivor, from Chau 1999

17 September 2026. Imported statements QUOTED-CHECKED at a parallel reader's
report (`reader: parallel-reader` in `docs/literature-statements.yaml`); the
derivations below are AUTHOR-PROOF and elementary. Terminal verdict: OPEN.

## 1. Two branches at infinity, and we have exactly two directions

Chau 1999 Theorem A: JC2 is equivalent to `Q|_{P=0}` having a single pole. So a
counterexample needs **at least two** branches at infinity of `{P=0}` along
which `Q -> infinity`.

The RNS survivor has ordinary leading form `H^r = x^{ru} y^{rv}`, a monomial.
The projective closure of `{P=0}` therefore meets the line at infinity only
where the leading form vanishes: at `[1:0]` and `[0:1]`, the two axis
directions - and nowhere else. Combined with Chau:

**CORRECTED (R16-C0 checkpoint 14).** The tempting conclusion - that both axis
directions must each carry a `Q`-pole branch - does not follow. Chau counts
BRANCHES, the leading form gives POINTS, and several normalized branches can
lie over one point; nothing above shows `Q` has a pole along any particular
branch. What survives is a task, not a theorem: compute, from the edge towers,
the number of normalized branches over each of `[1:0]` and `[0:1]` and the pole
behaviour of `Q` along them, then compare with Chau's threshold of two.

## 2. The (m r, m s) shape appears a third time

Chau 1999 Theorem C, for any Keller pair:

    deg P * (chi_Q - N) = deg Q * (chi_P - N),   N = deg_geo f = mu.

With `deg P = g r`, `deg Q = g s` this is `r(chi_Q - N) = s(chi_P - N)`, and
`gcd(r,s) = 1` forces

    chi_P = N + r t,   chi_Q = N + s t,   one integer t,

with `t = 0` exactly in the automorphism case. A counterexample has `t != 0`.
Chau's Theorem 4.6 then forces at least four punctures on a generic `Q`-fibre,
so `chi_Q <= -2` when that fibre has genus zero, and therefore `t < 0`.

This is the third independent appearance of the same arithmetic shape:

| where | statement |
|---|---|
| `A_f` components | proper parameterization degrees are `(m r, m s)` (Chau 2004) |
| repeated Newton face | face multiplicity `k` must satisfy `r \| k` (derived) |
| generic fibres | `chi_P - mu = r t`, `chi_Q - mu = s t` (Chau 1999) |

Three different invariants of the same hypothetical object are locked to the
same coprime pair. That is a strong hint that the right closing argument is
arithmetic in `(r,s)` and global, not analytic and local - and it is the
opposite of what the weight-homogeneous row algebra can see.

## 3. What is not claimed

Neither section excludes the survivor. Section 1 needs the branch count
computed from the RNS edge data, which has not been done. Section 2's
`P`-side puncture bound is the reported `Q`-side statement read symmetrically,
and is recorded as conditional. Euler characteristics are not determined by
`(g,r,s)` alone, so the arithmetic constrains rather than decides.

OPEN
