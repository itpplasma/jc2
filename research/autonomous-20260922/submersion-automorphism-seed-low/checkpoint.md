# Two triangular shears cannot supply the submersion seed

2026-09-22. AUTHOR-PROOF; independent review pending. Source base
`c7307765403ec04acf50539f8a392af6524b4509`; origin fetched before writing.
Owner: submersion_automorphism_seed_low. No authoritative files changed.

## Specification and result

On S: x²w=v(v−1), consider

    U=w+p(x), V=x+q(U), F=U+U^r V^n,
    p,q in C[t], r≥2, n≥1.

The initial specification was degrees p,q≤2, with symbolic coefficients
and full leading cancellation. The calculation instead gives an all-degree
obstruction: if F is a submersion on S, then p=q=0 and F(0,w)=w.
In particular this entire two-shear mechanism cannot refute proposal S.
Affine nonzero output scaling and output translation do not change this.

The plane polynomial U+U^r V^n is always nonsingular: a zero of its
V derivative has U=0 or V=0 (when n=1 only U=0), and its U derivative
there is 1. The automorphism (x,w)↦(U,V) has determinant −1.
The additional surface condition is exactly the branch restriction
F(x,−1/(4x²))=Ax^k+B, A≠0, k≠0, as proved in
`../surface-submersion-boundary-low/proof.md`.

Thus the decisive test is purely Laurent algebra over C; no finite
search or cutoff is used. Set c=1/4 and u=p(x)−cx^−2,
v=x+q(u), and R=u+u^r v^n. Every claim below concerns this exact
branch curve, not an unrestricted Keller source.

## Nonconstant p: the only leading cancellation still fails

Suppose a=deg p≥1. The least exponent of u is −2, and its greatest
is a. If q is constant, v has greatest exponent 1 and least exponent
0 or 1. The product u^r v^n has greatest exponent ra+n>a.
Its least exponent is −2r when q≠0, which cannot cancel u.
If q=0 instead, R=u+x^n u^r: the greatest exponent is again ra+n,
while its coefficient at exponent −2 is either the uncancelled −c
(when n−2r>−2), or its least exponent is n−2r<−2, or
n−2r=−2 and the coefficient is −c+(−c)^r≠0.
Hence in all constant-q cases R has both positive and negative powers.

Now let d=deg q≥1. The least exponent of v is −2d; hence that
of R is −2r−2dn<−2, without cancellation. Unless the leading terms
in x+q(u) cancel, its greatest exponent is b=max(1,ad)>0 and that
of R is ra+nb>a. This gives a second nonconstant power.

Leading cancellation requires a=d=1. Write

    u=ax+b−cx^−2, q(t)=−t/a+e,
    v=e−b/a+(c/a)x^−2, a≠0.

If e−b/a≠0, the greatest exponent of u^r v^n is r>1, again
impossible. Otherwise v=(c/a)x^−2. The greatest exponent of the
product is r−2n. For R to have no positive powers, it must equal 1
and its leading coefficient must cancel the ax term. Thus r=2n+1≥3.
Under that cancellation, if b≠0 the coefficient at x^−1 is
−binom(r,2)b²/a, nonzero: it comes from two b choices in u^r,
while any −cx^−2 choice lowers the leading exponent by three.
This exponent differs from the least exponent −2r−2n.
If b=0, the coefficient at x^−2 is (r−1)c, also nonzero and
distinct from that least exponent. Both alternatives are impossible.

## Constant p, including the degenerate monomial case

If p is a nonzero constant, u has greatest exponent zero and v has
greatest exponent 1. The product has positive greatest exponent n.
For nonconstant q it has least exponent −2r−2dn<−2. For constant
nonzero q it has least exponent −2r<−2. For q=0, the same
least-exponent alternatives used above apply to n−2r: a negative
term survives, including the potential coefficient −c+(−c)^r≠0.
Thus p must be zero.

Now u=−cx^−2. Put h=q(−cx^−2). If q≠0, h is a nonzero
polynomial in x^−2; let d=deg q≥0. In u^r(x+h)^n the least
exponent is the even integer E=−2r−2dn, with nonzero coefficient.
The least odd exponent is

    O=−2r−2d(n−1)+1≤−3.

Indeed it comes uniquely from the summand n x h^(n−1); summands
with three or more x factors have strictly larger least exponent,
and summands with an even number have only even exponents. Its
coefficient is nonzero. E≤−4 and O are distinct, and neither is
affected by the additive u term at exponent −2. Thus R has at least
two negative powers, precluding Ax^k+B for every B.

The only remaining case is p=q=0. Here

    R=−cx^−2+(−c)^r x^(n−2r).

The branch condition holds precisely for n=2r or n=2r−2; in the
latter case the combined coefficient −c+(−c)^r is nonzero. These
are positive controls, but F(0,w)=w has degree one. The branch
criterion already certifies their surface submersivity.

## Scope and stopping point

This is the first substantive obstruction requested by the strategy owner.
It handles arbitrary output offset B, all r,n, and all polynomial degrees
within the exact two-shear orientation. It does not classify arbitrary
polynomial automorphisms: additional alternating shears or other initial
linear frames are explicit residual cases. Nor does it establish the
suggested classification of coordinate zero lines disjoint from the branch
curve. No mate solve is justified by this family; no seed survived.

The inputs read were PLAN, the compact frontier tree, strategy round 1,
the exact double-cover proof, and the source/computation contract. This
proof removes an ansatz, not proposal S or unrestricted JC2. No independent
review, theorem promotion, CAS run, or chart-unit computation is claimed.
