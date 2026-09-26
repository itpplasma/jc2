# Independent review of repaired scalar boundary comparison

## Frozen input check

Read the live capsule with `python3 scripts/proof_context.py job ROW8C_GEOMETRY/geometry-scope/scalar-atypical-boundary`; it remains runnable and narrowed. The current freeze records base commit `97207f9a8d9fd029b9d1f5f1b70e841fe49a3aba`, candidate patch SHA-256 `5b7942cc3edee4d9264121048616424966c6625c0f28de7d1bb7b2ba4bdd6615`, and result SHA-256 `cdb060b5520d35eac71003939aa3adce1cdfa2d9a9c68b0703f968d74c1425c8`. The computed hashes match both recorded values; the base commit resolves.

## Repaired comparison

At the generic point of E, write

- `s = a(z)t^(-2r) + ...`,
- `H-c = t^m phi(z) + O(t^(m+1))`.

The terms of lowest possible order in `ds wedge dH` come from both `(-2r a t^(-2r-1)dt) wedge (phi' t^m dz)` and `(a' t^(-2r)dz) wedge (m phi t^(m-1)dt)`. Their combined coefficient at `t^(m-2r-1) dt wedge dz` is exactly

`-(2r a phi' + m a' phi)`.

The repaired result correctly conditions the comparison on this coefficient being generically nonzero. Then this is the leading coefficient on the left of `ds wedge dH = 2V dx wedge dy`. The right side has order `k-3r` and leading coefficient `2b u(0,z)`, so equality of orders gives `m-2r-1 = k-3r`, hence `m=k-r+1`; equality of coefficients gives the displayed identity. If the combined coefficient vanishes identically, the next nonzero coefficient in the full expansions controls the order, and `phi'` being nonzero alone does not recover that formula. This is correctly stated now.

The pole cancellation, exact-J identity, and horizontal comparison remain valid under the hypotheses already stated in the result. In particular, the horizontal coefficient has no same-order competing term because the leading `dH` term there is `h'(z)dz`.

## Scope and outcome

The result still treats only this same hypothetical Keller source and scalar map, and presents the valuation identities as necessary tests. It does not claim classification of every target-infinity end, a bound on all finite atypical values, or existence/nonexistence of the source. It keeps crossings and resolved point strata in the open obligation.

**Review outcome: repaired comparison passes.** The combined coefficient and the conditional formula `m=k-r+1` are correct. The target-infinity boundary classification remains open as stated.
