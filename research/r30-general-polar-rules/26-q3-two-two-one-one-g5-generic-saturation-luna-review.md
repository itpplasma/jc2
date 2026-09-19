# R30 note 25 — independent Luna Max review

19 September 2026. **PASS as an OPEN computational probe; no promotion and
no saturation conclusion.**

## Frozen inputs

The candidate was reviewed at base
9ca142053f78879d8eae50470d264be7bd2ccc32 and candidate commit
cf460f49dfcc5a3f549be6a644ace2dc7e607773. Exact digests:

    c463d83912f63c09fe166b83c0d827767c18db9ecaa1004386d836db7e501405  25-q3-two-two-one-one-g5-generic-saturation.md
    ea90814439925e0413d1f61b374ef5521531c0aedc6193d9aefb2e887e4a53f0  check_q3_two-two-one-one_g5_generic_saturation.py
    d83473e674e5aa4919a9a52a3025e87160dfc5d056cd5e1a7640e0f87694f491  24-q3-two-two-one-one-g5-interpolation.md
    a1aaa85bc8d5f613ba4d90b3bd3bf44994ae420b8be7476caf1d0945547d1ee7  25-q3-two-two-one-one-g5-interpolation-luna-review.md

The checker replay produced the note-24 interpolation PASS followed by:

    generic saturated variables: z,T,a,S,P
    generic saturated equations: 2 primitive g5 residuals + z*D-1
    legal divisor D=T*P*(1-S+P)*(S^2-4P)*(S-1)*L
    residual fingerprints: ((15, 193), (15, 235))
    OPEN: msolve timeout after 15 seconds; no saturation certificate

## Audit

The wrapper imports and executes note 24's exact Sage payload before appending
the saturation block. Thus the packet is regenerated in the global u
coordinate, the same two primitive residuals are reused, and the displayed
fingerprints are independently replayed rather than copied from prose.

The added divisor is exactly

    D=T*P*(1-S+P)*(S^2-4P)*(S-1)*L.

Here T=b^2 retains the legal b != 0 condition after the already checked
nonzero b factor is removed from each residual; P and 1-S+P separate the
simple roots from the double roots; S^2-4P separates the two simple roots;
S-1 is the generic interpolation pivot; and L is the packet leakage
numerator. The only generic interpolation denominators inherited from note
24 are b, P, 1-S+P, and S-1. No a, a+1, discriminant, or lambda is divided
out, and the S=1 rank-drop chart is explicitly excluded rather than silently
included.

The checker maps the residuals into the exact characteristic-zero ring
Q[z,T,a,S,P], verifies integral coefficients and the variable provenance,
and adds only z*D-1. The msolve invocation has a bounded 15-second timeout.
A timeout is printed as OPEN/no certificate; a completed result is accepted
as a unit certificate only when it is exactly [-1], and every other result
is printed as OPEN. Therefore the present timeout is not misreported as
either exclusion or a legal survivor.

## Verdict and scope

**PASS**, with no scoped repair required. This is a faithful open
characteristic-zero saturation probe for the generic S != 1 q=3
[2,2,1,1] two-double-zero simultaneous-g5 system. It establishes no
unit-ideal result, does not classify survivors, does not treat S=1, and
does not address g6, other partitions, or unrestricted JC2.
