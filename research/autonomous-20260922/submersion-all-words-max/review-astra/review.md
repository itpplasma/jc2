# Independent Astra Low audit

22 September 2026. Fresh reviewer; author files unchanged. Origin fetched
before writing. Review HEAD and candidate base:
`4325beeadd75a458bee6605cbf735f556a929868`.
Proof SHA-256 `f636c615604863fe1103ec00b2690c11fbcb65a3d875b81f36154e68d49228bf`;
candidate.patch SHA-256
`bc7bb009873c91662cd7429e70e995ab1eaa69a28e0c5836a81b44fee1f10172`.
Both checked directly and by the independent oracle. No authoritative state,
index, commit, or push changed.

VERDICT: PASS

REVIEWED SCOPE: For every polynomial automorphism (U,V) of the complex
(x,w) plane, if F=U+U²V² restricts on w=−1/(4x²) to A x^k+B,
with A nonzero and k a nonzero integer, then deg_w F(0,w)=1.
Equivalently within this fixed automorphism orbit, every submersion on
x²w=v(v−1) has retained restriction of degree one. The arbitrary-word
bounded-coordinate lemma is included in this review, as are arbitrary
affine frames, translations, and the exceptional coefficient resonances.

FIRST BAD BRIDGE: none.

EVIDENCE:

1. The external premise is correctly scoped. I read the Automorphism
Theorem on page 1 and its degree-reduction proof in section 4, page 5,
of Nguyen Van Chau, [arXiv:math/0408077v1](https://arxiv.org/pdf/math/0408077v1).
The theorem assumes a polynomial automorphism over C. Section 4 uses
degree divisibility to reduce one component by a power of the other until
both are affine. This supplies the required generation statement. It is
not a theorem about arbitrary constant-Jacobian maps. The locally retrieved
PDF has the author's pinned SHA-256
`b2c5815afad9af4c746d723f4a01b7d134834d952e19214d228096b246f15812`.
This is theorem-level source verification, not a new audit of the entire
Newton–Puiseux proof in sections 2–3.

2. Here is an explicit check that arbitrary affine frames are covered.
For M=[[a,b],[c,d]] invertible, c=0 puts M in the linear part of E.
For c nonzero,

    M = [[b-ad/c,a/c],[0,1]] τ [[c,d],[0,1]].

Both displayed triangular factors are invertible. Translations are in E.
Thus E and τ generate every completion of the coordinate H. A minimum
swap count exists in the nonnegative integers. If an interior E factor
has polynomial degree at most one, its two adjacent swaps enclose an
affine map. Replacing this affine map by E or EτE removes at least one
swap, and adjacent E factors can be merged because E is a group.
Consequently every interior polynomial is nonlinear. No reduced-word
uniqueness or hidden assumption on a chosen initial affine frame is used.

3. At the given place, e_0 leaves pole orders (m, bounded), m>0:
the polynomial in the bounded coordinate cannot cancel the pole. With
no swaps only the second output can be bounded, and it is affine in y.
With one swap the second output is polar; the first is bounded exactly
when the terminal polynomial is constant, and is again affine in y.
With at least two swaps the first interior factor produces (d m,m),
d>=2. Inductively (r,s), r>s>0, becomes (d r,r) after a swap and
an interior factor. The original summand has order s<r<=d r, so
equal-pole cancellation is impossible. At the last factor a constant
polynomial gives (s,r), whereas a degree-d>=1 polynomial gives (d r,r).
Neither output is bounded. This proves the lemma as a polynomial
identity H=λy+μ, not merely as equality of restrictions. Equal-pole
affine cancellations in an unreduced expression have already been
accounted for by the minimization argument.

4. On the actual branch, at zero (w,x) has pole/bounded orders (2,1),
and at infinity (x,w) has pole/bounded orders (1,2). A finite value of
F cannot occur with both U,V polar: the product U²V² has larger pole
order than U. They cannot both be bounded, because their polynomial
inverse would bound the escaping original coordinate. If the unique
bounded coordinate had a nonzero limit, the product would again force
a pole. The lemma therefore yields exactly a nonzero multiple of x
at zero, or of w at infinity, with zero constant offset. An automorphism
has nonzero constant Jacobian. Differentiating against this linear
coordinate makes the other coordinate b times the transverse variable
plus a polynomial in the bounded variable. This justifies all four
triangular completions without treating a Keller map as an automorphism.

5. For k>0, U=ax and V=bw+p(x) have orders 1 and −2, so U²V²
has a pole of order two and U cannot cancel it. In the reversed case
U=bw+p(x), V=ax, direct expansion gives the x^−2 coefficient
bc(a²bc−1). All other terms are polynomial in x. Thus finiteness forces
a²bc=1 and F(0,w)=bw+p(0), of degree one. This resonance is necessary
for finiteness, not claimed sufficient for the monomial condition.
The example (U,V)=(w+1,2x) gives 4x²−1 on the branch and w+1 on
the retained line, so the exceptional cancellation is a real positive
control. Arbitrary polynomial p need not be classified for this theorem.

6. For k<0, V=aw and U=bx+p(w) give a pole of order one in U,
while U²V² tends to zero, and are impossible. In the reversed case
U=aw, V=bx+p(w), h=p(−c x^−2) yields exactly the displayed three
terms of the author formula. If p is nonzero of degree d>=0, the square
term has a nonzero lowest even exponent −4−4d, distinct from −2;
the cross term has nonzero lowest odd exponent −3−2d. The remaining
terms are even, so both exponents survive. There is no constant term.
This excludes a monomial even when a b² c=1 cancels the x^−2 term.
Hence p=0, F(0,w)=aw, and the branch coefficient is nonzero precisely
when a b² c differs from one. The resonance (U,V)=(4w,x) gives the
constant zero branch, which is correctly rejected.

7. The surface-to-Laurent adapter also reconstructs independently. The
surface z²=1+4x²w is smooth. Off z=0 its projection is etale; on z=0
its tangent image is the branch tangent line. The seed has no plane
critical points, as its two partial derivatives cannot vanish together,
and composition with an automorphism preserves this fact. Consequently
surface critical points are precisely zeros of the branch derivative.
A nonzero Laurent polynomial with no zeros in C* is a unit. A Laurent
derivative has no x^−1 coefficient, so integrating this unit gives
A x^k+B with A k nonzero. This does not need the older quadratic-degree
theorem or the older two-shear classification.

COMPUTATION: `python3 research/autonomous-20260922/submersion-all-words-max/review-astra/independent_oracle.py`
exited 0: nine ambient critical ideals and 36 coordinate-endpoint checks.
The oracle constructs the defining equation G=x²w−v(v−1), and computes
the ideal of G and all 2-by-2 minors of d(G,F) over QQ, with lexicographic
variable order (v,w,x). Smoothness of G=0 makes a unit ideal equivalent
to absence of complex critical points; a proper ideal supplies a complex
critical point by the Nullstellensatz. This differs from the author's
two-chart gradient calculation and does not use the endpoint formulas
to decide submersivity. There are three positive and six negative
controls, including both resonances, nonlinear p, a bounded offset, and
the wrong bounded-coordinate orientation. Four successive nonlinear
shears with affine mixtures, plus deliberate affine pole cancellations,
calibrate the lemma directly by Laurent substitution. These finite checks
are not the all-word proof. The initial oracle run exited 1 because its
JSON formatting attempted to convert degree of the zero polynomial to
an integer; degrees are now serialized as strings. This was a reporting
bug, not a failed mathematical assertion. Results and final script hash
are retained in `oracle-results.json`.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: The separately reviewed retained-line
obstruction can exclude a nonzero-constant-bracket regular pair containing
any such F, since the necessary retained degrees would be at least two.
This review establishes its new fixed-seed input, not an arbitrary-output
normalization theorem.

UNNECESSARY DEPENDENCIES: The two-shear theorem, the failed third-shear
checkpoint, and finite word search are unnecessary. Only Jung generation
is imported into the new bounded-coordinate proof. The surface adapter
is independently reconstructed above.

NON-CLAIMS: No unrestricted submersion theorem, assertion for other seeds
or genuine v-dependent functions, normal form for Keller pairs, JC2
solution, Lean implementation, or novelty certification. The decisive
plane-specific input is Jung generation for actual automorphisms. It
does not apply to the noninvertible three-dimensional control and makes
no inference contradicting that control. Proof validity and applicability
to this precise seed orbit pass; unrestricted source applicability does not
follow.

REOPENING CONDITION: A changed seed, carrier, or substitution of the
Keller hypothesis for the automorphism hypothesis needs new input.
