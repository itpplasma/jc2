# Independent reviews of the chris-wave author proofs — 13 September 2026

Controller integration record, subordinate to `PLAN.md`; not a dashboard.
Both candidates were produced by bounded Codex one-shots (gpt-6-astra, max
reasoning) from packets recorded in `chris-wave-handoff-20260913.md`, frozen
by SHA256, and reviewed by a different model lane with a freshly written
SymPy oracle. Full review texts and oracles are kept in the session scratch
directory; the verdicts, hashes and required repairs are recorded here.

## local-boundary-cusp-lemma.md

    candidate 54a44d98b4ba7c518daccebbf14db5fb96bdbaebad496026047579c8a8bd0bb6
    checker   3a47ae642b4286484dceef3901ee35c8720433d104bec7144a23b02389a32f3f
    reviewer  gpt-6-astra, max reasoning; 541 independent checks, 0 failures

Verdict: PASS for the finite-order cusp theorem and its degree-bounded
global consequences; FAIL only for the opening determinant-only wording,
which omitted the contracted-boundary alternative (f' and g' both
identically zero). Repair applied in the note: the standing hypothesis that
the boundary germ is nonconstant (finite h), automatic for monic f,g of
degrees p,q>=2. The reviewer also records that the strict bound
deg L<=deg d-1 needs the positive-row bound from depression of the full
r-polynomial, that the gcd divisibility holds with full multiplicities
(control: d=r^2, U=1, V=r, L=1+r, kappa=1 fails divisibility by r^2 with
remainder -2r), that the Puiseux pair concerns the branch from one source
point, and that local degree h+2 supplies no global properness.

Reviewer's summary table, verbatim:

| Candidate claim | Verdict | Exact domain and finding |
| --- | --- | --- |
| (1), first-row jet identity | PASS | For finite common derivative order \(h\), \(W+\kappa=2t^h(Cv-uD)\), including the full order-\(h\) condition. |
| (2), evaluated second Jacobian row | PASS | Correct signs; no second-row value is assumed nonzero or zero. |
| (3), evaluated third Jacobian row | PASS | Correct signs; fourth rows disappear upon evaluation at the common derivative zero. |
| (4), consecutive boundary orders | PASS | For finite \(h\), suitable independent linear coordinates have orders \(h+1,h+2\). |
| (5), derivative in local source coordinates | PASS | The coordinate Jacobian and the factor relating \(w\) to \(u-\phi(t)\) are units. |
| (6), integral description and local degree | PASS | For finite \(h\), this gives a finite germ of degree \(h+2\); global finiteness is unnecessary. |
| (7), polynomial multiplier | PASS | With the nonzero monic gcd \(d\) and coprime reduced derivatives, Bezout gives a polynomial \(L\). |
| (8), polynomial row-1 identity | PASS | The sign, factor 2, full multiplicities, and gcd consequences are correct. |
| (9), multiplier degree bound | PASS | Requires \(D_0\ge1\) and the displayed bound \(\deg F_1\le p-2\). For \(D_0=0\), the conclusion is \(L=0\). Monicity alone is insufficient. |
| (10), sharp polynomial family | PASS | For centered monic \(d\), \(D_0\ge1\), \(p=D_0+1\), \(q=D_0+2\), and \(\lambda\ne0\), the full determinant and stated degree bounds hold. |

The unnumbered finite-order restrictions, Puiseux pair, tangent intersection, higher-row jets, cusp-order count, and noncomposition obstruction also **PASS** under their stated nonconstant-boundary and degree assumptions. The assertion that the determinant alone makes every common derivative zero a finite-degree cusp **FAILS** unless finite \(h\), or equivalently a nonconstant boundary germ, is made explicit.

**First invalid bridge and repair.** The unrestricted passage from “\(f'(a)=g'(a)=0\)” to a factorization

\[
f'=t^h u,\qquad g'=t^h v,\qquad h<\infty,\qquad
\min(\operatorname{ord}u,\operatorname{ord}v)=0
\]

is not automatic. Take

\[
F=w,\qquad G=7rw.
\]

Then \(J_{r,w}(F,G)=-7w\), while \(f=g=0\). Every boundary point is a common derivative zero, both derivative orders are infinite, and the local fiber ideal is

\[
(w,7rw)=(w).
\]

The local algebra is infinite dimensional. There is no image curve branch, Puiseux pair, or finite local degree. Also, \(\gcd(0,0)=0\) cannot be normalized to a monic divisor.

A complete replacement under the original determinant hyp

## squarefree-cubic-leading-data-d4.md

    candidate b7b289244c59d79d515b49b8736e0994b1c4cc6337ad2bc094d74a58886aff7b
    reviewer  gpt-5.6-sol, medium reasoning; fresh oracle deriving every row
              from the multiplicities

Verdict, verbatim:

## Overall verdict

**VERDICT: PASS.** At the expressly bounded scope of squarefree cubic leading
data with \(d=4\) and the reviewed necessary conditions, the classification is
exhaustive and exact: three minimal-\(h=2\) strata and ten minimal-\(h=4\)
strata survive. All normal forms and discriminants are correct. The valid
conditional suffix is only that these 13 strata remain candidates for the
unresolved cusp/global compatibility problem; no unrestricted JC2 conclusion
follows.

## descent-versus-boundary-cusp.md

    candidate d476f3f6bb3e0b057995f1441931fbee46fccbc36ad506b2ff8d6593cae6a542
    reviewer  gpt-5.6-sol, medium reasoning; fresh oracle, all checks pass;
              supplied checker 307 checks, 0 failures

Verdict: REPAIR, then PASS. Claims (1)-(6) (diagonal descent equations,
second-row solution, thin-family critical point, (4,6) boundary-family
exclusion, the W_N control, the local ring equality) pass at their literal
triple-root-chart scope. Claim (7), the statement of the unsupported
implication, was corrected: the diagonal system (D) and its degree budget
belong to the triple-root chart ring and are not transported to the
squarefree leading stratum, which needs its own descent and
coefficient-cover conditions. Repair applied in the note. Reviewer's
section, verbatim:

### 7. T3 and the nonclaims: FAIL AS WRITTEN; exact scope repair available

For the literal triple-root chart, the first unsupported implication is
correctly identified as

    full diagonal descent (D)
      + every Jacobian row
      + the fixed finite r/w-degree and leading budget
      ==> d=gcd(f',g') is constant

or, equivalently at the first-row stage, that there is no nonconstant `d`
compatible with

    d | kappa+L^2(U'V-UV')

and all remaining equations. The second-row parameter `T`, every higher row,
and every zero stratum must remain. The finite-jet controls prove why failure
of the bare term `lambda*w` to descend cannot supply this implication.

The wording becomes invalid at the parenthetical “(and for the squarefree
leading data).” System (D) is the descent system of the triple-root chart
ring

    A=C[r,rw,w(c+rw),w^2(c+rw)].

The candidate itself correctly notes earlier that squarefree cubic leading
data have nonconstant leading coefficients and a different
coefficient-cover/descent problem. Therefore (D), and the literal degree
budget derived from this `A`, cannot simply be transported to that stratum.
This is a scope mismatch, not a discovered contradiction in the triple-root
argument.

**Exact repair:** replace the opening of T3 by

> For arbitrary residual `p,q` in the literal triple-root chart, the first
> unsupported implication is (D) + all Jacobian rows + the prescribed finite
> degree/leading budget `=> d` is constant.

Then add separately, if desired:

> The squarefree leading stratum has an analogous open immersion problem,
> but its correct chart-specific descent and coefficient-cover conditions
> have not been formulated or solved here.

After that edit, all listed nonclaims are accurate: no T2 pair is produced;
no complete Keller lifting is obtained from a finite jet; no general
squarefree, arbitrary-cusp-divisor, fixed-degree-pair, or residual-sector
theorem is proved; and neither the chart controls nor local-ring equality
give an original plane Keller counterexample.

## Nonclaims

Neither review promotes any node beyond its stated scope. The cusp lemma
excludes no cusp; the classification excludes no stratum. The missing input
for every cuspidal stratum remains a GLOBAL argument through the complete
polynomials: descent adds no local condition at the cusp and finite jets
cannot decide it (descent-versus-boundary-cusp.md). JC2 is OPEN.
