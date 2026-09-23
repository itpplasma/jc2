# Fresh independent Luna Max review: actual (4,14), I=1, e=3

23 September 2026. Reviewer is a fresh agent, independent of the author.

## Freeze and verdict

The candidate is frozen at base `7a64bc9b6f2e787069f13407053c52b011b05fa5`;
the candidate patch digest is
`e050efa2f305521e6b19cd6da9f9a3d0b188a3d6c4908e85b3a64a43d348642a`.
Both `HEAD` and fetched `origin/main` equal that base. The proof, patch,
oracle, and all 18 listed dependency hashes in `freeze.json` match.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** There is no actual complete
irreducible plane Keller source with finite birational normalization degrees
`(4,14)`, intrinsic finite excess `I=1`, normal index `e=3`, and any literal
first odd infinity index `j`. The three residual cells are excluded on the
original source `S^3`. No unsupported bridge or omitted companion is needed.

## 1. Residual subtraction

The frozen C414 proof and scoped review pass Sections 1--3: they give odd
`j=1,...,21`, the ceilings `e<=12,11,9,8,7` at `j=1,3,5,7,j>=9`,
respectively, and do not promote Section 4's conditional G-lemma. The fresh
actual-source small-gcd theorem has the exact complementary scope needed
here: for every allowed literal `j`, it excludes `G=gcd(e,17-j)<=2`, with
`gcd(e,0)=e`.

I independently recomputed the table by intersecting each reviewed `e`
range with `gcd(e,17-j)>2`; `review-luna/independent_oracle.py` reproduces
the full residual list. Its only cells with `e=3` are `(j,e)=(5,3),(11,3),
(17,3)`. In particular the `j=17` endpoint uses `G=e`, while `j=15,19`
have no residual values. This step does not rely on C414 Section 4.

## 2. Actual-source entrance and signed cases

The reviewed prime actual-source bridge applies to this exact original
Keller carrier: put `s=7`; every allowed odd `j<=21` satisfies its `j<4s`
hypothesis, and `gcd(2,j)=1`. It supplies the literal marked
`C_(2,28-j)(T(2,7))` cap on the same finite normalizer, the specified cap
filling to the original source `S^3`, and the full retained-cover star. Thus
the conditional signed companion result is consumed under its actual
marked-cap contract. The failed earlier actual-source composition in the
signed-consumer history is not used.

For `(j,e)=(5,3),(11,3),(17,3)`, direct substitution gives
`(a,c_inf,B,G,N,A)=(23,34,12,3,1,4)`, `(17,28,6,3,1,2)`, and
`(11,22,0,3,1,0)`. These agree with the literal frame in the frozen source
bridge. At `j=5,11`, `|A|=4,2` is an even cone order greater than one. The
reviewed embedded-piece homology rule therefore sets the inherited order-two
cone count `v` to zero and the genus to zero. The source equation
`4g+2(t-1)+v=G-k` reduces to `2(t-1)=3-k`; with `0<=k<=3` and `t>=1`,
its only solutions are `(k,t)=(3,1),(1,2)`.

## 3. Full companion accounting and parity

The source-star formulas retain every companion component and each restored
retained cable leaf:

```text
L_i=n_i q_i,   D_i=n_i(q_i+r_i),
sum L_i=N(G+k),   sum D_i=2e,
9r_i=5q_i+E_i,   E_i in {14,7,2,-5}.
```

These are the frozen signed-consumer equations at `s=7`; the fresh source
bridge verifies that their pieces and edge maps live together inside the
same filled source `S^3`.

For `(k,t)=(3,1)`, the sole companion has `sum L=sum D=6`, hence `r=0`.
The companion equation gives `q=1`; its regular fibre is then a full
`D=6` cycle. In the torus-knot group `x^2=h_0`, so that full cycle would be
a square in a symmetric group. A 6-cycle is odd, whereas every square is
even. This rules out the sole-companion case.

For `(k,t)=(1,2)`, `sum L=4` and both companions have positive `L_i`, so
`L_i<=3` and `q_i<=3`. I checked the unsimplified orbifold Euler equation
directly with exact rationals, independently of the author's E-list loop:

```text
1-a2/2-6a7/7 = -5(q+r)/14+r,   a2,a7 in {0,1}.
```

The only solution with `q<=3` is `(q,r,a2,a7)=(1,0,1,1)`. For `r>=4`,
the right side is at least `3/2`, while the left side is at most `1`, so the
finite search covers every `r>=0`. The recorded independent run is
`review-luna/independent_oracle.log`. Thus both companions have `r_i=0`
and `D_i=L_i`; summing gives `sum D=4`, contrary to the required `sum D=6`.

The known hostile record `(q,r)=(4,3)` is preserved: it cannot enter this
two-companion case because `q_i<=L_i<=3`, while the one-companion case is
forced to `r=0`. No `D/L<=5/3` estimate is used.

## 4. The fibre cap at j=17

At `j=17`, `B=0`, `G=e=3`, `N=1`, `A=0`, and the literal filling is
`lambda=-h_*`. Bridge B Section 5 treats this as a fibre filling: its
van-Kampen free product forces the distinguished base genus and genuine
cone count to vanish, then its Euler identity gives
`D_*=2(e-t+1)` and `d_*=D_*-e`. Since `N=1`, `k=d_*`, hence `k=5-2t`.
The constraints `t>=1` and `k>=0` leave exactly `(t,k)=(1,3),(2,1)`.
The same full source-star totals are then `sum L=6,sum D=6` or
`sum L=4,sum D=6`; the same parity and `q_i<=3` contradictions above
apply. The argument neither inserts a cone of order zero nor divides by
`B`.

## Scope, novelty, and controls

The added implication closes precisely the three `e=3`, `G>=3` survivors
left by C414 Sections 1--3 and the actual-source G<=2 theorem. It is a new
whole-source consequence of the reviewed S3 star data, including the
`B=0` fibre cap. It does not close `e>=4`, the rest of the twenty-cell
`G>=3` residual, `I>=2`, other degree profiles, or JC2. The dimension-two
input is the original plane source boundary `S^3` and its embedded-piece
homology/free-product restrictions; the three-dimensional control supplies
no such plane source or S3 decomposition, so the review claims no conclusion
there.

No first invalid bridge was found. The exact-scope dependency chain is
C414 Sections 1--3 and their scoped review; the all-j actual small-gcd
source theorem and review; the prime actual-source marked-cap bridge and
review; the signed companion equations under their reviewed literal-cap
contract; and Bridge B's reviewed source-star and fibre-filling calculations.
All manifest-pinned files match the frozen candidate.
