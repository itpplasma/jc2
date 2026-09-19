# Semigroup-gap continuation: actual source to a rigid target pencil

20 September 2026. **All new mathematical results below are AUTHOR-PROOF
CANDIDATES pending fresh independent review. Unrestricted JC2 remains OPEN.**
This is a packet index and resumable proof handoff, not a replacement for
the repository's sole live dashboard PLAN.md or its canonical proof graph.

The work begins with the actual all-branch weighted-period theorem in
`../frontier-essential-jets-20260920/07-all-branch-weighted-periods-and-blind-endpoint.md`.
It does not assume that a chosen endpoint alone carries a nonzero period.
All relevant original-source branches and lower signed-weight terms are
retained. No formal root is asserted to be a polynomial source coordinate.

## 1. Five substantive checkpoints on main

| File | Commit | Author-level result and exact scope |
| --- | --- | --- |
| 01-target-multipliers-and-first-gap-cubic.md | df37ca05664dda55f967720dfb1c9b4db9bf2c9f | Extends the primitive identity to arbitrary POLYNOMIAL target multipliers. For a primitive nonmonomial 2:3 highest face at b-a=D, derives an actual cubic target relation T=q^2-g(P) of weight zero and its branch-value constraints. |
| 02-source-line-and-two-critical-values.md | bdb37e813693164b0215cd6a7d5c412af7575a32 | The actual source line y=0 must parametrize a nodal, not smooth/cuspidal, cubic through an affine-linear normalization parameter. Forces b>=2a and a marked two-critical-value screen. |
| 03-maximal-gap-and-two-nodal-fibres.md | e85faa59e2bbceb24bc583345c80201bf15a51f7 | For primitive nonmonomial coprime r:s faces at b-a=(rs-r-s)D, finite target cancellations produce a weight-zero pencil W(P,Q). It must have exactly two rational singular fibres, each with (r-1)(s-1)/2 ordinary nodes. Also b>=(r-1)(s-1)a. |
| 04-two-value-monodromy-and-ade-restriction.md | 1960268e2d603a0baf9feb46b5442bb6330ceb50 | Adapts the actual target pencil to a two-value morsification; Seifert/monodromy linear algebra forces 1/r+1/s>1/2. Only (2,2k+1), (3,4), (3,5), up to interchange, survive in this primitive maximal-gap class. Classical singularity-theory content and source imports are identified explicitly. |
| 05-chebyshev-rigidity-of-the-surviving-a-series.md | c6bee680ea37ca575efa6067c715f0f19cace268 | In the r=2, s odd class, the entire target pencil is V^2-T_s(U) after legal target changes. The normalization of the actual source-line image is explicit. This is not a polynomial extension of that line map to a Keller pair. |

Notes03--05 give the strongest general chain. Note01's arbitrary-multiplier
identity and primitive-centralizer lemma remain inputs, but note03 supplies
a finite polynomial construction in place of note01's formal square-root
bookkeeping for the general maximal gap. Note05 only needs note03 with r=2;
it does not need note04's monodromy restriction to be applied to that sector.

## 2. The combined statement, with all quantifiers visible

For a hypothetical polynomial Keller pair P,Q in C[x,y], fix coprime
positive a,b with b>a, and suppose

    wt(x)=a, wt(y)=-b,
    P_top=H^r, Q_top=beta H^s,
    wt(H)=D>0, beta!=0, gcd(r,s)=1, r,s>1,
    H nonmonomial and not a proper polynomial power,
    b-a=(rs-r-s)D.

The candidate proofs imply

    (r,s) in {(2,2k+1):k>=1} union {(3,4),(3,5)}

up to interchange, and

    b>=(r-1)(s-1)a.

For example (3,7) and (4,5) are excluded at this scope, independently of
lower source support or mate degree. This is NOT a claim about every
hypothetical Keller pair with degree ratio 3:7 or 4:5 in an arbitrary
coordinate system. The signed-face, primitive-H and maximal-gap conditions
are indispensable.

If H=x^alpha y^beta0 f(t), t=x^b y^a, f(0)!=0, the single marked
polynomial

    B(t)=integral_0^t u^(ell-1) f(u)^(rs-r-s) du,
    ell=((rs-r-s)beta0+1)/a,

has at most the two values 0,lambda (lambda!=0) at all roots of f, with
at least one nonzero value. The exact necessary screen is

    degree_V rad( V Res_t(f(t), B(t)-V) )=2.

The factor V records the ACTUAL source-line value. It must not be omitted
or replaced by a freely chosen boundary label. Passing the screen is not
a Keller construction.

## 3. Concurrent source work that must be preserved

`cancelled-multiplier-residue-quotient-and-cubic-spectrum.md` and
`maximal-gap-target-algebra-normal-form.md` were supplied concurrently and
are not claimed as this packet author's discoveries or independent reviews.
In particular the latter proves, at its conditional monic-pencil inputs,
that every target polynomial has a unique expansion

    sum_(0<=j<r,i>=0) a_ij(T) P^i Q^j,

and that the EXACT target weight spectrum is D*<r,s>. Thus after the
weight-zero pencil exists, there is no polynomial target multiplier of
any semigroup-gap weight. The proof packet does not instruct anyone to
keep increasing a degree cap in this mathematically excluded search.

The independent nonmonic valuation-algebra and missing-boundary/Euler
programmes are not silently specialized to these signed faces. They
retain their original hypotheses and review classes.

## 4. What has not been closed

The primitive maximal-gap class still requires a GLOBAL polynomial
source-extension obstruction for the A-series, E6 and E8 target pencils.
Explicit target pencils demonstrate why their existence is not a
contradiction. In particular V^2-T_(2k+1)(U) and the E6 polynomial in
note04 have the required target nodal fibres, without supplying a Keller
map from the original source.

Proper-power highest H, nonmaximal numerical-semigroup gaps, nonintegral
(b-a)/D, and all other positive-essential source charts are not covered
by the combined theorem. No argument here derives a qualifying signed
face for every minimal counterexample. Keller trace regularity and the
universal same-source filling/transport contradiction remain open.

The next mathematical question in THIS reduced lane is the simultaneous
realization of the explicit target pencil, the original signed faces,
the source-line normalization, the full retained/missing record and the
constant Jacobian. A first normal jet or a coherent formal extension is
not that realization; the standing arbitrary-depth controls still apply.

## 5. Review order and evidence boundaries

A fresh reviewer should first check the all-branch polynomial primitive
and primitive centralizer, then the finite cancellation and all-fibre
nonproper-component construction of note03. The irreducibility, infinity
pole orders, affine delta count and COMPLETE critical-point budget are
load-bearing. Next check the source-line immersion and marked-value
screen. Note04 separately needs the Milnor-tube adapter, grouped
vanishing-cycle basis, Seifert product input and cotangent threshold.
Finally audit note05's legal target changes and exact source-line formula.

The author is not an independent referee. No new mathematical result is
promoted in the canonical proof graph by this README. No historical
novelty for the singularity classification or Chebyshev characterization
is asserted; the proposed research step is their same-source adapter.

`check_maximal_gap_pencil_algebra.py` was executed locally and passed 302
finite exact checks under Python3.13.5/SymPy1.14.0. Its published Git blob
was checked against the actually executed bytes. See
`replay-maximal-gap-algebra.md` for the command, hashes and exact scope.
This is supplemental algebra only: it is not independent mathematical
review, branch-coverage verification, a Milnor/Seifert audit, a full
repository gate, or a Lean proof. The earlier author notes' statements
that no replay had then been performed remain historical checkpoint
statements; this later replay does not alter their evidence class.

All commits were added to current main while preserving intervening work.
No reset, force push, or terminal-proof promotion was performed.
