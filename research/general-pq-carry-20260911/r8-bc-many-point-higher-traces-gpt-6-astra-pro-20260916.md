# R8-4 continuation: higher origin traces and collinear-divisor exclusion

**Hypotheses and scope.** Use the full corrected normalized GGV equation,
notation and bc!=0 contract of [R8] below, over C, d>=4, both leading
roots and both m strata. All new results are **AUTHOR PROOF, unreviewed**.
Theorem 3.2 and Theorem 3.3 explicitly require m=0. Lemma 3.1 treats
both m strata. These are sector theorems, not the uniform bc!=0 exclusion.

[R8] r8-bc-many-point-gpt-6-astra-pro-20260916.md.
[R7A] r7-bc-squarefree-gpt-6-astra-pro-20260915.md.
Rows below are computed from the original square E in [R8], not from a
trace expression that is assumed to agree with it.

## 3.1. Reality descends from A in BOTH m strata

**Lemma 3.1 (AUTHOR PROOF).** Suppose the FULL normalized equation holds,
A has real coefficients, and q is monic of degree d>=3. Both roots of
F_d(a)=0 are permitted. Then m and q have real coefficients/values.
More generally, for fixed complex A,m,b,c and the allowed a, there is
at most one monic degree-d polynomial q satisfying the full equation.

Proof. Put z=q-m/2. Multiplying the original E by 8/3 gives a depressed
quartic polynomial in z:

    P(z)=z^4+U*z^2+W*z+Z,
    U=-8A+4by-3m^2/2,
    W=m*(4by+(8/3)c*y^2-m^2).                              (3.1)

The coefficient Z involves only real rational constants, A,A',b,c,m^2
and y. Since A is real, b,c and m^2=-4A(0) are real. Also

    F_d(1/4)=-d/2 != 0, so 2-8a != 0.                     (3.2)

If m is nonzero purely imaginary, U,Z are real and W is purely imaginary.
Thus z and -conj(z) are both roots of P. Subtraction gives

    (z+conj(z))*[(z-conj(z))*(z^2+conj(z)^2+U)+W]=0.

The first factor has leading coefficient 2. The second large factor
z^2+conj(z)^2+U has degree 2d and leading coefficient 2-8a. Since deg W
is at most 2, the bracket can vanish only when z=conj(z) and W=0.
But z(0)=m/2 is then both real and nonzero purely imaginary, impossible.
Hence m is real (including m=0).

Now all coefficients of P are real, and z,conj(z) are roots. The quotient
of P(z)-P(conj(z)) by z-conj(z) is

    (z+conj(z))*(z^2+conj(z)^2+U)+W,

with nonzero leading coefficient 2*(2-8a), hence cannot vanish. Therefore
z=conj(z), and q is real. The same subtraction, with any two monic
polynomial roots instead of conjugates, proves uniqueness over C. QED.

Consequently, if all roots of A lie on a line rho*R through zero, the
weighted dilation Q(Y)=rho^(-d)q(rho Y), Abar(Y)=rho^(-2d)A(rho Y)
makes Abar real (a remains real) and then makes Q and the transformed
m real. No translation of the marked origin is used. This extends the
m=0 reality argument of [R7A, Corollary 3.1] to both strata.

## 3.2. A complete collinear-divisor exclusion at m=0

Write q=u*y^2+O(y^3) and A=by+cy^2+a3*y^3+a4*y^4+O(y^5).
Direct expansion of E in the m=0 stratum gives

    E_4=-6b*a3-2c^2,
    E_5=-8c*a3-10b*a4-(3/2)b*u^2.                         (3.3)

Thus E_4=E_5=0 force

    a3=-c^2/(3b),
    a4=4c^3/(15b^2)-3u^2/20.                             (3.4)

For z_i=-1/alpha_i, alpha_i the roots of D=A/y with multiplicity, let
s_j=sum z_i^j and lambda=c/b. Newton identities give

    s1=lambda, s2=(5/3)lambda^2,
    s3=(14/5)lambda^3-9u^2/(20b).                        (3.5)

**Theorem 3.2 (AUTHOR PROOF).** There is no FULL normalized complex
m=0, bc!=0 solution with all roots of D on any line through the marked
origin. All d>=4 and both leading roots are covered. No squarefreeness
or prior reality assumption on q is needed.

Proof. Apply the weighted dilation and Lemma 3.1 to make D,q,b,c real.
First suppose c<0. For real z_i,

    s3^2 <= (sum |z_i|^3)^2 <= (sum z_i^2)^3=s2^3.          (3.6)

But (3.5) says

    s3/lambda^3=14/5-9*b^2*u^2/(20*c^3) >= 14/5,
    s2^3/lambda^6=125/27,
    (14/5)^2-125/27=2167/675 > 0,

contradicting (3.6). This part uses ONLY E_4=E_5=0, real jets and c<0;
it is a new origin-row exclusion, independent of A|V.

If c>0, apply [R7A, Theorem 3]: for real m=0 data with A|V, k=ord_0 q>=2,
D must have at least 2k-2 nonreal roots counted with multiplicity. The
FULL equation supplies A|V, so real-split D is impossible. That theorem
is cited, not reproved or assigned a stronger review status. The case
c=0 is outside bc!=0. This proves the stated complex collinear sector.
QED.

This closes the sign c<0 left out of [R7A, Corollary 3.1]. It does NOT
turn arbitrary complex root configurations into collinear ones.

## 3.3. A further angular obstruction from squared inverse roots

**Theorem 3.3 (AUTHOR PROOF).** Assume m=0, bc!=0, ord_0 q>=3 and only
E_4=E_5=E_6=0. With alpha_i the nonzero A roots, including multiplicity,

    0 is in relint(conv{alpha_i^2}).                       (3.7)

Thus the roots cannot be supported in the preimage of a closed half-plane
under squaring, with at least one squared root off the boundary. This
includes two opposite angular sectors of opening pi/2 each. In particular,
no collinear D is possible at this origin order, for ANY complex c,
without using [R7A] or a reality descent.

Proof. Up to the indicated rows q contributes nothing. Set x=(c/b)y and
write D/b=1+x+d2*x^2+d3*x^3+d4*x^4+O(x^5). From the original square,
with q omitted only at these orders,

    E=2b^2*y^2*(F^2-2x*F*F'-F+x)+O(y^7), F=D/b.

The coefficients give d2=-1/3, d3=4/15, d4=-29/105. Equivalently
A's y^3,y^4,y^5 coefficients are
-c^2/(3b), 4c^3/(15b^2), -29c^4/(105b^3).
Newton identities therefore give

    s2=(5/3)lambda^2,
    s4=(1489/315)lambda^4,
    s4=(1489/875)*s2^2.                                  (3.8)

Apply [R8, Lemma 2.1] to w_i=z_i^2, beta=1489/875>1. Inversion preserves
separating half-planes as in [R8, Theorem 2.2], proving (3.7). QED.

The trace form is 875*Tr(T^4)=1489*(Tr(T^2))^2 with T=-y^(-1) on
C[y]/(D). Both reduced and nonreduced algebras are allowed. A trace
pairing being nondegenerate is neither needed nor misused as positivity.

## 3.4. Why the first-row theorem cannot be extended to m!=0 for free

For general m, let u=[y^2]q. The same original-square calculation gives

    E_4=m^2*a4-6b*a3-2c^2-2cmu+(3/4)m^2*u^2.             (3.9)

The terms involving m have not vanished. In particular, there is an
all-degree local control even at BOTH leading roots: choose a root a of
F_d, put A=a*prod_(j=1)^(2d)(y-j), choose either m with m^2=-4A(0),
and let b=A'(0), c=[y^2]A. Then m,b,c are nonzero and A has 2d DISTINCT
positive roots, all lying strictly in a half-plane through zero. Equation
(3.9) is a nonconstant quadratic in u, so choose one of its complex
roots and put q=y^d+u*y^2+m. All normalized origin jets, the leading
root and E_4=0 hold. This is not claimed to satisfy the other rows.

This is a control against extending Theorem 2.2 across m=0 without a
new argument. It is not a GGV solution or a counterexample to B16.
The general m!=0 many-point sector remains an explicit first gap.
