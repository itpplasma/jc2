# Heitmann read: the corner identification, and a free hypothesis nobody here used

17 September 2026. Status: QUOTED-CHECKED for the imported statements, read in
the primary text of `literature/heitmann-1990.pdf`,
`literature/heitmann-1993-corrigendum.pdf` and `literature/kaliman-1993.pdf`.
Status of the identification argument: AUTHOR-PROOF. Terminal verdict: OPEN.

## 1. The corrigendum does not touch the degree bound

The 1993 corrigendum retracts the proof of Theorem 2.5 only - the
exact-differential/genus-zero equivalence - and repairs it by adding the
hypothesis that `f - gamma` is irreducible for every `gamma`. It states
explicitly that Theorem 2.5 "is not used to prove any other results and so the
remainder of the article is unaffected". **The gcd bound stands.**

Heitmann's abstract states the bound without any minimality or normalization
hypothesis: if `f,g` have unit Jacobian but `C[f,g] != C[x,y]`, then
`gcd(deg f, deg g) >= 16` (Theorem 2.23). So no minimality bridge is needed to
apply it to the RNS survivor, and the repository's blocked inference about
degree-gcd versus degree-sum minimality is not engaged.

## 2. The corner identification is confirmed, in Heitmann's own construction

For a counterexample with `deg f = p*g`, `deg g = q*g`, `g = gcd`, Heitmann's
Proposition 1.14 gives a polygon `P` with

    N(f) = p P,   N(g) = q P,

and he designates the **upper right vertex** of `P` as `(D,E)`. The upper right
vertex of `N(f)` is then `p(D,E)`, so the total-degree leading monomial of `f`
is `x^(pD) y^(pE)` and `deg f = p(D+E)`, giving `D+E = g`.

The RNS survivor has ordinary leading form `H^r` with `H = x^u y^v`, so its
upper right vertex is `r(u,v)` and `u+v = gcd`. Hence

    (u,v) = (D,E) and (r,s) = (p,q),

up to the orientation convention. The identification asked for in
`R18_CORNER_IDENTIFICATION` is therefore correct: our `(u,v)` is Heitmann's
corner. This is consistent with, and independent of, U5 note 02, which reached
`deg H = gcd` algebraically.

Note also that Heitmann's `(D_1,E_1)` - the vertex immediately right of the
ascending left side - is a **different** vertex which merely "coincide[s]" with
`(D,E)` in the low-degree examples. GGV's summary merges the two. Any use of
his corner results must keep them apart.

## 3. The hoped-for collapse does not happen: Theorem 2.25 is unproved

Theorem 2.25 lists, for corners `(12,4)`, `(15,6)`, `(20,5)`, `(21,7)`,
`(21,9)`, `(24,8)`, `(24,9)`, the possible `(p,q)` as explicit arithmetic
families - for `(12,4)`, `(p,q) = (3k+1, 2k+1)`. If it were a theorem, it would
restrict `(r,s)` to one family per corner, which is exactly the collapse the
critical review hoped for.

It is not a theorem. Heitmann writes, immediately before it, "We submit without
proof the possibilities for some of the smaller cases", and his introduction
says the results after Theorem 2.23 "require a computer search". **Theorem 2.25
is an unverified computer-search claim**, and GGV cite it as a theorem. It may
be used as a target list, never as a constraint. Same status for Corollary
2.26, whose four pairs `(64,48), (75,50), (84,56), (99,66)` are Moh's
exceptional cases and are in any case superseded by GGHV's proved statement
that the only surviving pair with `max < 125` is `(72,108)`.

What is proved and usable, besides the gcd bound: Proposition 2.22, `E_1 >= 4`.
Since `(D_1,E_1)` and `(D,E)` coincide only in low-degree cases, this gives
`min(u,v) >= 4` for the survivor **only** when the two vertices coincide; the
checker records it as conditional, not as a constraint.

## 4. A free hypothesis the project has never used

The corrigendum points to Kaliman, Proc. AMS 117 (1993) 45-51, read here in the
primary text. Its Weak Jacobian Conjecture assumes every fibre of `P` is
irreducible, and its theorem is: **the Weak Jacobian Conjecture implies the
Jacobian Conjecture.** So one may assume, with no loss, that

    P - c is prime for every c in C.

Kaliman also notes that under the Jacobian hypothesis `P_x = P_y = 0` has no
solution, so distinct components of a reducible fibre are disjoint and `P` has
no multiple fibre.

This matters here. The escaping-branch argument of the R17 first-face theorem
and the whole nonproper-set route work with fibres of `P`; irreducibility of
every fibre is exactly the hypothesis that makes fibre-wise arguments behave.
No node of the proof graph uses it.

**Hazard, stated before anyone uses it.** Kaliman's reduction replaces `(P,Q)`
by `(a_1(P,Q), a_2(P,Q))` for a target automorphism `a`. That changes degrees.
Adopting irreducible fibres is therefore legal for proving JC2, but it is
**not** compatible with simultaneously holding a degree-minimality or a fixed
`(u,v;r,s)` normalization unless the interaction is proved. Using the
hypothesis inside the RNS normal form requires that bridge. This is recorded as
a blocked inference.

## 5. What changed for the programme

- The degree constraints of note 01 are confirmed at their primary source and
  are safe to use.
- The corner identification is correct, but the published corner-to-`(p,q)`
  list is not a theorem, so the parameter space does not collapse. The list
  survives as a ranked target list for the search lane.
- A new, free and unused hypothesis is available - irreducible fibres - with an
  explicit compatibility hazard against the RNS normalization.

OPEN
