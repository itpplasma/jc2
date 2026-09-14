# Keller forcing of constant Magnus data on a signed strip

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

Working packet:

    TERMINAL CLAIM: unrestricted JC2 over C, or an exact genuine plane Keller
      counterexample.
    ESTABLISHED: signed-strip source coordinates, actual Keller bracket, and
      the canonical D-adic tail theorem.
    FIRST GAP: whether the constant-Magnus/full-scalar-tail hypotheses used by
      the chart application are consequences of the actual Keller identity.
    FALSIFIER: a signed-strip Keller branch with a nonconstant finite Magnus
      coefficient or a nonconstant scalar-tail integration constant.

Let `0<alpha<beta`, `Delta=beta-alpha`, `p>=1`, `n=beta*p`, and let
`A(z,t)` be monic and depressed of t-degree `n`. On the normalized source
chart

    X=z^beta,  Y=z^(-alpha)t,

the actual plane Keller identity gives

    [A,B]_(z,t)=A_z B_t-A_t B_z=beta*z^(Delta-1).       (1)

Put `C=A^(1/n)=t+O(t^(-1))`. The Laurent expansion of the polynomial target
in the local parameter `C` is unique:

    B=sum_(j<=m) b_j(z) C^j.                             (2)

The coefficients in the finite window `m>=j>=2-n` are the finite Magnus
coefficients; lower coefficients are the expansion of the polynomial part and
belong to the tail calculation.

In coordinates `(z,C)`, `A=C^n` and `C_t=1+O(C^(-2))` because `A` is
depressed. The chain rule gives the exact identity

    [A,B]_(z,t)=-n*C^(n-1)*C_t*sum_j b'_j(z) C^j.        (3)

The right side of (1) has C-order zero. Comparing the highest remaining C
power in (3), descending, gives

    b'_j=0                         (j>=2-n),
    -n*b'_(1-n)=beta*z^(Delta-1).                         (4)

Thus every finite Magnus coefficient is in `C`, and the scalar coefficient is
forced up to one additive constant. The additive constant is removed by the
source-root character: for `zeta^beta=1`, the coefficient of `t^(1-n)` has
character `zeta^Delta`; since `0<Delta<beta`, it cannot contain a nonzero
character-trivial constant. Hence, with the positive tail convention,

    s(z)=z^Delta/(p*Delta).                                (5)

The coefficient of `t^(-n)` in the exact bracket, equivalently the first
post-scalar differential recursion, gives `rho'=0`. Therefore `rho in C`.
The canonical D-adic normal form then supplies the complete scalar boundary

    R_1=...=R_(p-1)=0,
    R_p=(p*Delta)^(-1) z^Delta t+rho,  rho in C,          (6)

without setting any later `R_k` to zero.

This closes the constant-Magnus/full-scalar-tail construction needed by the
signed-strip Keller chart application, conditional on reaching an actual
normalized signed-strip branch with the endpoint powers and source polynomial
descent. It does not prove those branch hypotheses, opposite-end coupling,
vanishing of the boundary parameters `lambda_xi`, or later normal-defect
collapse.

Source/descent alone cannot replace (1). For any admissible coprime
`alpha,beta` and `q>p`, the sparse pair

    P=X^(alpha*p)Y^(beta*p),
    Q=X^(alpha*q)Y^(beta*q)
      +X^(alpha*(q-1)+1)Y^(beta*(q-1))

has signed-strip source data

    A=t^(beta*p),
    B=t^(beta*q)+z^beta*t^(beta*(q-1)),

and common monomial endpoint powers, but

    J(P,Q)=-beta*p
      X^(alpha*(p+q-1))Y^(beta*(p+q-1)-1) != 1.

Its `z^beta` coefficient is nonconstant, so it is an exact hostile control
against promoting source/descent data to constant Magnus data without the
Keller bracket. Replay: `check_keller_forces_constant_magnus_tail.py`.
