# Odd-surface polar checkpoint

Author-only checkpoint, 22 September 2026. No independent review or authority
promotion is claimed. Base HEAD when researched:
`102953b37276795ee956ff39a21d1622d669b6cb`.

## Decisive scope correction

On the original surface S: x²w=v(v−1), consider
F=p(w)+x A(w)+β(2v−1), β≠0, deg A=e>deg p=d≥2.
The entire class already has no rational Poisson mate by the **general
reviewed Theorem VL**, although its normal form fails the sufficient entrance
guard of Corollary VL-B. The claimed novelty beyond VL is false.

Indeed minimal denominator clearing in C(x)[v] is m=2e−1, not 2e.
With q=v(v−1),

    H=x^(2e−1)F
     =sum_j p_j x^(2e−1−2j)q^j
      +sum_j A_j x^(2e−2j)q^j + βx^(2e−1)(2v−1).

All exponents are nonnegative, since e>d. Its v-degree is N=2e,
highest coefficient a_e∈C*, and H(0,v)=a_e q^e. The bracket has
{x,v}=x², so h=2 and D=0. VL's infinity inequality is
2e−1<2e; its zero-fibre inequality is 2e−1>e (e≥3); its nonzero
leading-root guard is vacuous. Every geometric generic fibre component has
positive genus and F has no rational mate with nonzero constant bracket.
No field extension or source adapter is used. Neither gcd(A,p')=1 nor
β≠0 is needed for this application. The generic-genus conclusion does not
assert that F has an affine critical point.

Dependencies read: `danielewski-all-degree-time-obstruction/variable-leading-onset.md`
Section 1 and its `review-variable-astra/review.md`; retained-line and
affine-separated scoped reviews; `cas-mixed-surface-pairs-low/review-astra/review.md`.
Paths in this paragraph are siblings under research/autonomous-20260922.
These prior reviews are reused, not reopened.

The class is outside affine separation A0(x)H0(v)+B0(x): its highest-v
coefficient is a_e x^(1−2e), whereas its v coefficient contains the
nonzero x⁰ term 2β. All other contributions to that v coefficient have
strictly negative x-degree. Their ratio cannot be constant. This scope
fact does not remove the general VL exclusion above.

## Exact polar reconstruction and exceptional fibres

Put z=2v−1 and use S: z²=1+4x²w. On D(x), differentiating in (x,z)
gives the critical equations

    E=xB−2wp'=0,   Q=(1+4x²w)(p'+xA')²−4β²x⁴=0,
    B=A−2wA'.

For β≠0 and x≠0, Q forces T=p'+xA'≠0. Conversely E=Q=0
reconstructs the unique z=−2βx²/T, including the unsquared gradient
equation; there is no missing sign condition.

On w p' B≠0, put x=2wp'/B. Then T=p'A/B and
Q=p'^2 N/B^4, where

    N=A²B²+16w³A²p'²−64β²w⁴p'².

N=0 forces A≠0. Thus this localized eliminant is exact in both directions.
Its degree is 4e: the other two term degrees are 2e+2d+1<4e and
2d+2<4e. This degree alone does not bound the discarded-root budget.

Here is the complete set-theoretic exceptional accounting, assuming
gcd(A,p')=1:

* On x=0, the coordinates (x,w) are local parameters and dF=A(w)dx+p'(w)dw;
  hence there is no critical point.
* At w=0 in D(x), E=xA(0). If A(0)≠0, there is no critical point and
  N(0)≠0. If A(0)=0, then p'(0)≠0 and
  (p'(0)+xA'(0))²−4β²x⁴ has nonzero constant term and degree four.
  It has a nonzero root, giving an actual critical point by reconstruction.
* At w≠0, p'≠0, B=0, E cannot vanish for finite x. Such a point is an
  N-root precisely when A²=4β²w; these roots are entirely spurious.
* At w≠0, p'=0, B≠0, N=A²B²≠0 and E cannot vanish in D(x).
* At w≠0, p'=B=0, gcd gives A≠0 and A'=A/(2w)≠0.
  The remaining equation is A'²+4x²(wA'²−β²)=0. It gives actual critical
  points exactly when A²≠4β²w. Under equality there is no solution.

This accounts for points, not an upper multiplicity bound. For the resonant
cases put φ=A²/(4w). Since φ'=−AB/(4w²), one has

    N=16w⁴ [φ'²+4p'²(φ−β²)].

At a nonzero resonant B-root, let m=ord B≥1 and n=ord p'≥0.
Then ord(φ−β²)=m+1. If m<2n+1, ord N=2m; if m>2n+1,
ord N=2n+m+1. At equality m=2n+1 the two leading terms can cancel;
no asserted universal bound applies there. If p'=B=0 but the point is
nonresonant, it already supplies an actual critical point; the displayed
identity remains the exact local equation regardless of cancellations.

## First exact resonance defeating the naive bound

Take β=1, p=w²/2, and

    A=2+(w−1)−5(w−1)²/4+(w−1)³.

Here gcd(A,p')=1, e=3>d=2, B has a simple root at w=1,
A(1)=2, p'(1)=1. Nevertheless

    N=−304(w−1)³+O((w−1)^4).

Thus the tempting multiplicity estimate ord N≤ord B+1=2 is false.
The checker's independent defining-surface-gradient ideal proves there
is no actual critical point over w=1, even before restricting to D(x).
This is a spurious triple root, not a surface submersion example.

`check.py` uses exact rational arithmetic, checks the displayed eliminant
and jet, and independently computes all 2×2 minors of (dH,dF), H=z²−1−4x²w.
The ideal also contains w−1, with lex variable order z,x,w over QQ.
Positive, negative, and deliberately mutated behavioral controls are included.
The first checker run failed because x²+x was incorrectly proposed as a
negative control: it has critical points at x=−1/2. That invalid control
was removed; the final mutation is N↦N+1, which removes the resonant root.
The final checker exits zero, with output retained in `check.log`.

## Remaining gap and stop

The proposed critical-point proof still lacks a global bound on resonant
eliminant multiplicity, or another proof that an admissible root remains.
The general surface-submersion question remains open. This sector should
not receive further mate-exclusion work without a changed hypothesis:
the reviewed general VL theorem already excludes it. No unrestricted
surface-pair exclusion, JC2 theorem, source normalization, or literature
novelty is claimed. The checkpoint tests the named multiplicity mechanism
and corrects the candidate's scope; it does not extrapolate finite samples.
