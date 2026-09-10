# Independent review of the five-term exclusion and next-family gates

**PASS:** the all-coefficient theorem in three-addition-bkk.md is valid
subject to its explicitly quoted Bernstein theorem. Exact reviewed file
SHA-256: 24100018743b484ecdc5385acef0c294da8f969652b1b5deaddda87bdb8b0940.
The controller retains the base/patch freeze on integration. No search
implementation or later output is approved by this mathematical review.

## Five-term proof

The original four support vertices form a strict quadrilateral throughout
the stated ranges. A triple containing the additional (u,1) must use a pair
of these four vertices. The four edge lines and the two diagonal lines are
all treated in the proof. In particular, possible collinearity with the
pure-x/pure-y diagonal is harmless because two retained vertices lie on
opposite sides; that line cannot become exposed by adding a point.

The zero-weight issue from newton-face-correction.md is genuinely resolved
here. Both nonzero pure-axis points are retained. For a weight with opposite
coordinate signs they occur on opposite sides of the zero-weight line;
for equal signs all support weights have the same strict sign. Thus a
non-axis exposed face never has weighted degree zero. The Euler argument
for an edge binomial is therefore applicable. A monomial face always has
at least one nonzero monomial derivative, enough to exclude a common initial
zero even when its other derivative vanishes.

All four axis directions are checked on the actual derivatives, with the
u=1 minimum-x exception handled by the other derivative's monomial initial.
This avoids the false assumption that differentiation always preserves the
face. Both derivative Newton polygons are two-dimensional: the specified
triangle in P_x has nonzero area, and the determinant for P_y is strictly
negative for every allowed r,s,u.

I checked the external root-existence statement directly in Theorem 3.3 of
the [cited primary article](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/lojasiewicz-exponent-of-nondegenerate-surface-singularities/C99A4B2ED850E8446C7A87FF284DDF23).
Its nondegeneracy and positive mixed-volume hypotheses are exactly those
established here. The conclusion is a torus critical point for every
nonzero coefficient choice, hence no polynomial mate at any degree.
No failed inference was found within this stated family.

## Proposed six-term family passes the examined preliminary gates

Consider

    P=x+(x^16 y^20+sigma x^(r/2))^2+d y^s+e x^u y,

where r=2,4,...,30, 2<=s<=8, 0<=u<=r and sigma,d,e are independently
in {-1,1}. All six expanded monomials are distinct. Its case count is

    7*8*sum_(r=2,4,...,30)(r+1)=14,280.

The expanded support lies in the required [0,32] x [0,40] rectangle and
the strip j-i<=8. The cross term has j-i=4-r/2<=3; the pure-y term uses
s<=8. The top y row and right x column remain pure.

At the maximum weight w=(40,-(32-r)), the exposed face is exactly

    (x^16 y^20+sigma x^(r/2))^2,

of positive weight 40r. The other weights are 40, -(32-r)s, and
40u+r-32, all strictly less than 40r. Thus this face really has three
support points and a repeated Laurent factor. Its two derivative initials
share that factor, so the gradient is Bernstein-degenerate. The five-term
nondegeneracy proof cannot be reused for this family.

On y=0 the derivatives are 1+r x^(r-1) and e x^u, with no simultaneous
zero. On x=0 the first derivative is one unless u=1; in that case the
pair is 1+e y and d s y^(s-1), again without a common zero. This includes
u=0, where P_y has its extra constant e but P_x is one.

The simple one-coordinate line-degree gate also fails on every affine
line, not merely the axes. A line with both direction coordinates nonzero
sees the unique total-degree-72 top monomial. A nonzero horizontal line
has degree 32 and a nonzero vertical line degree 40. On the two axes the
degrees are r and s, both at least two. Lower terms cannot cancel these
leading degrees within the stated ranges.

The earlier mixed-support/diagonal theorem does not apply because the
pure-axis rows are nonlinear and nonzero. Thus none of the preliminary
gates examined here excludes the entire six-term family. This does NOT
prove that a member has nowhere-vanishing gradient, that its torus critical
set is empty, or that it has a Keller mate. Degeneracy alone does not imply
absence of critical points. Those remain fresh questions for an exact
search or a stronger theoretical exclusion; no genuine candidate is
certified by this eligibility review.
