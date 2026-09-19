# R30 primitive retained-prefix extension — finite-local repair candidate

19 September 2026. **AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED.** Companion
checker: `check_primitive_retained_prefix_extension.py` (which reuses the
literal-kernel constructor in `check_primitive_retained_prefix.py`). No PLAN
or proof-graph edit is made.

## Question and exact scope

Start with the native rectangle

```text
0<=i<=M=a*r,  0<=j<=N=(k+b)*r,
P_*=y^(k*r)*(x^a*y^b-1)^r+x,
```

and the literal canonical low-jet map

```text
T(R)(t,w)=R(t^b,t^(-a)+t^(a*(k-1))*w).
```

The kernel `K` consists of coefficient vectors for which every `(t^e*w^h)`
row with `e<=b` vanishes. The candidate projective order is

```text
I_0=M*(D-k-1)-b,  D=M+N,                          (C)
```

under `gcd(a,b)=1`, the exact canonical kernel condition, nonzero retained
residual, and stable projective polar degrees `(M-1,M)`. The base-cover
conversion is already explicit in note 70: with `g=gcd(a,b)`, `s=t^g`, and
`sigma=t^a=s^(a/g)`, one divides a pulled-back valuation by `a` (or `a/g`)
to recover the projective order. In this note all new tests have `g=1`.

## New full-kernel controls

Each specialization below uses every nullspace basis direction with a
nonzero exact coefficient, checks the literal row equations and directly
replays the canonical chart. The resulting low rows are exactly
`b^r*w^r+t^b`.

```text
(a,b,k,r)       dim K   primary order   I_0
(1,1,2,2)           6          9          9
(2,3,2,2)          17         41         41
(1,1,3,2)           9         11         11
```

For every row, the top support coefficient remains one, `deg_X(F)=M-1`,
`deg_X(G)=M`, and the exact primary resultant has the displayed order. These
are new controls, independent of the five cases in note 70. They do not
prove (C) for arbitrary primitive parameters or arbitrary specializations.

## A reusable finite-local result

The smallest new cell has a six-dimensional literal kernel. In the SymPy
nullspace basis its complete deformation is

```text
Delta = q0*(x*y-1) + q1*x^2 + q2*(x^2*y-x) + q3*(x^2*y^2-1)
      + q4*(x^2*y^3-2*x*y^2+y)
      + q5*(x^2*y^4-2*x*y^3+y^2).
```

For arbitrary `q0,...,q5`, the exact projective resultant of the two polar
forms has

```text
Res_X(F,G) = sigma^9*(-4 - 8*q1*sigma - 8*q5*sigma^2 + O(sigma^3)).
```

Thus this entire six-parameter primitive kernel cell has local primary order
exactly `9`; the leading coefficient is independent of every kernel
parameter. This is a finite-local uniform result, not a general primitive
theorem. The checker derives the basis from the row matrix, verifies the
top support coefficient, and checks the displayed `-4`, `-8*q1`, and
`-8*q5` coefficients rather than trusting the expansion.

## Candidate derivation and first gap

For `Delta=0`, the sparse normalized chart factorization in note 09 gives
`I_0` exactly. The new evidence says that, in several primitive cells, the
literal retained kernel changes only higher local coefficients and leaves the
leading polar resultant coefficient nonzero; the symbolic `(1,1,2,2)` cell
shows this uniformly in all its kernel coordinates.

The first unsupported implication is still:

```text
literal primitive retained-prefix kernel
  => the sparse leading polar coefficient remains a unit
  => I_primary=I_0 for every primitive (a,b,k,r).
```

No general finite-local factorization has been proved here. A complete proof
must account for every weighted branch, possible special coefficient strata,
and the exact relation between kernel rows and projective polar roots. The
translated-prefix slice is separate: note 70's q=3 translated control is not
in the canonical kernel, and no translated theorem is claimed here.

## Nonclaims and reproducibility

This is P-only local algebra. It makes no assertion that a source, Keller
pair, or RNS passport maps into this kernel; no affine critical count or
global proper-intersection claim is imported; and no JC2 conclusion follows.
The uniform primitive statement, translated-prefix extension, and any
uniform-primary-27 statement remain **OPEN**.

Replay:

```text
python3 research/r30-general-polar-rules/check_primitive_retained_prefix_extension.py
```

The replay was run from base `c6fe97d9bfccad4f99d0d52d00af15e44bb7f253`.
The two earlier inputs were frozen by SHA-256 as

```text
70-primitive-retained-prefix-candidate.md
134a88922e4392092ed3cf1536f6d781b37453afa19889c11d9545fa6d6fe446
check_primitive_retained_prefix.py
44cf261d72a412b928b229c44ee367b0e3931f77d3be15a5286c17b63f9be583
```

The new note/checker hashes are reported in the handoff; changing either
invalidates this exact replay record.
