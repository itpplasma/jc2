# Polynomial-part crossing: completed full mixed-power obstruction

10 September 2026. Original unrestricted JC2 remains OPEN. The new general
arguments are AUTHOR PROOFS, independent mathematical review pending.
PLAN.md remains the sole live dashboard.

## Outcome and scope

The full high-tail systems for (beta,deg R)=(9,14),(11,17) are excluded.
The result is an all-coefficient theorem, not a census or an assumption
that the newly polynomial term vanishes. The paper proves the interval

    p=6,q=9, D monic of degree beta, A=D^6+R,
    3beta/2 < deg R < 8beta/5
       => no full high-tail solution.

Every coefficient of D,R and every effective Magnus parameter is retained.
No generic nonzero-a_5 chart is used. Combining with the earlier author
proofs gives, for ODD beta>=5, exclusion of the forced scalar system for
all deg R<8beta/5. At beta9 this means deg R<=14; at beta11, deg R<=17.
For even beta the exact middle degree 3beta/2 remains outside these strict
interval arguments. Do not assert an all-beta combined theorem.

This is a normalized-tail theorem over characteristic-zero fields,
including C(z). It is not an ordinary universal-ideal certificate over a
nonreduced parameter ring, exclusion of all p,q sectors, or original JC2.

## What changed mathematically

The new polynomial part C=(3/8)[L^2/D]_+ is retained. The fifth equation
is M D=F5-CL/6+Chi, not the predecessor's zero-C equation. An all-parameter
quotient syzygy gives a relation linear in E,L,H, with the term -CL/6.
Its degree structure forces a new nonconstant polynomial Z and makes the
separately bounded correction Chi vanish.

Two independently obtained expressions for E-ZL have opposite Z^2
coefficients, +20a_5/9 and -20a_5/9. Thus the FULL equations force a_5=0;
we do not divide by a_5 or remove its zero stratum. On that forced stratum,
the third and fourth residuals are

    A3 L+B3(Z)=0, A4(Z)L+B4(Z)=0,
    deg_Z B3=4, [Z^4]B3=12xi!=0,
    deg_Z B4<=4, [Z]A4=A3.

If A3=0, the nonzero quartic is impossible. Otherwise L must be quartic
in Z, but A4 L then has degree five in Z and cannot cancel B4. This rules
out the apparent compositional resonance as well as the nonresonant cases.

## Paper and commit map

- proof.md, commit d03236acea04c426b4ea02d66fc400d1fdff4d7f:
  corrected eight-block system and exact full-tail cutoff. Its provisional
  OPEN classification is superseded by obstruction.md, not its identities.
- three-power-stratum.md, commit 7946bce724bbbb2cb9755f7a07032046efe715aa:
  independently useful restricted three-power exclusion for deg R<2beta.
  This is explicitly not an all-Magnus theorem.
- obstruction.md, commit 50a7ef9c94c05ac68fd1aea16fd5f6eef2edea8b:
  full mixed-power theorem in the new interval, including both assigned cases.

## Executed checks and controls

From the repository root:

    python research/polynomial-part-crossing-20260910/check_crossing.py
    python research/polynomial-part-crossing-20260910/check_obstruction.py

The standard-library checker passed 102 functional exact rational assertions
plus 14,625 bounded integer cutoff checks (14,727 total). It directly expands
the original A powers and compares all tails through 6beta+2 with the eight
blocks, retains a_5=0 and nonzero controls, checks the fifth correction,
and uses a separate binomial oracle. Some checks concern partial first-beta
charts, not full scalar solutions; the evidence scope states this explicitly.

The SymPy 1.14.0 checker passed 33 symbolic/specified-case assertions plus
1,880 bounded degree-inequality checks (1,913 total). These include all-column
compilation, the exact quotient identities, opposite quadratic coefficients,
and the terminal quartic obstruction. Integer bookkeeping is not additional
independent theorem evidence. Both checkers ran in two fresh processes with
byte-identical outputs. Their SHA-256 hashes are in the evidence files.

The known beta2 scalar point T_1=...=T_10=0,T_11=1/16 is still accepted.
Monomial beta9 and beta11 partial controls with a_5=0 fail at T39 and T48,
respectively, both equal to -1/16. They refute the old early-tail nonzero-a_5
inference, not the new full theorem. Three-power controls retain nonzero
lambda,mu and cancel the first rational block but fail at the cubic block.

All checks are self-audit and alternative algorithms, NOT independent
mathematical review. No Lean build, external reviewer, or new cluster
execution was performed by this packet.

## Exact remaining boundary

The next uncovered campaign degrees are 15 (beta9) and 18 (beta11).
At 5s=3beta, writing h=2s-beta, the strict inequalities s>3h become equalities.
Chi and the polynomial-division remainders can acquire new nonnegative parts;
this theorem does not eliminate them. General approximate-sixth-root
remainders can have degree up to 5beta-1 and other p,q sectors remain.

There is no full scalar survivor in the two families settled here, so no
fixed-Magnus Laurent/Kummer/descent analysis of a survivor is claimed. The
survivor-first guardrail remains binding: a partial carry solution is not
a full scalar component; a scalar component is not an original Keller map.
No universal small-remainder bound is assumed, and no universal pointwise
scalar-emptiness programme is asserted.

## Provenance and concurrency

Initial main was 1ba6034c807084885bcd7b4fb64360816296e4b8. Concurrent cluster
and boundary-search changes through 852d51b and 9eaaab6 were preserved; their
finite search results were not used to prove this theorem, rerun, or modified.
Earlier author proofs and their review qualifications remain unchanged.

Primary background: Guccione--Guccione--Valqui, arXiv:1406.0886v3, inspected
in HTML for the canonical-system and scalar-existence guardrail. All new
binomial/division calculations and implementations were independently written
in this session. No external proof prose or code was copied; no historical
novelty claim is made.
