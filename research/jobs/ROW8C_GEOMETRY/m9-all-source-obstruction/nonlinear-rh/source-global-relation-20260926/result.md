# Source-global endpoint relation remains unidentified

26 September 2026. **PRECISE BLOCK / scoped no-go.** On the assigned two-chart
carrier, source-polynomiality plus the full m=9 boundary maps do not by
themselves provide a relation beyond the coefficient support cone: the source
restriction map is onto the two boundary polynomial rings. Intersecting that
fact with the exact-J equations and the endpoint theorem yields a concrete
finite-support elimination problem, but no source-global elimination follows
without an additional identity controlling the unknown support or the other
normalizer divisors.

## What the same-pair equations say

Keep (t=xy, D=x^3y^2), and write the one source pair as
\(P=\sum_a p_a(t)D^a, Q=\sum_a q_a(t)D^a\). Source membership imposes
\(m+3a\ge0, m+2a\ge0\) on every monomial \(t^mD^a\). The full target
identity \(F=Q^2-P(P+1)^2\) gives
\[
A_r=\sum_{a+b=r}q_aq_b-\sum_{a+b+c=r}p_ap_bp_c
      -2\sum_{a+b=r}p_ap_b-p_r.
\]
For an exact Keller pair, all coefficient equations for \(J(P,Q)=1\) hold
on those same coefficients. The transferred endpoint result then requires
each of the two actual extreme nonzero \(A_r(t)\) to be a Laurent monomial.
These facts specify the elimination target but do not bound the finite
supports or eliminate an endpoint coefficient.

The boundary adapter does not close that gap. The source intersection
\(B=A\cap\mathbb C[x,y]\) maps surjectively to
\(\mathbb C[w_0]\times\mathbb C[w_1]\) for each output coordinate. Hence
the full pair of m=9 boundary maps can be realized by source polynomials;
the boundary values, even combined with source membership, supply no
obstruction. The all-order chart-Jacobian lifts also remain compatible, but
they are not a single exact-J source pair and cannot be substituted into the
finite-support equations.

## Exact remaining bridge

The next useful input must constrain one fixed finite support using the same
exact pair and the complete source geometry: either derive a new equation or
valuation inequality linking its two boundary restrictions and exact Jacobian
to an extreme coefficient, or close the full retained/missing/exceptional/
source-infinity divisor ledger. The current equations merely restate exact J
and the definition of (F); the endpoint result contributes necessary
monomial conditions. No admissible source-global relation connecting these
conditions was found. In particular, no support-by-support exclusion is
valid without a uniform support argument, and no finite-jet argument can
replace it.

This result does not rule out such a relation for an actual exact m=9 pair,
does not exhibit an exact pair, and does not establish an m=9 exclusion or a
JC2 consequence. It narrows the block to the missing same-pair,
source-global support/divisor constraint described above.

## Provenance

- Job: `ROW8C_GEOMETRY/m9-all-source-obstruction/nonlinear-rh`.
- Worktree: `/tmp/jc2-wave10-lead5-20260926`, branch
  `codex/wave10-lead5-20260926`.
- Base: `ed9230009c89fd517192009ba057ac9b87f4ecdd`.
- Inputs: `continuation-luna-20260926/result.md`,
  `luna-endpoint-intersection-20260926/result.md`, and the source-intersection
  and common-ring results cited there. Their scopes and review status are
  retained; this is not fresh independent Luna certification.
- No shared state changed; no promotion or commit made.
