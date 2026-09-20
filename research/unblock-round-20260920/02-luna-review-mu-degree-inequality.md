# Luna Max review: μ–degree inequality

Reviewer: Luna Max, 20 September 2026. Frozen base:
d80a74c7f914d584da54ef97a0065dd7a851839c.

Reviewed packet hashes:

- P-S07 degree arithmetic packet:
  fa40639d1a54c64a65a6035a94aea998308c87ab38e11286e508b000dff765dc
- controls:
  407a12ad134d8eaaf2c50ee29ead5538cda164b18f22464adb4b53546f068084
- enumeration:
  06b93a1be6162d7bfa94a52680802f2a904438f1e1d329f3890d3ad3355997a7
- mutation harness:
  5c29df63a3bd9cd3638c170d4ee76cadab4250a28fac69d06492952e15a412a6

## Verdict

**PASS WITH SCOPE.** The packet's Lemma 1 is correct after one explicit
proof repair. If

    deg P = K r,  deg Q = K s,  gcd(r,s)=1,  r<s,

and the nonproper set is nonempty with proper Chau multiplicities
`m'_i` and `M' = sum_i m'_i`, then

    mu <= K r s (K-M'),
    M' <= K-1,
    deg S_F = s M' <= s(K-1) = deg Q-s,
    mu <= (1-1/K) deg P deg Q.

The proof uses only the quoted Jelonek degree bound and Chau's
parametrization theorem, plus elementary degree arithmetic. It does **not**
use the packet's escape identity (ESC), so the graph statement is corrected
below. The Lemma 2 escape formulas, Proposition 3, and Lemma 4 remain
conditional on their recorded unreviewed inputs and are not promoted here.

## Independent proof

Let `h_i` be a component of the nonproper set. Start with any Chau
parametrization having coordinate degrees `(m_i r,m_i s)`. If its map to the
normalization has degree `nu`, then `nu` divides both coordinate degrees. The
missing line in the packet is

    nu | gcd(m_i r,m_i s) = m_i gcd(r,s) = m_i.

Thus `m'_i=m_i/nu` is an integer and the proper parametrization has degrees
`(m'_i r,m'_i s)`. Here the standard Chau input that the normalized component
is `A^1` is being used; without it this factorization is not justified.

For a generic affine line, the proper parametrization meets its image in
`max(m'_i r,m'_i s)=m'_i s` points. Since the nonproper set is reduced,

    deg S_F = sum_i deg h_i = s M'.

Jelonek's bound gives

    s M' <= (deg P deg Q - mu)/min(deg P,deg Q)
          = (K^2 r s - mu)/(K r).

Multiplication by `K r` yields

    mu <= K r s (K-M').

Since `mu>0`, `K-M'>0`, hence the integral bound `M'<=K-1`; since the
nonproper set is nonempty, `M'>=1`. Substitution gives the remaining two
inequalities. No escape identity, fibre Euler formula, Suzuki input, or
irreducible-fibre reduction is needed.

The properness repair is load-bearing: without dividing by `nu`, a
non-proper parametrization can overstate the image degree. The packet's
controls and the independent verifier's implicitization checks both exercise
this point.

## Scope corrections

The packet's opening claim that two statements are PROVED-HERE is too broad:
Lemma 4 is conditional on ESC and the recorded fibre/genus hypotheses, and
Proposition 3 is conditional on ESC, SUZ, and the unfinished local correction
term. Their algebra may remain useful, but neither is part of this promotion.

The corollary `M<=K-1` for Chau's leading resultant exponent requires the
leading coefficient `R_0` to be reduced, so that `M=M'`. In general the
factor multiplicities only give `M>=M'`; no upper bound on `M` follows from
Lemma 1 alone.

The packet's repository-level novelty statement also needs correction: the
special case `(K,r,s,M')=(36,2,3,1)` already occurs in
`research/r21-reverse-af/01-first-layer.md`. The general all-`M'` inequality,
the proper-parametrization reduction, and the corollaries are the incremental
repository contribution. Priority against the primary literature remains
unverified.

## Controls and replication

The local controls and exact enumeration both exit zero:

    python3 research/unblock-round-20260920/packets/P-S07-degree-arithmetic-controls.py
    python3 research/unblock-round-20260920/packets/P-S07-degree-arithmetic-enum.py

The enumeration excludes no admissible degree shape; it is a feasibility
check for a relaxed integer system, not a counterexample exclusion. The local
mutation wrapper cannot run from this checkout because it imports an absent
hard-coded scratchpad path. The independent replication report records the
mutation run as successful in its frozen scratchpad; this harness discrepancy
does not affect Lemma 1, whose proof is symbolic and whose controls passed.

## Boundary

Jelonek's and Chau's theorem-level applicability remains an imported,
QUOTED-CHECKED dependency. The result gives a necessary numerical ceiling; it
excludes no degree shape and supplies no lower bound on `mu`. It does not
establish a source-to-chart contradiction, close the finite-contact B0
frontier, or prove JC2.

Promotion: **INDEPENDENT-PASS-WITH-SCOPE** for
`UNBLOCK_20260920_MU_DEGREE_INEQUALITY`, restricted to Lemma 1 and its stated
corollaries.
