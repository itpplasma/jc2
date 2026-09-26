# G10c v3 — scope correction for the degree-one specialization

24 September 2026. **Controller correction packet; fresh independent review required.**
This addendum supersedes only the degree inference in `result-v2.md`; it keeps
that file and its review unchanged as frozen history.

## Corrected implication

The G10b survivor has a one-component bamboo and no critical point of the
surface morphism `P:X_P -> P1` on `E`. This does not say that the restricted
map `P|E:E -> P1` is unramified. Write

```text
d_E = deg(P|E) >= 1.
```

The G08 target-polar identity counts the `E` contribution as `q_E*d_E`, not
just `q_E`; symmetrically the Q-polar contribution on `E'` is `p_E'*d_Q(E')`.
Thus `mu >= q_E*d_E >= q_E`. G10b does not force `d_E=1`.

## What remains of the scalar ledger

The table in `result-v2.md` is one **formal scalar specialization** choosing
`d_P(E)=d_Q(E')=1`. The branchwise charts displayed there have these chosen
restriction degrees and a noncritical surface map along the respective
polar component. Le–Weber permits this because its degree-one exclusion
applies to a *strong* common dicritical; `E` is expressly non-strong in the
G10b survivor. The chosen values are not consequences of G10b and are not
claimed to occur in a global polynomial pencil or a complete normalizer.

With that limited reading, the v2 arithmetic remains a witness that the
listed coefficient, Le–Weber, G08 polar/source-degree, and Euler scalar
identities admit a formal assignment at `d_E=d_E'=1`. Therefore those scalar
identities alone do not give a contradiction in this specialization. No
simultaneous global realization of `E`, `E'`, `D`, and `Z` is established,
and no claim is made about profiles with other `d_E,d_E'` values.

## Exact repair and remaining task

Withdraw v2's inference that the G10b survivor is an unramified map
`P|E:P1->P1`, and replace every universal `q_E` polar contribution by
`q_E*d_E` (and the symmetric Q term). Keep the table only as the formal
`d_E=d_E'=1` specialization above. A broader actual-source exclusion still
needs a polynomial-pencil theorem bounding these restriction degrees or a
global compatibility relating the polar branches to the common strong `D`.
G09 and unrestricted JC2 remain open.

## Provenance

Base commit: `6a6b9e60597db4ed483fd3bdad896c348d8eb0f6`.
The primary Le–Weber PDF and the exact v2/G10d inputs are hash-pinned in
`freeze-v3.json`. This is a scope correction, not a review or status promotion.
