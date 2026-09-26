# The fixed seed under every plane automorphism

22 September 2026. AUTHOR-PROOF; independent review pending. Owner:
`submersion_all_words_max`. Source base
`4325beeadd75a458bee6605cbf735f556a929868`; origin fetched before writing.
Only this research directory is changed.

## The obstruction

Let `(U,V)` be any polynomial automorphism of the complex `(x,w)` plane,
and put

    F=U+U²V²,     S={x²w=v(v−1)}.

If F is a submersion on S, then `deg_w F(0,w)=1`. Equivalently, with
`c=1/4`, the two conditions

    F(x,−c x^−2)=A x^k+B,     A≠0, k∈Z\{0},
    deg_w F(0,w)≥2

cannot hold together. All complex coefficients, affine frames, terminal
affine mixtures, automorphism degrees, and word lengths are included.

The carrier is the actual branch curve of the double cover
`S→A²_(x,w)`. The additional information is the classification below of
automorphism coordinates bounded at either end of that curve. It replaces
the previous word-length induction; it does not use the unreviewed
third-shear checkpoint. Its consumer is the already reviewed retained-line
obstruction, if one seeks a constant-bracket mate for F. No assertion for
arbitrary functions on S or arbitrary plane submersions is made.

## A coordinate bounded along an escaping branch

**Lemma.** Let `(z,y)` be coordinates on a complex affine plane. Restrict
them to meromorphic functions at a place such that z has a pole and y is
bounded. If H is a polynomial coordinate and its restriction is bounded,
then `H=λy+μ` as a polynomial, with `λ≠0`.

Only the plane automorphism generation theorem is imported. Write

    E={(z,y)↦(a z+P(y), b y+c): a b≠0},
    τ(z,y)=(y,z).

Jung's theorem says that E and the affine automorphisms generate every
plane automorphism. Each affine automorphism belongs to E or to EτE,
by elementary elimination of its invertible two-by-two linear matrix.
Translations belong to E. Thus an automorphism completing H admits

    Φ=e_ℓ τ e_(ℓ−1) τ ... τ e_0,     e_i∈E,

where the rightmost factor acts first. Choose such an expression with
the smallest number ℓ of swaps. Every interior e_i, `1≤i≤ℓ−1`,
has `deg P_i≥2`. Otherwise `τ e_i τ` is affine and can be replaced
by an E element or an EτE expression, reducing the number of swaps.
This argument requires only generation; uniqueness of a reduced word
or a conjugacy classification is not being assumed.

Let the original pole order of z be m>0. After e_0 the first coordinate
has pole order m and the second is `b_0 y+c_0`, hence bounded.
For ℓ=0 this proves the assertion immediately.

For ℓ=1, after the swap the coordinates are a bounded affine function
of y and a function with pole order m. The final e_1 has one coordinate
with a pole. Its other coordinate is bounded precisely when P_1 is
constant, in which case it is again an affine function of y with nonzero
linear coefficient.

For ℓ≥2, the first interior nonlinear factor produces pole orders
`d_1 m,m`, with `d_1≥2`. Suppose before a subsequent swap the pole
orders are `r>s>0`. After the swap and an interior factor of degree d≥2,
they become `d r,r`: the polynomial term has strictly larger pole order
than the other summand, so cancellation is impossible. Inductively the
coordinates before the last swap have pole orders `r>s>0`. After that
swap, a constant final P_ℓ leaves orders `s,r`; a nonconstant final
P_ℓ of degree d leaves orders `d r,r`, because `d r>s`. Both
coordinates therefore have poles. This excludes a bounded H and proves
the lemma, including every affine cancellation allowed by Φ.

Apply the lemma to `(z,y)=(w,x)` at x=0 and to `(z,y)=(x,w)` at
x=∞ on the branch `w=−c x^−2`. A polynomial coordinate bounded at
zero is affine in x; one bounded at infinity is affine in w. The pole
orders entering these two applications are respectively 2 and 1.

## The finite end of the seed

The branch restriction of `(U,V)` cannot have both coordinates bounded
at either end: their polynomial inverse would then make x and w bounded,
contrary to their poles. If both have poles, `U²V²` has strictly greater
pole order than U, so F has a pole as well.

Consequently, at an end where F is finite, exactly one of U,V is bounded.
That coordinate must tend to zero. Indeed, a nonzero limiting U with V
unbounded makes `U²V²` unbounded; a nonzero limiting V with U
unbounded makes the same term dominate U. The lemma therefore says that
the bounded coordinate is a nonzero multiple of x at zero, or a nonzero
multiple of w at infinity, with no constant offset.

The other coordinate is a triangular completion. For example, if
`V=a x`, the nonzero constant Jacobian of the automorphism implies that
`U_w` is a nonzero constant, giving `U=b w+p(x)`. The other three
orientations follow by the same derivative argument. This leaves exactly
the following cases.

## Positive branch exponent

If k>0, F is finite at x=0. The first possibility is

    U=a x,     V=b w+p(x),     a b≠0.

Here U has zero order one and V has pole order two, so `U²V²` has a
pole of order two which U cannot cancel. This possibility fails.

The other possibility is

    U=b w+p(x),     V=a x,     a b≠0.

Direct substitution gives

    R=a²x²p(x)²+(1−2a²bc)p(x)+(a²b²c²−bc)x^−2.

Finiteness at zero forces `a²bc=1`. Regardless of the additional
conditions needed for R to be a monomial plus a constant, the retained
restriction is already

    F(0,w)=b w+p(0),

of degree one. The cancellation case is real: `U=w+1,V=2x` gives
`R=4x²−1` and retained restriction `w+1`. It is included, not excluded.
No classification of the remaining one-variable p is needed for the
stated obstruction.

## Negative branch exponent

If k<0, F is finite at x=∞. The possibility

    V=a w,     U=b x+p(w),     a b≠0

fails: U has a pole of order one, while `U²V²` tends to zero, so U
remains uncancelled. The other possibility is

    U=a w,     V=b x+p(w),     a b≠0.

Put `h=p(−c x^−2)`. Then

    R=(−ac+a²b²c²)x^−2
       +2a²b c² x^−3 h+a²c² x^−4 h².

All these exponents are negative, so B=0. If p is nonzero of degree d≥0,
the last summand has a nonzero lowest even exponent `−4−4d`; it cannot
cancel the first summand at exponent −2. The middle summand has a
nonzero lowest odd exponent `−3−2d`. These are two distinct negative
exponents. The even and odd supports cannot cancel each other, so R is
not a monomial. Hence p=0. Thus

    F(0,w)=a w,

again of degree one. In this case R is a permissible nonzero monomial
exactly when `a b² c≠1`; equality would make R constant and is excluded
by k≠0 and A≠0. Together with the positive-exponent case this proves
the theorem.

## Passage from the surface and checks

The fixed plane seed has derivatives `f_U=1+2UV²` and `f_V=2U²V`.
They have no common zero; composing with an automorphism preserves this.
Writing `z=2v−1`, the surface has equation `z²=1+4x²w`. Off z=0 its
projection to the plane is etale. On z=0 its tangent image is the tangent
line of the smooth curve `w=−1/(4x²)`. Thus F is a surface submersion
if and only if its branch derivative has no zero on C*. A nonzero Laurent
polynomial without a C* zero is a monomial. Since the derivative of a
Laurent polynomial has no x^−1 coefficient, integration gives precisely
`A x^k+B` with A and k nonzero. This is the unchanged criterion from
`../surface-submersion-boundary-low/proof.md`, independently passed in
its `review-astra/review.md`.

`check.py` supplies finite corroboration through the defining actual charts

    v=x²t,       w=t(x²t−1),
    v=1+x²t,    w=t(1+x²t).

It computes both chart gradient ideals over Q and does not use the
normal-form lemma, Laurent classification, or endpoint formulas to decide
submersivity. Positive controls include the affine resonance above;
negative controls include nonlinear retained restrictions and the mutation
`U=4w,V=x`, whose branch restriction is constant despite plane
nonsingularity. These exact finite checks do not prove the unbounded
automorphism statement. The separate finite word falsifier was exploratory
and is not a theorem dependency.

Validation: `python3 check.py` exited 0, verifying eight plane seeds and
sixteen actual-chart gradient ideals. The prose checker also exited 0.

The decisive two-dimensional input is Jung generation for polynomial
automorphisms of the plane, applied to the specified branch and this fixed
seed. The argument supplies no conclusion for an arbitrary Keller map,
which is not given to be an automorphism. It makes no inference that would
invert the three-dimensional control of `docs/control-normalization.md`.

## External premise and frozen scope

The imported theorem is Jung generation over C, as stated on page 1 of
Nguyen Van Chau, [A Simple Proof of Jung's Theorem on Polynomial
Automorphisms of C²](https://arxiv.org/pdf/math/0408077v1),
arXiv:math/0408077v1, 5 August 2004. The exact complex-field statement and
its reduction in section 4, page 5, were read; the source's Newton–Puiseux
proof was available in the same six-page text. Only the generation theorem
is used. No result about Keller maps follows by replacing its automorphism
hypothesis with a Jacobian hypothesis. The retrieved PDF has SHA-256
`b2c5815afad9af4c746d723f4a01b7d134834d952e19214d228096b246f15812`.
The E–swap reduction and its bounded-coordinate consequence are proved
above rather than quoted from a normal-form classification.

The full automorphism orbit of this fixed seed is excluded from the
retained-degree-at-least-two search. Unrestricted proposal S, other plane
submersion seeds, genuine v dependence, and unrestricted JC2 remain open.
No independent-pass label, authority update, index change, commit, push,
or formal implementation is claimed by this author. `freeze.json` pins the
proof, checker, unchanged surface dependency, and their new-file patch.
