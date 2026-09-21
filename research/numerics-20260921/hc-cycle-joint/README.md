# H_C cycle conjunction exact search

Base: `293d91bc84f6cf8a10592d9e493cdcf877dadc5e` (21 September 2026).
Mode: DISCOVER/FALSIFY. No theorem status or authoritative file is changed.

## Contract

The tested candidate was that the following finite conjunction might itself
force the two-node connector bound `min epsilon_i <= r`:

1. the original-source ledger `e_1+e_2+r=mu-1`;
2. literal based transverse-node relations `[a_1,b_1]=[a_2,b_2]=1`;
3. joint transitivity of these same four based local meridians (the finite
   permutation shadow of P3);
4. the same-frame overlap calculation, with both retained sets of size
   `n=1+r`;
5. the reviewed signed-incidence necessary condition `n in B_1 cap B_2`,
   retaining order-one missing primes.

The predeclared stop rule was the first exact conjunction counterexample, or
otherwise a stable sharp inequality through `mu=11` suitable for symbolic
proof. The search stops at the first counterexample.

## Result

`search.py` finds an exact finite passport satisfying all five encoded
conditions while its retained sets are disjoint, so `leak=n>r`. This refutes
the proposed implication at the finite passport level. Run:

```sh
./run.sh
```

`independent_oracle.py` reconstructs permutations, commutators,
orbits, ledger, retained overlap, and bounded signed sums independently.
`check_controls.py` adds a permutation-only tuple that fails the ledger, an
Euler/signed-sum row that fails generation, and deliberate commutator,
overlap and order-one-prime mutations.

The useful mechanism is a **cycle-rank deficit**. A ramification partition
`p=(a_1,...,a_s)` contributes only

`rank(p)=sum(a_i-1)=e-s`

edges to the orbit graph of its meridian. Four local meridians can be
transitive only if

`2(rank(p_1)+rank(p_2)) >= mu-1`.

Together with `e_1+e_2=mu-1-r`, this becomes the necessary inequality

`mu-1 >= 2(r+s_1+s_2)`.

It explains why many low-degree ledger/signed-sum rows die and predicts where
counterpassports become possible. It does **not** force overlap; once the inequality
permits enough cycle rank, the finite conjunction can fail.

## Scope and non-claims

This is an exact countercontrol to a finite-data implication, not an actual
curve complement, finite normalization, or Keller map. It does not encode the
retained/dicritical incidence curves `Gamma_alpha`, their intersection matrix,
the source boundary tree, or a complete van Kampen presentation. Therefore it
does not refute a theorem using any of those actual-carrier data.

The bounded run found its first hit at `mu=7`, after 63 ledger rows, 27 rows
surviving both signed-incidence tests, and 12,881 literal block allocations. This
is the first hit in the script's declared enumeration order, not a theorem of
minimality under every possible geometric presentation.

The next search should not raise `mu`. It should add one genuinely global
carrier invariant—preferably the paired intersection record (10), boundary
matrix/volume equations (11)--(12), or an exact complete-complement word—and
ask whether that invariant forbids this minimal passport. That is the stop
rule required by PLAN.
