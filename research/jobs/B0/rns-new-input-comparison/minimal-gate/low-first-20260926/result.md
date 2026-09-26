# B0 minimal-gate result: no surviving intermediate input

**Disposition:** scoped no-go for the reviewed adjunction-sign mechanism as a
new `B0_NEW_GLOBAL_INPUT`. This does not close or refute the consumer.

## Candidate and exact scope

The candidate is a relation on the complete literal-RNS source that forces
the total positive finite ramification defect to vanish, or balances it using
all factors and the complete source-boundary tree. At a clean point its local
quantity is

```text
Delta_p = ord_p(eta_i) - ord_p(H_i)
        = e_p / gcd(e_p, I_y) - 1.
```

For generic-centred transverse contacts (`I_y=1`), this is `e_p-1 >= 0`;
the reviewed lower bound ensures some positive finite ramification. Thus the
proposed source-global statement would have to exclude or balance those
positive contributions across the complete source. The archived review
explicitly classifies this as a JC2-strength source-global exclusion, rather
than an intermediate input distinguishing the full Keller pair from the
localized/arbitrary-jet controls.

## Hostile control and review boundary

Hostile control: keep the reviewed clean-point hypotheses and the local
identity, but permit a positive finite ramification index `e_p>1`. Then
`Delta_p=e_p-1>0`. Any claimed invariant obtained from that identity alone,
one factor, boundary degree, or fixed finite jets is compatible with this
control; it has not supplied the required joint-source exclusion. For the
boundary-stratum formula, the intermediate stratum contributes `e-1`, while
the `z=0` and `z=infinity` strata contribute `-(M-1)e-1` and `(M-1)e-1`,
respectively, with `M=(r-1)(s-1)`. A proposed cancellation must therefore
account for the actual full source boundary tree, not merely cite the local
stratum signs.

Independent review should check the exact literal-RNS ring, primes, and source
coordinates against any cited neighboring result; verify that the claimed
identity genuinely couples all factors and boundary strata; and challenge it
with the positive-defect clean-point control above. A proof that simply assumes
the total positive defect vanishes is circular at this gate.

## Evidence, gap, and nonclaims

Evidence: `/tmp/jc2-low-first-20260926/B0-archived-review.md`, extracted from
archive commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`. The dispatched
worktree evidence path `research/frontier-parallel-20260920/B0/52-luna-review-adjunction-sign-strata.md`
is absent here; the supplied archive copy is the evidence used.

First unsupported implication: the full polynomial Keller source forces the
total positive finite defect to vanish, or supplies a proved all-factor,
full-boundary balance. No such implication is present in the supplied review.

Nonclaims: this does not disprove existence of a different genuinely new joint
input, establish the global sign inequality, prove nonexistence of finite
ramification, or close `B0_NEW_GLOBAL_INPUT`/`B0_GLOBAL_SIGN`.

Next distinct falsifier: produce an explicit identity on the exact complete
literal-RNS source, with matched rings, primes, and source coordinates, whose
all-factor and boundary-tree terms force a strict constraint absent from
arbitrary finite-jet and one-factor controls; then send that identity for
fresh independent Luna review. If it only recovers `Delta_p` or assumes away
its positive sum, the mechanism fails this gate.
