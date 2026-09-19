# Luna Max review — primitive retained-prefix candidate

19 September 2026. **PASS WITH SCOPE.** This is an independent review of
note 70 and `check_primitive_retained_prefix.py`. The checker replay passes
after one scoped wording repair described below. The result is a bounded
canonical-slice control only; it is not a primitive uniform theorem, a
translated-prefix theorem, a source/Keller bridge, or a JC2 result. No PLAN or
proof-graph edit is made.

## Frozen packet and hashes

The reviewed repository base was

```text
754cc0b5f7f89f17be19bf167e2a24f3e2bbe822
```

The candidate and checker were untracked at review time. Their current
post-repair SHA-256 hashes are

```text
134a88922e4392092ed3cf1536f6d781b37453afa19889c11d9545fa6d6fe446  70-primitive-retained-prefix-candidate.md
44cf261d72a412b928b229c44ee367b0e3931f77d3be15a5286c17b63f9be583  check_primitive_retained_prefix.py
```

For the supporting source controls used in this review:

```text
4482a4b03835566cec22b96b2e61503f7d4bc63bf7d35b19d07bc4e8caed99bd  64-retained-native-primary-generalization-falsifier.md
5fe7fbcf21614d58b46b50d9f4dcb2adcc398d966b74ff8f2d77f99e201a8bdb  58-q3-prefix-retaining-family-candidate.md
cac7bfceed54785d8ea55622d0e26be26ec0276e8aad9b031bc54735e6d98484  60-q3-prefix-retaining-uniform-primary-candidate.md
02344e580f527e5c43233147b0af145ca0f524950c7d56595e474ab1739915b6  check_retained_native_primary_generalization.py
d8c2a0b81ffe918d32d488e465ba8168b0e2d1bb350cc3d47d8e199a993fd1a5  check_q3_prefix_retaining_family.py
b56d3ba4aaafac5aa1b3dfd6e84dcbc036956e51a1c94260d6e02fdbc2492184  09-toric-primary-critical-determinant.md
```

The pre-repair hashes of note 70 and its checker were respectively
`418b34b08e029e9164b2078ab703d220beb621bd7d4411031cf037fa0e8833ef` and
`70eb373cf160f3ced970fdcb93867312e146e4cc15a0c5a81d7e6780c56e08df`.

## Literal native low-jet kernel

For a monomial in the declared rectangle, direct binomial expansion of the
literal map

```text
T(R)(t,w)=R(t^b,t^(-a)+t^(a*(k-1))*w)
```

gives

```text
T(x^i*y^j)=sum_{h=0}^j binomial(j,h)
             t^(b*i-a*j+a*k*h)*w^h.
```

Thus the checker row `(e,h)` has exactly the stated entry
`binomial(j,h)` when `e=b*i-a*j+a*k*h`, and zero otherwise. The row set is
the complete finite set of all `e<=b` occurring in the rectangle; in
particular, negative exponents are included rather than silently discarded.
The nullspace is computed over exact rationals. The checker combines every
nullspace basis direction with a nonzero coefficient and separately verifies
`rows*coefficient_vector(delta)=0` and the direct substituted low terms, so
the five samples are genuinely full-kernel samples rather than sparse
hand-picked directions.

For the displayed controls, the exact replay returned:

```text
(a,b,k,r)       dim K  retained rows  Delta terms  I_primary  formula  ord_t
(2,1,2,2)          12       32            20          27        27       54
(2,1,2,3)          27       60            45          71        71      142
(2,1,2,4)          48       98            80         135       135      270
(3,2,2,2)          22       70            32          64        64      192
(2,9,10,2)         64      211           104         115       115      230
```

All five have `gcd(a,b)=1`. The checker also verifies the top coefficient,
the exact retained prefix `b^r*w^r+t^b` through exponent `e<=b`, degrees
`deg_X(F)=M-1` and `deg_X(G)=M`, `gcd(P_x,P_y)=1`, and `gcd(F,G)=1` for each
sample. These are controls for the canonical low-jet slice; finite samples
do not prove the all-parameter primitive formula.

## Nonprimitive base-cover audit

For the note-64 member with `(a,b,k,r)=(2,2,2,2)`, the exact projective
resultant valuation is

```text
ord_sigma Res_X(F,G) = 32,
M*(D-k-1)-b = 4*(12-2-1)-2 = 34.
```

Here `g=gcd(a,b)=2`, `s=t^2`, and the canonical map factors literally as
`(t^2,t^(-2)+t^2*w)=(s,s^(-1)+s*w)`. Pullback gives

```text
ord_t Res_X(F(t^2),G(t^2)) = 64,
ord_s Res_X(F(s),G(s))     = 32,
ord_t = 2*ord_s.
```

The candidate checker obtains exactly these values and verifies the retained
rows. The supporting note-64 checker additionally verifies degree stability
and the nonzero affine/projective polar gcd conditions for this member.
Therefore the base-cover conversion explains the factor of two between the
jet and projective parameters; it does not turn order 32 into the old
predicted order 34. The nonprimitive falsifier is an explicit member of the
complete kernel family, not evidence for a nonprimitive uniform formula.

## Translated q=3 slice

For

```text
P=x^4*(y^6+1)-2*x^3*y^4-2*x^2*y^5+x*(2*y^3+2)+y^4+y,
```

the translated graph `y=t^(-2)+t+t^2*w` has no negative powers and begins

```text
P(t,t^(-2)+t+t^2*w)=w^2+t+O(t^2).
```

Its exact primary projective polar order is `27`, and the checker verifies
`gcd(F,G)=1` for this control. On the canonical graph, direct substitution
instead begins

```text
P(t,t^(-2)+t^2*w)=t^(-2)-2*w*t^(-1)+w^2+O(t),
```

so the coefficients at `t^(-2)` and `t^(-1)*w` are respectively `1` and
`-2*w`. This polynomial is therefore not in the canonical low-jet kernel.
The translated control cannot certify the primitive canonical candidate;
combining the slices requires a separate affine jet map and degree/rank
analysis.

The candidate originally said that the translated substitution gave
“exactly `w^2+t`.” That was too strong: higher terms are present. I repaired
the note to say “retained prefix `w^2+t+O(t^2)` with no negative powers” and
made the checker comment equally literal. No assertion or checker condition
was weakened; the replay was rerun after the repair.

## Replay and verdict

The reviewed commands all exited successfully:

```text
python3 research/r30-general-polar-rules/check_primitive_retained_prefix.py
PASS bounded primitive retained-prefix candidate
canonical orders: 27, 71, 135, 64, 115
base-cover conversion: projective 32, t-order 64, s-order 32, formula 34
translated-prefix control: primary order 27; leakage t^-2=1, t^-1*w=-2
uniform primitive theorem and source/Keller bridge: OPEN

python3 research/r30-general-polar-rules/check_retained_native_primary_generalization.py
PASS exact retained-native nonprimitive falsifier

python3 research/r30-general-polar-rules/check_q3_prefix_retaining_family.py
PASS q=3 prefix-retaining family and control
```

**VERDICT: PASS WITH SCOPE.** The literal canonical kernel, the five
primitive orders `27,71,135,64,115`, the nonprimitive order mismatch
`32` versus `34`, the base-cover values `ord_t=64` and `ord_sigma=ord_s=32`,
and the translated-slice leakage are independently consistent and exactly
replayed. The primitive uniform theorem remains **OPEN**; the arbitrary
translated-prefix extension remains **OPEN**; and the source/Keller bridge
remains **OPEN**. Stable finite controls do not promote any of these to a
load-bearing theorem.
