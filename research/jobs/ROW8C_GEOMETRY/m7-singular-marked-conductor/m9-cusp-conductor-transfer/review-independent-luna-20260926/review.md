# Independent audit: chart cusp and source-plane correction

**Disposition: PASS WITH SCOPE.** The chart-to-source-plane correction is
valid on the stated conditional m=9 carrier. It proves a plane-branch defect
of 17 and unibranch conductor exponent 34 for the individual pushed-down
branch. It proves no m=7 transfer or source realization.

## Frozen input

- Base commit: 075839cf83adaedef6a47540453b9ad72e1af460
- Reviewed result: research/jobs/ROW8C_GEOMETRY/m7-singular-marked-conductor/m9-cusp-conductor-transfer/result.md
- Result SHA-256: 1b65bd40e2cd279a2472aec64a65727620688377fd8b632940acd8e0c9b2104b
- Result patch SHA-256 against the base: ef3aa7768aebbddd503167038be2d35d3e9e36203d460b3ea7bdc83abe76e2aa
- Corrigendum SHA-256: d5f25839a0e1bf5400a0ae42c2b2e84860556da9655d48920fa0b1cabc4765e3
- Prior review hashes checked against the freeze:
  - review-luna-low/review.md: 773455f1ff7fec6b08572c7d8bdcf5be105bfafa97fc33171170f424a8cf2369
  - review-second-independent/review.md: 5f55348ad6a739813fadffa7332165e49b0d69da6a30acffa755d59a38752135

The corrigendum freeze also pins the m=9 source result and source review
blobs used for the exact chart identities; their hashes match its manifest.
The second independent review reconstructs the projective branch and checks
the RH/adjunction identity and coarse arithmetic. The present review freeze
records this exact result and patch.

## Chart branch and pushdown

The split-chart orders are ord(t)=2 and ord(u-u0)=3. On the smooth chart
surface they give the primitive branch ring C[[s^2,s^3]], with chart
normalization defect 1 and chart conductor exponent 2. This is the
strict-transform chart branch; it is not the local source-plane ring at its
image at infinity.

Using the pinned M0 chart identities

    t = xy,  w = x - t^(-2),  D0 = 1 + t^2 w,
    x = D0/t^2,  y = t^3/D0,

and the normalized chart parameter t=s^2,
w-w0=a s^3+O(s^4), a nonzero, substitution gives

    x = s^(-4) + w0 + a s^3 + O(s^4),
    y = s^6 - w0 s^10 - a s^13 + O(s^14).

In the source-plane chart X not zero, set V=1/x and U=y/x. Then

    V = s^4 - w0 s^8 - a s^11 + O(s^12),
    U = s^10 - 2 w0 s^14 - 2 a s^17 + O(s^18).

The parameter is primitive for the image branch: off t=0 the chart
coordinates are recovered from the source coordinates by t=xy and
w=x-t^(-2), so the chart-to-source-plane map is invertible on that open
part of the branch. The projective branch at [1:0:0] therefore has
multiplicity 4 and characteristic exponents 10 and 17. If w0 is nonzero,
exponent 14 occurs in the Puiseux support but is noncharacteristic because
gcd(4,10)=gcd(4,10,14)=2. The gcd drops to 1 at 17. The delta formula gives

    delta = ((4-2)10 + (2-1)17 - 4 + 1)/2 = 17.

Equivalently, the source-plane multiplicity sequence (4,4,2,2,2,2,2)
has delta 17. For this individual unibranch plane branch the conductor
exponent is 2 delta = 34. Thus the exponent-2 chart conductor and
delta-1 chart defect must not replace the pushed-down source-plane
correction.

If other branches of the same source-plane curve pass through [1:0:0], the
total curve-germ delta is the sum of branch deltas plus their pairwise
intersection multiplicities, and is at least 17. Equality holds only when
the displayed branch is the only branch there. The full multibranch
conductor also depends on the other branches and their intersections.

## Transfer boundary

The m=9 calculation is conditional on one actual m=9 source satisfying the
reviewed chart and all-root hypotheses; it does not establish existence.
The dispatched m=7 evidence supplies no concrete original Keller pair,
selected singular marked point, or all-branch source-coordinate expansions.
It therefore identifies no m=7 prime or local ring to which this m=9 branch
could be transferred. Such a transfer needs an explicit same-source and
same-point identification, or a local-ring map preserving the marked ideal
and conductor data, followed by the actual two-output correction
calculation. The chart cusp, its conductor, and the source-plane delta bound
do not sign or bound the complete m=7 T_iB ledger.
