# Independent Luna review: special (4,10), I=1, j=7 cap exclusion

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** I find no invalid bridge in the frozen proof. The exact conclusion is limited to an actual plane Keller source whose complete nonempty reduced nonproper divisor is irreducible, has birational polynomial normalization of coordinate degrees (4,10), intrinsic finite excess I=1, and literal first odd infinity exponent j=7. No normal-index cutoff is assumed. This is not an unrestricted Jacobian-conjecture result.

## Freeze and provenance

- Base commit: `f64d2345a44326655ef3c262a30a1fcd062b2c77` (current HEAD at review).
- Candidate patch SHA-256: `a8e22489411f006e87ab370f408d4c10aa61219e96cb4581ef46b478949e0695`.
- `proof.md` SHA-256: `1603b0aefbd02b5c351bad9b00ac525c8f2399c35e4b07272ba036c761bdfc61`.
- `check.py` SHA-256: `1a3f8aca3f172b39031a5757e2e2892059ceeef5877a002abfddd5ebc726d8bd`.
- `inputs.json` SHA-256: `94eb62e0578a772291956e6f488c5ff689e5922798b0425a7e467eb5a85e864e`.
- All file hashes in `freeze.json` and all dependency SHA-256 entries in `inputs.json` matched at review. The listed dependencies are pinned at the stated base commit.

I independently reconstructed the symbolic cap arithmetic below. I also ran `timeout 120 python3 research/autonomous-20260923/r6-j7-cap-low/check.py`; it returned `PASS`. The checker is corroboration for the stated finite calculations, not a behavioral oracle for the topology or actual-source admission, and no conclusion here depends on it.

## Actual-source admission and composition

The reviewed I=1 source entrance applies to a complete irreducible A1-normalized actual Keller divisor with a finite multibranch point, without a coprime coordinate-degree restriction. It supplies `mu=2e`, `e>=2`, a smooth actual finite normalizer, a single residue-one missing component `M ~= A1` of index `e`, and a finite isolated cusp of type `(2,2e-1)`. The definition of I permits smooth branches at other points, but the theorem's equality argument isolates the multiplicity-two cusp; the cap proof uses that scope.

If there is no finite multibranch point, the separately reviewed node-free theorem applies directly to the complete irreducible A1-normalized actual divisor. If there is one, the source entrance above applies. This split covers the whole claimed source sector and does not conflate normalization with embedded curve regularity.

At infinity, the parameter `u=q^(-1/10)` is the literal normalized-end parameter used by both CAP-SI and C410. Thus `j=7` means the coefficients at odd indices 1, 3, and 5 vanish and the coefficient at 7 is nonzero. The actual (4,10) CAP-SI application has `m'=2`, `(r,s)=(2,5)`, so `gcd(m',j)=1`; the literal cable parameter is `a=20-j=13`. The same j satisfies C410's `j>=5` hypothesis. C410 applies to the birational polynomial parametrization of exact degrees (4,10), giving cusp exponent at most 11. Since the actual cusp exponent from the source entrance is `2e-1`, it follows that `2<=e<=6`. The reviewed all-level source exclusion removes `e=2,3,4`; the new cap calculation removes `e=5,6`. Together with the node-free case this proves precisely the claimed sector.

These imported scopes are correctly separated: the (4,10) cusp ceiling is a theorem about the curve parametrization, the source entrance produces its finite cusp, and the node-free theorem handles the alternative without such a cusp. I find no circular use among them.

## Independent reconstruction of the e=5 and e=6 cap argument

For `a=13`, the marked-cap constants are

    c_inf = 2(2-1)(5-1) + (13-1) = 20,
    B = 2a - c_inf = 6.

Set `G=gcd(e,6)`, `N=e/G`, and `A=6/G`. On the distinguished cable lift, the reviewed cap and source-splice relations give degree `N(G+k)` with `0<=k<=G`. After the retained fillings the base equation is

    4b + 2(t-1) + v = G-k,   t>=1.

Here `v` counts inherited order-two cones. Embedding the filled piece in the actual source `S^3` forces genus zero and at most one cone of each shared prime order. When `A=6` the missing cap contributes a genuine cone of order six, which forces `v=0`; when `A=1` the missing filling is regular and creates no cone, so only `v<=1` is initially available. The proof preserves this distinction.

For every companion component, retaining its purely meridional leaves is necessary for the sheet count. The underlying source-splice incidence graph is a tree; every other cable component becomes a solid-torus leaf upon retained filling, so each companion component has one distinguished edge to the cable piece. Filling its attached leaves produces a one-boundary submanifold `Q_i` of the same `S^3`. The companion fibre remains that of `T(2,5)`, and each leaf has degree `n_i` and fills regularly because its meridian is trivial and `h0=10m0+ell0`. With `L_i` the distinguished edge degree, `n_i` the companion fibre degree, `q_i=L_i/n_i`, and `r_i` retained leaves, the degree and Euler relations are

    D_i=n_i(q_i+r_i),   sum L_i=N(G+k),   sum D_i=2e,
    7r_i=3q_i+E_i,       E_i in {10,5,2,-3}.

The latter follows by equating `chi_orb(Q_i)=1-a2/2-4a5/5` to the lifted `(2,5)` base characteristic `-3(q_i+r_i)/10`, plus `r_i` ordinary disks for the filled leaves. The possible cone indicators `a2,a5` are each 0 or 1 by the torsion-free homology restriction for a one-boundary submanifold of `S^3`.

An ordinary one-boundary companion cover with no retained leaves has negative base characteristic. Among the homology-allowed one-boundary bases, only `-3/10` is negative, so its base-cover degree is one and its central fibre is one `D`-cycle. In `<x,y | x^2=y^5=h0>`, square and fifth roots of that full cycle require `gcd(D,10)=1`. This is enough to reject the even degrees arising below.

At `e=5`, `(G,N,A)=(1,5,6)`. The order-six cap forces `v=0`, and the cable equation then forces `k=1,t=1`. The distinguished cable degree is `5(1+1)=10`, equal to the full source degree `2e`; its sole companion has no retained leaves and is an ordinary degree-ten cover. This contradicts the ordinary-cover condition.

At `e=6`, `(G,N,A)=(6,1,1)`. The missing filling is regular. On the splice torus set `d=7m0+ell0`; then `hC=13m0+2ell0`, the determinant of `(d,hC)` is one, and `h0=10m0+ell0=7d-3hC`. Since `N=1`, `hC` is the identity on each distinguished outer orbit. Transitivity on that orbit makes `d` a single `L`-cycle, while `h0=d^7`. Thus `n=L/gcd(L,7)` and `q=L/n` is either 1 or 7.

For `q=7`, the four values `3q+E` are 31, 26, 23, and 18, none divisible by 7; no integral `r` exists. For `q=1`, the values are 13, 8, 5, and 0; only `E=-3` gives nonnegative integral `r`, namely `r=0`. Thus every companion has `D_i=L_i`. The full-source total gives `12=sum D_i=sum L_i=6+k`, hence `k=6`. The cap equation then forces `b=0,t=1,v=0`, so there is one ordinary degree-twelve companion. This violates `gcd(D,10)=1`. Allowing `v=1` before imposing the totals does not change this conclusion; at the forced `k=6` value, the equation gives `v=0`.

This checks the central new bridge: the `A=1` case does not silently treat the cap as an order-two cone, and the slope exponent seven follows from the literal basis relation, not an assumed slope. I find no missing companion sheets or discarded retained leaves.

## Dimension-specific control and scope

The argument uses the plane Keller source's complete curve normalization, the actual finite-multibranch cusp, CAP-SI's literal end, and the actual `S^3` boundary on which the cap and every companion piece embed. The stated three-dimensional control has a nonproper surface and a five-dimensional source boundary, so it supplies neither the `(4,10)` plane-curve/cusp contract nor this `S^3` cap assembly. The proof does not apply to that control and does not imply its invertibility.

**FIRST BAD BRIDGE: none within scope.** No conclusion follows for other (4,10) end levels, `I>=2`, reducible nonproper support, other degree frames, or unrestricted JC2.
