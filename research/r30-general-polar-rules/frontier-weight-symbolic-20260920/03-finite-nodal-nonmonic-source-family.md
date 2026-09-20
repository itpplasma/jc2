# A finite nodal family on the actual nonmonic valuation surface

20 September 2026. **AUTHOR-PROOF AND EXACT AUTHOR COMPUTATION; independent
review required.** Source surface read and checked against main
`c3b7ffb74f5491c5a6618d31db7417be372f5eed`; no reviewed scope is promoted.
This constructs genuine characteristic-zero polynomial plane maps with an
actual full finite normalizer, actual retained/missing endpoints, and the
nonmonic transverse index four. They are explicitly NOT Keller maps.

## 1. The fixed source and previously reviewed input

All functions below belong to the SAME B=C[x,y]. Put

    H=y^2-x^3-2x, K=xH-1,
    L=xK^2, U=yK^3, V=yHK, W=yH^2,
    S=C[H,K,L,U,V,W].

The input is the surface theorem and its independent review:

- ../frontier-essential-jets-20260920/09-astra-nonmonic-surface-and-exact-volume.md
- ../frontier-essential-jets-20260920/09-astra-nonmonic-surface-and-exact-volume-luna-review.md

At their reviewed scope, Y=Spec S is a smooth normal affine surface,
X=Spec B is its open subset D(H) union D(K), and Y minus X is exactly
one smooth affine line E=A1_V. All points of E, including V=0, are covered.
The exact source chart is

    x=z^-2, y=z^-3+z+z^6 w,
    V|E=2w, W=z+O(z^2), dx wedge dy=-2z^3 dz wedge dw.

The chart is etale along its axis as a map to Y. Also S is finite of
rank six over C[L,H]. This does NOT automatically make S finite over an
arbitrary new pair: that is proved separately below.

## 2. Explicit family and conclusion

Define

    T(K)=1-K+K^2-K^3,
    R0=U-V T(K),
    P=L+H^3,
    Q_M=R0+H^M,                    integer M>=7.             (1)

**Theorem.** For every M>=7:

(a) S is the full finite normalization of C[P,Q_M] in C(x,y), and
    [C(x,y):C(P,Q_M)]=6M.

(b) The actual nonproper-value locus is the irreducible nodal cubic

    D: q^2-p(p-1)^2=0,

    and the missing divisor map is its normalization

    E=A1_t -> D,       (p,q)=(t^2,t^3-t),  t=V.           (2)

(c) The generic transverse ramification index of this actual finite map
    along E is FOUR, not merely the formal source-volume exponent.
    The node (1,0) has the two actual missing points t=+1,-1. At each,
    one target branch pulls back as 4E and the other as a smooth retained
    curve transverse to E. These are actual retained/missing endpoints.

(d) The polynomial source Jacobian J_M is nonconstant. Its boundary value is

    J_M|E = 8 t^2(t^4+t^2-1).                            (3)

    It is nonzero, equal to 8, at both node preimages. Its zeros along E
    are t=0 and the four roots of t^4+t^2-1; these strata are not discarded.

For M=7, the pullback Q_7^2-P(P-1)^2 is squarefree in C[x,y]. Thus even
the reduced retained multiplicities of this particular target pullback can
be retained, rather than imitated by a nonreduced source factorization.

## 3. Finiteness proof, uniform in M, not a degree-box experiment

Use p=P and h=H as independent variables. Since L=p-h^3, the known
finite rank-six extension S/C[L,H] is also finite of rank six over C[p,h].
All six conjugates of R0 are integral over that polynomial ring. Therefore

    C(p,h,t)=Norm_(C(x,y)/C(p,h))(t-R0)
            =t^6 + sum_(i=1)^6 a_i(p,h)t^(6-i)           (4)

is in C[p,h,t], and C(p,h,R0)=0.

We bound the h-degrees of the coefficients at the generic p, without
specializing a source parameter. The identities

    K^3+K^2=H L,
    U^2=H K^6+L^3+2L K^4,
    L R0=U(L-1+K^4)                                    (5)

hold in the original source. For any extension of the h-infinity valuation
of C(p,h), normalize the base pole order of h to one. A conjugate of K
has pole order at most 4/3, since L=p-h^3. A conjugate of U has pole order
at most 9/2. The last identity then gives a pole bound for R0 of

    9/2 + 16/3 - 3 = 41/6.

All conjugates satisfy these bounds; cancellation can only improve them.
The elementary-symmetric expressions in (4) consequently satisfy

    deg_h a_i <= floor(41 i/6).                          (6)

These rational pole bounds are on extensions of one discrete valuation;
no irrational discrete-valuation branch or false partial-derivative bound
is being used.

Substituting t=q-h^M in (4) gives a polynomial C(p,h,q-h^M) annihilating
H over C[P,Q_M]. Its leading term in h is h^(6M), with coefficient 1:
for every i>0,

    floor(41i/6)+M(6-i) < 6M,

because M>=7. Thus H is integral over C[P,Q_M]. Since S is finite over
C[P,H], transitivity of finiteness proves (a)'s finiteness assertion.
Dimension two gives algebraic independence of P,Q_M. Normality and the
common fraction field then make S exactly the full integral closure.
This rules out unrecorded missing curves outside Y for THIS family.

For the exact degree, tensor S over C[p] with C(p). It is a torsion-free
finite module over the PID C(p)[h], hence free of rank six. Over
C(p,q)[h], multiplication by q-Q_M has determinant C(p,h,q-h^M).
Its cokernel has dimension 6M over C(p,q), by Smith normal form and the
degree of this nonzero determinant. That cokernel is the generic fiber
S tensor_(C[P,Q_M]) C(p,q), a field since S is a domain finite over the
base. Hence the field degree is exactly 6M, not just at most 6M.

## 4. Boundary image, nonproperness, and the actual index

On E, H=K=W=0, L=V^2 and U=V^3. Hence (2) follows immediately from
(1). The pair (t^2,t^3-t) is finite, generically one-to-one, and immersive:
its derivatives 2t and 3t^2-1 have no common zero. Its only multiple image
is t=+1,-1, mapping to the ordinary node (1,0). Thus it is the normalization
of the displayed irreducible cubic.

Since Y is the full finite normalizer and E is the entire complement of X,
the boundary-image theorem gives the actual nonproper locus pi(E)=D.
No arbitrary target curve has been substituted for that locus.

Direct exact differentiation of the original polynomials and substitution
of the chart give (3). The result is independent of M>=7. One can separate
this uniformity from the finite coefficient calculation: J(L,H) has
valuation -2 and v(H)=2, so J(L,H^M) has value 2M-4>=10. Also
v(J(H^3,R0))>=2 by the coefficient valuation of two differentials relative
to dx wedge dy=-2z^3 dz wedge dw. Thus neither added term changes the
value-zero coefficient of J(L,R0). That coefficient is precisely
8V^2(V^4+V^2-1).

Consequently J_M is a unit at the generic point of E and

    ord_E(dP wedge dQ_M)=ord_E(dx wedge dy)=3.

For the finite map at a generic smooth point of D in characteristic zero,
this equals e_E-1. Hence e_E=4. This is where the earlier degree-six
(L,H) control differed: its source Jacobian had a pole along E and its
actual index was two. The present family repairs that mismatch.

At t=+1 or -1, (3) is still a unit and the tangential map is an immersion.
Choose analytic target node branches f,g so that f vanishes on the branch
parametrized by that point of E. In smooth source coordinates (u,v),

    f(P,Q_M)=u^4 * unit,
    g(P,Q_M)=v * unit after a regular local change,
    E=(u=0).                                             (7)

The unit in the first equation is nonzero at the point because the boundary
Jacobian is 8 and the tangential derivative is nonzero. The second target
branch intersects the parametrized branch transversely, giving the second
equation. Its inverse-image curve is retained away from u=0 and meets E.
This proves the actual endpoint and transverse local assertions.

At the zeros of (3) we do not assert the cyclic form (7), constancy of the
local fiber length, or zero Euler excess. Finiteness and the smooth source
surface still hold there by sections 1 and 3. These exceptional points,
retained critical curves, and target infinity are not to be deleted when
using the family as a control.

## 5. Squarefree pullback and removal of the easy repeated-factor defect

The simplest precursor would use P=L=xK^2, which visibly has a repeated
factor and forces J(L,Q) to vanish on K=0. The choice P=L+H^3 in (1)
removes that particular defect. Exact source computation gives

    gcd(P,P_x,P_y)=1,
    J_M mod (K) = 6 y^2 H^4 mod (K),                    (8)

for M>=7 (the same formula in fact holds for M>=3). The second residue is
not identically zero on K=0; K is no longer a forced critical component.
This does not assert that P is a submersion or that the full map is Keller.

For M=7 set F=Q_7^2-P(P-1)^2. Direct expansion gives F monic of y-degree
28. The specialization F(1,y) still has degree 28 and is squarefree modulo
101. This proves squarefreeness in C[x,y]: a repeated y-dependent factor
would survive with positive y-degree at x=1 because the total leading
coefficient is 1, contradicting the exact modular gcd; a vertical factor
would divide the constant leading coefficient, so cannot occur. This is an
exact finite-source certificate, not a statement about all M inferred from
a computation. For M>7 no squarefreeness claim is needed here.

For M=7 the source Jacobian has the exact values

    J_7(0,0)=-1,       J_7(1,0)=59620.

Thus it is nonconstant, and over C it has a nonempty critical divisor in X.
More generally (3) is a nonconstant boundary value for every M, so no J_M
is a nonzero constant. None of these maps is a Keller counterexample.

## 6. Actual retained ideals and signed records

At each of the node preimages, the complete retained divisor of the
pullback of D is the second branch in (7), not E. Its exact local
symbolic ideals are

    I_n=(g(P,Q_M)^n),      n>=1.                         (9)

At the generic missing prime they are the unit ideal. This is a direct
instance of note 02's all-power automaticity, with actual geometric labels.
Globally the retained ideal is the contraction S intersect F^n B as in the
existing retained-localization theorem; no ordinary/symbolic substitution
is made at a singular ring (this Y is smooth).

For M=7, any actual affine UFD factorization F=c product rho_i is reduced.
Its divisors on this same Y necessarily obey

    div_Y(rho_i)=C_i + m_i E,
    sum_i m_i=4,
    [C_i]=-m_i[E].                                      (10)

The integers m_i can have either sign. The norm and infinity identities
are those of these actual rational functions on the actual finite
normalization; no effective-factor inequality is added. This note does not
claim to have enumerated every factor rho_i, every discriminant component,
or a resolution-at-infinity intersection table. The realization itself is
explicit, so those are well-defined data of one source, not glued data from
unrelated models. Retained critical divisors MUST be included in any full
ramification, trace, or Euler calculation.

## 7. What this falsifies, and what remains genuinely open

The following conjunction is compatible on an actual polynomial A2 source:

- the reviewed fixed nonmonic valuation surface and exact source volume;
- a full finite normalizer, with no extra missing components hidden outside it;
- a nodal ACTUAL nonproper curve, with two actual retained/missing endpoints;
- generic transverse index four and unit boundary Jacobian at those endpoints;
- actual retained symbolic ideals at every power;
- and, for M=7, a reduced affine pullback of the nonproper curve.

Therefore these properties, without the global absence of retained critical
curves, cannot prove the desired same-source contradiction. This is stronger
than a formal chart, an anonymous target nodal cubic, or the earlier index-two
nonmonic control. It still does NOT satisfy all the conditions of a hypothetical
Keller source: in particular its full Jacobian is nonconstant, and the common
leading-root conditions forced by J=1 are not asserted for this pair.

The family also has unbounded field degree 6M while retaining the same entire
boundary parametrization, index, and any fixed finite chart jet once M is
large enough. The difference between Q_M and R0 has valuation 2M. A finite
jet cannot silently be used to bound the degree even within these full
polynomial-source finite normalizers. This is not a new argument that finite
jets alone are insufficient for the constant-Jacobian equation.

The improved positive target is to force a retained critical divisor for
EVERY relevant polynomial pair, using its global leading forms or sections,
not just for (1), or to prove the complete global Jacobian equation impossible
by another invariant. The construction above proves no such universal
assertion. The corresponding Euler identity for Keller sources must not be
applied after suppressing the actual retained critical locus of this family.

## 8. Exact replay and review boundary

The author recomputed the resultant characteristic polynomial, its coefficient
degree bounds for the concrete shifted base, (3), (8), the two source values,
and the degree-preserving squarefree specialization using SymPy. A standalone
checker is supplied separately. The all-M finiteness/degree proof is the
valuation-and-norm argument in section 3, not a bounded CAS census.

Fresh Luna review: independently check the rank-six input and norm bound,
the Smith-normal-form degree argument, the node-local unit assertion, and
the modular squarefreeness inference. Full repository gate was not executed
because no repository checkout was available; no gate PASS or independent
review is claimed.
