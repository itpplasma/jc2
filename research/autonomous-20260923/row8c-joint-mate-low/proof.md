# Joint-mate exclusion of the first quadratic (N) pattern

23 September 2026. AUTHOR-PROOF, not independently reviewed.
Owner: row8c_joint_mate_low. Original carrier: the entire plane C[f,u].

## Exact theorem

Let P=A(f)u^2+B(f)u+C(f) with A,B,C in C[f]. Suppose

1. deg A=8, ord_0 A>=5, and B(0)!=0;
2. for a Laurent polynomial h(f), the substitution
   f=z^-1, u=h(z^-1)+z^4 w sends P and a polynomial Q in C[f,u]
   into C[z,w] (equivalently here, into C[w][[z]]).

Then J_(f,u)(P,Q) cannot be a nonzero constant.

In particular, in the reviewed marked bb2 chart

y'=f^5u+beta(f), lambda=y'/f^2,

with beta reduced modulo f^5 and a free M point lambda=l, no Keller
pair regular at M can have the P-side pattern z=(0,3,1), provided
this actual marked source chart is supplied. This is a scoped
exclusion, not a proof that every abstract (N) twig supplies the chart,
not an exclusion of every non-extremal pattern, and not JC2.

Information beyond the closest control: BOTH P and Q are polynomial
on the original plane and regular at the SAME M, and their exact
Jacobian is a nonzero constant. The P-only submersion control satisfies
the P hypotheses; the theorem forbids its mate and also treats arbitrary
lawful beta. Consumer: the first non-extremal (N) leaf. First decisive
checkpoint: the top-u coefficient equation forces A to be a square;
its possible root pattern leaves no pole for the odd part of the mate.

## 1. The leading coefficient equation really forces a square

Assume J(P,Q)=k in C*. Write n=deg_u Q and q_n(f) for its nonzero
leading coefficient. For n>=1 the u^(n+1) coefficient of J is

    n A' q_n - 2 A q_n' = 0.                         (1)

All other pairs of terms have smaller u-degree. Therefore
(q_n^2/A^n)'=0 in C(f), and q_n^2=c A^n with c in C*.
This uses characteristic zero and only rational differentiation.
If n is odd, the valuation at each irreducible factor of A is even,
so A=a^2 for some a in C[f], absorbing a nonzero scalar into a.
If n=2m is even, (1) gives q_n=c0 A^m. Replace Q by
Q-c0 P^m. Its u-degree strictly decreases and its Jacobian with P
is still k. It is still polynomial and regular at the same M.
Repeat finitely many times. Degree zero cannot terminate the process:
then Q=q0(f) and J=-(2Au+B)q0', which is either zero or has u-degree
one, not the nonzero constant k. Thus an odd degree is reached,
and A=a^2. This is not a supposition about a finite degree cutoff.

The numerical hypotheses imply deg a=4 and ord_0 a>=3. Hence

    a=d f^3(f-r),   d!=0, r in C,                  (2)

where r=0 includes a=d f^4. In particular every root other than
zero, if present, is simple. B(0)!=0 throughout.

## 2. Exact quadratic-field decomposition of any mate

Put t=P and work in the function field over K=C(t). Set

    v=a u+B/(2a),    R=C-B^2/(4a^2).

Then v^2=t-R(f), and f,t are algebraically independent. The latter
holds because P has positive u-degree over C(f). The element t-R is
not a square in C(f,t): as a rational function of t it has a simple
zero. Thus 1,v are linearly independent over C(f,t).

Every polynomial Q(f,u), after substituting u=(v-B/(2a))/a and
reducing powers of v by v^2=t-R, has a unique decomposition

    Q=E(f,t)+v S(f,t),   E,S in C[f,a^-1,t].       (3)

No denominators other than powers of a are introduced. The
Jacobian equation on the generic P-fibre is exactly

    dQ/df|t = -k/(2av).

Differentiating (3) and multiplying by v gives

    v E_f + (t-R)S_f - R' S/2 = -k/(2a).         (4)

Independence of 1,v yields E_f=0. Since E is polynomial in t with
rational f coefficients, E is in C[t]. The surviving exact equation is

    (t-R)S_f - R' S/2 = -k/(2a).                 (5)

This decomposition applies to the original Q; the temporary degree
reductions in section 1 were only used to prove that a exists.

## 3. Every finite possible pole is resolved, including r=0

Let alpha be a root of a of multiplicity m with B(alpha)!=0.
Over K[[f-alpha]], the equation

    a^2 u^2+B u+C=t

has a unique solution u0 with constant term
(t-C(alpha))/B(alpha). This is the formal implicit-function theorem,
or coefficientwise recursion with the unit B(alpha). Substitution
of u0 into the original polynomial Q is regular. E(t) is regular,
whereas v=a u0+B/(2a) has order exactly -m. Equation (3) therefore
forces

    ord_alpha S >= m.                            (6)

This is an actual branch of the original generic P-fibre, not an
assumption that the other branch is retained. It uses the polynomial
Q on that retained branch and the already proved f-independence of E.
It covers alpha=0, where m=3 or 4, since B(0)!=0.

Only a possible nonzero root r remains. It is simple by (2). If
B(r)!=0, (6) applies. If B(r)=0, then B/a and hence R are regular
at r. Over K, t-R is a unit there. If S had a pole of order j>0,
the term (t-R)S_f in (5) would have exact pole order j+1, while
R'S/2 has pole order at most j. The right side has pole order one,
a contradiction. If S has no pole, the left side is regular and the
right side still has a simple pole, also a contradiction. Thus this
B(r)=0 case is impossible. Equivalently, dQ=-k df/(2av) would have
a nonzero residue on the smooth generic-fibre branch over r, whereas
a derivative of a rational function has zero residue.

Consequently either we have already contradicted (5), or S has no
finite poles at all and vanishes at f=0. There are no unexamined
finite places: (3) allows poles only at roots of a. In the r=0 case
there is just the single multiplicity-four root, handled by (6).

## 4. Same-M regularity prevents a pole at infinity

Write the M substitution as u=h(f)+f^-4 w and put z=1/f.
Since deg a=4, the element alpha(z)=a(1/z)z^4 is a unit in C[[z]].
The substituted P is a polynomial in w of degree two, with unit
leading coefficient alpha(z)^2. By hypothesis all its coefficients
are regular in z. In particular its w-linear coefficient is regular.
Since

    v=alpha(z)w+eta(z),   eta=a h+B/(2a),

that coefficient is 2 alpha eta. Hence eta is regular. Its constant
coefficient is eta^2+R, so R is regular at infinity as well.

The substituted Q is also a polynomial in w with regular coefficients.
Over K[[z]], divide it by the quadratic P-t in the variable w.
Its leading coefficient is a unit, so polynomial long division gives
a remainder r0(z,t)+r1(z,t)w with r0,r1 in K[[z]]. This operation
uses no division by z and has finite length. Using
w=(v-eta)/alpha, the coefficient of v in that remainder is r1/alpha,
which is regular in z. Uniqueness of the quadratic-field expression
(3) identifies this coefficient with S(f,t). Therefore S has no pole
at infinity.

A rational function of f over K with no poles on P1_K is constant
in f. Section 3 gives S(0,t)=0, so S=0. Equation (5) would then say
0=-k/(2a), contradicting k!=0. This proves the theorem.

## 5. Adapter for the marked z=(0,3,1) pattern

This section names every geometric input; it does not promote the
unreviewed universal structure lemma for arbitrary abstract twigs.
Assume the original plane has the actual chart

y'=f^5u+beta(f), deg beta<5,

and the reviewed E1 chart f=z^-1, u=z^3 lambda-z^5 beta(z^-1),
E2 degree identity, monomial E3/N valuations, and twig equations.
Assume P,Q are polynomial on that same plane, regular on its M,
with the corner pole orders p1=2, q1=3. At z=(0,3,1), E2 gives
deg_u P=2, and the twig equations give p3=5,pN=19.

Write P=A u^2+B u+C. Monomiality at E3 gives ord_0 A>=5,
since a term f^i u^2 has E3 value i-10. At N such terms have
value 4i-38, never -19 for integral i. Terms of C have nonnegative
N value, while f^i u has value 4i-19. The exact minimum -19 can
therefore only be attained by B's constant term. Thus B(0)!=0.

The corrected E1 leading-face theorem from the reviewed E1 packet
says the nonzero leading residue p(lambda) is a square with a double
zero at the M point lambda=l. It has degree at most deg_u P=2,
so p(lambda)=c(lambda-l)^2 with c!=0. This argument uses the
actual Keller equation and q1=3; it does not discard corner defects.
The coefficient of lambda^2 in the E1 substitution is A(z^-1)z^6.
The exact E1 pole order two forbids deg A>8, and the nonzero
lambda^2 coefficient of its z^-2 face forces deg A=8.

The free blow-up lambda=l+zw gives

    u=h(f)+f^-4 w,
    h(f)=(l f^2-beta(f))/f^5.

For any polynomial in f,u this substitution is a finite Laurent
polynomial in z,w. Regularity at generic M means its negative
z-power coefficients vanish as polynomials in w, hence all its
coefficients lie in C[z,w]. This holds for both original P and Q.
Every hypothesis of the algebraic theorem is therefore supplied,
and the marked quadratic pattern is impossible for a Keller pair.
No polynomial shear removing the low terms of beta is used.

## Controls, provenance, and limits

The closest P-only control P=f^8u^2+bu+c, b!=0, h=0 satisfies all
P-side assumptions but has no regular polynomial mate by the theorem.
This agrees with its previously reviewed contracted-line certificate.
For beta=0, P=(f^4u-lf)^2+u has h=l/f^3 and also lies within the
coefficient scope; its existing affine critical-point obstruction is
consistent. A coordinate P=u does have a Keller mate Q=-f, but fails
both deg_u P=2 and the M-regularity of Q. Thus the theorem does not
exclude an actual coordinate positive control.

No finite search, literature theorem, or numerical evidence is used.
The coefficient recursion, formal local branch, and polynomial
remainder are exact algebraic proofs valid for all mate degrees.
The dimension-two content is the two-variable Jacobian equation on
a quadratic generic fibre and the SAME marked surface infinity chart.
The three-dimensional normalization control has neither this quadratic
P-fibre nor this two-variable Jacobian equation; it is not asserted
invertible and is outside the theorem's hypotheses.

Source dossier (read at the frozen base recorded in freeze.json):
- docs/frontier-index.md, PLAN.md, docs/repo-atlas.md and registry
  entries for E1 and quadratic-submersion controls;
- research/autonomous-20260923/row8c-e1-face-low/proof.md and its
  review-luna/review.md (corrected E1 face and E2 valuation);
- research/autonomous-20260923/row8c-quadratic-critical-low/proof.md
  and review-luna/review.md (closest hostile control);
- research/coord-20260922/bb3-r8c-keller-leading-forms/proof.md,
  with its reviewed N/E3 valuations and twig equations;
- research/coord-20260922/bb2-r8c-A-morrow-ramanujam/proof.md
  for the explicit source chart, not universal structural promotion;
- docs/control-normalization.md and the source-transfer clauses of
  docs/agent/mathematical-contract.md.

The sole original-source applicability obligation outside this theorem
is production of this exact marked plane chart for the actual case.
Within that chart, arbitrary lawful beta and all polynomial Q degrees
are covered. The rest of row 8c and unrestricted JC2 remain OPEN.
