# Coefficient-base generalization: integration handoff

9 September 2026. ORIGINAL UNRESTRICTED JC2 REMAINS OPEN.
Author derivations and self-checks only; no independent review or formalization.

## Scope and concurrency

Initial JC2 research intake: 7ad974f3b72be59d80886ff1d98c3ae3c06261ae.
Before publication main had advanced to a925fce3b50b0c844db1d0260cce09b618883036.
The three intervening commits and their updated Stafford-inspired assignments
were read and preserved. This packet does not edit PLAN.md or another lane.
Its two mathematical notes were pushed in
462c737ed78302ae3d8adb4c52340ebee52bf377.

## Proved here at author level

- An explicit canonical diagonal idempotent for any constant-unit-Jacobian
  map over any commutative coefficient ring; the complementary factor is a
  finitely presented algebra containing exactly the off-diagonal collisions.
- An exact equivalence between the fixed-degree complex-plane problem, one
  universal unit-ideal certificate, and polynomial inversion of the universal
  normalized map over its FULL nonreduced coefficient ring. The inverse degree
  on that ring is not forced to equal the field bound d.
- A finite polynomial correction for a nilpotent inverse residual, including
  a degree bound depending on the nilpotence exponent.
- The exact coefficient-adic intersection identity: the invisible intersection
  of all coefficient-ideal powers equals the entire off-diagonal factor.
- Stabilization retains the factor by polynomial extension. The actual Keller
  scaling homotopy retains it by LAURENT extension, although every infinitesimal
  neighborhood of its identity fiber has zero off-diagonal factor.

The Bezoutian framework is existing literature, credited in DIAGONAL.md. The
nilpotent test family is the existing S8 control, not a new counterexample.
These equivalences and obstruction identities DO NOT prove the target factor
zero. No arbitrary-degree certificate or separatedness theorem was obtained.

## Exact next missing mathematical step

Construct the unit certificate in DIAGONAL.md, Section 3, uniformly in d,
or prove coefficient-adic separatedness for this particular plane algebra.
An attempted Stafford-style support proof must provide a real finite module,
its bounded filtration, and its support restrictions. Neither formal vanishing
nor finite presentation as an algebra provides those inputs. The source-scaling
calculation in ATTEMPT.md is the mandatory check against that shortcut.

S8's degree-dependent radical certificates would feed the proved nilpotent
repair. This is a compatible alternative proof object, not a claim that S8,
S9, or the concurrent D-module/incidence generalization tasks are completed.
The current PLAN.md remains the sole allocation dashboard.

## Executed evidence

Three fresh runs of `python -I check_diagonal.py` gave byte-identical JSON:
92 scalar assertions in 28 named groups, SymPy 1.14.0. The count includes
entries of matrix identities and does not measure mathematical completion.
The script SHA-256 is
7e9779a2401dd4c0c77f758579af371fa0a0f015f12feae89b2b10a4188f4ecf.

The nilpotent test checks both inverse compositions and the unit certificate.
The three-variable control checks det DF=1, the actual distinct collision,
polynomial cotangent matrix identities, and Laurent collision sections of the
source-scaling family. No expanded six-variable determinant, independent
mathematical reviewer, parallel agent, or full repository suite ran here.
