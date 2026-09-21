# INFINITY-CORE noncyclic complex checkpoint

Date: 2026-09-21.
Original author branch base: `0e85fd7b132ec74ed9771440dfa1a0aec2e06f3a`.
Status: **AUTHOR-PROOF / REVIEW PENDING**. Universal special infinity and unrestricted JC2 remain OPEN.

## New result

The packet proves a source-compatible **group-valued hub** theorem: the central local group need not be cyclic or smooth. Connector changes are allowed only by elements already in the acquired hub subgroup, so the C/285 wrong-frame obstruction is avoided.

It applies this to

```text
P(s) = s^4 - s^6
Q_delta(s) = Q0(s) + delta (s^3 - 2s)
```

through the unbounded parameter domain

```text
Re(delta) <= -1/2
or [Re(delta) <= 0 and |Im(delta)| <= 31/1728]
or |delta| <= 2^(-20).
```

The exact failed untilted-strip parameter `delta = (31/1728)i` is repaired by a tilted real-linear fibre functional. The singular central wall `delta = -3/64` is handled by retaining the whole central local group.

## Consumer

Same-frame generation of the three selected unibranch local groups feeds C/251--252 / C/284--285 / C/300. Their common retained fixed sheet contradicts the original transitive `mu > 1` action.

## Residual

Still open: arbitrary special-infinity members outside this projection/family; general `N = m' r`; torsion/48 heavy finite-singularity residual and `nu_1 = 0` tail residual. No universal coverage theorem or JC2 proof is claimed.

## Verification

The exact author checker replayed 84 assertions under Python 3.13.5 / SymPy 1.14.0. It checks algebraic identities and specified mutations, not topology, universal coverage, repository-wide gates or Lean.

## Review

Fresh independent reconstruction required, especially the hub topology, cap attachment geometry, connector conversion, finite-birational boundary cases, and tilted-strip inequalities.
