# Joint H9+H10 global dichotomy: surplus index closes the third H5 family

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF**, not independently reviewed. **OPEN** for the requested full terminal theorem.

## Working packet

TERMINAL CLAIM: every actual marked Laurent pair reaches an already impossible primitive configuration or an exact finite two-endpoint compatibility system, and all terminal systems are empty.
ESTABLISHED HERE: the companion positive-defect theorem gives a finite same-pair continuation to sourced contacts. This note proves a surplus-index obstruction and excludes the complete H5 family n=3m-1.
FIRST GAP: emptiness of the remaining H5 families n=4m-1 and 2n=5m-1 and the analogous terminal systems on general corners.
FALSIFIER: a complete regular simple-root germ violating the surplus divisibility; a full H5 pair on n=3m-1; or use of a negative-surplus extension of the theorem.
FORBIDDEN: finite tests imply uniformity; angular contact equals global pair; failed H10 two-family claim is assumed; independent endpoint germs are glued; negative surplus is treated by the positive theorem.

## 1. Surplus-index theorem

Consider a complete regular Laurent pair at a simple common root with upper degrees mW,nW, coprime 1<m<n, and source

    J(F,G)=c(u)t^p+lower, c(0)!=0,
    p=W+r-1, r>=1.                                      (1)

**Theorem 1 (surplus index).** Necessarily

    m+n-1 divides r m   or   m+n-1 divides r n.         (2)

In particular for r=2 one must have n=m+1.

Proof. Run the complete first-break argument of reviewed H9 Theorem 5 with the source threshold changed from p=W or W-1 to p=W+r-1. If a first common-power break occurs before source equality, write its primitive normal as (-a,b), its lower common-root t-degree as l<W, and D=Wb-a>0. The common faces are h^m,h^n by the actual vanishing leading bracket and gcd(m,n)=1. The least coefficient orders of the two powers are proportional to m,n. Their integrality forces the normalized common lower order to be an integer; before source equality it lies in [0,1), hence is zero. Therefore b=1 and a=W-l exactly as in H9 Theorem 5.

After the complete ramified substitution and localization at a nonzero simple root of h, the new upper degree is l and the transformed source degree is

    p'=(p+1)b-a-1=(W+r)-(W-l)-1=l+r-1.                  (3)

Thus the same surplus r is preserved under strict common-power descent. Induct on W until no earlier break remains.

At the critical source equality the face pole degrees satisfy

    (m+n)D=(p+1)b-a=(W+r)b-a.                           (4)

The two least angular monomials must produce the nonzero source. Their delta-orders k_F,k_G are nonnegative integers with k_F+k_G=1. Hence one is 1 and the other 0. If k_F=1,k_G=0, the weight equations give b=nD and a=bW-mD. Substitute into (4):

    (m+n)D=(W+r)nD-(nDW-mD)=rnD+mD,

so m+n-1=rn. The opposite orientation gives m+n-1=rm. Restoring the factor D and primitive normalization yields divisibility (2) in the general integral normalization. The induction base has no smaller positive W, so equality is unavoidable. QED.

For r=2, m+n-1 divides 2m or 2n. Since m+n-1>m and m+n-1>n for m>1? The second inequality is false; use the exact equality orientation above: source equality gives m+n-1=2m or 2n. The second is impossible because m-1=n, while the first gives n=m+1. Thus r=2 forces n=m+1.

The theorem is deliberately not extended to r<=0. Exact formal controls show negative surplus can support regular sourced germs.

## 2. Application to the H5 n=3m-1 exit

At the reviewed H5 shape, H9 Theorem 7 leaves exactly three arithmetic contact families:

    n=4m-1,
    2n=5m-1,
    n=3m-1.                                             (5)

The third arises at the secondary vertex (2,3), reached from the repeated-root-five branch. The complete-pair continuation uses the actual common edge with normal (a,b)=(1,2). Make the complete substitution

    delta=tau^-1,  t=z tau^2.                            (6)

Its determinant is 1. The common coefficient at the child is z^2(z-beta), beta!=0. Localize at the nonzero simple root z=beta. The transformed pair is regular there, has upper degrees m,n, and the source degree is 2 with nonzero coefficient. Thus W=1,p=2, so r=2 in Theorem 1.

**Corollary 2 (family C empty).** No complete H5 marked pair with kappa!=0 exists on n=3m-1, m>=2.

Indeed Theorem 1 forces n=m+1, while n=3m-1 would give 2m=2, hence m=1, excluded. This is a complete-pair contradiction after the actual child substitution; it does not use the angular source equation alone. It supplies the missing higher-order argument absent from the FAIL-reviewed H10 checkpoint.

The smallest calibration (m,n)=(2,5) is therefore excluded uniformly by the theorem, not by a fixed computation. The angular contact control on n=3m-1 remains valid and is not contradicted: it fails only after the complete child continuation to the simple root.

## 3. Why the other two families remain

At n=4m-1 and 2n=5m-1, the sourced exits have different surplus data and admit exact local nonzero-source models already constructed in the R6 H10 lane. The surplus theorem does not exclude them. The reviewed two-endpoint theorem reduces them, at the conditional H5 embedding, to the exact same-coefficient finite system (18), but no uniform emptiness proof is currently available.

The R7 H10 source-rank result further shows that, at a genuine source solution, the complete linear G problem has no post-gauge rank-drop branch and the source column is independent. This gives uniqueness of (G,kappa) for fixed F and face data, not nonexistence. It therefore does not close the two families.

## 4. Combined dichotomy obtained

Combining the companion continuation theorem with Corollary 2 gives the following author theorem at the reviewed atlas/H5 scopes:

Every actual H6 marked pair admits a finite continuation, with all original polynomial-image and endpoint data retained, to a sourced contact of the same pair. The strict part is well-founded by the integer invariant E W. At the H5 shape, every terminal contact lies in only the two families

    n=4m-1 or 2n=5m-1,                                  (7)

because the third reviewed H9 family is excluded by Corollary 2. Each remaining terminal is the exact finite same-coefficient two-endpoint compatibility problem of reviewed H10 system (18).

This is the intended architectural shortcut through H9 into H10, but it is not yet the requested replacement theorem because emptiness of (18) on (7) remains open and the every-corner analogue of the H10 stopping-window theorem has not been proved.

## First gap

Prove the exact same-coefficient terminal systems empty on n=4m-1 and 2n=5m-1, uniformly in m, then establish the corresponding terminal compatibility theorem for the general H6 contact histories. Do not replace this by uniqueness, local-source impossibility, sparse lifts or fixed-degree CAS.

## Controls

Both roots of the quadratic family-A face remain. All zero coefficient strata and negative modes remain in the original pair. The H9 angular controls on n=3m-1 are source-soluble and are intentionally preserved; the contradiction occurs only at the complete child simple-root germ. The known local nonzero-source models on the other two families remain valid controls. Negative-surplus regular formal controls prevent overextending Theorem 1. No project status is promoted.
