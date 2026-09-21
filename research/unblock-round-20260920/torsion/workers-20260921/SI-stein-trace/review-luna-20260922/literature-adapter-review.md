# Literature-adapter audit: the labelled normal-disk pair

22 September 2026. This is a bounded source audit of `02-result.md` §2.2,
not a re-review of the chart calculation or of Bridge B.

**Verdict: UNVERIFIED (source-level; not a refutation).**

Freeze: base `ad70616814b4d1a973de60d1b6eea7956c3c2313`; the coordinator's
uncommitted repair patch over that base has binary diff digest
`fc1ad94d55f185bd838cef00e22e2c9defa324da6e02592dea5219df28c85e9d`.
Only this new review file is added here.

## The exact adapter being tested

Let

```text
U = Gamma_c0 union Gamma_c1
```

be the complete **labelled, reduced** union of the two parallel algebraic
normal-disk curves. The required implication is not merely that each curve
has a link at infinity. It is

```text
(S^3_R; K_0,K_1)  --->  (S^3_pl; F_0,F_1),
```

where the first pair is the large round source sphere and
`K_i = Gamma_ci intersect S^3_R`, while the second is the oriented boundary
of the Theorem-S plumbing core and `F_i` is the normal fibre circle over
`c_i`. The map must be ambient, orientation-preserving, componentwise
label-preserving, and relative to the product normal collar. Only then does

```text
lk(K_0,K_1) = lk(F_0,F_1)
```

identify the chart's `n` with the actual trace framing. In particular, all
places of both curves at infinity must be retained; the claim about the
`u=0` branch being disjoint from later resolutions is not a substitute for
the complete pair comparison.

## What the primary sources actually supply

1. **Durfee, *Neighborhoods of Algebraic Sets*, Trans. AMS 276 (1983),
   517--530, Props. 1.6--1.7** ([DOI](https://doi.org/10.1090/S0002-9947-1983-0688959-3)).
   For a compact real algebraic set `X` in an algebraic ambient set, a rug
   function and a sufficiently small regular level give an algebraic
   neighbourhood; Prop. 1.6 gives the homotopy-equivalence statement and
   Prop. 1.7 gives isotopy uniqueness of two such neighbourhoods, fixing
   `X`. These are hypotheses about one compact algebraic set and its rug
   neighbourhoods. They do not state uniqueness of a neighbourhood of an
   **ambient pair** `(ambient algebraic set, marked subcurves)`, do not state
   an infinity version for a labelled link, and do not transport a chosen
   normal product framing.

2. **Neumann, *Complex algebraic plane curves via their links at infinity*,
   Invent. Math. 98 (1989), 445--489** ([DOI](https://doi.org/10.1007/BF01393832)).

   * On p. 446 Neumann states that a reduced algebraic plane curve meets all
     sufficiently large round spheres transversely, defining its link at
     infinity.
   * Theorem 1, p. 447, and Theorem 4(i), p. 450, concern a **regular** plane
     curve (a typical fibre of its defining polynomial): its link determines
     the curve up to proper isotopy / a collar attached to a spanning
     surface. The packet does not establish that the reduced union `U` is a
     regular polynomial fibre, so these theorems cannot be imported as stated.
   * Lemma 2.2 and its proof, p. 456, define an “abstract link at infinity”
     as a manifold pair `(Z,L)` whose product end is diffeomorphic to a
     neighbourhood of infinity of `(C^2,V)`, and say that two such abstract
     links are diffeomorphic **as pairs**, invoking Waldhausen. In the proof
     of Theorem 4 this is used in the regular-fibre setup. Even granting the
     needed abstract-link hypotheses for `U`, this gives an unlabelled pair
     diffeomorphism. It does not assert a componentwise labelled isotopy, an
     orientation-preserving choice, or transport of the `c_0`--`c_1` normal
     strip/framing to a specified SNC plumbing boundary.

3. A primary cross-check exposes the missing relative hypothesis. Calcut--King,
   *Noncompact Codimension-1 Real Algebraic Manifolds*, Michigan Math. J. 52
   (2004), §3, pp. 365--366 ([PDF](https://isis2.cc.oberlin.edu/faculty/jcalcut/algint.pdf)),
   quotes Durfee's uniqueness of algebraic neighbourhoods and describes the
   large-ball example for neighbourhoods at infinity. On p. 370 (their proof
   of Lemma 2) they explicitly say that Durfee does **not** deal explicitly
   with regular neighbourhoods of pairs, and then give a separate vector-field
   argument for their specially constructed real algebraic set `Z`. That
   special argument is not a theorem for an arbitrary complex reduced union
   `Gamma_c0 union Gamma_c1`, its branch labels, or its normal framing.

Thus the literature supports the existence/well-definedness of the round
link and, under additional abstract-link hypotheses, an unframed whole-pair
comparison. It does not certify the exact relative framed source-to-cap map
used in §2.2.

## First bad bridge and residual

The first unsupported bridge is the sentence in `02-result.md` §2.2:

```text
round-sphere braid  ->  the attaching knot in Theorem-S's plumbing sphere
```

with the implicit strengthening to the ordered parallel pair and its product
normal framing. The local braid calculation and the intrinsic chart identity

```text
n_chart = w(beta_M) - q - e,
n_chart + |<c1,Sigma>| = sl(beta_M) - 1
```

remain valid for the round-sphere pair. The usual fact that linking number is
invariant under an oriented ambient isotopy of an ordered oriented pair would
finish the transfer, but the cited sources do not supply that isotopy with
the required labels, orientations, complete support, and collar framing.

The precise reopening condition is a source-specific construction of an
orientation-preserving ambient isotopy (or framed pair diffeomorphism) which,
for every `i=0,1`, carries `Gamma_ci`'s round link to the normal fibre over
`ci`, keeps the `u=0` normal collar fixed/marked, and carries the parallel
normal strip. A direct common-source logarithmic-collar argument of this form
could repair the gap; the Durfee/Neumann citations alone do not.

## Consumer limitation

At the round-chart level, the transverse Bennequin adapter still implies that
MPV cannot fail for the chart triple. The actual statement about Theorem S's
attaching trace, and hence the reading of the coprime contradiction as an
end-versus-chart mismatch, is only conditional on the framed pair map above.
This audit neither computes nor transfers the special-infinity cable/JSJ end
data. Bridge B remains open, and no universal retirement of the Stein-trace
route follows.
