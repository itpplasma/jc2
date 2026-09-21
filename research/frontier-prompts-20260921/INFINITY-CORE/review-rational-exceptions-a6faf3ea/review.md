# Independent Luna Max audit: rational exceptional source scopes

Date: 2026-09-21. This is an independent review artifact; it does not edit
the candidate, PLAN, proof graph, route ledger, or idea ledger.

## EXACT TARGET

Audit the two exact members of

```text
p(s) = s^4-s^6,
q_delta(s) = q0(s)+delta(s^3-2s),
q0(s) = s^9-(3/2)s^7+(3/8)s^5+(19/64)s^3-(3/32)s.
```

The two distinct review tracks are:

1. `delta=5/64`: verify finite birationality, the complete collapse of the
   finite `p=0` normalization fibre to one target point, and the exact
   composition into reviewed C/267 when the reduced image is the complete
   irreducible nonproper divisor of an actual Keller source of degree `mu>1`.
2. `delta=31/1728`: verify finite birationality, the two nonimmersive
   preimages of `(4/27,0)`, the exact one-centre defect formula, and whether
   all other finite defects really vanish. Preserve any residual allowed by
   that formula.

The tracks are mathematically distinct because C/267 is a one-point-fibre
consumer, whereas the second track has a non-collapsed `p=0` fibre and uses a
local defect ledger.

## FREEZE AND INPUTS

Before freezing I ran `git fetch origin main`; the checkout and remote both
resolved to

```text
f9e5badf3d1c3cc062157578d41c30201d733d96
```

The unrelated shared-checkout changes were preserved:
`scripts/README.md`, `scripts/gate.py`,
`research/frontier-prompts-20260921/INFINITY-CORE/braid-growth-4a1f75f3/`,
and `research/r24-common-prefix/global-prefix-verification.json`.

The candidate and its author oracle are committed at this exact HEAD:

```text
candidate proof.md       blob e8537b8222bad2ee59caff8de0e7b38c8b7433be
                          sha256 7599e35ca8d8fff34dc7d86cb8c28fb6ddbccd327542af4936ad38596b8f1cfc
author checker .py       blob d1e691a0290e641ebf46a2f37ddd7ffcfc139b23
                          sha256 aebed520885a750b9f71c0fc21dcb641253da0285ad20a8dbd1659c8477dc6e0
author receipt.txt       blob aa3fb12d8ff4f435e015c1d670c3b11824bf0475
                          sha256 2e37fad040d062376aeecc418bbfb5e0734245284eeac835b0702e8a9a26a359
```

The final refresh from `a6faf3ea` to `f9e5badf` changed only the marked-
continuation/T123 documentation paths; a path-limited diff showed no change
to the candidate or any listed mathematical dependency.

The relevant exact dependency blobs are:

```text
C/267 author       f166aa1e198943cedc0a1bff183e0a5aa054465d
C/267 review       721a66a19e4136996b14c0d12f7315cc60c3e074
C/201              6b172e8fac3217a752b022708681d8a88e5a352f
C/202 review       e6c763738a67c59bb47d75887cf32fa24b9e2dea
C/251              5f07ad10b490aa8f1f89288e69751ba2904ca7d9
C/252 review       104880861cb17facce59e1bc72abace149bca6ab
C/287              0cdd83ccdd375743d361b5ec4d14ff4182b9513d
C/288 review       db6f86eafde5aef79f1e3ad05f3a415339578f3e
immersed extension be44ed7b1118e00ccc5ed23d9c3d26a2cad2afb6
C/299 review       24c463620b20a35b297c4cc26b86df91350c8a13
```

The preamble, workflow, and authoritative context were read at this freeze;
their current blob IDs are `7884479f8ad0d9e159b61f1ed820af4219a912ee`,
`341fecb4e85cdc7f918c6cd0f71cd2ceff6e64bd`,
`c1223fadf1b31ca63c54911089acdac98f5022b4`,
`5d5cf81456853472f8977ba04b80070dbcb369cf`,
`d6f1a58107c8514bd2e226aff3b5d654afc98ae9`, and
`551a5b10b9a7a9498d8753a58653e4be61ba518e` for the worker preamble, PLAN,
proof graph, route ledger, and idea ledger respectively (AGENTS.md was also
read; its blob is `d50ff027d1e894b3fe22c88787f228fd988b6b4f`).

## FIRST UNSUPPORTED BRIDGE

For `5/64`, the first possible application bridge is the use of C/267's
one-point-fibre theorem. Its reviewed hypotheses are exactly the complete
irreducible actual-source hypotheses needed here, so that bridge passes with
scope.

For `31/1728`, the author packet correctly identified the apparent bridge

```text
every finite target value z != y* has immersed branches
    => Delta_z=0.
```

The current main contains the independently reviewed C/299 local cyclic
extension repair. Reconstructing its local lemma with C/126 shows that this
bridge is valid pointwise at an all-smooth finite value, even when the same
global component has a singular branch elsewhere. The first bad bridge is
therefore later: trying to turn the surviving `e=1,n_y*=0` ledger state into
a contradiction, or claiming that it excludes the member.

## INDEPENDENT EXACT CHECKER

I wrote `check_rational_review.py` independently from the author checker. It
rebuilds `p,q_delta` from the defining formula, computes the two collision
gcds over `Q(s)[t]`, computes the post-diagonal resultants, checks both exact
factorizations and residues, reconstructs the symbolic ledger, and runs the
two parameter mutations. It does not assert the source-topology bridge; that
is audited below from the reviewed local lemma.

Command, run twice with byte-identical output:

```text
python3 -B research/frontier-prompts-20260921/INFINITY-CORE/review-rational-exceptions-a6faf3ea/check_rational_review.py
```

Environment: Python `3.14.6`, SymPy `1.14.0`; `29/29` checks passed. The
checker SHA-256 is
`01bf9f5213501e7810fa03bdc2a7e437a52645665653c486a7df7c13025c4425`.
The deterministic JSON output SHA-256 is
`086665a61271d77c6c9a5b778a3fa03dccb4673a0ced68b89ea4989f4c512800`.

The independent run returned both collision gcds as `t-s` and both
post-diagonal gcds as `1`. Its exact post-diagonal resultants were:

```text
5/64:
s^2(s-1)^2(s+1)^2(3s^2-2)^2
  *(8s^6-4s^4-s^2+2)*(25s^8-10s^6-11s^4+8s^2+4)/32768

31/1728:
(3s^2-2)^6(24s^4-4s^2-7)
  *(77841s^8-44361s^6-32751s^4+19551s^2+8281)/470184984576.
```

The deliberate controls are `5/64 -> 3/32`, which makes both `q(1)` and
`q(-1)` nonzero, and `31/1728 -> 1/54`, which makes the residue modulo
`3s^2-2` nonzero. The quartic factor at `31/1728` is even, divides `q`, and
has no common root with `p'`; it is an exact smooth-branch collision control.

## TRACK A: `delta=5/64`

### VERDICT

**VERDICT: PASS.** Scope label: **PASS-WITH-SCOPE**.

### REVIEWED SCOPE

The exact statement is conditional on the reduced image being the complete
irreducible nonproper divisor of an actual polynomial Keller map with
`mu>1`, with its displayed finite-birational `A1` normalization. It excludes
this one exact family member under those hypotheses.

### EVIDENCE

The monic relation

```text
S^6-S^4+p=0
```

makes `C[s]` finite over `C[p]`, and hence over the intermediate image ring
`C[p,q]`. The independent function-field gcd is `t-s`, so the finite map to
its irreducible image has generic degree one. Thus its normalization is the
displayed `A1_s`.

The exact factors are

```text
p(s) = -s^4(s-1)(s+1),
q_5(s) = s(s-1)(s+1)(8s^6-4s^4-s^2+2)/8.
```

Consequently the complete set-theoretic normalization fibre over `p=0` is
`{0,1,-1}`, with multiplicity four at `s=0`, and all three points map to
`(0,0)`. The multiplicity four must be retained in the description, but it
does not defeat a one-point support statement.

C/267's reviewed theorem is not componentwise: its complete irreducible
support and finite-birational hypotheses are explicit. It proves local
nontransitivity at every point, including multibranch values, and proves
that a finite projection fibre supported at one affine target point has its
local complement image surject onto the full complement group. Its proof
allows critical fibres, several normalization points, and singular or
tangent branches. The C/201--202 actual-source interface supplies the
missing-prime degree inequality `d<mu`. Therefore an actual transitive
degree-`mu>1` source would be both locally nontransitive and generated by
that local image, a contradiction.

### FIRST BAD BRIDGE

None within this conditional one-member composition. The first failure is
only an overextension that drops complete support, irreducibility, finite
birationality, or the actual Keller source interface.

### CONDITIONAL SUFFIX THAT SURVIVES

The algebraic finite-birational and collapsed-fibre statement remains valid
for the abstract parametrized curve, independently of whether an actual
Keller source exists. The actual-source exclusion is the narrower C/267
composition above.

### NON-CLAIMS AND REOPENING CONDITION

This does not exclude an uncontrolled component of a reducible nonproper
support, the `31/1728` member, either complex exceptional member, the whole
six-sheet family, or universal special-infinity geometry. Reopen if the
consumer is applied componentwise or without the complete actual-source
hypotheses.

## TRACK B: `delta=31/1728`

### VERDICT

**VERDICT: PASS for the exact conditional statements.** Scope label:
**PASS-WITH-SCOPE**. The member is **not excluded**.

### REVIEWED SCOPE

The exact surviving result is: finite birationality; exactly two
nonimmersive branches over `y*=(4/27,0)`; all other finite target values have
only smooth analytic branches; the local source bridge gives
`Delta_z=0` for `z != y*` under the complete actual-source hypotheses; and
the ledger then leaves `e=1,n_y*=0`. No contradiction or actual Keller
realization is claimed.

### EVIDENCE: finite map and branch calculation

The independent checker obtains

```text
q_31(s)=s(3s^2-2)^2(24s^4-4s^2-7)/216,
p'(s)=-2s^3(3s^2-2),
gcd(p',q_31') ~ (3s^2-2).
```

It also verifies

```text
q_31'(0)=-7/54,
p(s)-4/27=-(3s^2-2)^2(3s^2+1)/27,
q_31 mod (3s^2-2)=0,
q_31 mod (3s^2+1)=-s/8.
```

Thus the only common derivative zeros are `s=+-sqrt(2/3)`, and both map to
`y*=(4/27,0)`. The other two points in the `p=4/27` fibre have nonzero
`q`-values and are not on `y*`; `s=0` is a critical point of `p` but is
immersed because `q'(0) != 0`. Since the map is finite birational, the two
distinct normalization points over `y*` give exactly two analytic branches.

Every finite singular value other than `y*` can therefore only be a collision
of branches whose normalization parameters have nonzero derivative. Those
branches are smooth individually; this does not assert that the image is
free of nodes or tangencies. In particular the even quartic
`24s^4-4s^2-7` divides `q_31`, is paired by `s <-> -s`, and has no common
root with `p'`, giving an explicit smooth-branch collision control. Finally,
`q_31(1)=13/216` and `q_31(-1)=-13/216`, so the `p=0` fibre is not collapsed
and C/267 cannot be substituted here.

### VALIDATION OF THE ALL-OTHER-DEFECTS-ZERO BRIDGE

This bridge is valid at the stated complete actual-source scope, but only as
a pointwise finite-value statement.

Let `z != y*` be a finite singular value and let `O` be a local monodromy
orbit of a missing normal-fibre point over `z`. C/126's orbitwise missing
branch assertion supplies one distinguished analytic target branch `beta`
for `O`, while every other branch meridian acts trivially on `O`. The C/299
local cyclic-extension lemma, independently checked in its review, applies
whenever this distinguished `beta` is smooth (the other branches may be
singular or tangent). It identifies the orbit cover with

```text
(u,v) -> (x,y)=(u^a,v),   a=|O|,
```

so the missing prime in this orbit maps isomorphically to `beta` and there
are no retained sheets from `O` along `beta`. If `r_O` denotes the retained
part of `O` on its distinguished branch, `r_O=0`.

The C/126 disjoint-complement count gives, directly,

```text
Delta_z = |intersection_j R_(z,j)| - n_z
         = sum_(missing local orbits O over z) r_O.
```

At `z != y*` every analytic branch is smooth by the derivative calculation,
so every summand is zero and `Delta_z=0`. This deduction uses the local C/299
lemma and C/126 at one finite value; it does not invoke C/299's narrower
global “all components immersed” theorem, and it does not make any claim at
the singular distinguished branches over `y*`.

### LEDGER RECONSTRUCTION AND FIRST BAD BRIDGE

For the irreducible member let `e=mu-d>0`, and at a finite value write
`Delta_z=mu-b_z e-n_z`. The reviewed C/287--288 source-Euler budget is

```text
e + sum_z Delta_z = mu-1.
```

At `y*`, `b_y*=2`. Solving the two displayed equations gives exactly

```text
n_y* = 1-e + sum_(z != y*) Delta_z.
```

After the validated pointwise vanishing, this becomes `n_y*=1-e`. Since
`e` is a positive integer and `n_y*` is nonnegative, the only possible value
is

```text
e=1,  n_y*=0.
```

This is the exact first bad bridge for any attempted exclusion: the ledger
does not contradict this residual. The independent checker includes the
explicit symbolic control `e=1,S_other=0,n_y=0`; with `mu=2`, `b=2`, and
`Delta_y=0`, it satisfies the complete budget. Thus the conditional
`e>=2` exclusion is valid, but no exclusion of the member follows.

### CONDITIONAL SUFFIX THAT SURVIVES

The finite algebra, branch count, all-other-smooth-defect vanishing, and
single-centre formula survive independently. A future source consumer must
handle the two nonimmersive branches and the residual `e=1,n_y*=0`; C/267's
one-point fibre hypothesis is unavailable because `q(+-1)` are opposite
nonzero values.

### NON-CLAIMS AND REOPENING CONDITION

No actual Keller map realizing this member is asserted. No claim is made that
the two branches at `y*` are excluded, that the complex pair is handled, or
that special-infinity coverage is complete. Reopen only with a reviewed
consumer for the residual, or with a new source theorem that genuinely rules
out `e=1,n_y*=0`; do not relabel the ledger residual as a contradiction.

## PROOF-AUDIT SUMMARY

```text
TRACK 5/64
VERDICT: PASS (scope label PASS-WITH-SCOPE)
REVIEWED SCOPE: one exact complete irreducible finite-birational actual-source member
FIRST BAD BRIDGE: none inside C/267 composition
CONDITIONAL SUFFIX: abstract collapsed fibre and one-member C/267 exclusion
NON-CLAIM: no componentwise or universal-family exclusion

TRACK 31/1728
VERDICT: PASS (scope label PASS-WITH-SCOPE for the conditional suffix)
REVIEWED SCOPE: exact algebra, two-branch centre, pointwise zero defects away from it,
                and the single-centre ledger
FIRST BAD BRIDGE: treating e=1,n_y*=0 as impossible / claiming member exclusion
CONDITIONAL SUFFIX: e>=2 is ruled out after the validated zero-defect bridge
NON-CLAIM: no exclusion of 31/1728
```

## FINAL HANDOFF

```text
LIVE SHA: f9e5badf3d1c3cc062157578d41c30201d733d96
TARGET: exact source compositions at delta=5/64 and delta=31/1728
STATUS: independent PASS-WITH-SCOPE for both exact conditional tracks
NEW RESULT: 5/64 composes validly into reviewed C/267; at 31/1728 the
            all-other-smooth-defect bridge is valid pointwise via C/299+C/126,
            but the exact residual is e=1,n_y*=0
FIRST OPEN IMPLICATION: a reviewed source consumer for the 31/1728 residual;
                        do not infer its exclusion from the ledger
DOWNSTREAM CONSUMER: C/267 for 5/64; C/287--288 ledger plus the local C/299
                     cyclic lemma for the 31/1728 conditional suffix
EXACT CONTROLS: 29-check independent checker, both gcds/resultants, d5/d31
                mutations, quartic smooth collision, explicit ledger residual
RESIDUAL CLASS: 31/1728 with e=1 and n_y*=0 after all other finite defects vanish
FILES: review.md; check_rational_review.py
COMMITS: none; no push requested or performed
REVIEW REQUEST: coordinator may integrate this evidence without promoting any
                universal special-infinity or JC2 claim
```
