# Proof review: one level curve and a mixed-sign missing prime

Independent hostile review of `result.md` (base 51d06110a), proof lens.
Reviewer checks: `review_proof_check.py`, log `review_proof_check.log`
(sympy, exact except the root-escape test, under one minute).

## Verdict: REPAIR

The constructions are correct, but the refutation is stated too broadly.
The flagship does not carry every single-curve datum of a Keller level curve.
Row A2 of the restriction library holds for a noninvertible Keller pair in
EVERY polynomial source frame. The reviewed node TARGET_INFINITY_SOURCE_GAP_20261007
says "every target-infinity prime and every original polynomial source frame
has m>=2e+2", and its packet says "In ANY polynomial source frame". The
Family II curve violates A2 in its own defining frame (x,y). So the claim
that A2 "holds" on the control is true only in the hand-picked frame
X = x+y^2, which raises the degree from 24 to 45.

The refutation stands for single-curve laws whose hypotheses either do not
depend on the frame (genus, punctures, T|C etale of degree mu, an exact
residue form, the Hurwitz, adjunction, conductor and Theta identities, the
curve forms of B1-B4, G1-G3 and B16) or are read in one chosen frame. It does
not reach a law that may use the degree bounds of A2 in every frame, for
example in a frame that minimizes the degree. Every curve in the packet's
families violates that law (see 1 below).

## 1. First invalid step: Proposition 2 and its use of row A2

Notation as in `result.md`: d is the degree of the plane curve, mu = deg(T|C),
and at a T-polar place p of the curve, e_W is the pole order of T and
m_W = max(-v(x), -v(y)).

*Why A2 is a single-curve law in every frame.* Let sigma be any polynomial
automorphism. Then (P o sigma, Q o sigma) is again a noninvertible Keller pair
with the same mu and the same target, and the same generic target line H works.
The ledger's transversality argument (a generic line meets each W at f_W points
of index e_W) identifies e_W with the pole order of T on the curve and m_W with
the curve's source pole order. So every generic Keller level curve satisfies
m_p >= 2e_p+2 at every T-polar place and deg C >= 2 deg(T|C)+5, in EVERY
polynomial coordinate system. This reads only C in C^2 and T restricted to C.

*The control fails it.* Family II, frame (x,y), on C_t: at x -> zeta
(x-zeta = sigma^3), v(y) = -(3m0+1) and v(T1) = -(3m0-2). Hence

| m0 | d_xy | mu | 2mu+5 | m_W | e_W | 2e_W+2 |
|---|---|---|---|---|---|---|
| 2 (flagship) | 24 | 12 | 29 | 7 | 4 | 10 |
| 3 | 33 | 21 | 47 | 10 | 7 | 16 |
| general | 9m0+6 | 9m0-6 | 18m0-7 | 3m0+1 | 3m0-2 | 6m0-2 |

Both inequalities fail for every m0 >= 2 (reviewer log, and the author's own
`family2.log`: "xy: v=(0, -7) m=7", "d_xy=24"). m0 = 1 has mu = 3, which row B2
excludes. **A2 in every frame together with B1-B4 therefore removes every
Family II curve.** Family I fails the same way in its frame (x,y) ((3,3):
d = 15 < 17; (4,4): d = 24 < 29 and m_W = 4 < 8; `fibre_check*.log`), and it
also fails C2 at its E_zeta. S5 fails as well (d = k+1 < 2k+3, m_W = k < 2k).
The unsheared seeds have the same (x,y) data as Family II and fail too.

Consequences for the text:
- "carry every single-curve datum of a Keller level curve" (Verdict) and
  "Any law about one level curve therefore holds on the control" are false.
- P2's "even combined with the single-curve forms of rows A2 ..." is
  unsupported. Its hypothesis "embedding in a fixed polynomial frame" is not a
  real restriction: any law proved for all Keller level curves in their own
  frame holds in every frame, so a counter-model must satisfy it in every frame.
- "A valid law must read more than one member" (located term, Lemma 3) is not
  supported by these controls: a law that reads one member in all its frames
  already removes them. Whether such a law removes the PROFILE is open.
- AFTER, "Do not retry a curve law for these profiles unless it consumes one
  of the inputs of Lemma 3": add "or uses the frame-universal degree bounds of
  A2". This is also the frame-minimization that CLAUDE.md requires before a
  profile is treated as real. The author went to a higher-degree frame.
- The reduction of ledger (8) to B - mu >= h does not depend on the frame and
  stays valid. The control refutes (8) with h > 6 at this profile only for
  proofs that do not use A2 in other frames.

## 2. "Exactly one missing prime" is false for the pair

The pair (h1,T1) has further missing primes that the h-pencil cannot see.
On {x^3 != 1}, with u = (x^3-1)^m0 y + 1 (a bijection in y), the system
h1 = eps, T1 = s implies s^3(x^3-1)^(3m0-2) = eps^(3m0-2) R^3. For m0 = 2 it is
equivalent to s^3(x^3-1)^4 = eps^4 R^3 with u = s(x^3-1)/(eps R), which has
12 = mu roots in x. As eps -> 0, all of them tend
to cube roots of unity with |x - zeta| ~ eps and |y| ~ eps^(-2): measured
9.2e-4, 9.2e-6, 9.2e-8 and 7e4, 7e8, 7e12 at eps = 1e-2, 1e-4, 1e-6.

So {h = 0} is a nonproper component. Above it lie three missing primes E_zeta
with e = 1, f = 3m0-2, v(x-zeta) = 1 and v(y) = -m0. They are mixed-sign in
the translated frame (x-zeta, y), and Theorem B holds there (1 > 1-m0). They
are invisible on C_t because the lines h = t and h = 0 meet only at [0:1:0].
The flagship has exactly one missing prime MEETING C_t. The Verdict, the
F2-fibre claim ("exactly one missing prime E") and AFTER ("one mixed-sign
missing prime") must say so. This supports the author's "located term"
(defects on {phi(h) = 0}), but it changes the stated profile of the pair.

## 3. Claims re-derived

- **L1 PASS.** J = y^c(G'S - cGS') and G'S - cGS' = -GL, re-derived by hand.
- **F2-construction PASS.** The x^N-coefficient of L is
  3[(N-3m0)r_(N-2) - (N+1)r_(N+1)] and the constant term is -3, so deg R = 3m0-2.
  h0 o alpha = u^3(x^3-1), and h1^(m0-1)(T0 o alpha) = R u^(3m0-2), so
  J = 3h1^m0. Exact check for m0 = 1, 2, 3.
- **F2-fibre REPAIR (wording only).** Re-derived: C_t is isomorphic to
  u^3(x^3-1) = t, a cyclic triple cover, so g = 1 and r = 6. On C_t,
  dT = -t^m0 dx/(u^2(x^3-1)^(m0+1)), which gives e = 3m0 at E and
  e_W = 3m0-2 at W. Hurwitz: 0 = -2mu + 3(3m0-1) + 3(3m0-3). Also re-derived:
  v_E(x) = -1, v_E(y) = 3m0, the conductor sums 504 = 2*252 (xy) and
  1890 = 2*945 (XY), and the XY values m_W = 6m0+2, d = 18m0+9. Repair the
  "exactly one missing prime" wording (section 2) and record that the (x,y)
  frame fails A2.
- **F1 PASS** for what is claimed (genus formula, r and mu re-derived from the
  cyclic c-fold cover; E_zeta monomial, e = a-M). At m = 1 the place is
  balanced (shear_variants.log), which is consistent with the claim.
- **P2 REPAIR**, see section 1. The tautological core (a law whose hypotheses
  C_t satisfies holds on C_t) is valid. The list of rows that "hold" is not.
- **L3 REPAIR (minor).** (a) and (c) are correct. (b) is correct as stated in
  result.md, for (h',T') a linear change of (h,T). The Verdict bullet "exact
  residue forms on the generic members of two pencils force J constant" is
  false without that tie: h = x, T = xy, J = h; the pencil y with primitive -x
  is also exact. (d) is true, but "dT vanishes on the smooth locus" needs the
  order count on a multiple component g^k: there J vanishes to order kj >= k > k-1,
  which forces T to be constant along g = 0. "Theorem B is not a single-curve
  statement: the unsheared seeds have e=a-M" is overstated, because the seeds
  fail A2 in their frame. Say instead that Theorem B does not follow from
  smoothness, etaleness, constant J|C and the curve identities.
- **S5 REPAIR (scope).** The identity is re-derived by hand:
  J = (k-1)u^(k-1)x^(k-1) with u = 1+x^(k-1)y, and there are no critical points.
  But the curve fails G3 (genus 0), B16 (2 punctures) and A2 (d = k+1 < 2k+3).
  So "single-curve data plus a pencil without critical points" should read
  "smoothness, etale T, constant J|C plus a pencil without critical points".
- **OPEN1 PASS.** Add: a control that satisfies A2 in every polynomial frame.

The reviewer also verified C2 at the flagship E in EVERY mixed polynomial
frame (u,w) with v(u) < 0 < v(w), not only the two frames the author checked.
Because e = A(v_E) (v_E(J) = 0, constant frame Jacobian), e >= a'-M', with
equality iff v_E is monomial in (1/u, w). Monomiality would force every
monomial of y(u,w) to contain w, hence w = lambda*y and u = alpha*x + p(y),
and then the residue of u^(3m0)y would be the constant -alpha^(3m0), a
contradiction. Not checked by anyone: C1 (not balanced), C3, and the clause
"v(x)=0: nonconstant residue impossible" of C2 in all frames.

## 4. BEFORE/AFTER and win gate

BEFORE = AFTER for the surviving class is correct: no restriction is claimed.
The win-gate claim "decisive refutation of a serious bridge" is valid only for
the narrowed bridge: single-curve laws that do not use A2 in every frame. The
plane-curve route GM-03 in its natural form, which uses the degree d of one
level curve in a degree-minimizing frame, is not refuted. Every control in
the packet already violates the reviewed bound d >= 2mu+5 there. To restore
the broad claim, construct a control whose level curve satisfies A2 in every
polynomial frame, or prove that one exists.
