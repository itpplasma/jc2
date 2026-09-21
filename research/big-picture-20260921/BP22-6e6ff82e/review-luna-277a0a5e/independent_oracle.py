#!/usr/bin/env python3
"""Independent finite oracle for the BP22 slack identity.

This deliberately reconstructs n_y from the pointwise source identity and
uses a different evaluation order from check_slack.py.  It is algebraic
regression only; it does not model an actual Keller source.
"""
from fractions import Fraction as F
from itertools import product


def evaluate(e, j, intrinsic, branches, weights, delta, loss):
    # First source identity, solved for mu.
    mu = F(1 + sum(e) + sum(i * jj for i, jj in zip(intrinsic, j)) - loss)

    # The local source identity is imposed independently for each weighted
    # point.  This makes the oracle test the substitution, not a copied
    # implementation of the candidate's n_y formula.
    n = [
        mu - sum(row[i] * e[i] for i in range(len(e))) - dd
        for row, dd in zip(branches, delta)
    ]
    lam = sum(weights, F(0))
    excess = [
        sum(weights[k] * branches[k][i] for k in range(len(branches)))
        - 1 - intrinsic[i]
        for i in range(len(e))
    ]
    q = sum(intrinsic[i] * (e[i] - 1 - j[i]) for i in range(len(e)))

    # Evaluate the claimed identity from its displayed terms.
    slack = (
        (1 - lam) * mu
        + sum(intrinsic)
        + q
        + loss
        + sum(excess[i] * e[i] for i in range(len(e)))
        + sum(weights[k] * (n[k] + delta[k]) for k in range(len(branches)))
    )
    return slack, n, excess


def main():
    cases = 0
    # Exhaustive small positive e and admissible J, with several incidence
    # matrices and rational weights.  Delta and loss are arbitrary algebraic
    # inputs; source-realizability is intentionally outside this oracle.
    weight_sets = [
        [F(0), F(0)],
        [F(1, 2), F(1, 2)],
        [F(2, 3), F(1, 3)],
        [F(3, 2), F(-1, 2)],
    ]
    for h in (1, 2):
        for e in product(range(1, 4), repeat=h):
            for j in product(*(range(x) for x in e)):
                for intrinsic in product(range(3), repeat=h):
                    for branches in (
                        [[0] * h, [1] * h],
                        [[1] * h, [2] * h],
                        [[2] * h, [0] * h],
                    ):
                        for weights in weight_sets:
                            for delta in ([0, 1], [2, 0], [1, 3]):
                                # Pick a loss that keeps the first identity
                                # integral; no positivity is needed for the
                                # identity itself.
                                loss = sum(intrinsic[i] * j[i] for i in range(h)) % 3
                                value, _, _ = evaluate(
                                    list(e), list(j), list(intrinsic),
                                    branches, weights, delta, loss
                                )
                                assert value == 1, (
                                    e, j, intrinsic, branches, weights,
                                    delta, loss, value
                                )
                                cases += 1

    # A deliberately mutated Q sign must fail on a concrete admissible row.
    e, j, intrinsic = [3], [1], [1]
    branches, weights, delta, loss = [[2], [1]], [F(1), F(0)], [0, 1], 0
    good, _, _ = evaluate(e, j, intrinsic, branches, weights, delta, loss)
    mu = F(1 + sum(e) + sum(i * jj for i, jj in zip(intrinsic, j)) - loss)
    mutated = (
        mu + sum(intrinsic)
        - sum(intrinsic[i] * (e[i] - 1 - j[i]) for i in range(len(e)))
        + loss
        + sum((sum(weights[k] * branches[k][i] for k in range(len(branches)))
               - 1 - intrinsic[i]) * e[i] for i in range(len(e)))
        + sum(weights[k] * (
            mu - sum(branches[k][i] * e[i] for i in range(len(e))) - delta[k]
            + delta[k]
        ) for k in range(len(branches)))
    )
    assert good == 1 and mutated != 1
    print(f"PASS_INDEPENDENT_BP22_ORACLE cases={cases} mutation=detected")


if __name__ == "__main__":
    main()
