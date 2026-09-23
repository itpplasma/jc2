# Independent review: target automorphisms at nondividing degrees

**Disposition: PASS, with scope.** The reviewed degree lemma is valid for polynomial pairs in one variable over a characteristic-zero coefficient field, under the stated assumption that the two positive degrees are distinct and neither divides the other. Its target is an arbitrary automorphism of the two-dimensional target. It makes no assertion about source-coordinate changes.

## Frozen inputs and source

- Base checkout: `5808ce0a0fff3be9221cfc5b51e5dbba77f22382`.
- Author file: `research/autonomous-20260922/a1-approximate-root-descent-low/result.md`.
- SHA256: `ebffe512d38ab38cbb965811d100d8533f671f24173a8c99e98af49ec3096bc4` (matches the assigned digest).
- Reviewed portion: “Degree lemma” and its stated degree-divisibility consequence only.
- Primary source: Stéphane Lamy, *A geometric proof of Jung’s Theorem*, English translation, Theorems 1–2, PDF p. 1: https://www.math.univ-toulouse.fr/~slamy/stock/jung_translation.pdf . Theorem 1 gives affine/elementary generation over C; Theorem 2 gives it over any field and the amalgamated-product structure. This is exactly the normal-form input needed here. The displayed “affines only at the ends” form follows by reducing the generated word using the amalgamated product and combining adjacent factors in the affine/elementary intersection. The author’s swap-triangular factors are elementary factors composed with the coordinate swap.

## Audit of the degree argument

For an input pair with sorted degrees `(a,b)`, a nonlinear factor `(U,V) -> (V, alpha U+p(V))`, with `deg p=k>=2`, gives degrees `(b,max(a,kb))` unless `a=kb` and leading terms cancel. Initially, the affine input factor yields `(d,N)`, `(N,d)`, or `(N,N)`. The only possible equality `a=kb` is in the `(N,d)` case and says `N=kd`, contrary to the nondividing hypothesis. In the `(d,N)` and `(N,N)` cases the `p(V)` term strictly dominates the other term. Thus the first nonlinear factor produces a strict degree pair with sorted entries at least `(d,N)`; the exceptional `(N,d)` case with `kd<N` simply returns `(d,N)`.

After that first factor, every pair is strictly ordered `a<b`, so `kb>a`; each later nonlinear factor changes it to `(b,kb)`. An affine map of a strictly unequal degree pair has sorted output degrees `(a,b)` or `(b,b)`, since only one input has the higher degree. If there are no nonlinear factors, the initial affine map directly gives the three listed possibilities. This establishes both lower bounds.

The stronger gcd assertion also follows along this reduced word. Initially every output degree is either `d` or `N`. At a nonlinear step, the only way to expose a lower degree by cancellation is the excluded equality `a=kb`; otherwise the new degree is `kb`, a multiple of the prior degree `b`. At affine steps, unequal-degree inputs cannot cancel the unique higher-degree term; when both input degrees coincide, canceling their common top part leaves a scalar multiple of the lower-degree component from the preceding strict pair. Consequently every degree that occurs remains divisible by `gcd(d,N)`. This concerns degrees, not divisibility of all exponents appearing in the polynomials.

## Hostile controls

- Divisible control `(8,4)`: the hypothesis intentionally fails. For example, the tame pair `F=u^8`, `G=u^4` admits the target swap/shear `(G,F-G^2)=(u^4,0)`, so a transformed degree can drop below 8 (with the second coordinate constant). This does not challenge the lemma’s scope.
- Equal-degree leading cancellation: take `F=u^8+u^7`, `G=u^36`. An invertible affine target map can produce `(G,G+F)`, both of degree 36, and then another affine map recovers `(G,F)`. Cancellation exposes degree 8, not an uncontrolled degree: the degree-36 tie arises only after the lower-degree component is retained, and the gcd remains 4.
- Nondividing control `(8,36)`: `F=u^8+u^7`, `G=u^36+u^5` has gcd 4 and neither degree divides the other. Any target automorphism covered by the lemma has sorted degrees at least `(8,36)`, and both degrees remain multiples of 4. The lower terms do not create a cancellation at a nonlinear step because the only degree equality that could do so would require one of the two fixed divisibilities.

These checks agree with the proof and did not reveal a bad bridge. The two-dimensional ingredient is only the target automorphism normal form; the degree reasoning itself also applies to a one-variable degree over a coefficient field. It neither proves inversion nor supplies a Keller-source exclusion.

## Consequence for row 8c

For the reviewed row-8c values `d=8`, `n=4s` with odd `s>=9`, the first case is `(8,36)`: both degrees exceed one, neither divides the other, and their gcd is 4. All target-automorphism-transformed `u`-degrees therefore remain divisible by 4, so target-only polynomial automorphisms cannot produce coprime `u`-degrees. At this precise scope, FA15’s proposed target-only `C_cop` descent is retired. This leaves source-coordinate changes, target membership/integrality, and a joint contradiction involving the Keller/source hypotheses available; none is resolved by this lemma.
