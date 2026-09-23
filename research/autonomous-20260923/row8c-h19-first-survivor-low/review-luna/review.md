# Independent review: H19 twig, support, and finite-jet control

VERDICT: PASS (INDEPENDENT-PASS-WITH-SCOPE).

REVIEWED SCOPE: The frozen candidate at base `585d44de8793d13df3881cf9e296446de42c5ec3`, patch SHA-256 `7ba5490743b2ba7a9c01d85929b1588452427b3721bc6d7ab8feb16a2271439a`. The twig and support conclusions hold for a Keller pair already satisfying the reviewed original-plane NQ/TD `(N)`-leaf contract and with `h_N=19`.

FIRST BAD BRIDGE: None in the candidate's stated scope. The argument does not produce that NQ/TD contract from arbitrary row-8c data. Its formal and truncated controls do not satisfy the actual geometric contract and are not polynomial Keller pairs with globally constant Jacobian.

## Freeze and dependency scope

The candidate `frozen.patch` has the stated digest. Its seven recorded input-file hashes match the current files. The base commit is `HEAD`; there are unrelated working-tree changes, which do not alter the packet freeze. I read the frontier, route and results registry entries, the exact NQ and TD proofs and Opus reviews, and the exact source-line floor proof and Luna review. The latter reviews pass NQ/TD only at their stated actual-plane contract. NQ supplies polynomial coordinates `(f,u)`, the complete line `L0={f=0}`, and the monomial valuations

    v_N(f^i u^j)=4i-19j,   v_E3(f^i u^j)=i-5j.

TD supplies `3z_i=2z'_i` and `p_N=2h_N`; its E2 chart identity is not used here. The floor proof says that `p_N<38` forces automorphy on this contract. These are exactly the dependencies needed below. No assertion transfers the result to an unadmitted row-8c source.

## Twig classification

TD's proportionality gives `z_i=2m_i`, `z'_i=3m_i` with nonnegative integers `m_i`. From NQ's intersection formulas,

    h_N = 3+7m_1+4m_2+m_3,
    p_3 = 2+4m_1+2m_2.

Setting `h_N=19` is equivalent to `7m_1+4m_2+m_3=16`. Enumerating `m_1=0,1,2` (larger values exceed 16) gives respectively `m_2=0..4`, `m_2=0..2`, and `m_2=0`, with `m_3` forced. Thus the nine arithmetic candidates in the proof are exhaustive. Their `p_3` values are `2,4,6,8,10,6,8,10,10`; only `(0,4,0),(1,2,1),(2,0,2)` have `p_3=10`.

For every other candidate, `p_3<10`. Since `v_E3(u)=-5`, any nonzero restriction `P(0,u)` of degree `d` has `p_3>=5d`; hence its degree is at most one. The reviewed line-injectivity floor handles both a linear restriction and the constant/zero restriction using the restricted Keller identity. It makes the source map an automorphism, contrary to the noninvertible realization under consideration. This use of the floor is valid, and it removes all six lower-`p_3` candidates.

## Supports and line image

For the three survivors, NQ and TD give `(p_3,q_3)=(10,15)` and `(p_N,q_N)=(38,57)`. A monomial `f^i u^j` in `P` must therefore satisfy

    4i-19j >= -38,   i-5j >= -10,   i,j >= 0.

For `j<=2`, the E3 inequality is automatic and the N inequality follows from `i>=0`. For `j>=2`, E3 gives `i>=5j-10`, whence `4i-19j>=j-40>=-38`. The allowed region is exactly `i>=max(0,5j-10)`. Likewise the `Q` inequalities are `4i-19j>=-57` and `i-5j>=-15`; for `j<=3` they follow from nonnegativity, and for `j>=3` E3 gives `4i-19j>=j-60>=-57`. Thus its allowed region is exactly `i>=max(0,5j-15)`.

Equality at the N pole for `P` forces `j<=2` by combining its bound with four times the E3 bound; solving `4i-19j=-38` then leaves only `(i,j)=(0,2)`. For `Q`, the same argument gives `j<=3`, and `4i-19j=-57` leaves only `(0,3)`. Since the N-pole orders are exactly 38 and 57, the respective coefficients are nonzero. Equality on E3 gives the stated rays `i=5j-10, j>=2` for `P` and `i=5j-15, j>=3` for `Q`. These inequalities classify the complete allowed supports; they do not claim that every coefficient pattern in those regions is realizable by a Keller source.

The same regions imply `deg_u P(0,u)=2` and `deg_u Q(0,u)=3`. The nonzero N-leading coefficients establish the top terms. Completing the square and applying invertible affine target operations puts the restriction in the form `(u^2,u^3+eta*u)`. If `eta=0`, both `u` derivatives vanish at `u=0`, so the full Jacobian vanishes there. Hence `eta!=0`. Equality of first coordinates at distinct parameters requires a pair `u,-u`; equality of second coordinates then requires `u^2=-eta`, giving exactly one unordered collision pair. At either parameter the derivative vectors are `(2u,-2eta)` and `(-2u,-2eta)`, with determinant `-8u eta != 0`. The image is therefore an immersed cubic with an ordinary node, as claimed.

## Exact formal control and finite jets

There is a unique `c in C[[f]]` with constant term `-2/3` and `c^2=4/9+4f/3`. For

    P=u^2+c(f),   Q=u^3+(3/2)c(f)u,

the Jacobian is

    P_f Q_u-P_u Q_f
      = c'(3u^2+(3/2)c)-2u((3/2)c'u)
      = (3/2)cc' = 1.

Its supports obey the proved bounds: the terms of `P` have `j=0` or `2`, and those of `Q` have `j=1` or `3`; the only terms with negative N or E3 weight are `u^2` and `u^3`, giving exact poles `(38,10)` and `(57,15)`. The restriction is `(u^2-2/3,u^3-u)`, the nodal case `eta=-1`, and is immersed everywhere.

This is an exact all-order formal Keller map in `C[[f]][u]`, not a pair in `C[f,u]`: the square root has infinitely many nonzero coefficients. Its construction supplies a consistent solution to every f-adic Jacobian equation simultaneously while respecting the support inequalities. Therefore no contradiction can follow from those inequalities and any finite list of f-adic Jacobian-jet equations alone.

More concretely, truncate `c` after degree `K+1`. The omitted tail is divisible by `f^(K+2)` and its derivative by `f^(K+1)`, so the resulting polynomial pair has Jacobian `1 mod f^(K+1)`. It retains the same permitted support regions, exact N and E3 pole orders, and nodal line restriction. This verifies the candidate's finite-jet claim for every `K>=0`. These truncations are not claimed to be global Keller pairs, and neither the formal pair nor its truncations are claimed to satisfy the compactification, twig geometry, or E1/M anchoring. Thus the control rigorously retires only a finite-jet-only route at this support scope; it does not exclude an argument using global polynomiality or the remaining source geometry.

## Conclusion and surviving work

The complete twig arithmetic, allowed support regions, line classification, and formal all-order control are correct at the frozen NQ/TD contract. No defect or replacement argument is needed. The candidate makes no exclusion of the `h_N=19` leaf: deriving a global obstruction from polynomiality together with actual E1/M data remains open. Production of the NQ/TD contract from arbitrary row-8c data also remains outside scope.
