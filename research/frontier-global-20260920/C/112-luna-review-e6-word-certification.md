# Independent proof-audit: E6 path-to-word certification

VERDICT: PASS (scoped; conditional on the published SIROCCO contract and the frozen Sage/libsirocco implementation)

## REVIEWED SCOPE:

I audited the four frozen coefficient-space paths in the E6 root model
`F(z,t,r)=f(z)-f'(t)z+t f'(t)-f(t)+r`, at the stated nonzero shift
`r=epsilon`: the ordinary cusp at `t=1`, the first and last roots of `P`,
and the fixed-`t0` normal circle.  The scope is the bridge from those actual
root paths to the four exact elements of `B5`, including initial-root
isolation, endpoint docking, certified continuation tubes, exact PL crossing
extraction, and the positive-radius radial premise.  It does not review the
centralizer theorem, the source adapter, or any claim about unconsumed node
branches.

## FROZEN INPUTS AND RECEIPTS:

The primary packet, script, and warning-free forced-precision log are:

```
a3e3975e5d60b13604241955dab3693aff875a1fe20ce2762efc2d906e7f80b0  /tmp/sol-e6-word-certification.md
6cccb5fb0feb361f671d17929f2b2054b3c7a09285c9daacfb46115cfb7e1be6  /tmp/sol-e6-word-certification.sage
196232ba0e7275ab48219d4f6082ecef21233ca60044281759a929a10f218e82  /tmp/sol-e6-word-certification.log
```

Fresh replay command: `cd /home/ert/proj/jc2 && timeout 240 sage
/tmp/sol-e6-word-certification.sage > /tmp/luna-e6-word-replay.lpSECL.log
2>&1`; exit status 0 and the output hash is the same
`196232ba0e7275ab48219d4f6082ecef21233ca60044281759a929a10f218e82`.

The independent tie audit and the independent MPFR-to-rationalization audit
were run from `/home/ert/proj/jc2`:

```
9500368d7c04c65ac35f29d783c5d2146c4523e3f77e6987e84948e0fe93305e  /tmp/luna-e6-tie-audit.sage
50bc385c4a3de037c872322067ec355f1e3d6d444dd519e878a3cb47c741296d  /tmp/luna-e6-tie-replay.iJPPcA.log
e379bd3e85eb712d42a231dbe5d5144c7372154d37960c16ff04a690511a6ce7  /tmp/luna-e6-rationalization-audit.sage
fc48ffd1eab68d9da3f8bb4532e3d67bf51d3117e1b18180aab41001e0fd3f38  /tmp/luna-e6-rationalization-replay3.MjviBh.log
```

The separately reviewed radial premise is frozen by

```
6e37ea5c942c29a72c54a095156479508d10dd2a0594a69a6a04155841da3534  /tmp/sol-e6-peripheral-certified.md
537842c97f496a850a07d3bd2dbe6ba73cac5f2f7c46da4b9584dcf0347a8bdd  /tmp/sol-e6-peripheral.sage
5b9d52849447c9c81ee7212f0b209465509e4a614bc2ed743c3b358f5bad45b1  /tmp/luna-e6-radial-replay.UA1SkT.log
```

The installed source/implementation hashes used for the contract audit are
`d1acc5fbbfe1dc58eded355e3def6dd2a67d91e8963f7716377236ea37c7121c`
for `zariski_vankampen.py`,
`9bf59f7a3fbb99f604a73199c122270d262fb7fc42abbb19a8ace10748f5af39` for
`sirocco.pyx`, `90a9108175c55489966c2b3838493721132442b3b6877e50f7ccccd9665c2b92`
for the Sage extension, `18c2ab607efec0b5b83d4ac0596a84ecb89caa0bf7f6f7bbb922cb53bbcde36d`
for `libsirocco.so`, and
`e4e6063240a00dbdf3dfb116fc6ab14dcfec0cc02c9ed19731786a573414388e` for the
primary SIROCCO postprint.

## FIRST BAD BRIDGE: none within the reviewed conditional scope

The packet does not claim that the installed numerical library is a formal
kernel theorem.  With that trust boundary stated, no unsupported
source-to-root or root-to-word implication remains.

## EVIDENCE:

### 1. The paths and the intended labels are the same paths

The script uses `t0=2-2i`, `rho=1/200`,
`epsilon=(100+37i)/10^14`, and for each `c` the exact based path

```
t0 -> c-i*rho -> c+rho -> c+i*rho -> c-rho -> c-i*rho -> t0.
```

The square is positively oriented.  The normal path is the positive circle
`epsilon, i*epsilon, -epsilon, -i*epsilon, epsilon` at `t0`.
The exact QQbar roots of
`P=81*t^4-162*t^3+36*t^2+30*t+25` were replayed in the frozen Sage
environment in the displayed order; `roots[0]` is the left/lower node and
`roots[-1]` the right/upper node.  This agrees with the retained E6 path
labels, rather than inferring labels from a permutation quotient.

The exact returned words are:

```
cusp:       s3*s2*s0*s3^-1*s2*s3*s0^-1
node_first: s1^-1*s2^-1*s1*s3*s1^-1*s2*s1
node_last:  s0*s3*s2*s1*s0*s1*s0^-1*s1^-1*s2^-1*s3^-1*s0^-1
normal:     s2
```

The first three are respectively the consumed cusp (`L1`), `L2`, and `L5`
labels; the last is the normal meridian.  The final comparison is exact Sage `B5`
equality, not a string or permutation comparison.

### 2. Initial isolation and endpoint docking

`braid_in_segment` starts from the exact QQbar roots at each endpoint and
isolates them in pairwise disjoint ComplexIntervalField boxes using the exact
endpoint polynomial and interval Newton containment.  Its source retries
until every initial interval is disjoint.  At both endpoints it calls
`roots_interval_cached`, whose Newton test encloses each exact root in a
disjoint rectangle.  Every returned PL endpoint is accepted only when it
lies in exactly one such rectangle; otherwise the function doubles
precision and retries.  A successful return therefore includes the two
docking braids from rectangle centers to the PL endpoints.

The centers used by Sage are rational representatives inside the exact
isolating rectangles, not silently asserted exact algebraic roots.  Since
the rectangles are convex and pairwise disjoint, the straight docking paths
are valid fiber paths.  All 110 strand continuations and all 66 calls to
`braid_from_piecewise` returned at the forced 424-bit precision, and every
endpoint match accepted exactly one isolating rectangle.  Shared segment
endpoints are therefore in a common disjoint-root frame up to these explicitly
retained docking paths.

### 3. Certified tube homotopy and implementation boundary

The primary SIROCCO paper, Section 2 Theorem 1/Corollary 1 and Section 3.1,
states the interval-Newton implication used here: a successful validated
step has a unique root in its box, and the actual root strand and the PL
approximation lie in disjoint certified tubes.  The installed Sage source
forms coefficient interval boxes containing the exact QQbar affine path,
calls `homotopyPath_mp` at precision above 53, and only returns after the
library call is non-NULL.  The Cython wrapper raises on NULL; Sage retries
at doubled precision.  The forced run had no retry diagnostic at 424 bits,
and exited 0 with the four exact words above.

Sage converts the returned MPFR coordinates to QQ before exact crossing
extraction.  I checked this additional bridge independently: 110 returned
strands, 66 PL calls, maximum MPFR-to-QQ coordinate displacement
`4.62e-128`, minimum exact rational pair separation
`1.298e-7`, and minimum PL breakpoint spacing `1.155e-9`.  Thus the exact
rational PL path is a braid-preserving perturbation of the returned MPFR PL
path by an enormous certified finite margin in this frozen run.  This is
implementation evidence, not a replacement for a formally verified MPFR or
SIROCCO implementation.

### 4. Exact crossing extraction and tied-crossing audit

`braid_from_piecewise` synchronizes all rational breakpoints, detects real
order reversals exactly, computes rational crossing times, and determines
the Artin sign from exact rational imaginary separation.  The packet's
wrapper independently rechecked all 42 order reversals and found no zero
separation.  The separate audit found, over all 66 calls:

```
events=42, endpoint real ties=0, endpoint complex collisions=0,
simultaneous exact crossing times=0, shared-strand tied events=0.
```

Hence no endpoint tie or simultaneous-crossing ordering convention is being
used invisibly by the exact Sage routine.

### 5. Actual complement paths, not merely formal parameter loops

The radial certificate proves the strict interval inequality for every
directed edge of all six based loops and the fixed-`t0` normal disk.  The
reverse triangle inequality gives `K(t,r) != 0` for every
`0 < |r| <= |epsilon|`; with the discriminant factor `r`, the frozen
nonzero-shift paths lie in the polynomial discriminant complement.  The
positive-radius annular homotopy supplies the local peripheral interpretation;
it is not an illegal contraction through `r=0`.  Combining that premise with
the SIROCCO tubes gives actual root-path braids, not just numerical plots.

### 6. Negative controls

The radial script's large-epsilon test reports the expected bound failure,
and the old low-precision replay reports the expected SIROCCO fallback
diagnostics.  These controls distinguish the certified small shift from an
uncertified scale and are not used as positive word evidence.  No claim is
made that a negative control alone proves the word list.

## REPLACEMENT ARGUMENT: none required

## CONDITIONAL SUFFIX THAT SURVIVES:

Subject to the SIROCCO paper/installed-library trust boundary, the four
displayed elements are the exact Artin braids of the actual frozen cusp,
first-node, last-node, and normal root paths.  The centralizer-generation
review may consume these words.  The conclusion remains conditional on the
independent radial certificate and on the stated common root-frame convention.

## UNNECESSARY DEPENDENCIES:

No permutation generation, centralizer equality, source-group isomorphism,
cover enumeration, or unused-node continuation is needed for this path-to-
word result.  The old warning-bearing run is not needed once the forced
424-bit receipt and the implementation contract are frozen.

## NON-CLAIMS:

This report does not prove `Gamma=C_{B5}(s2)`, any source-to-root
identification, conjugator-equivariance of retained source labels, or a
kernel-verified implementation of interval Newton/MPFR/SIROCCO.

## REOPENING CONDITION:

Reopen if any path constant, root-order convention, endpoint polynomial,
Sage/SIROCCO hash, or radial certificate changes; if the forced run falls
back from 424 bits; if a tie/collision appears; or if the project requires
formal verification of the external SIROCCO implementation rather than the
conditional certified-library contract used here.
