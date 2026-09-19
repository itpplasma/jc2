# R30 note 14 — Luna review of the three-root confluent-Hermite test

19 September 2026. **PASS AFTER SCOPED PROSE REPAIR, EXACTLY FINITE-SCOPED.**
The frozen base is
`6a18931da3149f1f13220a0e6c5b68c307f06925`, with candidate commit
`b6a647a598fa0492e01ac1b71b0aac42246f56e5`.

The original frozen note/checker digests were

```text
note:    29110cd489e4cbad1150e07a10280f1e9cdb9a271d86717f8ec2e8da598fa7dc
checker: 00d51b91f6fb9213a8ced1db0de1a4409de7dcd845f22ca8ef59e42b67c67112
```

I made only a candidate-note prose/scope repair; the checker is unchanged.
The repaired note digest is
`5747d51c3b21f864eb3a70c78be4dc743d6fa5297dde49c7c7a0c400d1d2bfd6`.

## Replay

```text
python3 research/r30-general-polar-rules/check_three_root_confluent_hermite.py

PASS R30 confluent-Hermite left-nullspace and three-root leakage
two roots, degree 2: K=2(R(a)-R(c))+h*(R'(a)+R'(c))
three roots, degree 2: compatibility residuals=(2*lambda,8*lambda,16*lambda)
three-root model: forced Hermite interpolant=1/4+2*lambda*W
q3 [2,2,2] first-contact split: B0 nonzero leaves g1; B0=0 gives g3=D0=lambda
scope: characteristic-zero finite smooth-root models and q3 first-contact support only
```

## Audit and repair

The normalized confluent matrix is correct: its determinant is
`product (alpha_l-alpha_i)^(mu_i*mu_l)` with no factorial factors, because
the rows use `R^(j)/j!`. The first `d+1` columns have left nullspace exactly
given by the rows `e_q^T V^(-1)` for `q>d`; the two-root relation and the
three explicit null rows are correct.

There was one basis-label error in the frozen prose. The residuals
`(2*lambda,8*lambda,16*lambda)` are evaluations of the three displayed null
rows, not the particular canonical `e_q^T V^(-1)` rows introduced earlier.
Those bases differ by an invertible change and have the same compatibility
zero locus. The note now says this explicitly. A separate sentence claiming
`1/4+2*lambda*W` has degree two for two roots was false for the cubic `W`; it
now correctly states that the corresponding two-root four-jet data are
quadratically interpolable.

For the `M=6` model, exact Hensel extraction at the three roots gives
`g1=0`, `g2=4(C(alpha)-1/4)`, and
`g3=3(lambda-C'(alpha)/(2W'(alpha)))`. The forced data are therefore
`C(alpha)=1/4`, `C'(alpha)=2lambda W'(alpha)`, with interpolant
`1/4+2lambda W`. For `lambda!=0`, its cubic coefficient is nonzero, so no
quadratic `C` realizes all six contacts. Only the smooth pivots `W'(alpha)`
and the nonzero root separations are used; no division by `lambda` occurs.
At `lambda=0` the data are constant, a cubic `C` interpolates for arbitrary
lambda, and root collisions invalidate the smooth confluent chart as stated.

For the literal q3 `[2,2,2]` slice, distinct roots make the value Vandermonde
a unit. A nonzero quadratic `B0` cannot vanish at all three roots, so some
branch has the unit first coefficient `g1=3B0(alpha)`. If `B0=0`, the displayed
packet-13 relation gives `D0=d0=lambda`, while the local `B` jets vanish, so
`g3=lambda!=0`. This split needs only distinct-root legality and
`lambda!=0`, and uses no illicit division. The checker verifies the local
consequence and treats the displayed packet-13 `B0/D0/lambda` relations as
input; it does not independently rebuild the full `C0/E0` source relations.

Thus the repaired candidate is PASS at its exact finite scope. It is not a
later-contact bound, a full `[2,2,2]` closure, a source-to-normal-form bridge,
global polar-budget proof, Keller exclusion, or JC2 result. No PLAN or graph
file was edited.
