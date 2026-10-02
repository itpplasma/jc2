# Independent review: gate-bypass packet

VERDICT: PASS

REVIEWED SCOPE:
The complete-stratum Euler identity and conditional `C_p` exclusion for an actual plane Keller source with complete reduced support; each `T_q`, including all analytic branches and actual connector transports; and the affine-etale square-map control. This pass does not assert that an R6 or R7 source satisfies the criterion.

FIRST BAD BRIDGE: none within this scope.

EVIDENCE:
- Under the stated source transfer `X = Y minus M`, `D = pi(M)`, the source is partitioned over `A2 minus D`, every smooth component stratum `D_i^o = D_i minus Sing(D)`, and every `q in Sing(D)`. The archived C/31 argument supplies the fixed-sheet formula and rules out extra exceptional points on smooth strata for this affine source. Thus no singular point or smooth retained-sheet jump is omitted.
- At each singular `q`, the local fibre is counted by `T_q = Fix(rho(G_q)) intersect intersection_b g_b(R_i(b))`. The intersection is over every local analytic branch at `q`, with each branch set transported into the same local sheet fibre using the actual connector frame. A missing index-one prime can have a fixed meridian sheet, but that sheet is not retained. The formula therefore counts the actual `X`-fibre, so `n_q = |T_q|`.
- Euler additivity and finite-cover multiplicativity give `1 = mu*chi(A2 minus D) + sum_i d_i*chi(D_i^o) + sum_q n_q`, since `chi(X)=1`. If one prime `p` divides `mu`, every `d_i`, and every `n_q`, every summand is divisible by `p`, contradicting the left side. With only the generic divisibilities, the identity instead gives `sum_q n_q = 1 mod p`. Independent free `C_p` actions on the separate finite sets imply the needed cardinality divisibilities; no common action is needed for this arithmetic.
- The square-map control is correctly outside the plane-Keller class. For `F0(x,y)=(x^2,y^2)` on `X0=(C minus {0,1})^2`, the Jacobian `4xy` is a unit, `X0` is affine and connected, and `chi(X0)=1`. Its nonconstant units show `X0` is not `A2`. With paths in the positive real quadrant, the two branch-retained sets at `(1,1)` are `{(-,+),(-,-)}` and `{(+,-),(-,-)}`; their intersection is `{(-,-)}`. The local monodromy there is trivial. The other three crossing fibres are empty, so all four counts are `(0,0,0,1)`. Thus `mu=4` and `d_i=(0,0,2,2)` are all even while one `n_q=1`; the full count is `4-(0+0+2+2)+1=1`. This confirms that generic parity alone cannot replace divisibility of every complete `T_q`.

REPLACEMENT ARGUMENT: none needed for the stated conditional criterion.

CONDITIONAL SUFFIX THAT SURVIVES:
The direct exclusion under `C_p`, and the forced singular-defect congruence under generic divisibility, hold for each actual source to which the complete-support identity applies.

UNNECESSARY DEPENDENCIES:
The criterion uses only the whole-source Euler identity. It does not depend on the separate global marked-action gluing argument, a JSJ-side Euler budget, or a finite computation.

NON-CLAIMS:
No evidence here supplies a common prime for an actual R6 or R7 source, or proves divisibility/free actions on every `T_q`. The packet does not discharge the historical gate, close either consumer, or prove JC2. The square-map control is not a plane Keller source. I did not rerun the finite certificate.

REOPENING CONDITION:
For an R6 or R7 application, provide one actual source and its complete `D`; compute every `d_i` and every `T_q` using all analytic branches in the unchanged connector frame; then establish a single common `p` dividing `mu`, all `d_i`, and all `n_q`. If only the generic divisibilities are obtained, identify the resulting singular defect with total `1 mod p` and prove a source-specific theorem that excludes it.

FREEZE AND SOURCE HASHES:
- Campaign review base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`; tracked patch SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty tracked diff).
- Packet `freeze.json`: SHA-256 `eef1b2a36f020c92173c7dc42c926727c0856fd72cab1d642dee53b701e8693e`; packet base `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`; source archive `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.
- Packet `candidate.patch`: `51a5e8d36182256c878a6ebe7bfdc3b19f2b0cffcd638cfa3615237543fc58f7`.
- Packet `result.md`: `ca84de5878eb0c48aad410b60eb8b3f0e7848730d75278b338298568baccb94b`; `certificate.py`: `1781d695efbaec73713ad9af7bcfcd562ce7f50bbb36b50f88518940773ff35e`; `certificate-results.json`: `d6ffdeb946c62c99c063710b36683241d692518b7f4ea4d074a7bcd815289946`; `source-manifest.json`: `8f3d9cf960dd0378828e5561374e1dedc32b645672b68048bde02a6edfab344f`.
- Frozen sources (SHA-256): FA/12 `c872e4171e6db5baac0700d90bc935123fa0c810f203b5311ae2fb83abf978e4`; R6 source-torus proof `555cbc35d986b99af6012cdfcf3ae7808507c4be2f5384e169b561ecf2383c92`; R7 sole-active proof `164c1a898584c9b3c1017a6b04f30fa6130ba7e05f9d528f4b396d8c12befe8b`; C/31 source-Euler proof `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`; sibling one-orbit result `09be1b68db9e6c850823d6801ece5c28155671ae14ce542c31aa2ecdab9e33fc`; mathematical contract `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
