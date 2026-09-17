# Collision verdict: GGV 2016 vs. the slope-one residue closure

Checkpoint under test: `research/general-pq-carry-20260911/r16/c0-terminal-
referee/checkpoint-13-slope-one-and-liouville.md` ("Native slope-one sector
closes", 17 September 2026). Its headline claim: for a polynomial Keller
pair, on a branch x=tau^A X(tau), y=tau^{-B}, X(0)!=0, the case A=B is
contradictory (arbitrary root multiplicity), via dR=Q dP+kappa x dy exact
=> Res_gamma(x dy)=0 on the branch, but the direct computation gives
Res(x dy) = -B[tau^{B-A}]X(tau) = -B*X(0) != 0 when A=B.

## Verdict: COLLIDES

Decisive statement: GGV 2016, **Corollary 1.6** (p.5): "If P,Q in L and
[P,Q] = mu in K^x, then there is no edge of the Newton polygon of P with
slope 1." No minimality or standard-pair hypothesis - it applies to every
polynomial Keller pair, exactly our hypothesis class. GGV attribute this
statement itself to Cassou-Noguès [4] ("Newton trees at infinity of algebraic
curves", 2011), reproved by GGV with "the more elementary proof of Makar-
Limanov" [14] ("On the Newton polygon of a Jacobian mate", 2014) - i.e. the
underlying fact plausibly predates this repository's checkpoint by a decade
or more.

## Why this is the same theorem, not a coincidence of wording

1. **Same object.** A support edge of H(P) with slope 1 and a Puiseux branch
   of a level curve {P=c} at infinity with x=tau^A X(tau), y=tau^{-B} and
   A=B are dual under standard Newton-Puiseux-at-infinity correspondence:
   along such a branch, x^i y^j ~ tau^{Ai-Bj}, and the dominant (most
   negative-power) support monomials of P along the branch are exactly the
   points of H(P) achieving the extreme value of Bj-Ai, i.e. the face of
   H(P) with outer conormal (-A,B) - an edge of DIRECTION (B,A), i.e. slope
   A/B. A=B <=> slope exactly 1. GGV's own construction (Proposition 1.4)
   builds exactly such a root-branch eta of P from an edge direction (rho,
   sigma) in Dir(P), confirming the duality is the one GGV themselves use.
2. **Same method.** GGV's proof is an exact-differential/zero-residue
   argument in the Laurent-Puiseux ring, not a coincidence of conclusion
   only:
   - Lemma 1.1 (p.3): if Dy(g)=Dx(f) and g in Im(Dx), then g dx + f dy is
     exact (has a Laurent-series primitive H).
   - Theorem 1.5 (p.4): applies this to g:=J~-Q Dx(P), f:=-Q Dy(P), where
     J~ is built from [P,Q] so that for a global constant-Jacobian pair
     J~ reduces to mu*y exactly (shown in the Corollary 1.6 proof, p.5).
     The exactness forces evaluating the leading form of J~ at any root eta
     of P coming from a slope-1 direction to be 0 - i.e. a formal-residue
     vanishing statement (their `Coef_{x^{-1}y^0}` is literally a residue
     functional on the Laurent series ring).
   - Corollary 1.6 specializes: with J~=mu*y identically, that same
     vanishing forces lambda*mu*x^{-1} = 0, contradiction for mu!=0.
   Our checkpoint-13 route: dR=Q dP + kappa x dy exact (polynomial primitive
   R, A_F built from explicit integrals) => on a branch of {P=c}, dP=0
   identically, so d(R|branch)=kappa x dy|branch exactly; Res of an exact
   differential of ANY Laurent series in tau is always 0 (elementary:
   coefficient of tau^{-1} in f'(tau) is 0*[tau^0]f(tau)); hence
   Res_gamma(kappa x dy)=0, contradicting the direct A=B computation. This
   is the SAME mechanism (exact differential forces zero formal residue,
   applied to kappa times one coordinate's differential) specialized to the
   global polynomial ring rather than the local Laurent-Puiseux ring GGV
   works in - GGV's Theorem 1.5/Lemma 1.1 machinery is essentially a
   local-ring version of checkpoint-13's dR identity, and Corollary 1.6 is
   essentially checkpoint-13 Part 1's theorem.

## What is and is not independently confirmed

- Read directly, in full, with proofs (for internal verification, not for
  reproduction): Lemma 1.1, Proposition 1.2, Remark 1.3, Proposition 1.4,
  Theorem 1.5, Corollary 1.6 - GGV pp.3-5. This is QUOTED-CHECKED,
  primary-text status.
- NOT independently read: Cassou-Noguès 2011 [4] or Makar-Limanov 2014 [14]
  - neither PDF is in `literature/`. The claim that the slope-1 exclusion
    predates GGV rests entirely on GGV's own citation (GGV p.2: "we need the
    following result of [4]: The support of a component of a Jacobian pair
    cannot have an edge with slope 1. In the first section we generalize
    this result, using the more elementary proof of Makar-Limanov in
    [14]."). If an exact priority date or exact hypothesis match to [4]/[14]
    is needed, those two papers must be fetched and read; this note does not
    establish more than what GGV states about them.
- NOT independently re-derived here: the edge<->branch duality argument
  above (point 1) is standard Newton-Puiseux-at-infinity theory and is used
  implicitly by GGV themselves, but no formal side-by-side computation
  translating GGV's (rho,sigma)/en/ell notation into our (A,B)/tau
  parametrization was carried out symbol-by-symbol. This is the one gap
  that keeps this from being a fully checked identity rather than a
  strongly-evidenced collision.

## Consequence for checkpoint-13 and the RNS route

Checkpoint-13 Part 1 ("Native slope-one sector closes", INDEPENDENT-PASS)
should be treated as recovering PRIOR ART (Cassou-Noguès/Makar-Limanov/GGV),
not as a new theorem, pending the one translation gap above. This does not
weaken the checkpoint's correctness or its role in the RNS route (checkpoint-
13 Part 3's A<B / A>B case split and equation (3), and Part 2's automorphism-
invariance argument (2), are NOT found anywhere in GGV 2016 - those go
beyond Corollary 1.6). It does mean any claim of NOVELTY for the bare A=B
exclusion needs to cite GGV 2016 Corollary 1.6 (and, through it, [4],[14])
rather than presenting it as originating in this repository. Heitmann's own
weaker slope<=1 result (HEIT90-P113, already imported, minimality-dependent)
is superseded by GGV's slope<1 (Corollary 1.6, minimality-free) for the
literal edge-slope question; this resolves HEIT90-P113's caveat about the
residue method "closing slope exactly one."

Sections 2 and 3 of GGV 2016 (the A'_0 restrictions, R2-R5 in
`00-restrictions.md`) contain NO further residue or exact-differential
argument on branches of slope != 1 - they use algebraic/combinatorial
constraints on the direction (rho,sigma) and the pair (G,R) with [G,R]=R^i
(Lie-bracket power relations, in the spirit of Heitmann's Lemma 1.2 already
imported as HEIT90-L12), not per-branch residue vanishing. So the PARTIAL
overlap is confined to R1/Corollary 1.6; R2-R5 bear on the corner list
(item 2) but do not touch the slope-one closure's method.
