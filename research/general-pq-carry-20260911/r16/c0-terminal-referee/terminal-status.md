# R16-C0 hostile terminal referee

17 September 2026. Checkpoint 19: zero-root closure, split-cluster finite limits, low-digit/Faber support, and repaired coupled row-2 audit.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous controller checkpoint: `9178b2ad1a919feb5287a514314cbb9d098a6c75`.

## Terminal contract

PROOF still requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, polynomial `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE still requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian and independently verified noninvertibility. No audited delta below meets either contract.

Every result below receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Fresh provenance

Fresh authorized GitHub reads immediately before publication gave `main=e8aee4507fb35c8caf69ec57bce2eba7931e06cd` and controller head `9178b2ad1a919feb5287a514314cbb9d098a6c75`. Live non-controller workers are `worker/r22-coupled-repair-luna-20260917` at `4b3911bfa8bd16f6e5f7a8c55aafc692609d5d6b`, `worker/r22-low-digits-luna-20260917` at `961d55701526920d4316a4fbd4688de90e4dd375`, `worker/r22-split-cluster-sol-20260917` at `c209b79407654e58c3c1cdae44de76f63ab55626`, and `worker/r22-zero-root-sol-20260917` at `e40decb0f37822121254073da448972c53ad28c6`. The last two are already ancestors of current main; the first two contain one unmerged mathematical commit each.

All ten explicitly requested R16/R15/one-shot producer refs remain absent live. Their integrated mathematical pins and supporting R15-P1/P2/X1, R14-X2 and HC2 inputs are unchanged from checkpoint 18 and are DUPLICATE for this delta.

## Zero-root/pure-monomial face is closed

**INDEPENDENT-PASS — current main, `research/r21-zero-root-face/01-zero-root-exclusion.md`.** Under the already-reviewed shared signed-face hypotheses, let the first signed form be `f=H_E^r`, with northeast monomial `x^u y^v`, and put `C(X)=H_E(X,1)`. The minimizing support point defining the first slope is distinct from `(ru,rv)` and lies on the same signed-weight line, so `f` is nonmonomial. Hence `H_E` is nonmonomial. On a fixed signed-weight line, the projection `(a,b)->a` is injective, so specialization `y=1` cannot merge distinct monomials of `H_E`; therefore `C(X)` is nonmonomial. Writing `C=X^h R` with `R(0)!=0`, the nonconstant polynomial `R` has a nonzero complex root. Thus the first shared face always has a root in `C*` and cannot be `cX^h`.

The source-line/nonconstant-axis input is material: without it the minimizing support point need not exist. At the actual RNS survivor scope that input is inherited from the reviewed source-line interface. This theorem closes the separate zero-root gap identified at checkpoint 18; split clusters remain.

## Every split subbranch has finite Q-limit

**INDEPENDENT-PASS — current main, R22 split-cluster packet (`c209b79407654e58c3c1cdae44de76f63ab55626`, notes 01-02).** Work in the original fibre chart with `v>u`, `d=rv`, `n=Aru`, `delta=Bd-n>0`, and a nonzero root `alpha` of `C` of multiplicity `mu`. For any normalized Puiseux subbranch of

`Phi(X,tau;p)=Phi_0(X,tau)-p tau^delta=0`, `Phi(X,0;p)=C(X)^r`,

write `tau=sigma^e`, `X=alpha+z(sigma)`. Direct differentiation of the original fibre equation gives

`P_y=(1/B) tau^[n-B(d-1)](A X Phi_X-tau Phi_tau)`

and, after cancelling the identical branch tangent factor from `dx/dsigma`,

`dQ/dsigma=-kappa e B sigma^[eA-1-e(n-B(d-1))]/Phi_X`.

Let `q=ord_tau(partial X/partial p)`. Since `Phi_X partial_p X=tau^delta`, `ord_sigma Phi_X=e(delta-q)`, hence

`ord_sigma(dQ/dsigma)=e(q+A-B)-1`.

The local Weierstrass polynomial has `k=r mu` roots. Comparing the chosen p-root with all roots for an algebraically independent parameter `p'` gives a product of k differences of total contact order `delta`; every contact is at most q, so `q>=delta/k`. Since `mu<=u` and `v>u`,

`delta/k=(Bv-Au)/mu >= B(v/u)-A > B-A`.

Therefore `e(q+A-B)` is a positive integer and `ord_sigma(dQ/dsigma)>=0`. Because Q is an original polynomial and its pullback is a finite Laurent series, every split normalized subbranch has a finite target limit. No total-ramification assumption is used.

This closes only the branchwise finiteness part of the split-cluster gap.

## Target monodromy is now the geometric blocker

**CONDITIONAL — R22 split-cluster note 02.** The finite limit `q_i(p)` is algebraic over `C(p)`. Its Galois conjugates occur among the `k=r mu` local roots, so `ell_i=[C(p,q_i):C(p)]<=r mu`. If the imported Chau 2004 proper-parameterization theorem is applied in the required RNS frame, then the corresponding nonproper component has first-coordinate degree `m_i r`; hence `ell_i=m_i r`, so `r<=ell_i<=r mu`. For `mu=1` this forces a full orbit of size r and therefore r index-one source branches rather than a graph.

The internal field/orbit argument is correct, but `docs/literature-statements.yaml` retains an explicit caveat that CHAU04-T1 is stated in a frame `deg=deg_y` and that the frame transfer to the RNS monomial-leading form must be carried explicitly. I did not find a new file in this delta discharging that adapter. Therefore the orbit-degree conclusion is retained as CONDITIONAL rather than promoted to an unconditional terminal theorem.

**NEGATIVE-CONTROL — same packet.** The rational Kummer families with `w=y(xy-alpha)`,

`P=w^r`, `Q=w^s-(kappa/r)y^(-r)(xy-alpha)^(1-r)`

and the symmetric polynomial-Q/rational-P variant have exact Jacobian `kappa` and target limit curve `q^r=p^s`. They realize orbit degree r exactly while failing simultaneous polynomiality. I independently checked the bracket identities algebraically for `(r,s)=(2,3)`; these are controls, not JC2 counterexamples.

## Low canonical digits: exact structure, one overclaim rejected

**INDEPENDENT-PASS — current main `research/r21-low-digits/00-low-digits.md`.** From the independently passed all-index canonical D-adic formula, exact index counting gives for `0<=k<=r-2` that `C_k` depends only on `a_0,...,a_(r-2)` and `e_0,...,e_(k+1)`; `C_(r-1)` has in addition only the leading cross-term `r*pi_0 J(D,e_0)`. In particular `beta=e_s` and every far coefficient `e_j`, `j>r`, are absent from all low digits. This is an all-index theorem, not a finite regression.

**INDEPENDENT-PASS — current main `research/r21-low-digits/01-support-restrictions.md`.** For the resonant legal target shear `Q->Q+cP^k` with `s-1=rk`, the low digits transform exactly by

`e_j -> e_j + c*digit_j(R^k)`, `j<r`.

For nonresonant `s mod r>=2`, every legal move `Q->Q+F(P)` respecting the RNS degree cap has `m<=floor(s/r)` and D-adic support top `rm<=s-2`; hence this established legal-move family cannot touch `e_(s-1)`.

**INVALID — same support-restrictions packet.** The broader prose claim that the literal RNS rectangle imposes no low-digit restriction sharper than the known total-degree bounds is not proved. The packet falsifies one proposed bound (`deg_X a_0<=ru`) on a second example and reports that no sharper box was found; failure of one candidate does not exclude all other bidegree/support consequences. Only that candidate bound is refuted.

The stale checkpoint-18 low-digit evidence mismatch is repaired on current main: `verification.json` now reports 86/86 PASS. This is EXACT-COMPUTATION provenance only and is not used in place of the written proofs above.

## Associated-graded scalar-Faber/native-support filter

**INDEPENDENT-PASS — live `worker/r22-low-digits-luna-20260917` at `961d55701526920d4316a4fbd4688de90e4dd375`.** Put `g=u+v`, `N=rg`, and let `Phi_m(P)` be the Faber polynomial. In the shear `x=X+Y,y=Y`, the top homogeneous form is `(X+Y)^(ru)Y^(rv)`, so the degree-m part of `Phi_m(P)` is

`L_m=sum_(j=0)^m binom(um/g,j) X^j Y^(m-j)`.

Returning to native coordinates, the coefficient of `x^a y^(m-a)` is

`(-1)^(m-a) binom(um/g,a) binom(um/g-a-1,m-a)`.

If `um/g` is nonintegral, every one of these coefficients is nonzero; if it is integral, the top form is the single native monomial `x^(um/g)y^(vm/g)`. With `h=g/gcd(u,v)` and `c=min(su,sv)`, the leading form fits the Q rectangle exactly only when

`m<=c` or `h|m`.

Thus every scalar Faber mode with `m>c` and `h` not dividing `m` is forced to vanish already in the associated graded. I independently reconstructed the binomial identity and checked the published `g=16` survivor counts. Lower homogeneous layers may remove more; this does not solve the low-digit system.

## Repaired coupled A<B row-2 theorem

**INDEPENDENT-PASS — live `worker/r22-coupled-repair-luna-20260917` at `4b3911bfa8bd16f6e5f7a8c55aafc692609d5d6b`.** At a simple nonzero root `C(alpha)=0`, in the oblique `A<B` chart with `(r,s)=(2,3)` and homogeneous rows 1 and 2, the native row-1 residual

`d1=2 q1-3 beta C p1`

satisfies `delta C d1'-(3delta-1)C'd1=0`, hence `q1(alpha)=0`. Evaluating the raw row-2 equation at the root with polynomial `q2` gives exactly

`(3 beta/2)(2delta-1) C'(alpha) p1(alpha)^2=0`.

Since `beta`, `C'(alpha)` and `2delta-1` are nonzero, `p1(alpha)=0`. Combining with the independently established residue relation

`p1(alpha)C''(alpha)-p1'(alpha)C'(alpha)=0`

forces `p1'(alpha)=0`. Thus p1 has double vanishing at every simple root in this stated `(2,3)` A<B sector.

The worker's written proof contains one unnecessary shortcut: it substitutes the particular row-1 solution `d1=0`. That is not forced when `delta=1`, where the homogeneous mode `d1=lambda C^2` is polynomial. This shortcut is **INVALID**, but the theorem survives: the extra mode vanishes to order at least two and contributes nothing to the row-2 constant term. I independently recomputed the constant term retaining this mode. For `delta>1`, a nonzero homogeneous mode has nonintegral order at a simple root and is incompatible with rational/polynomial coefficients.

No higher-row propagation or arbitrary `(r,s)` theorem follows.

## Requested terminal compositions

U3 coverage + U4 divisibility + strict termination remains OPEN: the new support filters and `(2,3)` double-vanishing result do not exclude arbitrary RNS. G1 + P1 remains OPEN: no universal finite-end unramifiedness theorem appears. D1 zero different remains OPEN. P3 + P2 remains OPEN with the selected finite-image and `c_E>=2` guards unchanged. HC3 + U4 remains OPEN in the composite/two-root regimes, with JD as intended output rather than premise. X3 + X2 remains OPEN because no actual bracket-one pair exists.

The direct frontier is narrower: the zero-root face is gone and every split nonzero-root branch has a finite Q-limit. The geometric obstruction is target monodromy/simultaneous polynomial descent. Algebraically, the live support theorem removes many scalar Faber modes and the `(2,3)` simple-root A<B sector forces double vanishing of the first native row, but neither result closes all lower layers or all exponents.

## Execution boundary

Fresh GitHub refs and exact files were read. I independently reconstructed the zero-root argument, the split-branch order formula and contact bound, the low-digit index count, the resonant/nonresonant target-shear action, the scalar-Faber associated-graded binomial formula, and the coupled `(2,3)` row-2 constant term including the omitted homogeneous row-1 mode. Targeted exact checks verified the two Kummer bracket-one controls at `(2,3)`, the published `g=16` Faber survivor counts, and the row-2 constant for `delta=1,2`. Producer suites, the full repository gate, Lean build and formal proof were not rerun.

OPEN