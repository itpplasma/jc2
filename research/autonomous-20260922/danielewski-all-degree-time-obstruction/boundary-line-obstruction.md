# Actual boundary-line exclusion for regular bracket pairs

22 September 2026. **AUTHOR-PROOF; independent review required.**
Source main: `af6303918b65f3b80cc7a6ca70e1695ef3866dee`.
Novelty: **NOVELTY-UNRESOLVED**. The decisive plane theorem is classical;
this packet supplies its explicit adapter to the exact F surface.

This supplements `proof.md`, rather than claiming that its no-RATIONAL-mate
conclusion applies to every coordinate below. Here the conclusion excludes
REGULAR pairs in the literal surface ring.

## 1. The theorem

Let a!=0 and

    B_a=C[x,v,w]/(x^2w-v(v-a)),
    {x,v}=x^2, {x,w}=2v-a, {v,w}=2xw.

Denote the two retained affine lines by

    L_0={x=v=0},        L_a={x=0,v=a}.

They both have actual coordinate w. If F,G in B_a satisfy {F,G}=1, then
for i=0,a the map

    gamma_i:A1_w -> A2, w |-> (F|L_i(w),G|L_i(w))      (1.1)

is noninjective. Each of its two coordinate polynomials has degree at
least TWO. In particular, a bracket-one pair is impossible if either
member satisfies either of the following checkable conditions:

* it belongs to the entire subalgebra C[x,v];
* its degree in w in the unique normal form over C[x,w] with v-degree
  less than two is at most one.

More generally, degree at most one on even ONE of L_0,L_a suffices for
exclusion, even if the global w-degree is arbitrarily large. All these
exclusions persist after any polynomial target automorphism of (F,G).

## 2. The actual plane charts and the contradiction

Use the reviewed open immersions from
`../danielewski-bracket/proof.md`, independently checked in
`../danielewski-bracket/review-luna/review.md`:

    j_0(x,u)=(x,x^2u,x^2u^2-au),     image Y-L_a,
    j_a(x,q)=(x,a+x^2q,x^2q^2+aq),   image Y-L_0.

Both pull the symplectic form back to the standard plane form. Consequently
H_i=(F,G) composed with j_i is an ACTUAL polynomial plane Keller map,
not a rationally identified or abstract surrogate source. The line x=0
in j_0 is L_0 with w=-au, and the line x=0 in j_a is L_a with w=aq.
These are linear changes of the line parameter, since a!=0.

The imported plane result is Janusz Gwozdziewicz, *Injectivity on one
line*, arXiv:alg-geom/9305008v1 (19 May 1993), Theorem 1.1, printed p. 1:
a polynomial plane map over an algebraically closed field of characteristic
zero with nonzero constant Jacobian that is injective on one affine line
is a polynomial automorphism. Primary source:
https://arxiv.org/pdf/alg-geom/9305008v1

The exact theorem and its two-page proof were read in the primary PDF's
extracted text; the requested screenshot calls failed with a cache error.
No visual verification is claimed. The import is Theorem 1.1, not any
extension to rational charts, abstract embedded curves, or higher dimension.

If gamma_i were injective, this theorem would make H_i an automorphism.
But that would force

    C[F composed with j_i,G composed with j_i]=C[x,u_i].

The left side is contained in j_i^*(B_a), a PROPER subring of C[x,u_i].
Indeed u=v/x^2 has a pole of order two on the other line L_a, and
q=(v-a)/x^2 has a pole of order two on L_0. Neither belongs to B_a.
This contradicts the displayed equality. Thus both gamma_i are
noninjective.

If F|L_i has degree one, gamma_i is plainly injective. If F|L_i is
constant, write F_i(x,u_i)=F composed with j_i and similarly G_i.
On the source line x=0, (F_i)_(u_i)=0, and the Keller equation gives

    (F_i)_x(0,u_i) (G_i)_(u_i)(0,u_i)=1.              (2.1)

These are polynomials in u_i. Since their product is a unit, both are
nonzero constants. Hence G_i(0,u_i) is affine linear and gamma_i is again
injective. The same argument with F,G interchanged completes the proof.

Every element of C[x,v] restricts constantly to both retained lines.
Every normal-form element of w-degree at most one restricts with degree
at most one. This proves the two stated entire-class exclusions. A target
automorphism only rescales the bracket by a nonzero constant, which can
be normalized; it does not change the two actual source lines. QED.

## 3. Combined residual after the time-form theorem

Combining this result with `proof.md`, every hypothetical regular pair,
in every polynomial target coordinate system, must satisfy all of:

    deg(F|L_0),deg(G|L_0),deg(F|L_a),deg(G|L_a) >= 2;
    each component has normal-form w-degree M>=2;
    each component has a NONCONSTANT x-dependent leading coefficient
       after clearing x^(2M), as specified in Theorem A of proof.md.

The last assertion is precise: if its highest w-coefficient is
b_M(x)+c_M(x)v and c_M is nonzero, then c_M cannot be a nonzero constant;
if c_M=0, then b_M cannot be a nonzero constant. The first two assertions
also require enough nonvanishing boundary coefficients to keep the two
restriction degrees at least two.

This supplies no descent theorem producing a forbidden target coordinate.
It is not a classification of the remaining mixed pairs or a full JC2
result. In particular, the no-rational-mate theorem must NOT be extended
by trace from this separate regular-pair argument: polynomial traces need
not be regular. For example x has the rational mate v/x^2, and in the
first plane chart x has the polynomial mate u; the mate is not in B_a.
This is exactly why the two conclusions are kept distinct.

## 4. A hostile simultaneous boundary control

The degree and noninjectivity constraints are not sufficient for a
Keller pair. Put

    d(v)=(2v-a)/a^2,
    F=w^2-x d(v),
    G=w^3-w-(3/2)xw d(v).                            (4.1)

These are actual elements of B_a. On BOTH retained lines their restriction
is (w^2,w^3-w). This parametrization is everywhere immersed, since
2w and 3w^2-1 have no common zero, and is noninjective at w=1,-1.
Furthermore

    {F,G}|L_0={F,G}|L_a=1.

Nevertheless (4.1) is not a bracket-one pair: at the actual surface point
(x,v,w)=(1,0,0), its bracket is 1-3/(2a), not 1. Thus both boundary
immersions and the simultaneous first Jacobian jet can hold without the
full coupled equation. No boundary-to-global producer is smuggled into
the theorem.

The pair is covered by the rational-time theorem as well, since its
leading w-coefficients are constants; this is a consistency check, not a
source counterexample to either result.

## 5. Exact checks and scope

`check_boundary.py` checks the two actual plane pullbacks by direct
Jacobian calculation, the intrinsic bracket, both boundary restrictions,
the immersion and collision, and the nonconstant global bracket of (4.1).
A first test run used an inappropriate structural comparison of expanded
and factored SymPy expressions; replacing it by exact comparison of their
zero difference repaired the checker without changing a mathematical claim.
The final run returned

    PASS: both actual charts, boundary immersion/collision,
          and hostile joint-boundary first jet

SHA-256:
`bc5a62396f40f4865d5c9944655abf776baf4b9d4f627f2bfeaa74fcd387b6b4`.
These are author checks, not an independent review or a computation of the
imported plane theorem. The genuine two-dimensional step is the actual
plane-line injectivity theorem; no analogous C3 implication is asserted.
The main time-form checker separately replayed the actual C3 determinant
and collisions. No plan, graph status, or other worker's proof is changed.
