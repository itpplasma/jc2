# Independent review of G10c v3 scope correction

**Verdict: PASS, WITH SCOPE.** The v3 correction accurately withdraws the
unsupported degree-one consequence of G10b and preserves the v2 table only as
the formal specialization (d_E=d_{E'}=1). That specialization satisfies the
listed G08 scalar identities and the applicable Le–Weber conditions. It is
not a simultaneous global realization.

## Frozen inputs

- Base commit: `6a6b9e60597db4ed483fd3bdad896c348d8eb0f6` (matches `HEAD`).
- v3 candidate SHA256:
  `46145301b85c65719afdcb7230a0f3205eb963f5c28534fb0d52d4385f33be10`.
- `freeze-v3.json` SHA256:
  `60eef96ff3edde954019854d6d5ad466c640197d810ab2103f32069d0493dfba`.
- Le–Weber primary PDF SHA256:
  `a12ff5c987b2a9a6993959a610ef64b9f7cb30345773d815e8bd9854f9b93d82`.
- I independently recomputed the candidate and every input hash listed in
  `freeze-v3.json`; all match, including G10b, its review, G10c v2 and its
  review, and G10d.

## First bad bridge and repair

The first bad bridge in v2, if read as an actual-source deduction, is:

> no critical point of the surface morphism (P:X_P\to\mathbb P^1) on (E)
> implies that (P|_E) is unramified and has degree one.

This implication is false. A smooth surface projection can have no surface
critical points while its restriction to a curve is ramified. For example,
project (\mathbb P^1_z\times\mathbb P^1_t\) to (z), and take the curve
(z=t^2): the surface projection is smooth, while its restriction to the
curve has degree two and ramifies. This is the distinction made explicitly
in Le–Weber (1994), pp. 378–379: non-equisingularity can refer to a critical
point of the restriction, whereas **strong** non-equisingularity requires a
critical point of the surface map itself (or a bamboo with multiple
components).

G10b leaves (E) on a one-component bamboo with no surface critical point,
so (E) is not strong. It therefore does not force or bound
(d_E=\deg(P|_E)) beyond (d_E\ge1). Le–Weber's degree-one exclusion applies
to a strong dicritical; it does not rule out degree one on this non-strong
singleton. The v3 correction properly retains (d_E) as a free positive
integer and changes the G08 (E)-term to (q_Ed_E), symmetrically
(p_{E'}d_{E'}) for the (Q)-polar component.

## Formal (d_E=d_{E'}=1) ledger

At the specifically chosen values in v2, the displayed equations recompute
as follows:

- Target-polar pole sums: (q_Ed_E=4\cdot1=4=\mu), and
  (p_{E'}d_{E'}=4\cdot1=4=\mu).
- On each polar branch, (k=-5,m=3), hence (u=k+m+1=-1). The signed
  source-degree contribution is (md=3=\mu+ud=4-1).
- The common strong divisor (D) is counted once among missing primes, not
  in either target-polar set. Its (mfn) term is (1\cdot1\cdot2=2);
  the formal (Z) term is (1\cdot1\cdot1=1). Thus the missing-prime
  sum is 3, and each displayed source-coordinate degree is (3+3=6).
- The Euler assignment is (\mu=1+e_D+e_Z=1+2+1=4), with the stated
  zero local excesses.
- Le–Weber does not exclude the assignment: (E,E') are non-strong
  singletons; (D) is the separate strong common dicritical, with both
  restriction degrees two and positive coefficient (k_D=1). It is neither
  a non-common strong dicritical nor a degree-one strong dicritical.

These checks establish formal compatibility with the cited scalar identities
and Le–Weber restrictions. The local branch models do not glue the divisors
into one surface or one polynomial pair, and (Z) remains a formal ledger
entry.

## Correction to the earlier review's scope

The v2 review's `PASS` is valid only for its expressly stated narrow claim:
the listed (E,D,Z) values satisfy the cited scalar restrictions as an
assignment. Its local calculation of the chosen degree-one branch is not
evidence that G10b forces (d_E=1). The v2 result's inference of degree one
from surface noncriticality must be withdrawn, as v3 does. Read together,
v2 plus its review must not be used to assert that every actual G10b survivor
has (d_E=d_{E'}=1).

## Review fields

**REVIEWED SCOPE:** Validity of the v3 scope correction and formal
compatibility of the v2 (d_E=d_{E'}=1) specialization with the named
Le–Weber and G08 scalar conditions.

**FIRST BAD BRIDGE:** The v2 actual-source inference from surface
noncriticality on (E) to unramified restriction / degree one. No unsupported
bridge remains in v3's corrected scope.

**REPLACEMENT ARGUMENT:** Use (d_E=\deg(P|_E)\ge1) as an unconstrained
parameter in the polar identity. Retain v2 only as the explicitly chosen
degree-one formal assignment. This repairs the scope, not the missing
global-source theorem.

**CONDITIONAL SUFFIX THAT SURVIVES:** The G10b necessary profile and the
formal scalar-consistency witness at (d_E=d_{E'}=1). The cited scalar
identities alone do not contradict that specialization.

**NON-CLAIMS:** No bound on other (d_E,d_{E'}); no simultaneous realization
of (E,E',D,Z); no actual Keller source; no G09 or JC2 conclusion. G10b
remains conditional at its stated actual-source scope.

**REOPENING CONDITION:** A polynomial-pencil or source-global theorem that
bounds the restriction degrees, or a global compatibility theorem relating
the polar branches to (D), would be needed to extend this result beyond the
formal specialization.
