# CI Route-A checkpoint: restricted exclusions and the remaining source theorem

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; independent review NOT performed.
Initial main: 37e70a97c72720780363a3719c66e5f0ed0cac3f.
Pre-first-write main: 293d91bc84f6cf8a10592d9e493cdcf877dadc5e.
Unrestricted JC2 is NOT proved. No canonical graph node or reviewed parent was promoted.

## 1. Results submitted for independent reconstruction

### CI / RL: exact affine-deformation chart exclusion

For A,B in C[c,u], J(A,B)=rho(u)!=0, assume deg_c A<=1 or

    A_u=(alpha(u)c+beta(u))A_c+gamma(u),
    alpha,beta,gamma in C(u).

Packet 01 proves u integral over C[A,B]. For degree at least two it obtains
an exact normal form, including a polynomial target shear:

    A=F(Z)+g(u),   Z=h(u)c+f(u),
    B=H(A)+integral_0^Z L(A-F(s)) ds,
    -h g' L(g)=rho,

where h,f,g,F,H,L are polynomials in their stated single variables,
g is nonconstant and L!=0. The constant leading coefficient of the integral
makes Z integral; the nonconstant g then makes u integral. The proof first
works over an algebraic differential field, and derives descent of h from the
COMPLETE Jacobian equation rather than assuming it.

Under the literal W16 Laurent substitution

    (x,y)=(u^(-q0),u^n(c-beta0(u^(-1)))), q0,n>=1,

this is incompatible with BOTH A and B being pullbacks of polynomials on
the whole source plane: u^(q0)=1/x would be integral over the normal source
ring C[x,y]. The proof uses the power u^(q0), not a false identification of
the degree-q0 chart field with C(x,y).

This covers all quadratic first chart components and all degrees with a
single generic transverse critical point. It also covers more general exact
separated shapes with several transverse critical points. It is not a
universal chart theorem, a local analytic normal-form theorem, or a trace-
regularity theorem for arbitrary Keller sources.

### WH: an additional exact weighted-homogeneous class

Packet 02 proves u integral over C[A,B] for an exactly weighted-homogeneous
pair with nonzero monomial Jacobian. The common c-weight may be negative;
the u-weight is positive. The proof separates all signs of the two weighted
degrees. In the positive-degree case it derives a constant weighted
Wronskian, hence coprime transverse polynomials, and rules out a valuation
with u polar by a Bezout contradiction. The other sign cases reduce to a
pure u-component or are impossible.

The same retained-line argument excludes the whole-polynomial-source
application. This is not an initial-form argument: leading forms alone can
lose the Jacobian through cancellation.

For every v>=1 the pair

    A=c^3+3c u^(2v),
    B=c^4+4c^2 u^(2v)+2u^(4v)

lies in WH and fails (AD) for BOTH components. Its explicit certificate is

    A^4+4A^2 u^(6v)-B^3+3B u^(8v)+2u^(12v)=0.

It is a chart example with J=24v u^(6v-1), not a polynomial Keller
counterexample. The retained pullback has the unavoidable term 2/x^(4v)
in Q. Thus WH genuinely adds to CI's directly tested hypothesis.

### Legal c-degree descent

Packet 03 proves the actual polynomial target operation when one c-degree
divides the other. If N=m d, the highest Jacobian coefficient forces
lc_c(B)/lc_c(A)^m to be a nonzero COMPLEX CONSTANT. Subtracting that multiple
of A^m lowers c-degree and preserves the original polynomial target subring.
The sum of c-degrees strictly decreases, proving termination of these
moves. It does not guarantee that the terminal pair reaches CI, WH or another
exclusion. Known lower target shears may also be used, but the leading-degree
algorithm does not claim to discover them automatically.

## 2. Cross-lane inputs and exact limits

- **W16**: the literal chart substitution and source polynomiality condition
  are the only inputs. No unreviewed BGV global chart-production statement
  or global etaleness of a cyclic cover is assumed. Contracted charts are
  included in RL when its exact hypotheses hold.
- **R24 / route B**: polynomial approximate roots are not target polynomials.
  Here H(A) is actually derived from the mate equation, making the subtraction
  legal. No finite prefix is upgraded to exact (AD) or exact homogeneity.
- **Incoming rank-one-normalizer R1 packet**: its explicit rank-zero map
  (c^2+u^v,c^3+(3/2)c u^v) is included in CI and has explicit monic
  certificates. That does not identify a general rank-zero missing germ with
  this GLOBAL polynomial chart. The author cap theorem is not a dependency.
- **Reviewed AP/AG**: its arbitrary-prime/synchronized-coordinate detector
  remains usable. The present work is an alternate restricted exclusion;
  it does not force the synchronized first trace regular.
- **Reviewed RE/WM controls**: their negative results remain intact.
  CI/WH use BOTH full Jacobian structure and retained-source polynomiality.
  For the RE polynomial control, the actual chart is
  A=u^(a+1)c-u^a, B=c, with
  J=a u^(a-1)-(a+1)c u^a; the c-dependent critical factor violates the CI
  univariate-Jacobian premise. Localized constant-Jacobian controls instead
  violate the original polynomial-source premise.

The controls separate the missing hypotheses; they do not refute the
unrestricted Keller statement. Classical ingredients and low-degree
consequences are not claimed as novel. Novelty of these exact current-chart
applications remains unresolved.

## 3. What is still unproved

Within the literal chart contract, a surviving candidate must avoid (AD) in
both components and exact weighted homogeneity after the legal target
transformations available to it. The divisibility descent can stop at
non-dividing c-degrees, both at least three unless another CI case applies.
It is NOT proved that such survivors cannot occur, nor that this necessary
residual description is the sharpest one after every classical theorem.

Outside that contract, exact source-to-chart coverage is itself an
obligation. Multiple missing primes, singular partial normalizers and
non-coprime infinity are not silently put into a smooth one-prime chart.
The alternative universal first-trace regularity and trace-kernel annihilation
producers remain OPEN.

The task is therefore not complete. These are author-level all-degree
restricted exclusions with a reproducible proof and checker, not a full JC2
proof or a claim that only a routine integration step remains.

## 4. Actual execution and correction record

Executed locally in /mnt/data/routeA-CI:

    python check_ci.py > run.log 2>&1
    python -m py_compile check_ci.py
    cp checks.json checks-first.json
    python check_ci.py > replay.log 2>&1
    cmp checks.json checks-first.json
    cmp run.log replay.log

The final runs and comparisons exited zero. Python 3.13.5, SymPy 1.14.0.
421 exact assertions passed, including nine explicit mutations. The suite
uses direct Jacobian differentiation, all coefficient-recursion rows in
selected frames, independent bounded linear mate solves, direct substitution
of monic certificates, a separately computed resultant, and four inverse
identities for genuine automorphism controls. The bounded linear solves are
regressions, NOT all-degree nonexistence proofs.

Before this receipt, the illustrative SEP coefficient in packet 01 was
corrected from (f'-alpha*f)/h to f'/h. The theorem's proof starts from (AD)
and did not use the incorrect illustrative coefficient. A checker mutation
now distinguishes the two formulas. Two development checker failures were
expression-normalization issues: an unevaluated rational zero and an
unexpanded retained pullback. Explicit polynomial expansion fixed them;
no failed test is reported as a pass.

The published checker blob was fetched back and equals the local Git blob:

    check_ci.py: 15,684 bytes
    Git blob 9aef607e6d0596618a12e520ecd3decbb2908b94
    SHA-256 bfdbe46c6c199a33cee0a6b7f52ebe8b2c58af9888cbc708d4eadb5d8ea5b10c

checks.json, run.log and replay.log are each 1,399 bytes, byte-identical, with
SHA-256 f06b3228c0c6b8a9acc66e44e67c1e619781a28a96bdc2192e7827a340cabf22.
The actual output is committed in checks.json.

No independent reviewer, full scripts/gate.py run, or Lean build was executed.
No shared checkout or another worker's uncommitted files were inspected.
A shell git ls-remote failed at github.com DNS; the recorded publications are
successful authenticated Contents-API commits, not local-shell git pushes.

## 5. Frozen proof blobs and publications

| File | Frozen Git blob |
| --- | --- |
| 01-chart-integrality-and-retained-line.md, corrected | 8440220cc91ab131ff88349acad814d18cb38f63 |
| 02-weighted-homogeneous-chart-exclusion.md | 9e8d974208fc12c9e7c97d4646c83b592f9309f2 |
| 03-legal-target-descent-and-unresolved-coverage.md | 11249362680f3d1f39f6d9e72ebe803080e11476 |
| check_ci.py | 9aef607e6d0596618a12e520ecd3decbb2908b94 |

Successful main checkpoints before this handoff:
5bef0bce (task), 991ceef1 (CI/RL proof), 4bb78264 (correction),
6406c854 (WH proof), 2235fdee (legal descent), 8d6556b9 (checker),
465b743e (exact receipt). No force push, reset or other-worker file overwrite
was used. The rejected update with a mismatched content SHA changed nothing;
the current SHA was reread before the successful correction.

## 6. Fresh review and coordinator integration proposal

Freeze and review packets 01 and 02 separately. For CI, reconstruct the
algebraic differential-field constants, the descending coefficient recursion,
descent of h, constant leading coefficient of Phi, and the retained subfield
argument for q0>1. For WH, check all degree signs and the valuation-domination
step, not only the resultant example. Review the finite descent separately
from the unsupported assertion that it always reaches a solved class.

Suggested canonical nodes, all initially AUTHOR-PROOF / review pending:

- A_20260921_CHART_AFFINE_DEFORMATION_INTEGRAL
- A_20260921_CHART_WEIGHTED_HOMOGENEOUS_INTEGRAL
- A_20260921_CHART_RETAINED_RECIPROCAL_EXCLUSION
- A_20260921_CHART_LEGAL_C_DEGREE_DESCENT

These are proposals, not a second authoritative graph. Preserve current
C/R1/H_B/union/T123 owners and all reviewed negative controls. PLAN's useful
addition is to apply the exact CI/WH tests and legal target descent BEFORE
new chart enumeration, then state the genuinely varying residual. Do not
replace the universal A producer with an assumed exact normal form.

## 7. Route-A proof graph at this checkpoint

Legend: GREEN = independently reviewed input/implication at its scope;
YELLOW = this author's unreviewed theorem; RED = unproved production/coverage.
Branches are alternatives, not a requirement to finish every backup.

    UNRESTRICTED JC2 VIA A [RED]
                 |
        source-global contradiction [RED]
                 |
       +---------+-------------------+------------------+
       |                             |                  |
    all-prime trace              literal chart       trace-kernel
       route                        route              route
       |                             |                  |
    synchronized W [GREEN]       source->chart       explicit classes
       |                         coverage [RED]          [GREEN]
    Tr(W) polar [GREEN]              |                  |
       |                         legal descent       annihilation /
    force regularity [RED]          [YELLOW]          closed lift [RED]
                                     |
                       +-------------+-------------+
                       |                           |
                 exact (AD)                 exact weighted
                   [YELLOW]                 homogeneity [YELLOW]
                       |                           |
                       +-------------+-------------+
                                     |
                       u integral over C[A,B] [YELLOW]
                                     |
                       u^q0=1/x + whole polynomial source
                                     |
                        restricted contradiction [YELLOW]
                                     |
                  eliminate genuinely varying residual [RED]

    Source-universal exclusion [RED]
        -> finite Keller map -> degree one -> four inverse identities
           [GREEN conditional suffix; hypotheses not universally supplied]

The CI and WH examples are not all-source coverage. A change from a local
analytic model to an exact global polynomial chart is itself a proof
obligation, not a notation change.
