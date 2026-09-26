# Fixed-family whole-source membership checker

This is a symbolic narrowing for one fixed mixed RNS rectangle. It checks
the full source support and Keller identity from one shared coefficient
vector. It does not close the source-boundary step in B0.

## Family and coefficient rows

Fix `r=2`, `s=3`, `u=v=1`, and `beta=1`. Set

```text
P = x^2 y^2 + sum a_ij x^i y^j,
    0 <= i,j <= 2, (i,j) != (2,2),

Q = x^3 y^3 + sum b_kl x^k y^l,
    0 <= k,l <= 3, (k,l) != (3,3).
```

The sums range over all indicated integer pairs. Thus the closed support
rectangles are `[0,2] x [0,2]` and `[0,3] x [0,3]`, respectively, with only
the northeast corner removed from each lower support. The corner coefficients
are fixed to `a_22=1` and `b_33=1`; the remaining eight `a_ij` and fifteen
`b_kl` form one shared 23-entry coefficient vector over `C`.

For every `A,B=0,...,4`, define the exact coefficient row

```text
C_AB = sum (i*l - j*k) a_ij b_kl,
       over all source-array indices with i+k=A+1 and j+l=B+1.
```

Here the sums include the fixed corner entries `a_22=b_33=1`. A coefficient
array belongs to the Keller subfamily precisely when

```text
C_00 = 1,       C_AB = 0 for (A,B) != (0,0).
```

Indeed these are exactly the coefficients of `P_x Q_y - P_y Q_x`: a pair
`a_ij x^i y^j`, `b_kl x^k y^l` contributes
`(i*l-j*k) x^(i+k-1) y^(j+l-1)`. Terms with a zero derivative coefficient
vanish, and all remaining exponents lie in `[0,4] x [0,4]`. Therefore the 25
rows check the whole polynomial identity `J(P,Q)=1`; they do not sample
points or discard high-degree terms.

Any downstream source calculation must reconstruct `P`, `Q`, and
`T=Q^2-P^3` from this same vector. It must retain every factor of this actual
`T`, and every actual missing prime and its source membership data. Replacing
these arrays with independently chosen contact polynomials would no longer be
a checker for this source.

## Exact finite scope

For a concrete specialization of the 23 complex coefficients, these support
and coefficient rows decide whether the pair belongs to this fixed rectangular
RNS Keller family. The formulas also give a finite symbolic system in the 23
entries. They make no assertion that the system has a solution. They do not
decide invertibility, identify nonproper values, enumerate missing primes, or
verify adjunction valuations. No finite family of actual missing-prime/source
membership rows is present in the archived evidence, so those checks cannot be
instantiated from it.

## Unsupported step and next discriminator

The reviewed common-source identity converts clean finite ramification into
the cross-factor defect
`ord_p(eta_i)-ord_p(H_i)`, but neither that identity nor its total divisor
degree determines the sign. The first unsupported source-level inference is
that literal polynomial RNS support and `J(P,Q)=1` force the total positive
finite defect to vanish (or provide an aggregate inequality strong enough to
do so). The localized rational control violates the proposed pointwise sign,
but lacks the polynomial-source hypothesis and cannot settle this family.

The next discriminator is an actual coefficient specialization in this fixed
family together with its complete `T` factorization, nonproper/missing-prime
data, and source membership rows. Those data would permit a finite symbolic
audit of whether the defect is forced to vanish for that source. Even a
successful audit would be a result for that specialization unless an argument
uniformly covers all solutions of the coefficient rows.

## Nonclaims

- No solution or nonsolution of the 23-variable Keller coefficient system is
  claimed.
- No transfer from the Laurent control to a polynomial source is claimed.
- No sign for `ord_p(eta_i)-ord_p(H_i)`, no vanishing of `R_fin`, and no B0 or
  JC2 closure is claimed.
- This checker is a finite support/Jacobian membership test, not a certificate
  for all boundary strata or missing primes.

## Immutable archive provenance

All sources below were read with `git show <commit>:<path>` from immutable
archive commit
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.

| Source path | SHA-256 |
| --- | --- |
| `research/frontier-parallel-20260920/B0/25-translation-stable-rns-and-generic-equilibrium-fibre.md` | `e38d9564c993919dbc953243960711072e9b8345185318503481520b632c4cd7` |
| `research/frontier-parallel-20260920/B0/42-global-cross-factor-adjunction.md` | `64c8ac7bd66c5056dfe26553352bce66b219f78ee41ededb862db7d8055dd2dd` |
| `research/frontier-parallel-20260920/B0/43-independent-review-cross-factor-adjunction.md` | `5b7c9a4a5bef60314471e7429992d73ee825e65a09d77259fd7fc95ef3835ae1` |
| `research/frontier-parallel-20260920/B0/49-luna-localized-adjunction-sign-control.md` | `883590e8b3768af60732c160b1d9b1ce693f2990e99c4ffaef884f8ce8a935a7` |
| `research/frontier-parallel-20260920/B0/52-luna-review-adjunction-sign-strata.md` | `124617dd77eb08853a97988d69c646786efe0d24d62c462308a287afd04d84ec` |
