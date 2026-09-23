# Independent Astra Low review

VERDICT: PASS WITH SCOPE. First bad bridge: none in the frozen packet's stated claims. This is an exact asymmetric hostile control, not a bracket-one pair, a universal exclusion, or a JC2 counterexample.

Frozen source: base `9c4115618a3289517cc6b040c54c2ca66a1690c4`; candidate.patch SHA256 `8c48d99fd4e8f9e19ec0fa377139facb1e770873237c0997fce97be525a5bcb4`. The base exists as a commit. The patch adds exactly README.md, check.py and results.txt; reconstruction gives their exact current bytes and all freeze.json hashes. No author or authority files were changed. The independent oracle and author replay both passed.

## Reconstruction

Write S={z²−1−4x²w=0}. Its gradient is (-8xw,2z,-4x²), which never vanishes on S: x=0 would force z=±1. Thus the full ambient critical-minor ideal detects precisely critical points.

For F=1+w²/2+z(w+w²/2)+2xw², the retained lines x=0,z=±1 have restrictions 1+w+w² and 1−w, respectively. The degree pair is exactly (2,1). At w=0 the surface has local coordinates (x,w); z_w=2x²/z, while F_z=0 there, so the derivative with respect to w is exactly z=±1. There is no critical point on this entire fibre, including arbitrary x.

For w≠0 the fibre conic is smooth and the nonzero tangent vector in (x,z) coordinates is (z,4xw). Applied to F it yields 2w²(z+2xk), where k=1+w/2. Stationarity on the fibre therefore forces z=−2xk and 4x²(k²−w)=1. In particular x≠0 and k²−w≠0. The stationary curve is locally a graph over w since its x derivative is 8x(k²−w)≠0. On this curve the value is H+t, with H=1+w²/2 and t=−w/(2x)≠0. Direct substitution gives t²=H²−1. Differentiating gives (H+t)'=w(1+H/t). This cannot vanish because w≠0 and H²−t²=1 excludes H+t=0. A critical differential would vanish along this stationary curve too. Contradiction. This also handles the exceptional conics where no stationary point exists, without assuming their existence.

The independent oracle uses hand-derived gradients and the multiplier equations dF=λdG over QQ, lex(λ,w,x,z), obtaining [1]. It separately checks the requested full ambient minor ideal over QQ, lex(z,x,w), obtaining [1], without localization or saturation. The geometric reconstruction is independent of that elimination calculation. Replaying check.py exactly reproduces results.txt. For the coefficient mutation F−2xw², the point (x,z,w)=(0,1,−1/2) satisfies the surface and dF=−3/16 dG. It is an actual critical point, not merely a proper-ideal inference; retained restrictions are unchanged.

## Pell paragraph scope

This paragraph is valid under its stated assumptions: polynomial K,M satisfying K²−wM²=H²−1, H=c+aw^n, a≠0, n≥3. On w=0, z=ε the transverse derivative is H'(0)+εK'(0)+2xM(0)+2εx²K(0), and the other derivative is zero. If c²≠1 then K(0)²=c²−1≠0, so this quadratic has a complex root. If c=±1, K(0)=0; absence of a critical point forces M(0)=0 and K'(0)≠0. Then K²−wM² has order exactly two, contrary to ord(H²−1)=n. Hence every member of this n≥3 norm ansatz has a critical point. The paragraph does not classify n=1 or n=2, arbitrary H, or arbitrary submersions. Any summary saying the whole Pell construction cannot yield both retained degrees at least two without the n≥3 qualification would exceed this proof.

## Applicability and value

The reviewed retained-line condition excludes F from every regular bracket-one pair because one retained restriction has degree one. Its validity is unchanged; no new use of its literature dependency is needed. The closest reviewed critical-free hostile example has constant restrictions on both lines. This example adds a distinct useful boundary calibration: a submersion can have nonlinear restriction on one retained line. It falsifies “each retained degree is at most one,” while leaving “at least one retained degree is at most one” entirely open. Integration as one compact hostile control is worthwhile if this distinction is a live consumer. It is not positive progress toward finding the required (≥2,≥2) submersion, and novelty outside the scoped dossier is not certified. No higher-dimensional or actual-Keller-source transfer is asserted.
