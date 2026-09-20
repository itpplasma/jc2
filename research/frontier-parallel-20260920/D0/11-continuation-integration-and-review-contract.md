# D0 continuation integration: five author packets, exact remaining constructor

2026-09-20. All NEW mathematics below is AUTHOR-PROOF or explicitly
conditional pending fresh independent Luna review. No JC2 proof or
polynomial Keller counterexample is claimed. No shared dashboard is edited.

Pre-write live main: 89c3a9d49fa1060d1477cfc09ca2fec0347f4afb.
The final pre-write comparison from cd5f900c897b6cef6f141f30bc6d51fce6ee6e7f
contains only D0/10. Each earlier write was remotely fetched at the commit
returned by the connector. This note supersedes neither historical author
records nor independent reviews.

## 1. Actual author commits in this continuation

All paths below are relative to research/frontier-parallel-20260920/D0/.

| File | Actual commit | Mathematical output |
|---|---|---|
| 06-torsion-divisors-and-no-pole-repair.md | c16e44d862fbf2d54bee601b6f2a908aceb0b5dc | Exact class group; universal quasi-finite pole reflection; no regular birational Darboux chart on R_n. |
| 07-parameter-onset-and-all-degree-monic-obstruction.md | d5a7c2025ce352f6c821dca47cccdfea2b12b47d | Branchwise parameter-onset bound; all-degree monic-r no-rational-mate theorem; all-chart-degree old-B_n extension with finite-root guards. |
| 08-nonmonic-boundary-multiplicity-obstruction.md | 59d34294525e6227eb14ff95422c38a0f28646d1 | Full nonmonic normal forms excluded under explicit finite-boundary multiplicity and nonvanishing hypotheses. |
| 09-high-multiplicity-affine-repair-obstruction.md | 3ef2fdaed607ae64038e1971c0cc4561f825087f | All scalar affine-r coordinates excluded; high-multiplicity rational-time obstruction; every polynomial q-linear repair excluded when the leading coefficient has at most n distinct roots. |
| 10-coupled-affine-frame-obstruction.md | 89c3a9d49fa1060d1477cfc09ca2fec0347f4afb | Joint transverse-affine constructor excluded for six arbitrary polynomial boundary profiles; explicit unit-ideal identity; arbitrary-depth native polynomial non-Keller controls. |

No force push, reset, concurrent-file replacement, or local checkout is
claimed. The operations were new-file contents-API commits on main under
the user's explicit authorization and assigned D0-only scope.

## 2. Prior and concurrent evidence, kept separate

The current main adds an actual scoped Luna pass for D0/01:

    02-two-layer-critical-algebra-luna-review.md

read at 33a38cdbc37166321b371a668c277231a94923b1. Its scope is the old B_n
two-layer critical algebra and native lift, not the new R_n intersection or
any of D0/06--10. The reviewer reports a finite exact replay; this author
did not execute it and does not broaden its PASS.

Concurrent D0 work added

    06-reflection-odd-asymmetric-closure.md
    06-reflection-odd-asymmetric-closure-receipt.json
    check_reflection_odd_asymmetric.py

at the checkpoint ending 960c4d094956e18c360c61300573358e44c906f0. The author
proof was read and its exclusion of the earlier reflection-odd construction
was incorporated. It is not used as a premise of any of our new theorems,
and its receipt is not claimed as this author's execution or independent
review. Filename numbers are historical; the two 06 files are distinct.

The updated AGENTS.md, PLAN.md and relevant research-workflow instructions
were read at 7c9784348d2e6022389932e4713b7ac8166f42dd. No local/free model
was asked to referee or certify anything. Other A0/B0/C0/E additions were
preserved and were not silently imported as proofs.

## 3. Common source and exact certificate boundary

Every R_n statement uses

    R_n=C[u,q,r]/(q^n-u-u^2r), n>=2,
    {u,q}=u^2, {u,r}=nq^(n-1), {q,r}=1+2ur,

with the actual original polynomials

    u=x^n, D=1+x^n y, q=xD,
    r=sum_(j=1)^n binom(n,j)x^(n(j-1))y^j.

A regular pair F,G with bracket kappa would give P=F(phi_n)/n and
Q=G(phi_n), full J(P,Q)=kappa, and the exact collision

    (1,0) != (epsilon,epsilon^(-1)-1),  epsilon^n=1, epsilon!=1.

No such pair was produced. This conditional sufficient decoder is not
arbitrary-counterexample coverage. The equality R_n=C[x,y] intersect
C(q,D^n) belongs to D0/04; D0/06 supplies an independent divisor proof of
its regularity-reflection part and preserves the same actual field.

## 4. Proposed graph additions, WITHOUT promotion or dashboard edits

The following are proposals to record at their AUTHOR-PROOF scope, not
instructions to mark them independently proved.

D0_TORSION_POLE_REFLECTION:
  source: R_n, Cl=Z/n, constant units
  result: any dominant quasi-finite map from a normal affine surface with
    constant units reflects regularity of rational target functions
  consumer: excludes every etale-self-map-chain repair of a genuinely
    polar rational chart, not just a fixed published formula
  boundary: does not exclude intrinsic nonbirational regular bracket pairs

D0_PARAMETER_ONSET_BOUND:
  result: for H_0(u,z)=p u^m, deg_z H_0=N and leading coefficient a(u),
    E_infty>=m-(m-deg a)/N branch by branch
  scope: actual full polynomial generic equation, transcendental p,
    characteristic zero; no finite-jet replacement
  consumer: time-form pole bounds with finite places checked separately

D0_MONIC_R_NO_RATIONAL_MATE:
  result: a*r^M+sum_(j<M,i<n) b_(j,i)(u)q^i r^j has no rational mate
  quantifiers: n>=2, M>=1, a!=0 constant, all coefficient polynomials,
    arbitrary mate degree
  native: normalized trace excludes arbitrary native rational mates
  boundary: does not make a variable leading coefficient monic

D0_NONMONIC_MULTIPLICITY_NO_RATIONAL_MATE:
  source: full reduced normal form with top coefficient A(u,q)
  guards: highest-q coefficient a(0)!=0, A(0,0)!=0,
    root multiplicities of a<=nM+deg_q A,
    root multiplicities of A(0,q)<=2M
  result: at most simple poles on the complete generic curve, hence no
    rational mate and no arbitrary native rational mate
  boundary: zero-at-u=0 and excessive-multiplicity strata remain

D0_HIGH_MULTIPLICITY_AFFINE_EXCLUSIONS:
  result_1: every scalar affine-r coordinate A(u)r+C(u) has no polynomial
    mate, with explicit critical points or the exact rational-time defect
  result_2: A*r+(A-A(0))/u+B(u)q is excluded for arbitrary B and arbitrary
    root multiplicities when A(0)!=0 and A has at most n distinct roots
  boundary: more than n roots with genuinely coupled corrections remain

D0_COUPLED_TRANSVERSE_AFFINE_EXCLUSION:
  source: F=f(r)+u a(r)+q b(r), G=g(r)+u c(r)+q d(r)
  result: all six polynomial profiles excluded, no degree bound in r
  certificate: n=2 forces H^2=12r modulo r^2; explicit identity (12)
  boundary: JOINT ansatz only; unrestricted mates outside it not excluded

The old B_n POISSON_BRACKET_ONE parent is additionally narrowed by D0/07's
all-chart-degree monic/simple-finite-root theorem. Its finite-root guard
must remain; the known rational repeated-root controls still apply.

## 5. What red parent is actually narrowed

The sufficient R_n constructor, provisionally called
D0_PSEUDOPLANE_BRACKET_ONE, is still OPEN, but loses the complete mechanisms
and quantified families above. POISSON_COUNTEREXAMPLE remains OPEN.

No universal A0, B0, C0, E-GENERIC or E-SPECIAL parent is removed. A transfer
from an arbitrary source to one of the displayed finite-place/normal-form
hypotheses has not been proved. In particular, a parameter-onset estimate
at infinity is not a proof that a missing finite place is harmless.

The strongest reusable transfer to other lanes is the canonical-time
criterion: if an ACTUAL same-source generic curve has no time-form poles
of order >=2 anywhere on its smooth projective completion, it has no
rational primitive. D0/07--08 supply explicit producers of that premise
at their stated source scopes. Other lanes must supply their own faithful
finite-place adapter; monic-key existence is not provided by this criterion.

## 6. Exact remaining construction problem

Construct regular F,G in the full R_n with {F,G}=1. A successful pair must
be genuinely NONBIRATIONAL over R_n: [Frac(R_n):C(F,G)]>1 by D0/06, so the
native degree is n times that larger degree. Reparametrizing a rational
Darboux chart and precomposing etale maps cannot evade its pole obstruction.

A surviving normal-form coordinate must escape every applicable no-mate
family in D0/07--09. Both coordinates cannot have the transverse-affine
shape of D0/10. Nonlinear transverse terms and exceptional leading roots
must be handled globally, retaining all finite places, not only infinity.

For the A*r+(A-A(0))/u+Bq continuation with more than n leading roots,
D0/09 equation (19) is an exact necessary moment system on the ACTUAL
critical eliminant's multiplicities. Roots-of-unity data show why the n-row
Vandermonde argument alone stops there. No integer moment solution has
been promoted to a polynomial pair or even to a critical-free F.

The polynomial controls in D0/10 satisfy

    {q,G_N}=1+(-1)^(N-1)(N+1)(ur)^N

at every finite depth and retain the native collision, but their full
Jacobian is nonconstant. Their rational limit has a genuine polar divisor.
This explicitly prevents a future run from mistaking arbitrary jet depth
or a correct Jacobian value at collision points for a completed candidate.

## 7. Finite fresh-Luna review priorities

First, audit the source ring/decoder and D0/06 pole-reflection argument,
especially the torsion class group and the dominance of each target divisor.
This is the shared source adapter, not a review of later no-mate algebra.

Second, reconstruct D0/07's first-parameter-dependent-coefficient proof and
D0/08's finite-place variants, with opposite valuation conventions checked
explicitly. Verify each original-fiber integrality argument and the equality
case of a simple pole. Review complete branch coverage, not just examples.

Third, independently derive D0/09's cyclic time ODE, the no-p=0-pole lemma,
and the incompatible degree congruences. Rebuild the full critical
eliminant and its native lifts before using the Vandermonde restriction.

Fourth, derive D0/10 from the full original bracket. The finite unit-ideal
identity is small, but its source-to-equations map is load-bearing. Retain
n=2 separately and replay arbitrary-depth negative controls.

Each mathematical file has more detailed finite positive/negative controls.
No review is claimed to have occurred for these five new packets. The
coordinator should freeze the exact files and keep review, computation,
source dependency closure and novelty status separate.

## 8. Execution and publication limits

Actually performed: live GitHub ref reads, commit comparisons, relevant
file/review/instruction reads, new-file commits on main, remote write
verification, primary Stacks HTML checks for D0/06, and written algebraic
proofs/certificates. No local checkout or shell git push is claimed.

NOT performed: CAS execution, repository gate, Lean build, independent
Luna review, cross-model review, or a publication-level novelty audit.
No manufactured receipts, timings, root numerics, script passes or review
labels appear in these author packets. A targeted literature search was
inconclusive and is not evidence of historical originality.

All five mathematical files contain their full hypotheses, proof, source
adapter, scope boundaries, controls and first remaining gap. This integration
note proposes changes without rewriting PLAN.md, the canonical graph, the
route ledger, or another lane's files.
