# Paper continuation of adaptive tail certificates

10 September 2026. Original unrestricted JC2 remains OPEN. All new general
arguments in this packet are AUTHOR PROOFS, independent review pending.
`PLAN.md` remains the sole live dashboard.

## Results delivered

[First bands](first-bands.md), committed in `a5f01ef7c369f612516482c681ffe878626d6247`:
for p=6,q=9 and beta>=2, arbitrary monic D and deg R<=beta give the explicit
ordinary ideal identity T_(6beta-1) in (T_1,...,T_(6beta-2)), over the full
normalized coefficient ring, including nilpotents. The next strict band
beta<deg R<4beta/3 is excluded over every characteristic-zero field.

[First overlap](overlap.md), committed in `52d55b982cf0df410189108b54632db10752837a`:
when beta=3s, deg R=4s, the high tails force D and E to be polynomials in
L of degrees three and two. For s>=2, composition makes the prescribed
first nonzero tail of order 18s-1 impossible. This closes the requested
(beta,deg R)=(9,12) family. The next strict band is excluded by the exact
nonzero coefficient 243/(1600 a_5^2) of H L^2 after coupled division,
including (11,15).

Combined, for beta>=4 this excludes all A=D^6+R with deg R<7beta/5 from
the forced scalar system, retaining arbitrary D,R coefficients and every
effective Magnus coefficient. The coverage is deg R<=12 at beta9 and
<=15 at beta11. This is a remainder-family result, not exclusion of entire
Keller degree sectors or the unrestricted original-plane residual ideal.

## Scope boundaries and exact controls

The scalar control beta2, D=t^2+1, R=t^3 has T_1=...=T_10=0,T_11=1/16
with the explicitly retained coefficients in first-bands.md. It is not a
polynomial Keller pair or a fixed-constant Laurent descent branch.

At 5s=2beta, the overlap note supplies an exact beta5,s2 polynomial control
satisfying the first two coupled quotient equations but having the next
carry W=243/2. It fails the full tails at T_12=729/2. It blocks only the
unsupported extension J=Hq(L) beyond the strict range.

The next carry has degree at most 5s-2beta. It has not been eliminated.
The next uncovered campaign remainder degrees are 13 (beta9) and 16
(beta11), whose carry degrees are at most two and three. General approximate
sixth-root remainders can have degree up to 5beta-1. No theorem forcing a
residual Keller map into the excluded interval has been supplied.

Guccione--Guccione--Valqui, arXiv:1406.0886v3, Proposition 4.3 and Section 4,
provide homogeneous scalar solutions outside degree-dividing cases. Thus a
universal pointwise scalar exclusion is not a viable substitute for original
descent. Primary HTML inspected; no external implementation or proof prose
was copied. This packet makes no historical novelty claim.

## Reproduction

From the repository root:

    python research/tail-block-overlap-20260910/check.py
    python research/tail-block-overlap-20260910/check_symbolic.py

The first uses only the standard library and passed 101 exact rational
assertions, including a separate binomial-expansion oracle. The second uses
SymPy 1.14.0 and passed 11 universal symbolic identities, including a separate
all-column compiler for the four denominator blocks. Two fresh processes
per script gave byte-identical outputs saved in evidence.json and
evidence-symbolic.json. Checks are not independent mathematical review or
an all-degree proof; the written arguments carry the general claims.

No previous cluster coverage, jobs, source files, or theorem evidence was
rerun or modified. This run did not perform a Lean build, remote cluster
execution, or formal verification. The mathematical proofs were committed
promptly before the final replay/dashboard integration.

## Provenance and preserved concurrency

Input main was `0e78ed6767e699eb7695017d006d626a44627cf8`, already containing
the concurrent distinct-order improvement, the row-restoration packet and
prior wave records. New files are isolated in this directory; the dashboard
addition preserves the earlier text and source boundaries.

The proofs use the same-owner row-restoration/scalar-tail packets and
independently derived binomial and monic-division identities. Author proofs,
finite self-checks, explicit falsifiers, and remaining open tasks are kept
separate. Neither cyclic coefficient fields nor auxiliary tail solutions
are identified with the original Keller normalization.
