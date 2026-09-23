# Independent review: mixed-rectangle polar obstruction

23 September 2026. Fresh independent Astra review; the reviewer did not
author the theorem.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.**

**FIRST BAD BRIDGE: none within the stated scope.**

## Frozen inputs

Base: `e0a0211c7253999c5506388e1dae6072dd1a9013`.
The new-file binary patch for `../proof.md`, computed from the repository
root with `git diff --no-index --binary /dev/null`, has SHA-256
`8169c45a0d6d488d4d5bd76feefb1be8ecda6e115436a05a4ad23bf632c39d0f`.
This digest was checked before and after the audit and again before
writing this report.

The executed `../check_ambient.py` has SHA-256
`15f52e29470986bb5fac1d546590fe33d0ae759e446a16016cb669c3b62f8c1b`.
The imported variable-leading proof has SHA-256
`ab24b1d2492a4cdc440a15187a00669a3c9d4ddde0d37dcb0fad1f311e77e80a`,
matching its existing independent review.

## Scope and decisive inequality

On `B=C[x,v,w]/(x^2w-v(v-1))`, put `z=2v-1` and
`F=A(x,w)+h(z)`. Assume `m=deg_x A>=2`, `n=deg_w A>=2`, and
`[x^m]A=alpha`, `[w^n]A=beta` are nonzero constants. The theorem excludes
rational constant-bracket mates when `deg h<=2n`, and gives an actual
critical point, hence excludes regular nonzero-constant-bracket mates,
when `d=deg h>2n` and `d>=m-1`.

I independently reconstructed the strengthened high-degree estimate.
At infinity on the polar curve, write the pole orders of `x,w,z` as
`p,r,q`, respectively. They satisfy `p,r>0` and `q=p+r/2`.
Every term of `A_w` comes from a monomial with `i<=m-1` and `1<=j<=n`:
the sole degree-`m` term of `A` is `alpha*x^m` and disappears upon
differentiation with respect to `w`. The excess of the pole order of
`h'(z)` over that of its competing monomial in `z A_w/(2x^2)` is

    (d-i)*p+(d-2j)*r/2.

The first summand is nonnegative under `d>=m-1`; the second is strictly
positive under `d>2n`. Thus the excess is strictly positive, including
the new boundary `d=m-1`. No cancellation can remove the pole of `F_z`.

## Components, omissions, and the actual critical point

For `D=x A_x-2w A_w`, the leading coefficients in `x` and `w` are the
nonzero constants `m alpha` and `-2n beta`. This gives both integrality
statements. Specializing either coordinate to a constant leaves a
nonzero polynomial of positive degree in the other, so neither
coordinate is constant on any curve component. In particular `x=0`
does not contain a component.

Adjoining `z` with `z^2=1+4x^2w` is a finite free quadratic extension.
Its curve components dominate components of `D=0`; there are no
additional isolated components that invalidate the component argument.
Each resulting projective normalized component has an infinite place
because `x` is nonconstant. If one of `x,w` has a pole, the mutual
integrality forces both to have poles. The surface relation then gives
the asserted positive pole order of `z`. Conversely, finite `x,w`
force finite `z`.

The remaining omitted places have `x=0`, finite `w=w0`, and `z=+1`
or `-1`. At these surface points, `x,w` are local coordinates and
`dz=0` in the cotangent space. If both partial derivatives of `A`
vanish there, the boundary point is already critical. Otherwise the
cases in the proof are exhaustive. For `w0!=0`, the polar identity
`A_w=x A_x/(2w)` gives pole order `p` for `z A_w/(2x^2)`.
For `w0=0` and `A_w(0,0)!=0`, that pole order is `2p`.
For `w0=0`, `A_w(0,0)=0`, and `A_x(0,0)!=0`, the same identity gives
pole order `p+s`, where `s=ord(w)>0`. Here `w` cannot vanish
identically on the component because `D(x,0)=x A_x(x,0)` is not the
zero polynomial. In all three cases `h'(z)` is regular and cannot
cancel the pole.

Thus `F_z` has a pole at every omitted place and at least one pole on
each complete normalized component. It has a zero somewhere on that
component, and this zero lies in the actual chart `x!=0`. The function
is the pullback of a regular chart function, so even a point over a
singularity of the polar curve maps to an actual zero of `F_z`.
The polar equation gives `F_x=0` there. Since `x,z` are regular surface
coordinates, this is an actual critical point of `F`. A regular
nonzero-constant-bracket mate is therefore impossible.

## Imported adapter, carrier, and controls

For `d<=2n`, reduction via `z^2=1+4x^2w` produces the literal normal
form required by Corollary VL-B, with `M=n`, `N=2n`, `c_n=0`, and

    L(x)=beta+4^n h_(2n)*x^(2n).

This is nonzero at zero, and every nonzero root is simple. All lower
coefficients, including the mixed terms of `A`, are unrestricted by
the corollary. This branch correctly excludes rational mates without
asserting a critical point. I read the exact VL-B statement and its
existing Astra review; its verified source hash above is unchanged.
The additive-potential proof and its scoped review provide the closest
polar comparison. Their unchanged reviews are preserved, not reopened.

The B2 crosswalk identifies the actual endpoint
`x^2w=v(v-a)`, `a!=0`, through `V=v/a`, `W=w/a^2`. This preserves the
polynomial family and constant extreme coefficients and changes the
bracket by a nonzero scalar. No arbitrary-pair normalization or
source-plane adapter is imported.

The hostile example is genuinely critical-free. On `x!=0`, its output
is `x f(z)+h(z)`, with `h'=z^2 f`. The displayed `f` is squarefree:
its derivative vanishes only at `0,+1,-1`, where `f` is nonzero.
Thus `F_x=f=0` forces `F_z=x f'!=0`. On the retained lines, `dF=dx`.
Both constant-extreme hypotheses fail. This is a valid falsifier of
the proposed weaker critical-point statement, not a bracket-one pair
or a JC counterexample. Its constant retained-line restrictions place
it within the existing reviewed boundary exclusion.

The proof uses the specified two-dimensional surface relation and
complete polar curves. It supplies no dimension-free implication
that would incorrectly force the three-dimensional Keller control
in `docs/control-normalization.md` to be invertible.

## Exact execution and limits

I ran

    timeout 120 python3 research/autonomous-20260923/f-mixed-rectangle/check_ambient.py

It exited with code zero and printed:

    mixed m=2,n=2: critical=True
    mixed m=4,n=3: critical=True
    equality m=6,n=2,d=5: critical=True
    hostile non-bimonic submersion: critical=False
    mutation: x coordinate: critical=False
    mutation: w coordinate: critical=False
    PASS independent ambient-minor controls

These computations use ambient Jacobian minors and exact Groebner
ideal tests, independently of the proof's pole-order characterization.
They establish only the six displayed finite examples; the universal
claim rests on the written argument above.

The degree split covers every polynomial `h` when `m<=2n+2`, since
an integer `d>2n` then satisfies `d>=m-1`. For larger `m`, the range
`2n<d<m-1` remains open here. Outputs without the two constant extreme
coefficients remain outside the theorem. Historical priority or
equivalence under arbitrary surface automorphisms was not established.

The conditional consumer is a literal member of this excluded class
in a proposed regular bracket-one pair, including a nonzero constant
pencil member. No theorem supplies such a member universally. No
unrestricted surface-pair exclusion, unrestricted rational-mate
exclusion in the high-degree branch, or JC2 conclusion is claimed.

Only this review file was written. The proof, checker, authoritative
status files, and unrelated work were not edited; no commit or push
was made.
