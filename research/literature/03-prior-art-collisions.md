# Prior-art collisions: our results that are already in the literature

17 September 2026. Written after the R19 ingest. Every collision below was
found by reading the primary text; each is recorded so that the eventual paper
claims only the native adapter and not the principle.

## Collisions

| Ours | Already published as | What is still ours |
|---|---|---|
| U5 note 02 statement (D): JC2 is equivalent to `deg P \| deg Q` or the reverse, for every Keller pair | Abhyankar, Tata notes p. 143, restated as Lang 1991 Theorem 1.9(iv) | The native equivalence proof and the cancellation machinery; not the equivalence |
| U5: the ordinary leading form has at most two distinct linear factors, with unequal multiplicities | Heitmann 1990 Theorem 1.12 (three explicit shapes, `m != n` in all) | The radial-coefficient derivation |
| R17 shared signed face: `f = H_E^r`, `g = H_E^s` | Heitmann 1990 Lemma 1.2 (`J(F,G)=0` forces `F^{u(G)} = a G^{u(F)}`); Lang 1991 Proposition 4.3 at `omega_1 omega_2 < 0` | The literal native adapter, already declared non-novel in the R17 note |
| Newton polygon similarity `N(P) = r P_0`, `N(Q) = s P_0` | Lang 1991 Theorem 3.4; Heitmann 1990 Proposition 1.14 | Nothing; we import it |
| R17 note 12 first-face exclusion via a line component | Chau, arXiv:0710.5212, corollary before Theorem 1.2 | The escaping-branch construction that produces the component |
| "Excluding positive-slope edges closes the route" | Lang 1991: that exclusion **is** JC2 | Nothing - and the framing must change, see below |

## The framing that has to change

Lang 1991 proves JC2 is *equivalent* to eliminating positive-slope edges, and
Abhyankar's Theorem 1.9 gives two more equivalent forms - one point at
infinity, and degree divisibility. The RNS target is therefore **not a
sub-problem of JC2 with extra structure**; it is one of several known
equivalent formulations. No proof of it can be easier than the conjecture, and
any argument that appears to close it cheaply is wrong somewhere. The
dashboard's language has been corrected accordingly.

## The one place where we may be ahead

Lang's Remark 4.4 asks whether the signed-weight leading form's base `H` must
reduce to a monomial `x^u y^v`, and calls the possibility too optimistic. That
is precisely the shape our RNS normal form uses - but at the **ordinary**
weight, where it follows from Heitmann's Theorem 1.12 plus a linear change.
Our signed-face `H_E` is only known to be a polynomial with northeast monomial
`x^u y^v`, which is weaker and is not Lang's question. Anyone who asserts a
monomial signed-face `H` is asserting Remark 4.4 and owes a proof.

## A synthesis worth testing

Heitmann Proposition 1.13: for a minimal counterexample, every edge of `N(f)`
to the right of `(D,E)` has slope at most one. The R17 residue method closes
slope exactly one and is vacuous for slope above one. If the slope conventions
match - which has NOT been checked - then the two results leave exactly the
slope-below-one edges, i.e. the `A < B` case, where the residue identity forces
the later coefficient `[tau^{B-A}]X` to vanish. That single coefficient would
then be the whole remaining obstruction in this sector. **Reconciling the two
slope conventions is a half-day task with a large payoff.**

OPEN
