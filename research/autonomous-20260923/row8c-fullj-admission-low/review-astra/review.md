# Independent review of root-prime contact and extraction budgets

VERDICT: PASS — INDEPENDENT-PASS-WITH-SCOPE.

REVIEWED SCOPE: Every actual missing prime of the original plane Keller
normalizer centered at (t=0,B=d), d nonzero, has e>=a+b and e>=L+1,
with the normalized contacts and minimal extraction length in the candidate.
Index two therefore forces the first ordinary exceptional and all the
stated output-layer inequalities. The rational local control is sharp.
FIRST production, prime placement and unrestricted admission remain open.

FIRST BAD BRIDGE: none.

## Frozen evidence

Base: `b22105bf2a23d66b7d0218c7e7dd5e04c1c677d1`.
Candidate patch SHA-256:
`96a0a7c7c6f5bd1bfd3e0dfb4a818347654d1b17324c0d2b8e1b9383fb43b882`.
Proof SHA-256:
`f43d5360f6542f3de4c3a261683454b21afd1107888797930294ac7575985873`.
The patch, proof and all ten source hashes in the candidate freeze matched
at review time. `source-hashes.json` records the review inputs and oracle.
No authoritative state, integration or promotion was performed.

## Reconstruction

Direct differentiation in the SAME original field gives
`dx∧dy=-dt∧dB/B`. As d is nonzero, this is a unit form at p.
The valuation is normalized, so a,b are positive integers and B is a
unit. Hence v(x)=-ma and v(y)=(m+1)a; their indicated gcd is exactly a.
For t=z^a A and B-d=z^b C on a smooth extraction, differentiation gives
order at least a+b-1, including when leading differentials cancel.

At the generic point of its finite target curve, choose a local equation
h for that curve and a separating tangential parameter q. On the source,
h=z^e H with H a unit, and the residue of q is nonconstant. Characteristic
zero makes its tangential derivative nonzero. Thus dh∧dq has order e-1.
The target affine volume differs from dh∧dq by a unit at this generic
point. Normality makes the actual finite-normalizer prime smooth
there, and its valuation is unchanged by resolution. The full original
Keller scalar therefore equates this order with that of dx∧dy, proving
e>=a+b. There is no assumption of residue degree one or target-curve
smoothness at every closed point.

A divisorial valuation centered at a smooth surface point is extracted
by its finite sequence of infinitely near point centers. The center after
each nonterminal blowup lies on the just-created exceptional. The pullback
of the original unit form has effective SNC exceptional divisor. At a
free center its next order is k+1; at a satellite center on an older
exceptional it is k+k'+1 with k'>=1. Additional coordinate strict
transforms have order zero and do not weaken this bound. Thus after L
blowups the order is at least L. This includes satellite centers, and
uses the valuation's extraction sequence, not the length of an arbitrary
global resolution. With e=2, necessarily L=1 and a=b=1.

Substitution B=d+tz is now the actual first exceptional. Coefficients are
regular near d because they are Laurent polynomials in B and d!=0.
At each negative t power j, the potentially offending Taylor terms have
powers z^i with i=j-k; distinct k give distinct i. These monomials are
linearly independent in C(z), so cancellation cannot hide a bad layer.
This proves exactly the displayed all-layer criterion. Regularity along
the prime follows from P,Q being elements of the finite target ring.
Both restrictions cannot be constant because the finite map sends a
prime divisor to a curve. The conclusion does not infer nonconstancy
merely from a chosen leading coefficient.

## Local control and independent calibration

For arbitrary n>=1, P=u/t^n and Q=t^(n+1)/(n+1) have unit Jacobian -1.
The primitive projective triple vanishes at the origin, so its base
point is genuine. The successive charts u=t^j z_j have polar P for
j<n and regular nonconstant P=z_n at j=n. The integral closure of
C[P,Q] in C(t,u) is C[P,t]: t is integral, this polynomial ring is
normal, has the correct field, and is finite over the target. Its unique
prime with t positive is (t), of ramification n+1 and residue degree one.
Consequently every finite-curve-image valuation centered at the origin
is this prime; divisors over closed points do not supply further affine
dicriticals. Contacts (1,n), length n and index n+1 give equality in
both bounds. The source functions are rational, not original-plane
polynomials, so the retired implication is only the local unit-volume
FIRST/upper-bound shortcut.

`timeout 120 python3 independent_oracle.py` passed. It independently
differentiates the symbolic toric and arbitrary-n local maps, checks a
satellite chart with contacts (2,3) and form order 4, and checks a regular
first-exceptional expression against a deliberately polar mutation.
These exact identities calibrate the argument rather than replace it.

## Dependency and novelty scope

The reviewed root-to-prime theorem supplies existence when starting from
a polar leading root. For this candidate's conditional statement about
ANY already-given actual prime, its root-production argument is unnecessary:
only the same-field normalizer interface and the full Keller identity
are consumed. The coordinate/form calculation and point extraction give
the new same-prime budgets directly. The coefficient criterion and
FIRST=>index two were already available in the placement certificate;
the reverse implication and arbitrary-index local control are the additions.
No historical novelty is asserted.

The GI finite repairs and nodal conductor calculations are not dependencies
of this theorem. Neither the Q54 cap index 36 nor its unresolved full-cover
placement is contradicted by a lower index bound. The three-dimensional
normalization control remains untouched: the extraction-length assertion
uses successive point centers on a surface, and this argument never
supplies finite-map inversion. Ramification/form order itself has broader
analogues and should not alone be advertised as exclusive to dimension two.

REPLACEMENT ARGUMENT: none needed.
CONDITIONAL SUFFIX THAT SURVIVES: the entire stated theorem and local no-go.
UNNECESSARY DEPENDENCIES: GI8--GI10 and nodal conductor work; root existence
is needed only for a root-based consumer, not the given-prime budget.
NON-CLAIMS: no new row-8c exclusion, no upper index bound, no global cap
location, no original-polynomial counterexample, and no solution of JC2.
REOPENING CONDITION: a same-prime index/contact/placement producer using
original polynomiality or other actual-source information beyond local
unit volume can turn these necessary bounds into a stronger consumer.
