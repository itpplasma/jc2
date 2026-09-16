# Actual contradictions beyond the monic cubic calculation

Status: AUTHOR-PROOF, independent review pending. The graph exclusion below has the precisely identified literature dependency in section 2. These are scoped producers, not unrestricted JC2.

## 1. An arbitrary-degree vertical-line obstruction

Let P have positive y-degree and admit an actual polynomial mate Q with J(P,Q)=kappa!=0. Then P(c,y) is nonconstant for EVERY c in C. Equivalently, the positive-y-degree coefficients of P have no common root.

Proof. Suppose P(c,y) is constant; translate c to zero and subtract that constant. Restriction of the WHOLE Jacobian equation to x=0 gives

    P_x(0,y) Q_y(0,y)=kappa.

Units of C[y] are constants. Therefore a_i'(0)=0 for every i>=1, a_0'(0)!=0, and Q(0,y)=lambda*y+mu with lambda!=0. Set h_i=ord_0 a_i>=2 for the nonzero positive-degree coefficients. Write min_i(h_i/i)=a/b in lowest terms with a,b positive integers. Give x,y weights b,-a.

The least part of P is F(z), z=x^a*y^b, of weight zero, with F nonconstant. Every other term of P has positive weight, including a_0-a_0(0). The least weight ell of Q is at most -a. For its nonzero homogeneous part H one has

    J(F(z),H)=-ell*x^(a-1)*y^(b-1)*F'(z)*H.

This is nonzero, with weight ell+a-b<=-b<0. It is the unique lowest bracket row and cannot equal a constant. Contradiction. Every coefficient multiplicity and arbitrary mate support are retained.

This proves the degree-one sector's nonconstant-leading-coefficient obstruction and the all-degree pure-power obstruction without any denominator cancellation at an omitted line.

## 2. Exact external theorem used, with applicability

Nguyen Van Chau, 'Plane Jacobian conjecture for simple polynomials', arXiv:0711.3894v1 (2007), Theorem 4, PDF page 3: a polynomial map C^2 -> C^2 whose nonproper-value set has an irreducible component isomorphic to A^1 has a critical point. The PDF statement was read and visually checked. It references the author's 'A note on singularity and non-proper value set of polynomial maps of C^2', Acta Math. Vietnam. 32 (2007), 287-294, for a separate proof.

Application below: F=(P,Q) is an actual polynomial map with everywhere nonzero Jacobian. We explicitly construct an entire closed polynomial graph in its nonproper-value curve. A graph is isomorphic to A^1, so it is an irreducible component and the theorem contradicts the unit Jacobian. We do not apply the theorem to a rational mate, an abstract residue curve, a merely formal auxiliary covering, or a component mapping to a point.

The nonproper set of a dominant generically finite polynomial plane map is empty or an algebraic curve; this is the nonproper-set setup of the same source, not an assumption of properness. The graph is produced below from actual escaping analytic arcs for every parameter value.

No claim of novelty is made for the external theorem. No Abhyankar-Moh hypothesis is being inferred from a merely rational parametrization.

## 3. Simple leading-coefficient roots are excluded in EVERY degree

Let d=deg_y P>=2. If a_d(c)=0 but a_(d-1)(c)!=0, then P has no polynomial Keller mate.

Proof. Put t=x-c and z=1/y. The literal generic-fibre equation becomes

    G(t,z,p)=a_d(c+t)+a_(d-1)(c+t)z+...+(a_0(c+t)-p)z^d=0.

At t=z=0, G_z=a_(d-1)(c) is a nonzero COMPLEX CONSTANT. Formal implicit recursion gives a unique z(t,p) in C[p][[t]]. If h=ord_c a_d, then

    z=t^h u(t,p), u(0,p)=-a_(d,h)/a_(d-1)(c) in C*.

Thus substitution of any original polynomial Q gives a Laurent series in C[p]((t)) with a finite principal part. Differentiating G=z^d(P-p) on the fibre gives exactly

    P_y=-z^(2-d) G_z,
    dQ/dt=kappa*z^(d-2)/G_z.                            (L1)

The right side lies in t^((d-2)h) C[p][[t]]. Characteristic zero forces ALL negative t coefficients of Q to vanish. Hence

    Q(t,p)=q_0(p)+c_0*t^(1+(d-2)h)+higher,
    q_0 in C[p], c_0 in C*.                            (L2)

The assertion q_0 in C[p] uses the original polynomial substitution and the constant unit in the recursion; it is not deduced merely from a rational primitive.

For every complex p_0, the analytic implicit-function theorem gives the convergent same branch near t=0. Its y=1/z diverges, P stays p_0 and Q tends q_0(p_0). Thus the whole graph (p,q_0(p)) is contained in the ACTUAL nonproper set of F. Section 2 gives the contradiction.

Consequently a Keller component of degree d>=2 must satisfy

    rad(a_d) divides a_(d-1).                           (L3)

## 4. Exact P2 boundary labels for this eliminated exit

The valuation in section 3 has parameter t and residue coordinate p. Since y_p=1/P_y, equation (L1) gives

    ord_E(dx wedge dy)=(d-2)h,
    a_E=1+(d-2)h.

For the actual reduced target graph equation g(U,V)=V-q_0(U), (L2) gives

    ord_E g(P,Q)=a_E.

Thus the simple exit has the genuine P-horizontal label a_E and multiplicity m_E=a_E for this graph. It is excluded through its produced degree-one boundary projection, not through a fictitious universal tree/index bound. The arbitrary affine x-ramification index of note 03 is a different object.

## 5. Cubic refinement: every nonmonic leading root must be a repeated quadratic face

Write P=A y^3+B y^2+C y+D with nonconstant A. Sections 1 and 3 force, at EVERY root c of A,

    B(c)=0, C(c)!=0.

Put h=ord_c A and ell=ord_c B, allowing ell=infinity. In reciprocal coordinates

    G=A+Bz+Cz^2+(D-p)z^3.

The following three cases all yield the same forbidden polynomial graph, not merely a formal obstruction.

(a) h<2ell. Substitute x-c=t^2, z=t^h u. Divide G by t^(2h). Its leading equation is A_h+C(c)u^2=0, with two simple nonzero COMPLEX roots. At either root implicit recursion gives u in C[p][[t]], u_0!=0. Moreover P_y=-G_z/z has nonzero constant term -2C(c). Hence dQ/dt is regular, Q has no negative t coefficients, and its constant coefficient is polynomial in p. For each p the parametrization is an actual convergent escaping arc; section 2 applies. Using t^2 is a parametrization for this calculation, not the assertion of a new primitive in an auxiliary field.

(b) h>2ell. Substitute x-c=t, z=t^ell u and divide by t^(2ell). The nonzero root u_0=-B_ell/C(c) of B_ell u+C(c)u^2 is simple. Again the recursion has coefficients in C[p], and P_y has a nonzero constant term. The same graph contradiction follows.

(c) h=2ell and B_ell^2-4A_h C(c)!=0. Substitute x-c=t, z=t^ell u. Both nonzero roots of A_h+B_ell u+C(c)u^2 are simple. At either root -G_z/z has nonzero constant term, and the same proof applies.

Therefore a hypothetical nonmonic cubic Keller component must satisfy at every leading root

    h=2ell, B_ell^2=4A_h C(c).                          (L4)

In particular there are actual polynomials H,b and a in C* such that

    A=a H^2, B=H b, gcd(H,b)=1,
    rad(H) divides b^2-4aC.                            (L5)

This follows from the even multiplicities and exact half-multiplicities in (L4), not from a rational source change. It is a proved necessary condition, NOT yet a contradiction for all such coefficients.

## 6. Attack on a genuine repeated survivor: an unbounded family killed directly

For every integer h>=1 and every polynomial D(x),

    P=y*(x^h*y-1)^2+D(x)

has an affine critical point, hence no polynomial Keller mate. This family lies precisely in the repeated-face regime of (L4).

Indeed

    P_y=(x^h*y-1)*(3x^h*y-1).

If D'=0, the curve x^h*y=1 consists of critical points. If D'!=0, choose a nonzero complex root x_0 of the nonconstant polynomial

    27*x^(h+1)*D'(x)-4h.

Its constant term is nonzero, so all its roots are nonzero. At y_0=1/(3*x_0^h), one has P_y=0 and

    P_x=D'(x_0)-4h/(27*x_0^(h+1))=0.

This is a complete unbounded exclusion, including arbitrary D and arbitrary mate degree. It does not assume the corresponding two-chart Poisson construction.

## 7. The remaining nonmonic cubic structure is explicit

For (L5), the RATIONAL chart z=H*y gives the exact equation

    a*z^3+b*z^2+C*z+H*(D-p)=0.

With r=-b/(2a), T=C-b^2/(4a), and u=z-r, this becomes

    (r+u)*(a*u^2+T)+H*(D-p)=0.                         (L6)

The original coordinate is y=(r+u)/H; division by the nonunit H is NOT an allowed source automorphism. At a root of H, r is a unit and T vanishes. Thus repeated roots can persist until the parameter p enters the quadratic splitting equation. This produces a p-dependent coefficient field or a higher pole of Q, in contrast with the constant-unit recursions in sections 3 and 5. No bounded pole ladder, cancellation of H, or degree-reducing polynomial shear has been proved for arbitrary H,b,C,D in (L6).

The family in section 6 attacks, but does not exhaust, (L6). Monicization by a generic linear change may raise the y-degree above three. Consequently the constant-leading theorem in note 02 and (L5) do not yet solve every cubic chart, and neither is a terminal JC2 theorem.

## 8. Exact falsifiers and computation prediction

P=x*y^2+y with the RATIONAL mate Q=-1/y has J=1 and a finite boundary graph. It is not a polynomial plane Keller pair, so it must NOT be excluded by pretending that Q is polynomial in section 2.

Predicted checks: reciprocal differentiation agrees with direct P_y; implicit recursions at a simple root have polynomial p-coefficients; (L4)'s repeated-face algebra and (L6) expand identically; the critical-point equations of section 6 vanish exactly. A failed identity falsifies the corresponding formula. Finite tests do not establish the unbounded no-graph theorem or classify all repeated branches.
