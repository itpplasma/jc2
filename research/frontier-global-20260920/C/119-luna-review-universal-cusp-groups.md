# Independent Luna proof audit: universal cusp groups

VERDICT: REPAIR (universal affine-open scope)

## Frozen packet and scope

The review used git show only at
main@62b4856d72efc1c272d82b0ad31f078727e33656 (parent
0d0ce025e5fc4620a8b570f103dda25dd275698f). No Fable file or repository
state was edited.

| source | Git blob | SHA-256 |
|---|---|---|
| research/unblock-round-20260920/torsion/25-universal-space-surjection-and-scoped-a-prime.md | 094ad5464a4fb45902249e91aea639b2467d847c | 8cd837763507fc207d702c6ca85617cbd0cf89cc42277a19eda5df7beb607d56 |
| research/unblock-round-20260920/torsion/26-generic-member-identification-for-linear-strata.md | ca96697c98ba8ea5b036614aaede257620cdb7de | 9291be186ca50f04385eeb2949bfb47dc570f9f7ddc386c4204bb0dc4df7eb37 |
| research/unblock-round-20260920/torsion/27-maximal-cusp-universal-group-is-Z-for-d-at-least-2.md | 6f5a14389c9a9891ddb25cf12103ff581c0e5c8a | ad6c806e17cc86a487267a63d12fcb5f952e8376357bfda3762f0b1968d8ce1d |
| research/unblock-round-20260920/torsion/28-all-cusp-cells-and-ordinary-members.md | 4453ca5122125133952d280b331699c5fd59d7a6 | 1c520074c34ee133f9e66e71f152d4a41355137ab89b0a4a2991ebd91a71cab2 |

Reviewed: the universal-space half only: Lemma S's fibre-surjectivity
mechanism, incidence irreducibility/reducedness and H_1, the Hattori line
slice in note 27, and the uniform witnesses/Theorem 1 in note 28, including
non-coprime degree pairs. Note 26's generic-member Lemma L, both
presentations as used for Theorem 2, and the ordinary-member classification
are not reviewed here.

## First bad bridge

The first false quantifier is note 25 section 3, line 60: the proof claims
that every physical member slice contains a generic fibre, adding that a
non-birational member can be handled by passing to its reduced image. That
parenthetical does not give a map onto the fixed-degree universal space and
is false for the non-coprime degrees used by notes 27--28.

Concrete counterexample: in X_b, take r=4, b(x)=x^2, p_0(x)=x^4,
v_0=0. Then

    Q_b(p_0) = (2/3)x^6,
    Res_x(x^4-u,(2/3)x^6+v) = (v^2-(4/9)u^3)^2.

The physical slice is the cusp v^2=(4/9)u^3, while D_b is the reduced
irreducible hypersurface. Thus its meridian maps to twice the universal
meridian in H_1(X_b)=Z, so this slice does not surject on H_1, let alone on
pi_1. This example has degree pair (4,6), so it is outside the initial
coprime setup of note 25 but inside the all-r,d universal theorem claimed in
note 27. For coprime (r,s), the issue disappears for a genuine polynomial
parametrization: a non-birational factor would divide both degrees.

This does not kill the universal-group argument. The needed statement is a
different, direct fibre lemma for a base line; it does not use a member curve
at all. The source currently invokes that stronger statement under the name
Lemma S without stating the replacement hypotheses.

## Irreducibility, reducedness, monicity, and vertical divisors

These parts are valid after making one omitted reducedness check explicit.
For X^(r,d), and likewise for Y^(r,s,c), let I be the incidence space with a
root xi, and map

    (parameters,xi) -> (parameters,u=p(xi),v=-q_0(xi)).

The condition p(xi)=u makes I an affine bundle after writing
p-u=(x-xi) pbar; hence I is irreducible. Its image is exactly the
resultant zero set, so the support D is an irreducible hypersurface. The
resultant is a unit-monic polynomial in v (with the fixed leading-coefficient
normalization of p); therefore every fibre has finitely many punctures and no
puncture can escape through v=infinity.

Reducedness is not implied merely by the word “irreducible,” but it follows
here from the displayed witnesses: at a generic parameter on the witness
line the r puncture values are distinct, so the monic resultant has a simple
root in v. If the resultant were g^m, m>1, every such specialization would
have repeated roots. Thus m=1. Consequently the standard
meridian/Alexander-duality calculation gives

    H_1((affine parameter space x C) minus D) = Z.

For a reduced irreducible component Delta_i of the base bifurcation
hypersurface, monicity gives

    E_i=((Delta_i x C) minus D) != empty.

Indeed D cannot contain a whole vertical fibre because its equation is
monic in v. Moreover E_i is a nonempty principal open in the irreducible
variety Delta_i x C, hence connected. A generic meridian of E_i projects
once to a meridian of Delta_i. This is the vertical-divisor input required
by van Kampen; no hidden “missing vertical component” remains.

The ancillary W-normalization in note 25 section 2 should be read up to a
nonzero scalar: integral(p b') has leading coefficient d/(r+d), not 1,
under the stated monic conventions. Multiplying W by (r+d)/d repairs this
and does not affect the complement or the hyperplane argument. Repeated roots of
b' also introduce multiplicities in the displayed discriminant factor; only
its reduced support is used here.

## Replacement fibre-surjectivity lemma

Let B=C^N, let f:B x C_v -> C be polynomial and monic of degree r in v,
and put

    Y=(B x C) minus V(f),  U=B minus V(disc_v f).

Assume the discriminant support is a hypersurface and use its reduced
components. Over U, Y_U -> U is the locally trivial fibre bundle
F -> Y_U -> U, F=C minus {r points}. The exact sequence has kernel the
normal image K of pi_1(F). Since B is simply connected, pi_1(U) is normally
generated by meridians of the components of the discriminant. Adding the
vertical divisors E_i back to Y_U kills a lift of each such meridian; any
other lift differs from it by an element of K. Therefore the quotient pi_1(Y)
is generated by the image of K, i.e.

    pi_1(F) ->> pi_1(Y).

More generally, if Z is any connected subspace not contained in the
discriminant and Y_Z=Y intersect (Z x C) contains a whole fibre over one
point of Z intersect U, then

    pi_1(Y_Z) ->> pi_1(Y).

This is the exact repair needed in notes 27--28. It also proves Lemma S for
a physical member whenever its coefficient line meets U; it makes no claim
for a non-birational member whose line is wholly in the bifurcation locus.
The sentence in note 25 that the base quotient is simply “killed” should be
replaced by “every base lift becomes a fibre word after the vertical
meridian relations”; that weaker statement is sufficient and is the actual
group argument.

## Hattori slice and note 27

The import is applicable in the precise form of A. Hattori, Topology of
C^n minus a finite number of affine hyperplanes in general position,
J. Fac. Sci. Univ. Tokyo Sect. IA Math. 22 (1975), 205--219: for r affine
lines in C^2 with no parallel pair and no triple point, the complement has
pi_1 = Z^r. The source's “general position” conditions are exactly these
hypotheses.

For note 27, p_0=x^r-1, b_0=x^d+c x^2, and direction m=x. The punctures are
r lines with

    B_j = -r omega^j/(r+1),
    A_j = -r(omega^(jd)/(r+d) + c omega^(2j)/(r+2)).

The slopes are distinct, so no parallels. For d=2, the points (B_j,A_j)
lie on the irreducible parabola
A=-(r+1)^2 B^2/(r(r+2)), hence no three are collinear. For d>=3, each
triple determinant is affine-linear in c, and its c-coefficient is the same
nonzero parabola determinant. Only finitely many c's are excluded, so a
valid c exists. This argument uses no coprimality of r and d. The line is
not contained in the bifurcation locus because p_0 is squarefree and
distinct slopes make all pair collisions finite.

The replacement fibre lemma gives

    Z^r = pi_1(W_Z) ->> pi_1(X^(r,d)),

so the target is abelian. The irreducible/reduced calculation above gives
H_1(X^(r,d))=Z; hence pi_1(X^(r,d))=Z for every r>=2,d>=2, including
non-coprime r,r+d. The d=1 parallel-line failure is correctly excluded.

## Note 28 uniform witness

The algebraic witness is valid for all r>=2, s>r, and 0<=c<=r-1,
without a gcd assumption, when Y^(r,s,c) is the explicit affine incidence
space of note 26 (which allows additional shared roots beyond the prescribed
w).

* If c<=r-2, take w=x^c, a=r x^(r-1-c), p=x^r-1, and k=r-2-c.
  Then 0<=k<=e-1, e=s-1-c, and B_j is proportional to omega^(-j), hence
  the slopes are distinct. If s=r+1, the intercept points lie on xy=1.
  If s>=r+2, add a generic coefficient gamma in degree r-c; the triple
  determinants are affine in gamma with nonzero hyperbola coefficient, so
  finitely many gamma are excluded.
* If c=r-1, put d=s-r>=2, use b_0=x^d+gamma x^2 and direction x.
  This is exactly the note 27 conic argument.

The degree inequalities needed for the displayed lower terms are valid at
the boundary s=r+2 and for non-coprime pairs. Thus the line arrangement is
in Hattori general position, and the repaired fibre lemma proves
pi_1(Y^(r,s,c))=Z for every non-graph-dual affine incidence space.

One scope sentence must be retained: the witness for s=r+1,c<=r-2 can
have extra common factors in a,b (for example gamma=0). This is harmless
for the literal Y defined in note 26, but it is not a witness in the exact
open locus gcd(a,b)=1. If “cell” is intended to mean that exact locus, the
source has not proved its universal group: the base is no longer the stated
affine simply connected space and a new slice/monodromy argument is required.
The literal incidence-space theorem and the ordinary-member Lemma L/Theorem
2 are different claims.

## Conditional suffix and non-claims

CONDITIONAL SUFFIX THAT SURVIVES: after replacing Lemma S by the fibre/base-
line lemma above and stating D as reduced, irreducible support, the Hattori
arrangement proves pi_1(X^(r,d))=Z for all r>=2,d>=2, and
pi_1(Y^(r,s,c))=Z for the explicitly defined affine incidence spaces outside
the graph-dual case. The witness works for non-coprime degrees.

UNNECESSARY DEPENDENCIES: the W-discriminant model, certified SIROCCO
samples, Nori inequalities, and generic-member presentations are not needed
for this universal conclusion; only monicity, the vertical-meridian lemma,
irreducible/reduced incidence, and Hattori are needed.

NON-CLAIMS: this report does not validate note 26 Lemma L, Theorem 2, the
ordinary-member equality, the graph-dual B_(r+1) case, or any statement
about degenerate physical members. In particular, the false universal
“every member slice surjects” sentence must not be used for non-coprime,
non-birational members.

REOPENING CONDITION: promote to PASS only after the source states the repaired
fibre/base-line lemma (or restricts Lemma S to coefficient lines meeting the
non-bifurcation locus), records reducedness of the resultant hypersurface,
and labels Y^(r,s,c) as the affine incidence/closure space unless the exact
gcd-open cell is separately handled.
