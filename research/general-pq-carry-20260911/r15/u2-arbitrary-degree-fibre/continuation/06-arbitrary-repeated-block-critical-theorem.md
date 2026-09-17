# Arbitrary repeated blocks and arbitrary polynomial x-potentials

Status: AUTHOR-PROOF, independent review pending. This strengthens note 04's affine-perturbation example to arbitrary polynomial L, arbitrary repeated-block exponent, and arbitrary polynomial D. It is an explicit critical-point producer, not a search with bounded mate support.

## Theorem RB

Let r>=2, L in C[z] with L(0)!=0 and deg L>=1, and D in C[x] arbitrary. Then

    P(x,y)=y*(y L(xy)-1)^r+D(x)                          (1)

has an affine critical point. Consequently it has no polynomial Keller mate.

This includes the repeated cubic control of note 04, but does not assume that every higher-degree repeated face can be put into (1).

## 1. A polynomial parametrization of one critical curve

Set

    z=xy, H=yL(z),
    A(z)=(r+1)L(z)+r zL'(z), B(z)=L(z)+zL'(z).

Direct differentiation in the ORIGINAL x,y variables gives

    P_y=(H-1)^(r-1)*(yA(z)-1).

Thus the rationally parametrized curve

    y=1/A(z), x=zA(z)                                 (2)

lies on P_y=0 wherever A!=0. Notice that x(z) is actually polynomial. This is a parametrization of points, not a polynomial source-coordinate transformation.

On (2), H-1=-rB/A and the other native derivative is exactly

    P_x=D'(zA)+(-1)^(r-1)*r^r*B^(r-1)*L'/A^(r+2).     (3)

## 2. The constant-potential stratum

If D'=0, the nonempty original curve H=1 consists of critical points, since r>=2. To see it is nonempty, choose any z with L(z)!=0 and put y=1/L(z), x=zL(z). This retains the constant D stratum without dividing by D'.

## 3. The nonconstant-potential stratum: all forbidden roots are counted exactly

Suppose D'!=0. Put d=deg L>=1 and n=deg D'>=0. Define the actual polynomial

    C(z)=A(z)^(r+2)*D'(zA(z))
           +(-1)^(r-1)*r^r*B(z)^(r-1)*L'(z).          (4)

The first summand has degree (r+2)d+(d+1)n and nonzero leading coefficient. The second has degree rd-1. Therefore

    deg C=(r+2)d+(d+1)n.                              (5)

We must find a root of C at which A is NONZERO; merely exhibiting a numerator is not sufficient.

If A(alpha)=0, then alpha!=0 because A(0)=(r+1)L(0)!=0. At such a point,

    L(alpha)=-r*alpha*L'(alpha)/(r+1),
    B(alpha)=alpha*L'(alpha)/(r+1).

Hence C(alpha)=0 and A(alpha)=0 imply L'(alpha)=0 and then L(alpha)=0. The common roots of C and A are thus exactly repeated roots of L.

Let alpha be a root of L of multiplicity ell>=2. Because alpha!=0,

    ord_alpha A=ord_alpha B=ord_alpha L'=ell-1.

The second summand of (4) has EXACT order r(ell-1), while the first has order at least (r+2)(ell-1), which is strictly larger. Therefore

    ord_alpha C=r(ell-1).                             (6)

Let N be the number of distinct roots of L. The total multiplicity of all forbidden C-roots is exactly r(d-N). But (5) gives

    deg C-r(d-N)=2d+(d+1)n+rN>0.                     (7)

There is consequently a complex root z0 of C with A(z0)!=0. Substitution into (2) gives a genuine finite original point (x0,y0), and (3)-(4) give P_x=P_y=0 there. This proves RB for arbitrary L,D,r.

The roots at singular/degenerate coefficients were not dropped: repeated roots of L are precisely the forbidden denominator roots, and their multiplicities are removed by the exact count (6).

## 4. Falsifier and scope

Nonconstancy of L is essential. With L=2 and D=3x,

    P=y*(2y-1)^r+3x, Q=y

is a polynomial automorphism with J=3. Its inverse is x=(U-V*(2V-1)^r)/3, y=V, and all four identities hold. The degree estimate (7) deliberately does not apply at deg L=0.

The theorem excludes an arbitrary repeated-block family but not arbitrary R(x,xy) in place of D(x), arbitrary additions of independent negative rows, or all unequal source weights. No polynomial Keller counterexample and no unrestricted degree-one theorem is asserted.

## 5. Executed exact evidence

scripts/check_repeated_block.py passed 268 exact assertions under Python 3.13.5 / SymPy 1.14.0. It differentiates the original polynomials independently before substituting (2); checks the exact common-root multiplicity polynomial, admissible-root degree and denominator guards for multiple L and D; retains constant potentials; and verifies the constant-L automorphism with all four inverse identities.

Executed script SHA256: c7b309bb432239a9fc0a7cf14540e38a7bf3afc79aea1cb959be9e5474284581.

The finite regressions supplement, not replace, the symbolic degree and multiplicity proof (2)-(7).
