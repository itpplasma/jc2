# Independent review: G14 divisorial-order adapter

**VERDICT: REPAIR.** The generic divisorial identity and the G08 signed ledgers are correct at their stated scopes. One pointwise assertion at a marked fold is too strong: an unramified residue map and a simple fold do not force the leading normal coefficient `a(t0)` to be nonzero. Finite maps can have special local ramification excess there. The global order-only no-go survives after deleting that assertion or adding an explicit no-excess/transversality hypothesis; the packet does not establish a global Keller realization.

## Freeze and provenance

The candidate `attempt-divisor/result.md` has SHA-256 `1e012c1ff649e78ed397bb5fe679894e611f2ae6150b2e691d4252b70c2f464b`, as assigned. `HEAD` is the stated base `6a6b9e60597db4ed483fd3bdad896c348d8eb0f6`; tracked and index diffs from that base are empty. I recomputed every cited input hash in the packet's provenance table; all match. The local `candidate.patch` is only the author's parent packet, so the reviewed child claim is the exact result file pinned above.

## Generic missing-prime order

At the generic point of an actual missing prime `Z`, the finite normalizer map is a finite extension of DVRs over the generic point of the image curve. In characteristic zero it is separable and tamely ramified. After choosing a target normal parameter `X` for the smooth generic image curve and a parameter `s` at `Z`, one has `X = unit*s^e`; a parameter along the image has generically nonzero derivative under the residue extension. Thus the pulled-back target area form has order `e-1` along `Z`. Since `dP wedge dQ = c*omega`, this gives `k_Z=ord_Z(omega)=e-1` on the strict transform of the genuine missing prime. This is a generic divisorial statement. It does not assert the same pointwise leading coefficient at every closed point of `Z`; later blowup divisors and exceptional curves are not assigned this `e`.

The packet's expansion at a smooth simple fold correctly gives the coefficient `e(aq'-bp')`; if `p'(t0)=0`, `q'(t0) != 0`, and `a(t0) != 0`, its order is `e-1`. The unsupported step is the asserted implication from residue-unramifiedness and the fold to `a(t0) != 0`.

A finite local map shows why that implication needs another hypothesis. Set

```text
(P,Q) = (t^2 + s^2*t + s^3, t).
```

It is finite because `s` satisfies the monic equation `s^3 + Q*s^2 + Q^2 - P = 0`. The divisor `Z=(s=0)` maps to the smooth parabola `(P,Q)=(t^2,t)`; its residue map is the identity, hence unramified. The restriction `p(t)=t^2` has a simple fold at `t=0`. In coordinates, the coefficient of `s^2` in `P` is `a(t)=t`, so `a(0)=0`. Equivalently, the target normal coordinate `P-Q^2` pulls back as `s^2(t+s)`: its generic order along `Z` is `e=2`, but at the fold the other factor also vanishes. The Jacobian is `s(2t+3s)`, of generic order `1=e-1` along `Z`, with higher pointwise vanishing at the fold. This example is a finite-map control, not a Keller source. It refutes only the claimed implication from finite-map/residue/fold hypotheses to a nonzero special normal coefficient.

## G08 identities and value blindness

The G08 derivations used here are correct under their common resolved model and full-boundary hypotheses. On `H_P`, the nonzero tangential derivative of `P` and pole of `Q` give `k_E=-q_E-1`, `u_E=m_E-q_E`; symmetrically `k_E=-p_E-1`, `u_E=m_E-p_E` on `H_Q`. The complete generic-fibre pole sums are `sum_(H_P) q_E*d_P(E)=mu` and `sum_(H_Q) p_E*d_Q(E)=mu`. Combining these with the source-coordinate pole-degree formula gives the displayed signed forms, including the subtractive nonpositive-`m` terms. The singleton specialization uses `n_P(D)=4`, `n_Q(D)=5`, and the actual-prime Euler term keeps `e_i` separate from residue degrees `f_i`. No sign or degree term was silently dropped.

These identities and generic divisor orders record degrees and valuations, not the grouping of distinct critical points under `p`. The two charts
`P=c_i+z_i^2+s^e, Q=d_i+z_i` have Jacobian `e*s^(e-1) ds wedge dz_i`; taking `d_1 != d_2` keeps the image points distinct while changing `c_1=c_2` to `c_1!=c_2` changes equality of their `P` fold values. They are valid formal local order controls (with compatible boundary order for `omega`), not a glued quartic normalization, full global ledger realization, or Keller pair. Read at precisely that local/order-only scope, they support the packet's no-go. They do not establish that every global constraint in an actual `(4,5)` source is independent of critical-value incidence.

## First bad bridge and valid suffix

The first bad bridge is the sentence concluding that an unramified residue chart at a simple `p`-fold forces `a(t0) != 0` and hence the same pointwise order `e-1`. Require transverse normal nonvanishing/no local excess at that point, or state only the generic divisorial order.

The valid suffix is: `k_Z=e-1` generically on genuine missing primes under the finite separable characteristic-zero hypotheses; the reviewed G08 polar and source-coordinate identities; and the scoped conclusion that these order/degree entries alone do not encode the finite critical-value labels. The formal charts do not supply an actual-source counterexample or settle admission to G14.
