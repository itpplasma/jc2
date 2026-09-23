# Quadratic retained deformations of the hostile submersion

23 September 2026. AUTHOR-PROOF, unreviewed. Base commit
`7e9f1db64f242a8872d14a2663e8136d46a5027a`.

## Exact implication and novelty

On S={z²−1=4x²w}, let p be a nonzero squarefree polynomial of degree
at most four, with p(1)p(−1) nonzero. Let q be a nonzero polynomial of
degree at most two, and let h have degree d>=5. Then

    F=x p(z)+h(z)+w² q(z)

has an actual critical point with x nonzero. Consequently it has no
regular nonzero-constant-bracket mate. Its two retained restrictions are
h(±1)+w²q(±1), so both have degree two when q(1)q(−1) is nonzero.

This includes every nonzero quadratic-profile correction w²q(z) of the
reviewed hostile submersion, and arbitrary compensations x r(z) which
leave p=f+r squarefree of degree at most four and nonzero at ±1.
Here f=1+(z²−1)²/16 and the original h has degree seven and h'=z²f.

The predecessor mixed-rectangle theorem requires constant extreme
coefficients; these fail already for the original x f(z)=x+x⁵w².
Odd q gives genuinely z-dependent mixed terms, beyond the additive and
mixed-rectangle presentations. This is a critical-point theorem, not
merely a rational-mate exclusion. No claim of novelty modulo arbitrary
surface automorphisms is made. PLAN F, atlas G, registry rows 371–375,
and the predecessor proof and review were checked. The original carrier
is S; the consumer is the regular bracket-one search. The checkpoint is
an exact complete-polar zero count, not a finite coefficient scan.
Owner: f_hostile_deformation_low. General compensations involving other
x,w powers, nonsquarefree p, and larger q remain OPEN.

## Chart and shared simple roots

Put t=(z²−1)²q/16. On x nonzero, (x,z) are regular coordinates and

    F=x p+h+t/x⁴,
    F_x=p−4t/x⁵,       G=F_z=x p'+h'+t'/x⁴.

If r is a common root of p and t with t'(r) nonzero, the entire line
z=r is polar. On it G=0 is equivalent to

    p'(r)x⁵+h'(r)x⁴+t'(r)=0.

Its leading and constant coefficients are nonzero, so it has a nonzero
complex root. This gives an actual critical point. Since p(±1) is
nonzero, common roots can only come from q.

We may therefore suppose there is no such shared simple root. The only
remaining possible common root is a double root r of q; there is at
most one. The squarefreeness of p makes its multiplicity in p one.

## The normalized polar curve

Consider the projective smooth curve C with function field

    C(z)[x]/(x⁵−4t/p).

This is a field of degree five over C(z): at z=1 the order of t/p is
2+ord_1(q), an integer between two and four, hence is not divisible by
five. A rational function with this valuation cannot be a fifth power;
for prime degree five over C, the binomial is irreducible.

Away from zeros of pt and infinity, this curve is the actual polar
curve on x nonzero. Analyze every potentially omitted place.

* If t has a root of multiplicity k and p is nonzero there, then
  1<=k<=4. For a local order e=ord(z−r), ord(x)=ke/5. The orders of
  x p' and h' are nonnegative, while
  ord(t'/x⁴)=(k/5−1)e<0. Thus G has a pole.
* If p has a root and t is nonzero there, squarefreeness gives
  ord(x)=−e/5. The term x p' has a pole; h' is regular and t'/x⁴
  has positive order or is zero. Thus G has a pole.
* At the possible shared double root r of q, write p=a(z−r)+... and
  t=b(z−r)²+..., with ab nonzero. There is one place above r, with
  ord(x)=1 and ord(z−r)=5. The relation gives
  t'/x⁴=(a/2)x+terms of order at least six, and x p'=a x+
  terms of order at least six. Consequently

      G=h'(r)+(3a/2)x+terms of order at least five.

  If h'(r) is nonzero this is not a zero; otherwise it is a zero of
  order exactly one. This is the only possible omitted zero.

All finite places with p and t nonzero have x finite nonzero, hence
finite w=(z²−1)/(4x²), and are actual chart points. No other omitted
finite places exist.

## Infinity forces more zeros than can escape

Let l=deg p, T=deg t=4+deg q<=6, and let e be the pole order of z at
any place over infinity. Then ord(x)=−(T−l)e/5. If p' is nonzero, the
pole order of x p' is

    ((T+4l)/5−1)e <= (17/5)e.

The same upper bound applies to t'/x⁴ (indeed its order gives exactly
the displayed expression). For l=0 the first term vanishes and the
second still obeys the bound. Since d−1>=4, h' has strictly greater
pole order (d−1)e; cancellation is impossible. Thus G has a pole of
order (d−1)e at every infinite place. The sum of e over these places
is five, the degree of C over the z-line. Its total pole degree is
therefore at least 5(d−1)>=20.

A nonzero rational function on a smooth projective curve has equal
total zero and pole degrees. At most one of these zeros can occur at
an omitted finite place, and none occur at infinity. Thus G has an
actual zero in the x-nonzero polar chart (in fact at least 19 counting
orders). At this point F_x=F_z=0, proving the theorem.

## Limits and controls

The original q=0 hostile control is critical-free; nonzero q is essential.
The proof explicitly allows zeros escaping to the surface boundary at
infinity and bounds their total multiplicity; simply claiming all omitted
points are poles would be false for double q sharing a p-root.

This uses the precise two-dimensional chart of S and a finite degree-five
polar curve. It makes no dimension-free Keller assertion and supplies no
adapter from an arbitrary plane Keller pair. The unrestricted target and
the universal submersion boundary-degree statement remain OPEN. No
computer search or unit-ideal certificate is asserted or needed for this
class-wide proof; there is no submersion candidate to certify.
