# Luna Max review: monodromy-generation bound

Reviewer: Luna Max, 20 September 2026. Frozen base:
9c22764dfce628405f34d759c5418d6676401307.

Reviewed packet hashes:

- P-INV-A-topology-2:
  0a3f3114d2968b3d497be6270aa3c72253a1294e0c96dd78910c1bd1d122f4b0
- mathematics verifier:
  1f078eefbbc0740f336de66bd3d377376149e683e998e60adb83d1c9c45eb6f6
- replication verifier:
  607603e409997eeac7ef7acbff8eb5f5f73ac37c392060925c0b093e57197e6b

## Verdict

**PASS WITH SCOPE.** For a hypothetical polynomial Keller pair with generic
field degree mu>=2, the packet's generation inequality is correct under its
two named imported inputs:

    r * sum_i m'_i * kappa_i >= mu - 1,
    kappa_i = sum_(j over i) (e_j-1) f_j = m_i - F_i.

Here the Chau parametrization makes the P-projection of the complete
nonproper set proper and finite of degree r sum_i m'_i, and affine
Zariski--van Kampen supplies honest generation by the meridians of one
generic P-line. The same argument gives the weaker s-form. The permutation
inequality itself is proved here and is sharp.

The corollaries using the global missing-sheet Euler bound E2 are conditional
on E2's recorded scope (smooth disjoint missing affine lines and normalized
nonproper components A1). No unrestricted monodromy theorem or JC2 closure
follows. The Zariski--van Kampen theorem and the Chau degree statement are
literature inputs; this review does not promote them beyond the repository's
recorded applicability.

## Independent proof

For a permutation sigma on a mu-element set, let kappa(sigma) be the sum of
cycle lengths minus one over all cycles. Build a graph whose vertices are the
sheets and whose edges join successive entries in every generator cycle. The
graph components are exactly the orbits of the generated subgroup. If the
generators act transitively, the graph is connected and therefore has at least
mu-1 edges. Consequently

    sum_a kappa(sigma_a) >= mu-1.

For a generic P-line, Chau's parametrization gives r*m'_i intersection
meridians with h_i, so the complete nonproper set is met in
N=r*sum_i m'_i points. The properness of P restricted to the nonproper set is
essential: the affine Zariski--van Kampen theorem then says these N meridians
generate pi_1(A2 minus S_F). Their monodromy permutations generate the
transitive sheet image.

At a generic point of h_i, a missing divisor E_j contributes f_j cycles of
length e_j, while retained affine sheets give fixed points. Therefore

    kappa(rho(m_i)) = sum_j (e_j-1) f_j = m_i-F_i.

There are r*m'_i generators of this type for component h_i. Applying the
spanning-graph inequality yields exactly the displayed bound.

This argument does not accidentally treat unramified missing sheets as
retained: e_j=1 contributes a fixed cycle and contributes zero to kappa,
while F_i still counts it. It also does not use any braid relation, so no
unproved relation calculation is hidden in the inequality.

Under E2, sum_i m_i<=mu-1. If r=1 and every m'_i=1, the generation bound gives
sum_i(m_i-F_i)>=mu-1, while E2 gives sum_i m_i<=mu-1; hence
sum_i F_i<=0, contradicting F_i>=1 for every nonproper component. For mu=2,
E2 forces one missing unit with kappa=0, contradicting the bound. These are
conditional low-degree filters, not new unrestricted results.

## Controls

The exact symbolic controls were replayed:

    python3 research/unblock-round-20260920/packets/P-INV-A-topology-2-lemma.py
    python3 research/unblock-round-20260920/packets/P-INV-A-topology-2-passports.py

Both exited zero. They reproduce 100000 random spanning-graph samples,
sharp equality families, cycle-type identities, and the stated bounded
passport enumeration. The optional geometric-control script was attempted but
cannot run in this environment because Python has no numpy module:

    ModuleNotFoundError: No module named 'numpy'

That failure affects only the supplementary non-Keller geometric examples,
not the theorem proof or the two symbolic controls.

## Boundary

The first unsupported step for a fully self-contained use is the imported
affine Zariski--van Kampen generation theorem, followed by theorem-level
verification of Chau's degree parametrization. A finite permutation survivor
still need not lift to a polynomial Keller pair. The inequality is sharp at
the permutation level, so it cannot be strengthened by transitivity alone.
The nonabelian complement problem, the finite-contact B0 consumer, and
unrestricted JC2 remain open.

Promotion: INDEPENDENT-PASS-WITH-SCOPE for
UNBLOCK_20260920_MONODROMY_GENERATION_BOUND.
