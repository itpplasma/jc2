# Independent review: NQ source-line injectivity floor

VERDICT: PASS (INDEPENDENT-PASS-WITH-SCOPE)

REVIEWED SCOPE: The frozen candidate patch at base `7c4f64867ce48c1442fa752964daa204f8a1607b`, SHA-256 `62787591558c6bbb128e28b70ece457946acd9e5a14cae80ee7421a91cd66fe5`. The claim passes for an actual plane Keller pair on the reviewed NQ/TD `(N)`-leaf contract: `X=A^2` has polynomial coordinates `(f,u)`, the full source line is `L0={f=0}`, `v_N` is monomial with weights `(4,-19)`, and TD(iii) supplies `p_N=2h_N`. It does not apply the NQ contract to arbitrary row-8c sources.

FIRST BAD BRIDGE: None within this scope. Producing the NQ/TD contract from arbitrary row-8c data remains open and is expressly outside the candidate's claim.

EVIDENCE:

1. The freeze is reproducible: the stated base is present; the candidate patch digest and the per-file hashes in `freeze.json` match. I read the exact NQ proof and review, the exact TD proof and review, and the primary cached Gwoździewicz version listed below.

2. The NQ carrier is the original plane. In the NQ setup, `(f,u)` are polynomial coordinates on `X=A^2`; the set `L0={f=0}` is the complete affine line with parameter `u in C`. The NQ review reconstructs the coordinate from the source compactification and verifies this line and the monomial valuation. Directly, its local formula is `f=x'`, `y'=c f^5 u+beta(f)`, while `N` has the `(4,1)` valuation in `(x',y'-beta(0))`; since `beta(f)-beta(0)` has N-order at least 4, `v_N(f)=4` and `v_N(u)=-19`. The initial monomials `x'^(i-5j)(y'-beta(0))^j` are distinct, so the valuation on `C[f,u]` is exactly `min(4i-19j)` and minimum terms cannot cancel. Thus, for every nonzero restriction `P(0,u)` of finite degree `d`, its `u^d` term gives `p_N >= 19d`, including the constant case `d=0`. If the restriction is the zero polynomial, this degree estimate is not needed.

3. If `p_N<38`, a restriction of degree at least two is impossible by that estimate. If `P(0,u)=au+b` with `a!=0`, the first output is injective on all of `L0`. In every constant case, including `P(0,u)=0`, `P_u(0,u)=0`; restricting `J_(f,u)(P,Q)=kappa` gives `P_f(0,u) Q_u(0,u)=kappa`. These are polynomials in `C[u]` whose product is a nonzero constant, so `Q_u(0,u)` is a nonzero constant. Characteristic zero then makes `Q(0,u)` affine of degree one. The second output is injective on the whole line. This verifies the zero-restriction edge case without assigning it a finite degree or assuming quasi-finiteness proves line injectivity.

4. The primary source is Janusz Gwoździewicz, *Injectivity on One Line*, arXiv `alg-geom/9305008v1`, 19 May 1993, cached at `sources/gwozdziewicz-1993-v1.pdf` (SHA-256 `4cce6a7334640ea47036b1fb8c676e28da7946dbd15d0a48868b30d94c68585a`). Read depth: the complete two-page source. Theorem 1.1 states exactly: `k` algebraically closed of characteristic zero, a polynomial map `H:k^2->k^2` with nonzero constant Jacobian, and injectivity on one complete source line imply that `H` is a polynomial automorphism. The adapter has `k=C`; after writing the source in `(f,u)` coordinates, its Jacobian is the assumed nonzero constant and `{f=0}` is literally a line. If these coordinates are viewed as a polynomial automorphism of previously named source coordinates, precomposition by its polynomial inverse gives the same map to which Theorem 1.1 applies. The source's displayed `G=H1 composed with H` in the proof is a composition typo: its next Jacobian calculation and final identity require `G=H1^{-1} composed with H`. This does not affect the theorem statement or the present adapter. Polynomial automorphy gives a polynomial inverse and hence all four inverse identities.

5. The dimension boundary is genuine. In `docs/control-normalization.md`, the three-dimensional map restricts on the complete line `x=y=0` to `(z,0,0)`, which is injective; the map nevertheless has generic field degree three (and explicit collisions). The candidate invokes Gwoździewicz only in dimension two, exactly where the theorem applies.

6. TD(iii), independently reviewed at NQ scope, gives `p_N=2h_N`; TD(iv), the E2 degree identity, and the two-output box are unused. Hence `h_N<19` gives `p_N<=36<38`, forcing an automorphism, contrary to realization of the nonproper N-leaf. The conclusion excludes `h_N=7,...,18` on this contract; it does not exclude `h_N=19`.

REPLACEMENT ARGUMENT: None needed; the candidate's argument is valid as written.

CONDITIONAL SUFFIX THAT SURVIVES: The floor `h_N>=19` holds for every noninvertible realization already satisfying the NQ/TD contract. Applying that contract to an arbitrary row-8c source remains a separate open adapter.

UNNECESSARY DEPENDENCIES: Beyond the NQ coordinate/valuation facts, only TD(iii)'s proportionality at `N` is needed. No E1/E2 valuation, NQ leading-form Jacobian lemma, TD(iv), chart identity, GGHV condition, or finite-normalizer regularity is used.

NON-CLAIMS: This does not produce an NQ/TD leaf from arbitrary row-8c data, settle `h_N>=19`, or prove unrestricted JC2.

REOPENING CONDITION: Reopen this proof only for a concrete defect in the frozen NQ coordinate or valuation transfer, in the restricted-Jacobian argument, or in the quoted theorem's exact version. Review any universal row-8c use separately at its source-admission bridge.
