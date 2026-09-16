# Arbitrary-end coefficient calculation and the complete conditional FE consumer

2026-09-16. AUTHOR-PROOF of the stated calculations and conditional implication.
FE itself is NOT proved here. No polynomial Keller counterexample is supplied.
The original-field inverse assembly is banked in R15-P1/05; it is spelled out
below because the requested endgame must not hide a properness or puncture step.

## 1. At an arbitrary actual finite missing end

Let P,Q in A=C[x,y] satisfy J(P,Q)=kappa!=0. Put K=C(P), L=C(x,y),
and let k be an algebraic closure of K. Work on the smooth projective
completion of the original geometric generic P-fibre.

At a missing point at least one original coordinate has a pole: otherwise
both extend there and give a point of the smooth affine fibre, contradicting
missingness. A determinant-one linear source change lets x have pole order
a>=1. In the original completed DVR over k, absorb the unit in its Laurent
expansion into an a-th root of a unit. This changes the uniformizer inside
the same completed DVR; it introduces no auxiliary ramified extension.
We may therefore use a TRUE uniformizer t with

    x=t^-a, y=Y(t,p)=sum_{j>=j0} y_j(p)t^j,
    P(t^-a,Y)=p,
    Q(t^-a,Y)=q0(p)+q_e(p)t^e+..., q_e!=0.           (1)

The coefficients lie in k. The derivation d/dp extends uniquely to the
algebraic coefficient field in characteristic zero; take t fixed for this
coefficientwise differentiation. Differentiating the exact P equation gives

    P_y Y_p=1.

The complete original Keller equation, or its wedge form, gives

    Q_t=kappa*a*t^(-a-1)Y_p.                        (2)

Thus

    ord_t(P_y)=-a-e,
    ord_t(Y_p)=a+e,
    [t^(a+e)]Y_p=e*q_e/(kappa*a)!=0.               (3)

Equivalently the leading coefficient of P_y is kappa*a/(e*q_e).
No use of the x-projection ramification in place of Q-ramification occurs.
In particular all y_j below j=a+e have zero p-derivative.

The actual polynomiality constraint is still the SAME finite polynomial

    Q(t^-a,Y)=sum_{i,j} c_ij t^(-a*i)Y^j,
    c_ij in C, finitely many nonzero.               (4)

One cannot replace it by an arbitrary formal primitive. If ord(Y)>=-b,
b>=0, the constant term of a monomial t^(-a*i)Y^j with j>=1 can read
coefficients of Y up to index a*i+b*(j-1). These indices are not uniformly
bounded for arbitrary polynomial Q. Equations (2)-(3) therefore do not,
by themselves, force the finite boundary value q0 to be constant or make
the coefficient in (3) impossible.

The all-e example in note 01 realizes (1)-(3) exactly with a=1,
Y=p*t^(e+1)-t^e and q_e=1/e. It fails (4) globally for its exact mate.
Note 02 instead retains (4) with global polynomials and ramification e,
but fails the exact equation (2) beyond the prescribed finite jets. Neither
control meets both hypotheses, and neither is an FE counterexample.

## 2. Why the original generic fibre is geometrically integral

This prerequisite is not silently assumed. The argument applies to every
polynomial submersion P and matches the constant-field proof in the
one-shot torsion packet.

Let K' be the relative algebraic closure of K=C(P) in L. It is finite over K.
Let B be the integral closure of C[P] in K'. It is a finite normal affine
curve algebra. Every element of B is integral over C[P], hence over A;
since it lies in L and A is integrally closed, it belongs to A. Thus A2
maps to the smooth affine curve C'=Spec B.

Choose an affine line on which P is nonconstant. Its map A1 -> C' is
nonconstant. On smooth projective completions it extends to a nonconstant
finite map P1 -> Cbar'. Riemann-Hurwitz gives genus(Cbar')=0. Every point
of Cbar' omitted from C' has all its preimages in the single point infinity
of P1; surjectivity therefore permits at most one omitted point. There is
at least one, since C' is a positive-dimensional affine curve. Hence
C'=A1, B=C[R] for some R in A, and P=h(R) with h in C[t].

If deg h>1, take a complex root c of h'. The nonconstant polynomial R-c
has a zero in A2, and grad(P)=h'(R)grad(R) vanishes there, impossible.
Thus deg h=1 and K'=K.

Here is the field-base-change step explicitly. An irreducible polynomial
f(T) over K cannot acquire a proper monic factor over L: the coefficients
of that factor are symmetric functions of roots of f, hence algebraic over
K, and if they belong to L they belong to K. This would contradict
irreducibility over K. Every finite extension of K is simple in characteristic
zero, so L tensor_K K1 is a field for every finite K1/K. Passing to the
algebraic closure gives a domain. The original generic affine fibre and
its smooth projective completion are therefore geometrically integral.

The nonzero derivation D has rational constants exactly K as well. A
D-constant transcendental over K would form a transcendence basis with P;
D would vanish on that basis and, by separability, on L, a contradiction.
An algebraic D-constant is already in K by the preceding argument.

## 3. Degree, ramification and the exact defect identity

P and Q are algebraically independent. If R(P,Q)=0 were a nonzero relation
of smallest total degree, differentiation and inversion of the Jacobian
matrix would give R_U(P,Q)=R_V(P,Q)=0. Any nonzero partial derivative is a
relation of smaller degree. Hence both partial derivatives are zero,
forcing R to be a constant in characteristic zero, a contradiction.

Let

    n=[L:C(P,Q)]>=1.

On the smooth projective geometric generic fibre Cbar, q=Q is a nonconstant
separable function of degree n. Degree is unchanged by extension of the
constant field: on a nonempty target open the finite morphism is locally
free of rank n, and base change preserves that rank; geometric integrality
ensures we have not split the source into separate constant-field components.

On the original affine fibre U, the relative differential

    omega_P=dy/P_x=-dx/P_y

is regular and nowhere zero. The two expressions are used on their
respective charts, which cover because the gradient is nowhere zero.
The identity dq=kappa*omega_P shows q is unramified at every point of U.
All poles of q are missing points because Q is polynomial.

Split the missing set into T_fin and T_inf. Write r=|T_inf|>=1,
and b_v=-ord_v(q)>0 at each pole. Then sum_(T_inf) b_v=n. At a finite
missing point write e_v=ord_v(q-q(v))>=1. In characteristic zero the
ramification contribution is e_v-1 (and at a pole b_v-1).
Riemann-Hurwitz therefore gives the EXACT identity

    2g-2=-2n+sum_(T_fin)(e_v-1)+sum_(T_inf)(b_v-1),
    sum_(T_fin)(e_v-1)=n+r+2g-2.                    (5)

Reference for the curve theorem and characteristic-zero different orders:
Stacks Project, Section 53.12, tag 0C1B; Lemma 53.12.2, tag 0C1D.
The hypotheses are smooth proper geometrically integral curves and a
nonconstant separable map, all verified above.

## 4. Insert FE, and only here

Assume FE for this actual pair: e_v=1 for every v in T_fin. Then (5) becomes

    n+r=2-2g.

Because n>=1, r>=1, g>=0, it forces

    n=1, r=1, g=0.                                 (6)

This proves ORIGINAL field equality C(x,y)=C(P,Q).
It does NOT yet prove T_fin empty: an abstract P1 with extra finite points
removed can still have degree-one q. The total puncture count is not
inferred from ramification alone. Polynomiality of the original plane
coordinates will remove those remaining holes below.

## 5. Denominator cancellation without assuming properness

Let phi:C[U,V] -> A send U,V to P,Q. It is injective by algebraic independence.
If nonzero a,b in C[U,V] are coprime, then a(P,Q),b(P,Q) are coprime.
Indeed, if an irreducible r in A divided both, the prime contraction
phi^-1((r)) would contain a,b. It has neither height zero nor height one:
a height-one prime in the two-dimensional UFD C[U,V] would give a common
irreducible factor of a and b. Thus the contraction is maximal, necessarily
(U-u,V-v) for some complex u,v. Therefore r divides both P-u and Q-v.
Writing P-u=rP1 and Q-v=rQ1 and expanding the derivatives shows every term
of J(P,Q) is divisible by r, contradicting kappa!=0.

By the field equality in (6), choose reduced expressions

    x=a(P,Q)/b(P,Q), y=c(P,Q)/d(P,Q),
    gcd(a,b)=gcd(c,d)=1.

Since x is polynomial, b(P,Q) divides a(P,Q). Coprimeness after pullback
forces b(P,Q) to be a unit. By injectivity, b itself is a nonzero constant.
The same argument makes d a nonzero constant. Set

    A(U,V)=a(U,V)/b, B(U,V)=c(U,V)/d.

These are genuine polynomials, and the two identities are individually proved:

    A(P,Q)=x, B(P,Q)=y.                              (7)

No finite-degree-one normalization is being treated as a proper map without
proof; this is direct UFD denominator cancellation on the actual plane.

## 6. Both right identities and the final puncture count

Substitute (P,Q) into P(A(U,V),B(U,V))-U. By (7) the result is zero.
Injectivity of phi gives P(A,B)=U. Independently the identical substitution
argument for Q(A(U,V),B(U,V))-V gives Q(A,B)=V. Thus

    A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V.           (8)

Now A=C[P,Q], so the original generic-fibre ring is K[Q]. It is A1_K;
its smooth completion is P1_K and exactly one point is removed, the pole
of Q. Hence T_fin is empty and there is exactly one place at infinity.
In fact every fibre P=c is A1, by the same polynomial inverse.

For exact computable coefficients, A and B may be recovered from the graph
ideal (U-P(x,y),V-Q(x,y)) by elimination once (6) is established. No claim
is made that this algorithm has supplied that missing hypothesis.

## 7. Exact remaining implication

The prior component-principal-part theorem defines, whenever D has a rational
slice q, its affine polar data modulo common rational functions of P.
It vanishes exactly when q can be corrected to a polynomial slice. A finite
missing end and its e are unaffected by such a correction, which is constant
on the generic P-fibre.

The unproved global implication is: if some actual finite missing end has
e>1, then at some finite P-value an affine componentwise polar coefficient
of the rational slice is NONDIAGONAL. Note 01 produces precisely (1/e,0)
at P=0 for its all-e family. No argument here forces such a coefficient for
an arbitrary polynomial submersion admitting a rational slice. For an actual
polynomial Keller Q the polar class is zero already, so assuming its
nonvanishing would be the missing theorem, not a proof.

Notes 01-02 therefore execute falsifier mode and isolate the global gluing
condition. Sections 2-6 above prove the entire FE-to-four-inverse implication,
with FE expressly conditional. The terminal verdict remains OPEN.
