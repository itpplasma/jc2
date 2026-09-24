# Actual boundary graph forbids the paired marked-incidence profile

24 September 2026. **AUTHOR-PROOF; fresh independent review requested.**
This is a source-level no-go for the reviewed degree-three \(m=9\) ledger
profile as written. It does not exclude the \(m=9\) carrier or all alternative
incidence ledgers.

## Exact claim and scope

Assume one actual polynomial Keller pair satisfies the reviewed
split-first-free \(m=9\) source chart and its source-boundary completion
hypotheses. In particular, on the same source completion the divisor \(E\)
with chart parameter \(t=0\) is blown up at the two distinct centers
\((t,s)=(0,0),(0,1)\), producing the actual primes \(M_0,M_1\). Let
\(\Gamma_3\) be a distinct actual target component and \(B\) one actual
finite-normalizer prime over \(\Gamma_3\). Write \(C_B\) for its unique strict
transform in the smooth source completion.

Then \(C_B\) cannot meet both \(M_0\) and \(M_1\). Consequently, the
degree-three \(m=9\) profile in the reviewed all-root ledger is not an
actual-source incidence table for one \(B\): its chosen simple-root rows
require \(C_B\cap M_0\ne\varnothing\) and \(C_B\cap M_1\ne\varnothing\).

The claim only rules out that paired incidence on a single \(B\). It permits
the two named-prime incidences to occur on different primes over
\(\Gamma_3\), and it does not rule out other values of the complete
\((\rho,T,\beta,k)\) ledger.

## Original-source boundary graph

The reviewed actual-source interface constructs the smooth completion from
the original source plane by point blowups supported on its line at infinity.
Its full reduced boundary graph starts as a tree and remains a tree: a
blowup at a smooth boundary point adds a leaf, and a blowup at a boundary
crossing subdivides that edge.

In the common chart
\[
t=xy,\qquad x=(1+ts)t^{-2},\qquad y=t^3(1+ts)^{-1},
\]
the divisor \(E=(t=0)\) is one boundary component. The actual \(M_r\) are
created by blowing up the distinct smooth points \(p_r=(t=0,s=r)\) on \(E\),
for \(r=0,1\). Before later blowups, \(M_0\) and \(M_1\) are disjoint and
each meets \(E\) at a different point. Subsequent point blowups cannot make
these disjoint curves intersect. In the boundary tree, the only possible
common neighbor of \(M_0\) and \(M_1\), if one remains, is the strict
transform of \(E\). A blowup can subdivide either of the two \(E\)-edges or
add a branch, but cannot create a new vertex meeting both \(M_0\) and \(M_1\).

The strict transform of \(E\) cannot be \(C_B\). The frozen polynomial
expansions have \(h(s)=s(s-1)\) and
\[
P=t^{-2}h(s)^2+O(t^{-1}),\qquad
Q=\lambda t^{-3}h(s)^3+O(t^{-2}),\qquad \lambda\ne0.
\]
Since \(h\) is nonzero at the generic point of \(E\),
\(\operatorname{ord}_E(P)=-2\) and \(\operatorname{ord}_E(Q)=-3\).
Every prime of the finite normalizer over the affine target has
nonnegative orders for both target coordinates. Thus \(E\) maps to target
infinity, not to \(B\). The unique strict transform \(C_B\) is a different
boundary component and cannot meet both named primes.

## Test against the complete profile rows

The two selected rows of the reviewed curve profile assign, on the same
degree-three map \(q_B\),

| Selected root | \((m_i,k_i)\) | \(e_b\) | \((\rho_b,\beta_b)\) | Full contact |
|---|---:|---:|---:|---:|
| \(Z_0\), on \(M_0\) | \((1,0)\) | \(3\) | \((2,0)\) | \(3=3I_b(C_B,M_0)+T_b,\ I_b=1,\ T_b=0\) |
| \(Z_1\), on \(M_1\) | \((1,0)\) | \(3\) | \((2,0)\) | \(3=3I_b(C_B,M_1)+T_b,\ I_b=1,\ T_b=0\) |

Each row separately satisfies the pointwise source-Jacobian identity:
\[
e_b(m_i-k_i)=3=\rho_b+1-\beta_b.
\]
Each also retains the full pullback contact and residual value \(T_b=0\);
there is no omitted component term at either selected point. The root sets
are disjoint, so the two incidences are at different points of \(C_B\).
Together they force the forbidden common-neighbor configuration in the
actual source boundary graph. The contradiction is at the source-incidence
step, not in the profile's local identities or its Riemann--Hurwitz count.

The other roots retain the reviewed profile's full contacts: \(T_b=1\) at
the other simple roots and \(T_b=2\) at the double \(Z_0\)-root, with their
listed \(\rho_b,\beta_b,k_i\). They are not reassigned or combined with
data from another control here.

## Closest control, falsifier, and first gap

The closest control is the reviewed degree-three rational curve map
\(q(u)=a+(b-a)u^3/(u^3+1)\) on the \(m=9\) target root data. It satisfies
the pointwise equations, complete contact sums, and full RH partition, but
it is only a curve map. The cheapest source-level falsifier is to ask whether
its two selected full-triplicity rows can lie on one actual \(B\). The
original-source graph above answers no. This does not turn the curve map into
an actual-source counterexample or prove the \(m=9\) carrier impossible.

The first remaining theorem is a source-global classification or bound for
the full incidence ledger over every actual \(B\): it must handle the
possibility that \(M_0\) and \(M_1\) meet different primes over
\(\Gamma_3\), and constrain all other boundary coefficients in \(\rho\),
all pullback terms in \(T\), all residual terms in \(\beta\), and the actual
polar orders \(k_i\). The graph argument alone supplies none of those
remaining bounds. No \(m=9\) exclusion, source realization, or JC2
conclusion follows.

## Frozen provenance

- Exact source pin: base commit 81d564b813eeea483bf0dd88f844d3b4380bdefe;
  the cited tracked inputs had no changes between this commit and the
  preceding observed head.
- Source chart and actual \(M_0,M_1\): reviewed
  research/coord-20260924/strategy-execution/ROW8C-MULTICHART-GLUING/result.md.
- Actual completion by boundary blowups: archived source-interface result
  at commit c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7.
- Rationality and the unique source-boundary strict transform for each
  normalizer prime: reviewed
  research/coord-20260924/row8c-m9-endpoint/source-boundary-rh/result.md
  and its review-luna-max/review.md.
- Full-J, complete contact and profile rows: reviewed
  research/coord-20260924/normalizer-residue-budget/all-root-incidence/result.md
  and its review-luna-max/review.md.
- Reviewer status: author proof only; fresh independent review is requested.
  An independent subagent could not be started because the agent thread limit
  was reached.
