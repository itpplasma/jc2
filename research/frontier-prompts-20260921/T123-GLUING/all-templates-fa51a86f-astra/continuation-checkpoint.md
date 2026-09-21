# Live T123 continuation checkpoint

21 September 2026. AUTHOR-PROOF / independent review PENDING.
Publication repair: 4a1f75f3fed5fe41a97e4ccdf0ab3144cb1880c2.
Finite-axis consumer: 0887ec9ae998ce1b66a00885c3ed884f0b3b1667.
This containing commit adds the multi-Puiseux/polar/resonant checkpoint.
All 13 original archived files remain byte-identical. Their NOT PUSHED
strings are historical; README.md supplies current publication provenance.

## Exact results

FA: for the stated actual finite smooth-critical-axis germ with literal
monomial discriminant, f(a+b)-1 | ea OR eb. Same-prime cap coupling gives
H(a+b)-1 | a(S-a-b) OR b(S-a-b). This removes all nonempty tails from the
(3,7) consumer and makes its final signed filling determinant C5 unnecessary.
The original empty-tail exclusions remain; no additional source premise is
inferred from merely integral local degrees.

RA: in the resonant one-pair case S=a+b, the cap order A divides a OR b.
Every mixed-factor order violating this is excluded. In particular all
(4,9), A=6, H=1+6k, e=2+13k numerical caps, k>=1, are nonrealizable as
actual finite germs, although their older arithmetic/index tests pass.

FALSIFIER: for every odd d>=7, the displayed polynomial germ with critical
image (t^4,t^6+c t^d), c!=0, has N=24,e=9,f=1,r=15 and two characteristic
levels. Using its reduced first pair in the one-pair formula gives 27/2.
It is not a Keller counterexample. At c=0 f becomes two and r becomes six.

REPAIR: for an arbitrary owned branch, the classical polar calculation on
the ACTUAL smooth source gives N=(e-1)fm-mu_line+1. At a smooth-axis quotient
of order H and normalized degree one, r=(m-1)(e-1)-kappa with
kappa=(mu_line+H-1)/H a nonnegative integer. Exact source Euler then gives
mu-1=(T+1)M-cT-K_pol. This last identity is a consumer, not universal exclusion.

## Checks actually executed

Python 3.13.5, SymPy 1.14.0. The finite-axis checker passes 38 named controls
and 2530 bounded primitive-weight regressions. The multi-Puiseux checker
passes 84 named controls, including symbolic all-d/all-k identities. Both
new scripts byte-compile. The two original checkers replay byte-for-byte
via check_packet.py --replay, and the original 13-file manifest matches.
No Lean, full repository gate or independent mathematical review was run.

## Ownership, source pins, and first remaining implication

The root local-degree producer and Part II endpoint/QS argument are consumed
at the pins in continuation-freeze.json; they remain AUTHOR. We do not
duplicate or certify the root owner's H=alpha proof. The first applicability
review must compose that SAME-normalization pair with actual-gluing/02,04,05
and the analytic finite-axis proof. C5 was removed only from the actual-germ
consumer, not from arbitrary numerical C1--C4 records.

For multi-Puiseux sources the next genuine mathematical task is to constrain
the ACTUAL inverse-line Milnor numbers in K_pol by the resolved map/cap data.
Choosing those integers to satisfy Euler is forbidden. Resonant orders
that divide one factor, other coprime pairs, nonprimitive/multipiece infinity
and reducible complete divisors are not excluded by this checkpoint.
Universal C_20260921_T123_GLUING_RESIDUAL and JC2 stay OPEN.

Latest dependency compare at freeze preparation:
a6faf3ea3c6f610df7bbd8daafbbe4e07fc1b784. Changes after 0887ec9a concern other
lanes, not consumed T123 inputs. Authoritative PLAN/graph/bibliography remain
untouched; integration-continuation.md contains proposed deltas only.
