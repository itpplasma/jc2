# R10-03 independent review and repaired boundary-theorem handoff

Date: 2026-09-15. Reviewer/repair author: GPT-6 Astra Pro.
Decision: **FOLLOW THROUGH — boundary repair delivered**.
Outcome: **B, repaired by a radial replacement**, not an unqualified PASS of the original adapter/interface claim.

## 1. Verdict and evidence boundary

The original R9-03 submission at `a9400014f73d18326f96d9732910dd9bc56013e8` does not establish that its ANGULAR continuation lands in the RADIAL polynomial-center interface subsequently specified by R9-02. The first confirmed gap was committed at `21d27715cdfd820fabd9be2e03cb529f6d7a0166`, before attempting repair. The exact separating Laurent control and the frozen quantified theorem are in `001-gap-and-frozen-theorem.md`.

The repair is the full independent proof in `002-radial-boundary-replacement-proof.md`, commit `0887bafab0f6a8d536e7f62e4aebf99c4dbde33c`. The angular substitution is now used ONLY to extract the auxiliary polynomial source ODE. Every actual nonzero-root continuation uses the radial adapter; corresponding roots have the same full multiplicity. Both strict successors preserve the marked pair and decrease EW. The resulting finite chain lands literally in R9-02's complete radial interface, rather than merely in a local completion carrying remembered preimages.

**FIRST GAP, original claimed R9-02 handoff:** adapter-class mismatch, recorded and repaired by replacement.

**FIRST GAP, the written radial boundary replacement:** none identified in the proof-level audit below. Its new mathematical content remains **AUTHOR PROOF, independent controller/referee review pending**. A reviewer cannot turn their own new repair into an independently reviewed project theorem merely by naming the file a review.

The R9-03 local slope, root-switch, common-power and next-choice arguments survive at the exact scopes reconstructed here. This does not certify every sentence about arbitrary angular completions beyond the needed replacement theorem. Recommend promotion only of the explicitly checked sublemmas; register the new radial capstone only after a different referee verifies it and the controller runs the required repository gate.

No shared PLAN, AGENTS, proof graph, frozen checks, main, max, reviewed branch or other worker branch was edited. No universal H9, H10, UniversalCollapse or JC2 conclusion is claimed.

## 2. Exact terminal theorem supplied

For EVERY actual complete marked H6/U1 polynomial Keller pair in the frozen input of 001 and 002 section 1, every initially selected root sector (Z positive, zero or negative) admits a finite chain of the permitted root selections, unchanged-coordinate lower-vertex slides and exact radial root adapters. There is at most one initial switch to a positive-defect nonzero root of the SAME top polynomial. Every subsequent strict transition decreases the positive integer EW. First-event existence is proved, not assumed. All positive normals, including slope one and subunit slopes, all coefficient-zero strata, and repeated/nonprimitive effective-root factors are retained.

At the final contact, for positive integers E,D and the SAME coprime 1<m<n, the WHOLE pair is

    F=P(A(t)+v*t^R,t^(-H)),
    G=Q(A(t)+v*t^R,t^(-H)),
    A in C[t], R>H>=1, R-H=(m+n)D,
    J_(v,t)(F,G)=-H*kappa*t^((m+n)D-1).

Its complete maximum-radial-degree faces are

    F_top=t^(mD)*h(v), G_top=t^(nD)*k(v),
    deg h=mE, deg k=nE,
    D*(n*h'*k-m*h*k')=-H*kappa!=0.

The full finite coefficient image, its explicit inverse, all original coefficient/face/rectangle/zero equations, the complete unquotiented deck action and the original actual U1 endpoint record accompany this SAME pair. No projected source row substitutes for the whole Jacobian identity.

The conclusion is EXISTENCE of a terminating legal choice chain, not termination of every deliberately arbitrary root choice. No additional unsupported choice/continuation hypothesis is hidden in the statement.

## 3. A-I hostile audit

### A. Contact slope — PASS at stated positive-defect state

Put L=m+n, B0=LW-p-1. Direct expansion gives

    wc=(LE-1)/B0,
    W*wc-E=((p+1)E-W)/B0=Z/B0,
    (L*(bW-aE)-((p+1)b-a))/a=B0*(b/a-wc).

Initial B0>=1 follows from cancellation of the two top common-power rows in the full bracket. Its positivity after a slide is derived from the strict edge, not from a false assertion that the slid vertex is the globally highest t-row. Its root-successor value is exactly Delta=LD-T>0.

Z>0 and D=bW-aE>0 imply b/a>E/W>1/(p+1), hence T=(p+1)b-a>0. All divisions here have positive denominators. No inequality b>a was introduced.

### B. First event — PASS for the repaired finite-support chain

The old angular adapter does NOT preserve finite Laurent-polynomial support; R9-03 correctly retracts that claim in its later version. The radial replacement DOES preserve it: expand the nonnegative old angular power in (alpha+v*t^-a)^i and retain every old negative spectral power.

Choose a finite slope w0 inside the current exposing interval. The relevant sweep is the compact interval [wc,w0] of ordinary real slopes, not a neighborhood of infinity. There are only finitely many ratios determined by the actual finite supports. Coefficients are combined first; zero coefficients contribute no monomial. Thus an event cannot disappear into an unachieved accumulating sequence.

At wc a singleton/singleton pair has zero initial bracket and every other bracket contribution is strictly below source weight p*b, while the nonzero source has exactly that weight. Therefore a first event must be attained at or above wc. At equality the complete tied faces, not a selected pair of terms, supply the exact source.

After a slide, each retained higher spectral row j>W has gap (eta-E)-(j-W)w, increasing as w decreases. It cannot re-enter. The strict-gap formula also gives w_old>wc_new, so the next exposing interval is nonempty in the direction actually used.

### C. Complete-source ODE and every place of Psi — PASS

Section 2 of the replacement rederives rational source extraction with COMPLETE commuting series; no truncated source primitive or marked replacement of G is used. It proves V polynomial and rad(h)|V before introducing

    D*V'-T*(h'/h)*V=C*v^p,
    Psi=V^D/h^T in C(v).

Under the negation of both successor alternatives, a nonzero h-root of multiplicity r has ord V=1 and D-Tr>0. At zero, either a pre-source resonance D*ord_0 V=T*l makes ord_0 Psi=0, or ord_0 V=p+1 makes it -a*Z0>=0. Larger zero order cannot produce the source. At extra V-roots the denominator is nonzero. At infinity, deg V=p+1 gives order a*Z>0, while higher degree forces D*deg V=T*deg h and order zero. Lower degree is impossible.

Psi is an actual rational function with INTEGER exponents D,T; there is no multivalued power. A reduced rational function with no finite pole is a polynomial; absence of an infinity pole makes it constant. Its logarithmic derivative C*v^p/V is nonzero, giving the contradiction. Every repeated root is counted with its actual multiplicity.

### D. Lower vertex — PASS, with the missing top-row shortcut avoided

For Q=delta^k*t^l*psi(delta^b*t^a), degree psi=R0>=1,

    E=k+bR0, W=l+aR0, D=bl-ak>0.

l=0 is impossible, since k>=0 would give D<=0. If Z0=(p+1)k-l>0 then k>=1, k<E, l<W and kl<EW. When k=0 this branch is not available and the source theorem instead supplies the nonzero-root branch. R0=1 causes no exception.

The new source budget follows from

    Delta=b*(Ll-p-1)-a*(Lk-1)>0,

with Lk-1>0. This proves B0_new>0 and w_old>wc_new. No old higher row is removed.

### E. Nonzero-root decrease — PASS, including full repeated content

Angular h(v)=v^l*psi(v^a) and radial q(v)=v^k*psi(v^b) are related through roots of psi, NOT by identification of their covers. If gamma^a is a root of psi, select beta with beta^b=gamma^a. Both power maps have nonzero derivative at the selected nonzero points over C, so the same repeated multiplicity r occurs on both sides.

Thus r<=R0<=E/b and D=bW-aE<bW give rD<EW. Equality r=R0, a>b, a=b, k=0 and Q=B^g do not remove the final strict inequality. No primitive-root quotient is used. The successor has (W',E',p')=(D,r,T-1), positive defect Tr-D and B0'=Delta.

### F. Root switch — PASS on the actual H6 top input

The initial top polynomial has at least two distinct roots: the toric root and at least one nonzero H6 root. The undivided constant-source equation produces V divisible by rad(M). If every root had (p+1)e<=W, V^W/M^(p+1) would have no finite pole; deg V>=2 and the source degree force cancellation at infinity as well. Its nonzero logarithmic derivative is a contradiction.

At the toric root Z=h(s0-r0)<0. Hence a positive-defect root exists among the nonzero roots of the SAME M. Source and original source polynomials are unchanged. All conjugate roots stay in the deck ledger; selecting a place is not quotienting its orbit.

An additional equality audit: at any M-root the nonzero constant source forces ord V=1 and W-(p+1)e!=0. Thus an actual constant-sourced initial root with Z=0 is itself impossible. The switch proof does not rely on this strengthening or divide by Z.

### G. Slope <=1 and slope one — PASS without endpoint reversal

The positivity argument in A applies to every positive normal. At a=b=1, D=W-E>0 and Z>0 force p>=1, and T=p>0. Every tied term is retained in the exact bracket.

A useful minimal-state audit is EW=1: neither strict successor can exist because it would have a smaller positive integer product. The proven first-event theorem therefore forces contact immediately; it does not demand another edge.

At the strict source ODE, Z0=0 would give Tl=D(p+1). An order q0<=p has nonzero leading coefficient D(q0-p-1) below the source; q0=p+1 cancels the required coefficient; q0>p+1 starts too late. Thus that equality cannot secretly provide an omitted successor. The main no-pole proof already covers it without using this stronger exclusion.

### H. Same global pair, inverse marks and source character — PASS after radial replacement

The recurrence for A,R,H is derived by literal substitution in 002 section 10. A slide changes only the selected vertex. A root selection is stored as a place until the next adapter, avoiding an illicit final recentering term of exponent R in A. Each actual radial adapter has determinant b*t^(b-a-1) in coordinate order (v,t); the composed source scalar is exactly -H*kappa.

The inverse v=(x-A(t))*t^-R recovers the original polynomial and every original coefficient equation. The inverse uses no root-center or generic-minor denominator. This is stronger than merely asserting local regularity or deck invariance.

For a single radial cover, zeta^b=1 acts by (v,t)->(zeta^a v,zeta t). Its source two-form multiplier is zeta^(T-1)*zeta^(a+1)=zeta^((p+1)b)=1. For the composite H-cover, the explicit deck map in 002 fixes x,y and has determinant zeta^(1-R); its source two-form multiplier is zeta^(R-H-1)*zeta^(1-R)=zeta^-H=1. No source character is killed; no averaging is performed.

The original U1 projections, endpoint constants, low compatibility rows and binomial image constraints remain equations on the recovered original pair. We do NOT assert that the new chart's bottom endpoint has the same numerical type. Actual inversion t=s^-1 has source exponent -p-2 and a mixed-sign weight; reciprocal-slope reasoning is unused.

### I. Terminal interface — PASS for the replacement, FAIL as originally asserted without the adapter bridge

The exact radial output in section 2 agrees with R9-02 `002-adapter-transport.md` sections 2--5, including its maximum-radial convention, R>H, polynomial center, finite coefficient image and ALL source rows. The final coefficient is -H*kappa, not an unspecified unit depending on v.

For Lambda=lc(k)^m/lc(h)^n, the actual complete defect has leading radial row

    t^(mnD)*(k^m-Lambda*h^n),
    deg_v(k^m-Lambda*h^n)=(mn-m-n)E+1,
    lc_v=((-H*kappa)*lc(k)^(m-1)) /
          (D*lc(h)*((m+n)E-1)).

Section 11 proves this by the product-rule identity and degree comparison, and proves preservation of the starting face scalar through every transition. Any original upper-vertex/common-chain scalar record used by R9-02 section 1 stays an ORIGINAL source datum; this review does not manufacture an unrelated source-face chain. No support-only exclusion or automatic associated-graded strictness is assumed.

## 4. Refreshed siblings and hostile controls

R9-02 advanced from pinned `90b413c3fbcad576d95563d969e427add228a574` to `7faefa21ac7f823ac82b38911da2a33fc925cd85`. Connector comparison shows only the addition of `003-marked-contact-source-control.md` and its checker: the consumed `002-adapter-transport.md` is unchanged. The new note supplies a descended contact control with a NONCONSTANT full source and explicit missing positive/negative rows. It is not used here as a proved input. Our replacement requires the full nonzero CONSTANT original Jacobian, so it neither falsely excludes that control nor calls it a Keller pair. Its warning against support-only exclusion is respected.

At inspected R10-01 head `cd1726755491f27ca2f6b500f3400ab929477159`, `001-source-audit-and-pivot.md` also identifies the angular/radial mismatch and leaves full-source exclusion OPEN. A sign discrepancy in its angular prediction was immediately recorded in 003; our radial proof and oracle do not use it.

At inspected R10-02 head `eb1141d60b8b087af16c0167b783b1a49a9516bb`, `003-rational-chain-completion.md` proposes denominator-complete images for the ANGULAR chain. That is a complementary enlarged-image route, not a premise of this radial replacement. It explicitly leaves nonlinear contact exclusion open.

The branch collection also contains `worker/r10-08-review-r10-03-radial-20260915` at base main as of this inspection. No review result from that branch existed in the inspected ref; none is assumed.

Our own exact controls include actual local contacts at slopes 1,1/2,1/3,1/4, repeated/nonprimitive source-soluble strict faces, a slide-essential ODE with no positive nonzero-root alternative, constant-source root-switch families, zero-center adapters, an actual polynomial automorphism, complete coefficient inverse/deck transport, and a retained negative-row perturbation preserving contact faces but destroying the whole source. The Abhyankar pair is rejected only because its source is nonconstant. These controls are not full marked H6 counterexamples and are never promoted to one.

## 5. Provenance and full reviewed-branch coverage

All paths in this section are relative to `research/general-pq-carry-20260911/` unless prefixed `docs/`. Base sources were read at `2eee20e8262c66033c8242ba76061f175d71436d`.

Repository contract: AGENTS.md, PLAN.md, docs/target.md, relevant proof-graph nodes and registration queue; docs/jc2-assembly.md. Source theorem and its review: `r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md`, `controller-uniform/reviews/r3-h9-universal-pole-lemma-astra-opus.md`; source extraction is independently rederived here rather than importing an unproved H9 consequence.

H6/U1/bridge sources: `h6-uniform-coverage-astra-20260914.md` and `controller-uniform/reviews/h6-astra.md`; `u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md` and `controller-uniform/reviews/u1-astra-opusreview.md`; `r7-jc2-bridge-constant-polar-endpoint-20260915.md`, `r7-jc2-bridge-two-projections-20260915.md`, and the bridge review/promotion diff at `17df06392b04125b6ff92dbf9012905360b02c09`. Also inspected `controller-uniform/reviews/r7-h9-lanes-opus.md`. Reviewed scopes supply an actual finite marked pair, not universal collapse. The translated inverse-binomial equations are NOT replaced by the old unshifted support inequalities.

All 19 added files at the frozen R9-03 head were read. Under `r9/03-h9-boundaries/`:

    check_r9_03_h9_boundaries.py
    r9-03-source-ledger-20260915.md
    r9-03-root-defect-switch-20260915.md
    r9-03-slope-boundary-gate-20260915.md
    r9-03-all-normal-next-choice-20260915.md
    r9-03-common-power-lift-20260915.md
    r9-03-boundary-termination-theorem-20260915.md
    r9-03-boundary-theorem-consolidated-20260915.md
    r9-03-adapter-valuation-transport-20260915.md
    r9-03-opposite-end-audit-20260915.md
    r9-03-failed-finite-support-and-repair-20260915.md
    r9-03-slide-higher-row-repair-20260915.md
    r9-03-downward-face-monotonicity-20260915.md
    r9-03-adversarial-audit-20260915.md
    r9-03-integration-proposal-20260915.md
    r9-03-working-packet-20260915.md
    r9-03-sector-partition-20260915.md
    r9-03-boundary-delivery-20260915.md
    r9-03-checker-results-20260915.md

The author's checker was inspected as code, not accepted as an independent oracle. The distinct R10 checker was written from definitions after the proof predictions were committed.

## 6. Controller action and integration boundary

Integrate 001--005 and the checker as one review/repair packet; do not merge an older angular theorem while citing only the repaired radial interface. The proposed result is the quantified boundary-to-actual-radial-contact theorem of 002 section 1. Its finite-choice construction and EW bound are part of the result, not new hypotheses.

A separate referee should check especially 002 sections 2, 5--8 and 10--11: complete rational source extraction; the finite downward fan after slides; the root correspondence across DIFFERENT power maps; exact full source/inverse/deck transport; and the final maximum-radial contact datum. The standalone regression is supplemental, not the proof. Repository-wide gate and Lean checking have not been run here.

The boundary mission now has a written replacement proof with no identified internal gap. The still-open downstream problem is exclusion or the required adapted-collapse exit for actual complete marked positive contacts. That is not another unentered boundary sector and is not claimed solved by this packet.
