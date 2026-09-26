# Independent review: R4 double-plus-chain passport

24 September 2026. Reviewer: fresh independent audit.
Verdict: **PASS-WITH-SCOPE**.

## Frozen inputs and scope

Reviewed the packet in `freeze.json` at base
`64d9bb08ad73d5e51ca739b196fe63312561f139`, patch SHA-256
`95397f65109a41ba5f49f19112b3194a76988d1aed0e8ea4ff5dbe06a738a479`.
The patch digest, all four packet-file hashes, and all 20 dependency hashes
match the manifest. I ran the frozen `check.py`; it exits 0 with four away
labelled survivors, two through labelled survivors, and exact algebra checks.

The reviewed claim is only that the actual original-plane R4 carrier with
`(a,b,s,n)=(2,1,0,4)` is impossible. The proof retains the same polynomial
mate, the same smooth proper normalizer `Z`, the actual disjoint missing
primes `E,E'`, and their actual residue maps `u|E=w^4` and `u|E'=U(z)`.
It does not promote the four-double passport or close R4/JC2.

## Audit

The source constraints and finite exhaustion are complete at the stated
carrier. On each labelled terminal, the one-pole polynomial map has degree
`m=2k+n`: an ordinary `E` point has ramification contribution two, an
ordinary `E'` point contribution one, and the exceptional terminal node
contributes its stated baseline (with its local mate order handled
separately). In a nonzero chain the two `E'` nodes lie at its ends; in the
zero chain the E-node joins the order-6/order-2 components and the E'-node
joins the middle to the third component. This gives the stated terminal
contributions without counting a node as an ordinary critical point.

The marked stabilization is the same construction as in the reviewed
two-chain proof. On a two-component double fibre its component degrees for
`L=omega_(Z/A1)(P_1+P_2+P_3)` are zero and one; on a chain they are zero,
one, zero. The fibrewise normalization sequence gives `h0=2`, `H1=0`, and
basepoint freeness. The three marked sections trivialize the resulting
P1-bundle. The pullback of a marked target section consists of its polar
section and the terminal components carrying that label, each with
coefficient one: generic-fibre degree fixes the horizontal coefficient,
and `C^2=-1`, `P_i.C=1` fixes the terminal coefficient. Thus the two
actual maps `t|E` and `t|E'` have precisely the stated finite labelled
fibre counts. They are nonconstant by the generic-fibre isomorphism and
preserved degree-four residue fields.

For any nonconstant rational map on `A1`, its three completed fibre counts
are the degree, with at most the single label attained at domain infinity
losing count on restriction to `A1`. Therefore the positive maximum is
attained at least twice. Applying this independently to `K` and `N`, and
allowing equal pole orders with distinct labels, exhausts the terminal
choices. The away-chain odd triples are exactly `(1,1,9)`, `(1,3,7)`,
`(1,5,5)`, `(3,3,5)`; the zero-chain role triples come from all six
nonnegative distributions of two ordinary `E'` points. The supplied finite
enumeration then leaves precisely the three symmetry classes in the proof.
I checked the endpoint/node assignments against the `E'` degree-four
fibres; the chain's middle component is not incorrectly counted as a
terminal label fibre.

Each class is contradicted by the actual residue maps:

- For `(1,5,5)`, the degree-three polynomial on `E` has simple zero set
  `{0,a,b}` and one set `{r,s,q}`. Since the four nonzero points are the
  four roots of `w^4=c`, equality of the quadratic and linear coefficients
  forces `q=2(a+b)` and `2ab+(a+b)^2=0`. Opposite or adjacent fourth-root
  pairs give respectively `2ab != 0` or `4ab != 0`, a contradiction.
- For `(3,3,5)`, the degree-two map on `E` gives `d/c=16` or `-4`.
  The two critical parameters of `U` over `c` can be normalized to `+/-1`;
  equality of their values forces its third critical point to be zero.
  Then the actual marked degree-two map on `E'` is
  `1-z(z+1)/2`; its other zero is `-2`, which lies over `u=0`, forcing
  `d/c=8/9`. This contradicts both possibilities.
- For `(6,3,2)`, the `E` map gives `d=-4c`, `c!=0`. The quartic `U`
  normalized at its three critical parameters has the displayed form, and
  its actual labelled `E'` fibres give the rational degree-two identity
  (6). Eliminating its numerator scale without division yields `pC=D`;
  combining with the residual quadratic for `p` gives the displayed
  quadratic reduction and norm `G`. No exceptional case `C=0` is lost:
  the polynomial identity follows by multiplication, and the reduction
  still forces the bracket to vanish. The factor `2lambda-1` is nonzero
  because `c!=0`.

I independently checked the exact resultant/norm identities by replaying
the submitted symbolic equations. Reducing `G` modulo monic `F` gives
`-6(589x^3-1840x^2-4044x+2294)`. Modulo 5, Euclidean remainders are,
up to units, `x^3+4x+1`, `x^2+4x+1`, `4x`, `1`, so the gcd is one.
Because `F` is monic integral, any common positive-degree factor over Q
would have a monic integral factor whose reduction retains its degree;
this proves characteristic-zero coprimality and excludes a common complex
root.

## Controls and scope limits

The nearest generic-mate hostile control is the reviewed exact rational
R4 mate in `research/coord-20260924/r4-global-mate/`: it realizes generic
pole, critical, and cusp-value data, but its residual image normalizes to
P1 minus three points, not the required A1. It therefore shows why generic
critical equations alone do not close the source problem; it does not meet
the actual polynomial residue-map and marked-family hypotheses used here.
The reviewed two-chain proof is the closest passport control: its same
stabilization and divisor formula exclude `(0,2,0,4)` only, and do not
supply the two-double-plus-chain arithmetic proved here. The four-double
passport `(4,0,0,4)` remains outside this argument.

The reviewed Veronese triple-fibre control has a seminormal triple-point
fibre but a singular ambient normalizer; it fails the actual smooth `Z`
carrier used to reduce to node-only passports. None of these controls is an
original-plane Keller source realizing the excluded passport or a
counterexample to the proof.

**FIRST BAD BRIDGE: none found in the frozen scope.**

**CONDITIONAL SUFFIX THAT SURVIVES:** none needed; all three finite
symmetry classes for this passport are excluded. The original-plane
carrier and same-mate assumptions remain essential.

**NON-CLAIMS:** The `(4,0,0,4)` four-double passport, unrestricted R4, and
JC2 remain open. No three-dimensional analogue follows.

**REOPENING CONDITION:** Reopen for a concrete defect in the reviewed
same-source residue adapters, terminal pullback formula, exhaustive
labelled incidence enumeration, or exact critical-value/resultant
calculation; generic-mate controls alone do not change this scope.
