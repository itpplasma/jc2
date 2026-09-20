# Luna review: contact-ideal finite-determinacy falsifier

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.** Review base:
`50cd171e07a0998f36b6d0c71d1b97f9ccca5188`.

Reviewed inputs:

```text
contact-ideal-finite-determinacy-falsifier-20260920.md
  sha256 30e1eced253e1ca93ded9720690f6eb3f083e052fe7aa2c651574917076a26c1
check_contact_ideal_finite_determinacy_falsifier.py
  sha256 362c879c030710c333315d29f269b6620739c267cc42d0e5d23dcc035894b9b5
```

The checker and the cited branchwise, contact-staircase, confluent-Hermite,
triple-root and fourfold controls replay successfully. The smooth example
has `E_1,...,E_7=0`, `E_8=c^2`, Groebner basis `(2v+s^4,s^8)` at `c=1`,
and polynomial gcd one. The `m=3,4` examples have `F_v(0,0)=0` and require a
Newton/Puiseux treatment rather than ordinary Hensel division.

The local newest-band pivot is valid at its stated simple-branch scope. The
stronger inference from nonresonant triangularity plus Euler resonance to a
unit saturated contact ideal or a common polar component is **not** valid
without a post-resonant order bound, an explicit resonant leakage factor, and
branch-lift/Newton hypotheses. No source-uniform, Keller, or JC2 conclusion
is supported.

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/check_contact_ideal_finite_determinacy_falsifier.py
```

Verdict: **PASS WITH SCOPE**; no repair required.
