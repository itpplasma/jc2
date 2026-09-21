# Two spare degrees suffice for a general-position line certificate

Author: GPT-6 Astra Pro, 21 September 2026. **AUTHOR-PROOF; fresh independent review required.** This is algebra on the literal affine jet space, not a proof of the nonordinary member adapter or JC2.

## Contract and synchronization

- Consumer: torsion/34--39 and C/200, specifically the certificate-failure-to-heavy-jet step in the irreducible nonordinary lane.
- Scope: new files in `research/frontier-parallel-20260921/TEMPLATE-REPAIR/`; complementary repair, not another enumeration or a takeover of Fable's geometry or Codex's balanced-trigonal work.
- Initial source: `9af5891ff9ef7c2df751ef615d2a967ecfed854a`; refreshed through `de310fe884986dcb74ab62e42901c88fd5359853` to `ef3d47f0d9e38706828ae355bcd7b2249a9439ba`. Concurrent C/214--223, parity-spectral and T123 work is preserved.
- Frozen relevant blobs: torsion/38 `cdabc2e8941dddcae044ef22b34a1869b541b61c`; torsion/39 `e02f89c2a14a88612f33c2da834ffd6d9ee5928a`; C/200 `fcd3f15ef46438e822dac1b96fc9fa3fe9167a16`.
- Delta: replace the full-fibre interpolation requirement `D <= s-r` by the weaker and sufficient certificate requirement `D <= s-2`. No indecomposability, transitivity assumption, coprime degrees, or shear invariance is used.
- First remaining application gap: a general-position certificate in the universal parameter space does not identify an arbitrary member's complement group with that universal group. C/200 remains open at member scope.
- Novelty: NOT ASSESSED; no priority or originality claim. The proof below is supplied in full and needs only polynomial determinants and the root bound.

## 1. Exact setting

Let `p in C[t]` be monic of degree `r >= 2`. Let `I` be the kernel of finitely many homogeneous linear conditions on jets of `q` at distinct fixed points `a`. Cross-point linear conditions are allowed. If the largest derivative used at `a` is `K_a`, set

    h(t) = product_a (t-a)^(K_a+1),       D = deg h.

Thus `h C[t] subset I`. Let `L` be the nonempty affine space of all monic degree-`s` polynomials in `I`, with direction space

    L0 = I intersect C[t]_(<=s-1),       L = q_* + L0.

The proof works more generally whenever the particular h-multiples used below belong to these spaces. Extra fixed leading coefficients, infinity constraints, or nonlinear/exact-type conditions must not be silently added: check that they preserve the required directions and base polynomials. In particular, the statement concerns the affine linear jet space, not automatically its exact-singularity open subset.

Choose `u0` outside the critical values of `p` and the values `p(a)`. Write the distinct roots of `p(t)-u0` as `x_1,...,x_r`. Then `h(x_i) != 0`.

A certificate is `m in L0`, `q0 in L` such that the lines

    v = q0(x_i) + tau m(x_i),       i=1,...,r,

have distinct slopes and no triple intersection. This definition does not require `1` or `p` in `L0`; we prove the two conditions directly rather than invoking a rank criterion outside its shear hypotheses.

## 2. Theorem: explicit bounded search for a certificate

**Theorem.** If `D <= s-2`, such a certificate exists on every squarefree fibre avoiding `h=0`.

More precisely, put `m_T=(t+T)h(t)`.

- If `D=s-2`, put `q_T=(t^2+T^2)h(t)` and `N=binom(r,2)+2 binom(r,3)`.
- If `D<=s-3`, choose any `q_* in L`, put `q_T=q_*+T^2 t^2 h+T^4 h`, and `N=binom(r,2)+4 binom(r,3)`.

At least one integer `T` in `0,...,N` gives a certificate `(m_T,q_T)`.

### Degree and jet conditions

In both cases `deg m_T=D+1<=s-1` and `m_T in L0`. In the boundary case, `q_T` is monic of degree `s` and lies in `h C[t] subset I`. In the interior case both added terms have degree at most `s-1` and are in `I`; hence `q_T in L`. These checks are essential: a monic leading term cannot be varied as though it were a direction.

### Pair separation

Set `h_i=h(x_i)`. For `i != j`, the slope difference is

    (x_i h_i - x_j h_j) + T (h_i-h_j).

This is a nonzero polynomial in `T` of degree at most one. If both coefficients vanished, `h_i=h_j != 0` would force `x_i=x_j`.

### Triple nonconcurrence

Fix three roots and regard their evaluations as column vectors. Write `x=(x_i)`, `b=(1/h_i)` and `1=(1,1,1)`, and define

    D0 = det[b,x,x^2],
    D1 = det[b,1,x^2],
    D2 = det[b,x,1].

At least one of `D0,D1,D2` is nonzero: the Vandermonde vectors `1,x,x^2` form a basis of `C^3`, while `b` is a nonzero vector. Equivalently, the three determinants recover, up to nonzero signs/factors, the three coordinates of `b` in that basis.

Triple concurrence is tested by `det[1,m_T(x),q_T(x)]`. Divide its three rows by their nonzero `h_i`.

In the boundary case the resulting determinant is

    det[b,x+T*1,x^2+T^2*1] = D0 + T D1 + T^2 D2.

It is nonzero as a polynomial in `T` and has degree at most two.

In the interior case put `w=(q_*(x_i)/h_i)`. The determinant is

    C0 + T C1 + T^2 D0 + T^3 D1 + T^4 D2,

where `C0=det[b,x,w]` and `C1=det[b,1,w]`. Its last three coefficients cannot all vanish, so it too is a nonzero polynomial, of degree at most four.

### Simultaneous choice

Multiply all pair differences and all triple determinants. The product is nonzero and has degree at most `N`; consequently it cannot vanish at all `N+1` distinct integers `0,...,N`. A nonzero product gives all certificate conditions simultaneously. When `r=2` the triple product is empty. This proves the theorem.

The finite integer bound is universal, but a verifier must use exact arithmetic in a field containing the complete fibre. Numerical roots or a subset of the roots do not certify the hypotheses.

## 3. Consequence and sharpness

**Algebraic consequence.** For this full affine jet space, failure of a certificate on every admissible fibre implies

    D >= s-1.

Unlike torsion/38--39's proposed route to a weight bound, this implication does not first pass through maximal rigidity or 3-transitive monodromy. The R1/R2 classification may still contain useful structure, but is unnecessary for this particular bound. The theorem does not assert full `r`-point evaluation surjectivity in the improved range.

The bound is sharp even with coprime degrees. For any `r>=2`, take `p=t^r`, `s=r+1`, and conditions `q^(j)(0)=0` for `1<=j<=r-1`. Then

    h=t^r, D=r=s-1, L=t^(r+1)+span_C(1,t^r).

Every direction is constant on each `p`-fibre, so pair separation fails everywhere. Thus `D<=s-1` cannot replace `D<=s-2` in a universal certificate theorem.

## 4. Source boundary: do not promote the wrong implication

C/200 separates three statements:

1. A line certificate exists in the affine parameter space: the present theorem proves this at AUTHOR scope in the improved range.
2. The literal universal incidence complement `Y_L` has group `Z`: this needs the repaired fibre-surjection argument and the irreducible-support `H1=Z` argument. C/200 describes the needed repair; neither is a member identification.
3. The particular nonordinary curve has that universal group: this still requires an actual off-exceptional-locus/member adapter, with the correct local analytic profile and infinity/no-escape hypotheses.

Therefore `nonabelian member => D>=s-1` remains **CONDITIONAL on (2)--(3)**. Extra infinity restrictions, nonlinear or moving strata, and the choice/minimality of the jet presentation must also be handled explicitly. This note does not establish an intrinsic weight for every curve, a finite classification across all degrees, or universal source incompatibility.

## 5. Independent review request

Reconstruct the pair and triple determinants, check the boundary/interior degree distinction, and verify the sharpness example. Then separately assess universal-space applicability and the particular-member adapter. A PASS on the determinant proof must not be copied onto either topological application. Exact finite controls and an execution receipt will be supplied separately; they test the implementation, not the universal proof.
