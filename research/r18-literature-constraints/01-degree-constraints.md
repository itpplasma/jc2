# Published degree constraints, applied to the RNS survivor

17 September 2026. Status of the imported statements: QUOTED-CHECKED, read in
the primary text of `literature/ggv-2017-shape.pdf` (arXiv:1401.1784v3) and
`literature/gghv-2022-degree.pdf` (arXiv:2204.14178v1). Status of the
derivation below: AUTHOR-PROOF, elementary. Checker:
`constraints.py`, 21 exact checks, independent oracle for every enumeration.
Terminal verdict: OPEN.

## 1. What the sources actually say

GGV 2017 define, with `v_{1,1}` the total-degree valuation,

    B = min gcd(v_{1,1}(P), v_{1,1}(Q)) over all counterexamples (P,Q),

and give an elementary proof of Heitmann's `B >= 16`. Their abstract states
`gcd(deg P, deg Q) != 2p` for any prime `p`, and their introduction states the
sharper `B = 16 or B > 20`, obtained from their divisibility criterion for
regular corners (their Theorem 7.6).

**The quantifiers differ and must not be merged.** `B >= 16` bounds the minimum,
hence every counterexample: `gcd >= 16`. `B = 16 or B > 20` constrains the
minimum only; it does not say that an individual counterexample cannot have
gcd in `{17,...,20}`. The checker enumerates both readings separately.

GGHV 2022 list every pair `(deg P, deg Q)` with `max < 125` for a hypothetical
counterexample and discard all of them except `(72,108)` and `(108,72)`, which
raises Moh's bound from 100 to 108. GGHV also record that Moh's exclusion up to
degree 100 was obtained **using approximate roots of polynomials in two
variables**.

## 2. The identification

U5 note 02: for a non-affine Keller pair with ordinary degrees `d,e` and
`g=gcd(d,e)`, the leading forms are `alpha H^r`, `beta H^s` with `r=d/g`,
`s=e/g` and `deg H = g`. RNS normalizes `H = x^u y^v` with `U,V` inside the
closed rectangles minus the northeast corners, so every lower monomial has
total degree at most `r(u+v)-1`, giving

    deg P = r(u+v),   deg Q = s(u+v),   gcd(deg P, deg Q) = u+v

because `gcd(r,s)=1`. No minimality hypothesis is used: the bounds above are
quantified over all counterexamples, and the RNS survivor is one.

## 3. Consequences

    u + v >= 16,            (Heitmann via GGV)
    u + v != 2p,            (GGV, for the gcd)
    u + v composite,        (Abhyankar-van der Put-Heinzer-Sathaye 1994, Thm 3.6)
    max(r,s)(u+v) >= 125  or  (deg P, deg Q) = (72,108).   (GGHV)

The third is PER-PAIR, not a statement about the minimum: its hypothesis is
that neither degree divides the other, which holds for us because `gcd(r,s)=1`
with `r,s>1`. With `u+v >= 16` it removes 17, 19, 23, 29, 31, ... The allowed
gcd values below 60 are 16, 18, 20, 21, 24, 25, 27, 28, 30, 32, 33, 35, 36, 39,
40, ...

Checked consequences (`constraints.py`):

- Every parameter point of the finite CAS corpus - `(u,v) = (1,2), (2,3),
  (3,2), (4,6)`, i.e. `u+v` in `{3,5,5,10}` - is excluded for **every** `(r,s)`.
  The 1005 certificates remain valid fixed-system computations and a valid test
  of the compiler; they are not evidence about JC2.
- `(32,48)`, that is `g=16, r=2, s=3`, is excluded. The repository's standing
  `(32,48)` near-Keller control keeps its role as a control on `J_11=0`, but it
  is not a possible counterexample shape.
- `(72,108)` survives, and in RNS coordinates it is exactly `g=36, r=2, s=3`,
  hence `u+v=36` with `u != v`. This is the unique surviving shape below max
  degree 125 and the natural first target for any exact search.
- The smallest surviving shapes by degree sum are `g=18,(r,s)=(2,7)`;
  `g=19,(2,7)`; `g=25,(2,5)`; `g=16,(2,9)`; `g=16,(3,8)`; `g=18,(3,7)`.

## 4. What this does not give

These are necessary conditions on a counterexample's degrees. They do not
exclude the survivor, do not bound `u` and `v` separately, and do not touch the
RNS equation itself. Their value is that the search space is now bounded below
and the exact-search lane has a target list instead of small-parameter sweeps.

## 5. The open identification, and why it matters most

GGV report that in Heitmann's Theorem 2.24 the two smallest possible regular
corners are `(D,E) = (12,4)` and `(15,6)`, and that `D+E` is the gcd of the
total degrees. Our `H = x^u y^v` has `u+v` equal to that same gcd. If the
regular corner `(D,E)` is our `(u,v)` - which the shapes make plausible, both
having unequal entries summing to the gcd - then the survivor's `(u,v)` is
restricted to an enumerable published list beginning `(12,4)` and `(15,6)`,
which would be a far stronger constraint than anything in section 3.

Settling this requires Heitmann 1990, which is paywalled and has never been
read here. **This is the highest-value item in the R18 queue.** Until it is
settled, no argument may assume the identification.

## 6. Relation to the approximate-root ansatz

GGHV record that Moh's degree exclusion used approximate roots. The ansatz of
`docs/critical-review-20260917.md` section 4 therefore uses the tool that
produced the strongest published degree results - which is both encouraging and
a warning: in fifty years that tool has produced bounds, not a proof. The
ansatz's only claim to be more than a repetition is the combination with two
inputs those attempts did not have, R17 normal-cofactor rigidity and the
escaping-branch consumer.

The ansatz algebra is no longer a hand derivation. `constraints.py` verifies
symbolically, for `(r,s) = (2,3), (2,5), (3,4), (3,5)`, that with
`P = D^r + R` and `Q = beta D^s + S` for an actual polynomial `D`,

    J(P,Q) = D^(r-1) [ r J(D,S) + s beta D^(s-r) J(R,D) ] + J(R,S),

that `J(P,Q) - J(R,S)` is divisible by `D^(r-1)` in the polynomial ring, and
that `J(G^k,Q) = k G^(k-1) J(G,Q)` vanishes on `G=0`, which is the no-exact-power
lemma. The remaining obligations are unchanged: `deg S <= e-g`, the
face dichotomy, and closing the two-sided degree inequality.

OPEN
