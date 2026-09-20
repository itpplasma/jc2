# Independent Luna review — irreducible-fiber genus filter

20 September 2026. **PASS WITH SCOPE.** This review does not promote the
packet to an unrestricted JC2 result and does not edit authoritative files.

## Frozen inputs

Base: 6ad7675aa825e1cf47f771ef7dd905a11c1bf92d

Input hashes:

    85789a44dc3aa27f42d43d8a38070c8a4b43a51c437c57e67a099415b4dbea98  187-irreducible-fiber-genus-filter.md
    85d8bd5349b7c24729937efa871900409973444760a2fe56e58b09e5dd3ee096  check_irreducible_fiber_genus_filter.py

## Replay

    PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/187-irreducible-fiber-genus-filter/check_irreducible_fiber_genus_filter.py

The replay returned PASS_EXACT_IRREDUCIBLE_FIBER_GENUS_CONTROLS for the two
automorphism controls and the reducible non-Keller control.

## Audit

The genus-one differential argument is valid under the displayed hypotheses:
the generic affine fiber is smooth and geometrically integral, its units are
exactly \(k^*\), \(Q\) is nonconstant, and
\(\Omega^1_{U_\eta/k}=\mathcal O(U_\eta)\,dQ\). A nowhere-zero holomorphic
differential on a genus-one completion makes \(dQ/\omega\) a constant unit;
then \(dQ\) would extend holomorphically across infinity, contradicting a pole
of the nonconstant function \(Q\).

The genus-zero consumer correctly uses \(\nu_P=0\), \(n_\infty\ge1\), the
reviewed Picard identity, and the finite-normalization boundary budget to
obtain \(N=0\) and then \(\mu=1\). The extra nonvertical target-direction
exclusions are valid for finitely many nonconstant boundary-image curves.
Target automorphisms preserve \(\mathbf C[P,Q]\), the normalization, \(N\), and
\(\mu\).

## First unsupported bridge

The Kaliman irreducible-fiber theorem is an imported hypothesis here, not
proved by this packet. Even after that reduction, no source-global obstruction
excludes the remaining genus-\(\ge2\), irreducible-fiber case, and no universal
rank bound or JC2 conclusion follows.
