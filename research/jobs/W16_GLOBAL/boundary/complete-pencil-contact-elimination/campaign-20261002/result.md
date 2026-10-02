# Complete-pencil branch-contact matrix: scoped no-go

Campaign date: 2 October 2026. Consumer `W16_SCOPE_ASSEMBLY`, target U2.
Exact base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Tracked worktree patch SHA256 at freeze: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Status: author analysis; no fresh independent Luna review. No theorem is
promoted. This result is a scoped no-go for deriving a new source constraint
from the listed row identities, matrix symmetry, and their aggregate totals.

## Quantifiers and verdict

**Before.** Fix an arbitrary hypothetical nonautomorphic pair
`P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, literal
`R=C[P,Q]`, `L=Frac(C[x,y])`, `K=Frac(R)`, and the finite normalization
`A` of `R` in `L`. Take one generic target pencil in one shared source frame
and its complete reduced projective member of degree `D`. Retain every
component, every branch over every actual missing prime, and every target-
infinity (`W`) branch on its normalization. No lower bound on the number of
missing primes or any chart profile is assumed.

**After.** For every such pencil the full symmetric contact matrix obeys the
row equations below. Its same-prime blocks have the reviewed exact contacts,
and its off-block entries include all other-prime and `W` contacts. Summing
the matrix rows and applying plane adjunction yields exactly the already
known Riemann--Hurwitz relation. I prove no further restriction on which
nonnegative symmetric matrices are realizable by an actual source. Thus this
does not close U2; the first unsupported bridge for a stronger conclusion is
identified below.

## The complete matrix and its row equations

Let `I` index **all distinct branches** of the normalization over all points
of the projective curve at infinity. These are branches of the one complete
source curve, not cover representatives. For `i in I`, let `x(i)` be its
projective point, `m_i>0` the pole order of the chosen generic source
coordinate, and `sigma_i` its individual branch self-conductor. Define

    H_ii = 0,
    H_ij = I(branch_i, branch_j) if i != j and x(i)=x(j),
           0 otherwise.

Thus `H` is symmetric and nonnegative. Write `r_i=e_i-1` if `i` is a finite-
`tau` missing end, and `r_i=-E_i-1` if `i` is a `W` pole of order `E_i`.
The conductor of the **whole reduced curve** on branch `i` is

    c_i = sigma_i + sum_j H_ij.

The complete-pencil polar/conductor identity gives, row by row,

    sigma_i + sum_j H_ij = (D-3)m_i - (e_i-1),   i in M,
    sigma_i + sum_j H_ij = (D-3)m_i + E_i + 1,    i in W.       (1)

Here `M` denotes all finite-value omitted ends and `W` all poles of `tau`.
Every `m_i`, `e_i`, `E_i` is on the original normalized source curve. The
complete-map identities are `sum_i m_i=D` and `sum_(i in W) E_i=mu`, where
`mu=[L:K]`. The curve may be reducible: if it has `b` components and total
genus `G`, neither is replaced by an irreducibility or genus-zero assumption.

For an actual missing prime `M_a`, let `I_a` be its `N_a=f_a deg(Gamma_a)`
distinct generic-pencil branches. Under the reviewed primitive residue and
maximal-pole hypotheses, these branches occupy one same-prime contact block.
If its primitive chart data have `q_a,e_a,beta_a`, write `sigma_a` for the
exact gcd-tower self-conductor and `I0_a=sigma_a+3q_a+e_a-1` for their exact
pairwise contact. The reviewed result gives

    H_ij=I0_a  (i != j in I_a),
    T_i := sum_(j not in I_a) H_ij = D*q_a-N_a*I0_a >= 0,  i in I_a. (2)

The terms in `T_i` include contacts with every other missing-prime block and
with every `W` branch at the same projective point. No such term is dropped.
Formula (2) is the already-owned exact one-row budget, now embedded in the
complete matrix; it is not a new result of this task. Distinct pairs count
twice in row sums: `H_ij` occurs in row `i` and `H_ji=H_ij` in row `j`.
In particular the block `I_a` contributes
`2 * binom(N_a,2) * I0_a` to `sum_i sum_j H_ij`, not one copy of each
unordered intersection.

## What global elimination proves

Summing all rows of (1), with the symmetric matrix convention above, gives

    sum_i c_i = sum_i sigma_i + 2 sum_{i<j, x(i)=x(j)} H_ij
              = D(D-3) - B + mu + w,                            (3)

where `B=sum_(i in M)(e_i-1)` and `w=|W|`. The factor two is exactly the
conductor contribution of each pairwise intersection on both branch rows.
For the whole projective plane curve, conductor--delta and adjunction give

    sum_i c_i = D(D-3)+2b-2G.                                   (4)

Equating (3) and (4) yields `B=mu+w+2G-2b`. Riemann--Hurwitz for the same
complete component maps `tau: C_tilde -> P1` gives

    B + sum_(i in W)(E_i-1) = 2G-2b+2mu,

which rearranges to that same equality. Hence the matrix row identities,
their correct double-counting, and plane adjunction add no independent
aggregate scalar defect. Keeping the matrix before summation preserves the
row budgets (2), but I found no further exact-J elimination from the stated
data.

## First unsupported bridge and falsifier

To obtain the requested new U2 restriction one must prove an additional
source-specific condition on `H` (or on its diagonal data) from the fact
that all rows arise from one unchanged pair `P,Q` with exact nonzero
Jacobian. The unsupported bridge is: **the row equations, symmetry,
nonnegativity, and the exact same-prime blocks force a further relation on
the remaining cross-block entries of an actual complete pencil.** No such
implication is established here. A formal matrix satisfying those equations
is not evidence that it comes from a polynomial Keller source.

The scalar campaign's unbounded ledger is a falsifier for any purported
contradiction using only these row totals. For `mu>=11`, put `N=mu+1`,
`b=G=w=1`, `D=4N`; assign `N` formal missing-end rows with `m_i=1,e_i=2`,
one `W` row with `m_W=3N,E_W=mu`, and within the missing block set every
off-diagonal entry to `4`, all its cross contacts to zero. Give each missing
row `sigma_i=0` and the `W` row
`sigma_W=(D-3)3N+mu+1`. Then (1)--(4), the exact q=1,e=2 block value
`I0=4`, the row budget `D-N*4=0`, the complete degree and pole sums, and
Riemann--Hurwitz all hold with nonnegative entries. This is only a formal
ledger: it is **not** asserted to be a projective plane curve, finite
normalization, or source. It falsifies an algebraic contradiction from the
listed equalities and signs, while leaving open precisely the actual-source
bridge above.

## Conditional suffix and non-claims

If a future proof supplies a genuinely source-derived constraint on the
remaining matrix entries, it must be imposed on this same complete pencil,
include all `W` branches and all actual primes (including a singleton),
preserve each branch's diagonal self-conductor and both row appearances of
every pairwise contact, and separate the source field from any chart-cover
field. It can then be combined with (1)--(2) and tested against the full
Jacobian system. This conditional suffix proves no such constraint.

This result does not prove that arbitrary formal matrices are realizable,
does not exclude any actual Keller source, does not establish a universal
degree bound or contact separation beyond the reviewed same-prime theorem,
and does not settle U2, U1, U3, or JC2. The genus-cover-defect review is
`PASS WITH SCOPE` for the scalar aggregation no-go only; the present matrix
analysis has not received fresh independent review. Any decisive theorem
candidate must be frozen for fresh Luna review before promotion.

## Frozen inputs

The tracked worktree patch was empty at freeze; its SHA256 is recorded above.
The additional uncommitted decisive input was the scalar campaign's review,
hashed below. Other decisive-input hashes are included for reproducibility:

* `w16-assembly.md`: `9830e9b197dcf5cbac48eb528e576ad84e85ef0c443e53da2156f7658e8a5d10`
* `chart-conductor-contact-20260926.md`: `32b54845c926da7e9aee8a5990c328430700cb2759bac6481ae1a8be0e1e23a9`
* `primitive-residue-exact-contact-20260926.md`: `635ffe8035c589735fe6bfb425579e67589d22cebbddecd0d895f27313fbf645`
* `genus-cover-defect/result.md`: `45a7980a67f052e9c289a8eb7f2cd7d80baf91674cf8cec53e08dc076036115b`
* `genus-cover-defect/campaign-20261002/review.md`: `ca50d1b871c9b2ce6534f1df2d82f5b603c93500ff62950dc68d04d6324f5312`
