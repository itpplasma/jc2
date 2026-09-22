# The same descent excludes two affine nodes

22 September 2026. AUTHOR-PROOF by the controller; independent review pending.
This extends the frozen one-node proof, without changing that file. The
carrier and same-source transport are exactly those in `proof.md`.

## Strict conductor bound

Use the degree notation of that proof: `0<m<n`, `d=gcd(m,n)`, and
`D=delta_fin`. The genus formula and the imported conductor inequality give

    (n/d-1)m <= n-1+2D.

The inequality is strict when `d>1`. Here is the additional source check.
In García Barroso--Płoski, arXiv:1208.0913v1, Corollary 6.5's proof
(printed pp. 22--23), the difference between its displayed upper bound and
the conductor is a sum over the characteristic generators with indices
`k>=2`. Each summand is

    (n_k-1)(n^2/e_(k-1)-b_k).

The semigroup theorem (Theorem 3.2, printed p. 12) gives `n_k>1`; Theorem
6.4 and the increasing sequence `e_(k-1)b_k` make the second factor
positive. If `d=e_1>1`, the numerical semigroup has final gcd one, so it
has at least one such further generator. Hence the omitted sum is strictly
positive. Read depth: these statements and the displayed proof of Corollary
6.5, including the definitions of the gcd sequence. No finite table is used.

For coprime `a<b` with `m=da,n=db`, the resulting necessary conditions are

    d(ab-a-b) <= 2D-1,
    d(ab-a-b) <= 2D-2                    if d>1.       (1)

The second line uses integrality after the strict inequality; it is not
an assumption of coprime projection degrees.

## Two-node terminal degrees

Assume the only affine singularities are exactly two ordinary nodes, so
`D=2`. Apply the same actual ambient degree descent as in `proof.md`:
cancel equal degrees linearly, and whenever `m|n` cancel the leading term
by a triangular target automorphism. Each operation preserves the nodes
and strictly lowers the sum of the degrees.

At a terminal nondivisible pair, `a>=2`. If `a>=3`, then `b>=4` and
`ab-a-b>=5`, contradicting (1). Thus `a=2`, with odd `b>=3`. For `b=3`,
(1) allows only `d=1,2`: the apparent `d=3` case is excluded by strictness.
For `b=5`, only `d=1` survives. Larger `b` are impossible. The only possible
terminal pairs are therefore

    (2,3), (2,5), (4,6).

The first pair need not be realized with two nodes; the necessary list
already gives a genuine target coordinate of restriction degree at most
four. Degree zero or one cannot terminate descent on a nodal curve, as
proved in the one-node packet independently of the number of nodes.

Reapply the reviewed profile-specific Lemma T to the transformed actual
degree-six Keller pair. It requires projection degree at least six, which
contradicts this upper bound four. Therefore C1 cannot have exactly two
nodes either. Together with the one-node theorem, any survivor in that
reviewed immersed profile has at least three nodes on C1. No conclusion
about all profiles or unrestricted JC2 follows.

## Controls and boundary

The two-node curve `t -> (t^2,t(t^2-1)(t^2-2))` realizes terminal degrees
`(2,5)`; it is immersed and its only double identifications are the pairs
over `t^2=1,2`. Thus this is not a claim that two-node polynomial curves do
not exist. Forgetting strictness leaves the false candidate `(6,9)` at
`D=2`, so that mutation must be detected. The reviewed four-node `(6,9)`
control remains outside the theorem: its conductor 48 is strictly below
the bound 52. Larger node counts require further information; (1) alone
does not exclude them.
