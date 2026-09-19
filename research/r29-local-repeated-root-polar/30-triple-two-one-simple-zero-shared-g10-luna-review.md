# R29 — Luna review of note 29 shared `[3,2,1]` simple-zero `g10` filter

19 September 2026. This review freezes the shared simple-zero audit at
candidate commit `62f013490b4e81c64c5501055b6cdf7d28995e94`. It checks the
literal source reconstruction, the new `g9/g10` residuals, and the exact
boundary of the resulting evidence.

## Frozen inputs

| input | SHA-256 |
|---|---|
| base commit | `62f013490b4e81c64c5501055b6cdf7d28995e94` |
| `29-triple-two-one-simple-zero-shared-g10-filter.md` at base | `d00ec94055ec310b9ec17d0a33afbf2af8b3ceb22629fbff6cbda21113f2dca8` |
| `check_triple_root_3_2_1_simple_zero_shared_g10_filter.py` at base | `8a142cf8d52095aeb8a005f46306b2771b1b15310535b74b20d7fcc6db717b2f` |
| literal source checker imported by the candidate | `check_triple_root_3_2_1_double_root_partial.py` |

The base is the reviewed commit containing the candidate note and checker.
The source note has a post-commit wording repair recorded below; it changes
only the explanation of a legal `h^2` cancellation, not the formulas or
checker.

## Checker replay

Command:

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_simple_zero_shared_g10_filter.py
```

The frozen checker returns:

```text
PASS R29 [3,2,1] shared simple-zero g9/g10 independent filter
Q9 residual: factor exponents (0, 4, 0, 9, 9) degree/terms 56 783
Q10 residual: factor exponents (0, 4, 0, 12, 12) degree/terms 70 1542
gcd(Q9,Q10)=gcd(Q9,H5)=gcd(Q10,H5)=1
scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], shared m=b*h, contacts through g10
```

## Independent literal-source audit

I independently reran the position-honest smooth branch using the base
`smooth_branch` implementation with per-coefficient factorization, rather
than importing the candidate residuals. The chart is

```text
A0(u)=(u-(c-h))^3 (u-c)^2 (u-(c+q)),
B(c+t)=b*h*t+b*t^2,
h*q*(h+q) != 0.
```

The native first-contact equations reproduce

```text
C0 = -b^2/(4*h*q),
d0 = b*c - C1*b/(2*h^2*q)
      + b^3/(8*h^4*q^2) - b^3/(8*h^3*q^3).
```

After this substitution, the independent replay gives `g1=g2=g3=g4=0`
and confirms the exact denominators

```text
g5:  128*h^10*q^7,
g9:  32768*h^22*q^15,
g10: 65536*h^25*q^17.
```

The `g9` numerator is cubic in `C2`; the `g10` numerator is quartic. Clearing
the `g5` pivot and removing only the displayed legal monomials reproduces
the candidate fingerprints exactly:

```text
Q9:  factor b^4*h^9*q^9,  content 20480,
     degree 56, 783 terms, degrees (7,14,9,34,23);
Q10: factor b^4*h^12*q^12, content 98304,
     degree 70, 1542 terms, degrees (9,18,12,44,28).
```

The characteristic-zero gcd checks independently return units for
`gcd(Q9,Q10)`, `gcd(Q9,H5)`, and `gcd(Q10,H5)`.

## Legal-division audit

The smooth-branch Hensel divisor is `-2*h^3*q`. The `[3,2,1]` chart retains
`h*q*(h+q) != 0`; the shared simple-zero allocation has `m=b*h` and `b != 0`.
The leakage scalar `lambda` remains a hypothesis and is never divided out.
The only new pivot division is `H5 != 0`, with the reduced exact expression

```text
K5 = 16*b*h^3*q^3*H5,
H5 = -4*C1*h^2*q^2 + 4*h^5*q^3 - 3*b^2*h + 5*b^2*q.
```

The unreduced generic expression is `h^2*H5`; canceling this `h^2` is legal
because `h != 0`. Neither `h+q` nor `lambda` is canceled. The remaining
simple root has derivative `(h+q)^3*q^2`, so it contributes no positive local
intersection unit in this chart.

## First obstruction and verdict

The exact gcds remove common hypersurface factors but do not make the contact
ideal the unit ideal. In particular, coprime multivariate residuals do not
exclude a common zero of the displayed equations. The complementary
allocation `m != b*h`, the exceptional `H5=0` stratum, and all contacts after
`g10` remain open. No finite local-contact cap, `[3,2,1]` closure, or
partition-wide budget conclusion follows.

**Verdict: PASS as an independent exact-computation review of the shared
`g9/g10` filter, with the stated fixed scope only.**

## Wording repair

The source note's post-commit clarification replaces the ambiguous sentence
that `H5` “differs from the unreduced generic expression” by the precise
statement that the unreduced expression is `h^2*H5` and that this legal factor
was canceled before the displayed pivot. This is a prose-only repair; the
checker, formulas, fingerprints, and verdict are unchanged.
