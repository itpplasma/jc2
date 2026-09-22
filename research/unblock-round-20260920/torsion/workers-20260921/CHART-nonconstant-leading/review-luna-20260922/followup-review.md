# Focused follow-up: repaired nonconstant-leading chart theorem

Reviewer: Luna, 22 September 2026.  This follow-up audits only the changed
working-tree bytes of `02-result.md`; it does not edit author or authoritative
files and does not commit or push.

## Frozen input

```text
original packet base: 77a39a21
current checkout HEAD: f84c57b8a16934fa73409359ee74fab8e8229b62
file: research/unblock-round-20260920/torsion/workers-20260921/CHART-nonconstant-leading/02-result.md
base blob: 7e71a761e0c53f55ca29530455136023c31d02b8
working-tree blob: 3bf77c81c030d8e32e0a8ea8a58c8958698c56cf
working-tree SHA-256: 3c952f0fd5f0179b8030397ced9d889fe79508644ff6bb1e406f91abcccfd3f8
binary patch SHA-256 (77a39a21 -> working tree):
  0d2b697487a912d7ce8be87a393203b8f31e93007e28644e135d4c90c7a5a21a
```

The patch contains only the three requested repairs: the max-with-zero
valuation convention, the explicit `phi(V)=hZ` ring identification, and the
positive/zero c-degree split in Corollary 4.1.

## Focused audit

1. The new definitions

   ```text
   mu_A=max({0} union {(-v(alpha_i))/(d-i): 0<=i<d, alpha_i!=0}),
   mu_B=max({0} union {(-v(beta_k))/(N-k): 0<=k<N, beta_k!=0})
   ```

   are defined for every `d,N>=1`, including `d=1` and `N=1`.  Under the
   pole contradiction at least one displayed ratio is positive, so `mu>0`;
   the lowest-face argument and its `crit_A/crit_B` assertions are unchanged.
   If both degrees are one, the lower coefficients are polynomial constants
   and the pole assumption is impossible.  No new exceptional branch is
   introduced.

2. The map

   ```text
   phi:C[V,u] -> C[Z,u],  V |-> hZ,  u |-> u
   ```

   is injective because `h` is a nonzero polynomial and substitution into the
   domain `C[V,u]` has no kernel.  It maps `C[At,Bt]` exactly onto
   `C[A,B]` and fixes `u`.  The `V`-depression is performed before applying
   `phi`, after the leading coefficient has become constant; applying `phi`
   to the resulting monic equation is therefore a valid integrality transfer
   and does not replace the original source chart.

3. Corollary 4.1 now states the positive-degree theorem explicitly.  Its
   added boundary cases are correct: for nonnegative degrees, one zero degree
   and coprimality force the other degree to be one, which is covered by the
   reviewed low-degree RL/CI case; two zero degrees force zero Jacobian.  The
   claimed exclusion therefore has no hidden `d=0` use of Theorem 3.

No changed line alters the valuation proof, the CUBIC-cascade hypotheses, the
legal target descent, or the RL source entrance.  I found no remaining
unsupported bridge in the repaired scope.

## Checks

```text
git diff --check -- <02-result.md>
exit 0

python3 -B <CHART-nonconstant-leading>/check_reduction.py
ALL PASS (20 exact C1--C12 checks)
```

The executable check is a bounded behavioral control only; the PASS verdict
comes from the repaired proof audit, not from the finite table.

## Final verdict

**PASS at the repaired stated scope:** Theorem 2 and Theorem 3 for all
positive coprime `Z`-degrees, arbitrary polynomial leading factor `h`, and
`J in C[u]` nonzero; plus Corollary 4.1's separately handled zero-degree
boundary and the legal `(3,N)/(N,3)` descent under its reviewed hypotheses.

This does not promote the theorem or close any residual. The nondividing
`gcd(d,N)>=2` class, multiple-prime/singular-normalizer chart coverage,
novelty, and unrestricted JC2 remain open.

VERDICT: PASS-WITH-SCOPE
FIRST BAD BRIDGE: none after the three repairs
REMAINING SCOPE BOUNDARY: positive coprime chart theorem, reviewed RL/CI
entrance, and reviewed legal descent only
