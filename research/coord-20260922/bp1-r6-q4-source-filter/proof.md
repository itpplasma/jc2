# R6(c) Q4 source filter: an admissible two-cusp/tacnode carrier

**Status:** AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED; fresh independent review
pending. This does not construct a Keller source. It decides the finite
branch-count checkpoint for the exact degree-11 Q4 orbit before any complement
group or filling computation.

## Claim and carrier

Let

```text
p(t) = t^4 + 4t,
q_a(t) = Pol_w(w^7 - (3a/10)w^5 + a w^3 + (70-6a)w),
         w^2 = t^4 + 4t.
```

Let `Q4(a)` be the following monic degree-11 factor of the reviewed bad
parameter polynomial `rad(E)` from the (4,14), `s=7` family:

```text
a^11 - 40313792/232137 a^10 + 11722518220/696411 a^9
- 19984696991600/18803097 a^8 + 8162476858616000/169227873 a^7
- 90100647081760000/56409291 a^6 + 27095448318400000/696411 a^5
- 1408327661944000000/2089233 a^4 + 5466054119120000000/696411 a^3
- 4437535883200000000/77379 a^2 + 54668196128000000000/232137 a
- 31953468400000000000/77379.
```

It is irreducible over `Q`; one real root is approximately `11.853942`.
For **every one of its eleven embeddings** `a:Q[a]/(Q4)->C`, the complete
finite singularity profile of the image of `(p,q_a)` is:

| Finite singularity | Number | Analytic branches | Branch data |
|---|---:|---:|---|
| ordinary cusp (`A2`) | 2 | 1 each | multiplicity 2 each |
| ordinary node (`A1`) | 8 | 2 each | both branches smooth and transverse |
| ordinary tacnode (`A3`) | 1 | 2 | both branches smooth, contact order 2 |

There is no finite point with three analytic branches. The two cusps give
intrinsic excess `I=2`; the tacnode has two smooth branches and contributes
zero to `I` regardless of its contact order.

## Exact branch certificate

The exact (reviewed bb5) discriminant factorization is

```text
disc_y Res_t(p(t)-x, q_a(t)-y)
  = unit * (x+3) * (x^2-3x+9)^3 * f10(a,x)^2,
```

where `deg_x(f10)=10`. In `K=Q[alpha]/(Q4)` the exact specialization has
degree 10 and

```text
gcd(f10(alpha,x), d f10(alpha,x)/dx) = x - x0,
f10(alpha,x) = (x-x0)^2 * f8(x),
```

with `f8` squarefree of degree 8. Also `x0` is disjoint from `-3` and the two
roots of `x^2-3x+9`. Thus the eight simple roots of `f8` give eight distinct
node x-coordinates. Their fibres are unramified for the projection `x`;
the discriminant has order 2 at each, so each is one transverse double
intersection. No other finite multiple point occurs outside these
discriminant roots and the two critical cusp parameters.

At the repeated coordinate `x0`, a separate exact quotient-ring resultant
gives

```text
Res_t(p(t)-x0, q_alpha(t)-y) = unit * (y-y0)^2 * h2(y),
deg(h2)=2,  h2 squarefree,  gcd(h2,y-y0)=1.
```

The quartic `p(t)-x0` is separable. Its exact gcd with `q_alpha(t)-y0` is a
squarefree quadratic `h(t)`, so the double y-value has exactly two distinct
normalization parameters. The script checks that `p'` is nonzero on both,
that their tangent determinant vanishes modulo `h`, and that the difference
of their second derivatives as local graphs `y(x)` is nonzero modulo `h`.
They therefore form one ordinary tacnode with contact order exactly 2. The
remaining quadratic y-factor is squarefree; its two points are distinct and
smooth. This rules out the tempting but incorrect reading of the Q4
discriminant collision as a triple point or as two aligned ordinary nodes.

Finally, `gcd(p',q')=t^2-t+1`. On its two roots, `p''` and the determinant of
the second and third derivative vectors are nonzero, giving exactly two
ordinary cusps. Their x-values are the roots of `x^2-3x+9`, disjoint from
`f10`; the fold value `x=-3` is smooth because `q'(-1)!=0`. The displayed
discriminant and these exact gcd/resultant checks account for every finite
singularity. The divided-difference resultant of `p(t),q_alpha(t)` is nonzero,
so the parametrization is generically one-to-one and its image has `A1` as
normalization.

All computations are in characteristic zero over the exact degree-11 field;
nonzero identities and factor multiplicities transport through every complex
embedding. No numerical root sampling is used to establish the branch table.

## Reviewed actual-source count

The reviewed I=2 identities apply to a complete irreducible nonproper
divisor of an original-plane Keller pair, with its actual missing primes:

```text
mu - 1 = e + I*J - L,
n_y     = mu - b_y*e - Delta_y >= 0,
Delta_y = sum_beta ((m_beta-1)*J - L_beta).
```

The Q4 branch table passes these necessary source counts with two hypothetical
degree-one missing primes `(a_j,f_j)=(2,1),(2,1)`. Then

```text
e=4, c=2, J=2, L=0, I=2, mu=1+4+4=9.
```

| Point type | `b_y` | `Delta_y` | `n_y=mu-b_y*e-Delta_y` |
|---|---:|---:|---:|
| either cusp | 1 | 2 | 3 |
| any of the 8 nodes | 2 | 0 | 1 |
| tacnode | 2 | 0 | 1 |
| smooth point | 1 | 0 | 5 |

Thus the exact Q4 orbit is **source-count-admissible** and is the next
multi-prime filling carrier at this checkpoint. This only passes the reviewed
necessary local/global scalar count: it does not realize the two prime
markings, construct a global cover, or prove that any embedding is an actual
Keller nonproper divisor. In particular, this does not close R6(c) or JC2.

The positive source-count control is the reviewed isolated-two-cusp I=2
ledger in `r6-i2-sp-producer-low`: it permits the `(2,1)+(2,1)`, `e=4,c=2`
counts at two cusp points and smooth double points. The Q4 tacnode still has
two smooth branches, so its higher contact adds no branch loss. The Q3 packet
is the negative control: its reviewed all-embeddings ordinary triple point
gives `n_y=1-2c-L<0` for every actual I=2 ledger. The Q4 checker also includes
a deliberate coefficient mutation `q -> q+t^3`; the repeated y-value at
`x0` disappears.

## Reproduction and provenance

Run from this directory. The first two commands replay the exact reviewed bb5
discriminant source into local scratch files; no upstream scratch file is
overwritten.

```sh
timeout 120 sage /home/ert/proj/jc2/research/coord-20260922/bb5-r6c-class-statement/locus.sage > locus.log 2>&1
timeout 120 sage /home/ert/proj/jc2/research/coord-20260922/bb5-r6c-class-statement/bad.sage > bad.log 2>&1
timeout 120 sage extract_orbit.sage > extract_orbit.log 2>&1
timeout 120 sage branch_certificate.sage > branch_certificate.log 2>&1
timeout 120 sage /home/ert/proj/jc2/research/coord-20260922/bp1-r6-q3-source-filter/check.sage > q3_negative_control.log 2>&1
```

Exact inputs and controls: `extract_orbit.sage`, `branch_certificate.sage`,
`Dfac.sobj`, `bad.sobj`, `Q4.sobj`, and the five compact logs in this
directory. The main branch calculation finishes in under 10 seconds; every
command is bounded by 120 seconds. The direct fibre resultant uses variable
order `t` then `y`; no saturation or localization is used. The only
coefficient denominators are nonzero rationals in the displayed family and
Q4 polynomial.

Source pins at base `73ea85a430659be05d312c4d0cdb6a47bc0dbe0a`:

- Family and discriminant identity: `bb5-r6c-class-statement/proof.md` and
  `review-opus/review.md`.
- Q4 orbit identification, previously OPEN: `bb7-r6c-galois-orbits/proof.md`
  and `review-opus/review.md` (the review scope is Q2 only).
- I=2 source identities and scalar control: `r6-i2-sp-producer-low/proof.md`
  and `review-luna/review.md`.
- Q3 negative control: `bp1-r6-q3-source-filter/proof.md` and
  `review-luna-max/review.md`.

Replay artifact and source hashes are recorded in `SHA256SUMS`.

No graph, PLAN, ledger, or registry status was edited.
