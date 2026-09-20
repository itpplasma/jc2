# Luna review: simple-branch contact finite determinacy by Bézout

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.** Review base:
`da43e7bb6c4b9d5dcb4f13dede9438989ac446ac`.

Reviewed inputs:

```text
contact-ideal-finite-determinacy-bezout-20260920.md
  sha256 9ed43bc553107bf9c46cf6502d58db41c48a56b9c1a686890f3ec3f98d41d1d3
check_contact_ideal_finite_determinacy_bezout.py
  sha256 bbbba977bd3d4d2649ebc71a413284929a41a64f5647f7819db5a2ecd23bc8dc
```

The proof is correct at its stated simple-branch scope. The Euler identity

```text
g = M*phi - s*phi'
```

and the coefficient relation `(M-n)[s^n]phi=[s^n]g` imply that contact of
`g` beyond `B=(d-1)*max(d,M)` makes
`H=Psi-c*s^M` vanish to order greater than `B` on the lifted branch. The
simple-branch hypothesis `F_v(0,alpha) != 0` identifies this order with the
local intersection multiplicity. Bézout then forces a common projective
component of the homogenizations of `F` and `H` when no such component was
assumed. The resonant coefficient is handled by subtracting `c*s^M`; no
illegal division by `M-n` is used.

The exact replay passes the two post-resonant finite-contact examples and the
identically resonant example. It records `B=20`, order `8` in the first
example, `B=6`, order `4` in the second, and the expected common component
when `g` vanishes identically.

The result is deliberately projective. A common component can be supported at
infinity, and the packet does not provide the actual native simple-branch
adapter, the required contact order in a Keller source, or an argument turning
the projective component into an affine common polar component. Ramified
branches and unrestricted source transport remain outside scope. No q3 or
JC2 conclusion follows.

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/check_contact_ideal_finite_determinacy_bezout.py
```

Verdict: **PASS WITH SCOPE**; the notation and branch-formulation repairs are
included in the reviewed note, with no further mathematical repair required.
