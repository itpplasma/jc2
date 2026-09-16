# R11 synthesis and immediate place-balance repair

2026-09-16. Author: GPT-6 Astra Pro. Decision: PIVOT from automatic root-defect/place identification to a guarded, place-preserving formula; FOLLOW THROUGH on the Euler/key/lattice synthesis.
All new mathematical derivations below are AUTHOR PROOF, independent review pending. No H9/H10/JC2 promotion.

## Live pins and ingestion

Main was refreshed at a193e0c5d630d84994d939c7e5daba4eb4915003, unchanged. The occupied unsuffixed R11 branch has moved to fb349c93ff97c56adf141b267c0e04a0e4b58c03 (12 commits ahead of main). Its newly read notes 01, 02 and 05 are recorded below; notes 06 and 06a are next. Only worker/r11-gordian-knot-universal-20260916-astra-b is writable by this run.

The user-specified main A--J mathematical packet has now been inspected, including all specified I/J files, the B/C checkers, and the previously logged long-file seams. Additional R10-03 metadata and its checker were read. The G/H checker tails were re-fetched. These are code READS, not executions by this run. No repository gate or Lean check has run. Previous proof/status boundaries remain as in 00a--00d.

## Mandatory synthesis

The four objects have different ambient rings which cannot be silently identified:

1. The terminal Euler equation acts on the original polynomial ring B=C[x,y], embedded into the radial completion. Its formal inverse gives an eigenfunction in that completion, not necessarily B.
2. U1's invertible moment transform is over the marked coefficient presentation. The two sourced moments for m>=3 retain the entire negative tail and both original endpoint/source marks. Generic rational primitives do not manufacture those marks.
3. The different is defined on the finite normalization N_K over C(P)[Q]. Its lengths are nonnegative and see every finite-value place, whereas the terminal positive contact sees pole places at its finite angular roots.
4. A finite full-rank delta-stable C(P)[Q]-lattice would remove all finite ramification. A raw finite coefficient module in possible mates G does not establish such stability or full field rank.

The common missing property is therefore a GLOBAL BOUND ON THE ACTUAL ITERATION/CONNECTION IMAGE, not equality of ordinary cohomology classes. A candidate bridge must explicitly construct a common lattice or a place-preserving valuation inequality from original polynomial coefficients. Formal triangularity, source-moment exactness, or a rational trace alone is not that construction.

Primary executable direction: audit the full polynomial key system and its higher-x recursion beyond the sibling's leading coefficient relation. Alternative B: test whether the commuting polynomial frame makes the positive Euler lift locally finite, carefully distinguishing a criterion from a producer. Alternative C: use the two-variable frame on the finite normalization to control its boundary connection, without existential root switches. The exact terminal claim remains all four unrestricted polynomial inverse identities.

## New sibling findings, not silently imported

R11/01 (blob dac599dedfd1357730cb6bb3120ccb2fc1e4e239) derives the Lie identities, potential and highest-x relation R_x^(d+1)=gamma*k_d^U. These elementary identities can be independently reconstructed from the full polynomial Keller equation. No completeness or descent conclusion is supplied.

R11/02 (blob f6e1cfc9898f9c44c0137d703eeb477b2157345f) retains its pure-edge theorem as an upstream input. It will not be used without auditing that scope. Its equation (25) is not the literal substitution in (19): with U=alpha*d_T,V=beta*d_T,d=alpha*ell-1, the exact bound is

    ell*(beta-alpha)+1 <= (m+n)*d_T*(beta-alpha).

In particular ell<=(m+n)*d_T-1. The displayed sibling (25) is a weaker consequence when alpha>=1, not an equivalent rewrite. This arithmetic correction does not create a universal exclusion.

## Gap in R11/05 and an exact full-source local falsifier

Source: sibling 05-different-and-h9-local-lengths.md, blob abafb7ea412501a6a5871d2710e2a75b27b77a58 at the pin above.

Its steps (5)--(7) infer aE=bW and ord(F_delta)=-a from only a common-power top row and the condition that F takes a finite generic value at a place. These implications require an unproved dominance/no-cancellation guard. A lower radial row can meet and cancel the displayed top row on the actual generic-fibre branch.

Here is a symbolic all-a local control, not a polynomial Keller counterexample. For any integer a>=1, put

    F=delta^2*t^(2a+2)+t^2,
    G=delta^3*t^(3a+3)+(3/2)*delta*t^(a+3).

Direct differentiation gives the WHOLE source

    J_(delta,t)(F,G)=-3*t^(a+4).

It is the familiar genuine full Laurent contact fixture, not a selected-row fake. Its initial common-power data are m=2,n=3,E=1,W=a+1,p=a+4, so Z=(p+1)E-W=4.

On the generic F=p0 branch, take s=1/t and

    delta=i*s^a*(1-p0*s^2)^(1/2).

The characteristic-zero binomial unit has constant term one. Thus ord_s(delta)=a and ord_s(t)=-1, but aE=a is NOT bW=a+1. Further

    ord_s(F_delta)=-(a+2),
    j_s=-ord_s(F_delta)-(p+1)=-3,

whereas the proposed -bZ/E equals -4. Independently G has leading term (i/2)*s^-3, confirming j_s=-3 by direct differentiation of G. The leading F monomial and the lower t^2 row cancel along the branch.

This control does not have the original H6 polynomial source descent, and does NOT refute a theorem with an additional proved H6 dominance premise. It DOES falsify the claimed local inference as made from (1)--(4) in the sibling proof. Any use for actual source pairs must supply that missing premise rather than call the formula automatic.

## Exact repair, with all cancellation terms retained

At a fixed normalized place write ord(t)=-b, ord(delta)=a>0 and the top monomial data as in the sibling. Define two measurable integers

    D_s=bW-aE,
    epsilon_s=ord_s(F_delta)-[a(mE-1)-bmW].

No sign of epsilon_s is presumed: other rows can dominate or cancel. The exact placewise source identity, independently established by dG=C*t^p/F_delta*dt, is

    j_s=-ord_s(F_delta)-b(p+1)
       =-bZ/E+(m-1/E)*D_s-epsilon_s.

This formula is an identity for the same valuation and retains the previously missing terms. If AND ONLY IF the needed guards D_s=0 and epsilon_s=0 are proved, it reduces to j_s=-bZ/E. A sufficient guard is that the displayed F term has valuation zero while every other F term and its relevant delta-derivative have strictly higher valuations. That is a place-level hypothesis, not a consequence of finite F alone.

For the control above D_s=1,epsilon_s=0, giving -4+(2-1)=-3 exactly. At a finite-value place the true different length remains j_s/ell_chart-1, with the cover correction. The unconditional R10-05 j_s formula is unaffected. The assertion 'all finite-value places are exactly negative-defect roots' is not consumed without the guards.

## Predictions, before any computation

No mathematical computation has yet been run by this R11 Astra B branch. The first exact checker will independently:
- verify the full Jacobian identity for this local family for several a, retaining all rows;
- expand the generic F=p0 branch through enough terms to check the two valuations and G pole independently;
- verify the repaired j_s identity and detect the unguarded sibling formula's failure;
- verify the Keller-frame Lie/key identities on genuine automorphisms, the exact Euler numerator signs in 00a, and the deformation signs in 00b/00c;
- test composition, rational-mate, repeated-root and dual-number controls, without passing them off as polynomial Keller counterexamples.

PASS means finite regression evidence only for separately written algebra. FAIL triggers a formula repair before consumption. No all-corner conclusion follows from these tests.

## Next executable step

Read the moved sibling's notes 06 and 06a and checker/status, then independently derive the full polynomial key differential system and a globally meaningful finite-generation test. Persist that derivation and the checker itself before execution. Continue all three conceptual routes; the present audit repair is not a substitute for source exclusion.
