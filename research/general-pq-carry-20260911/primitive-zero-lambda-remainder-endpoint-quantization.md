# Endpoint quantization and boundary equation for nonconstant remainders

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This sharpens `primitive-zero-lambda-nonconstant-remainder-valuation-window.md`. The window alone leaves finitely many signed-strip normal orders. Every order strictly below its upper endpoint is now arithmetically quantized; the upper-endpoint equality has one explicit leading differential equation. At the second-cheapest genuine tuple this deletes the last degree-seven survivor without any spectral casework.

## 1. Setup and retained window

Keep the primitive 2:3 lambda=0 square core with

    p=2d, q=3d, g=beta*d, Delta=beta-alpha,
    deg_t R=beta*k, 1<=k<d,

and top remainder coefficient `c_k in C*`. In signed-strip variables `x=z^beta`, `w=z^Delta t`, write

    Hhat=x^(dDelta)H,
    Nhat=x^(2dDelta)N,
    Qhat=x^(3dDelta)Q,
    rho=ord_x Nhat.

The preceding theorem proves

    dDelta < rho <= ((4d-k)/3)Delta.                      (1)

It also proves `2rho<(4d-k)Delta`, so

    Nhat=x^rho n(w)+...,
    Qhat=x^(2rho) q0(w)+...,
    Hhat=G(w)+...,

with

    n^2=G q0,                                             (2)

where G is the primitive monic endpoint root of degree `g=beta*d`.

Put

    m=deg n,
    ell=deg q0.

Then

    2m=g+ell,   m<g.                                     (3)

## 2. Strict interior orders are logarithmically rigid

Assume the upper inequality in (1) is strict:

    3rho < (4d-k)Delta.                                  (4)

The leading signed-strip order of `x{N,Q}` is

    -5dDelta+3rho,

while that of `x{H,R}` is

    -(d+k)Delta.

Condition (4) makes the N,Q term strictly more singular. Since the right side of the scalar bracket is a nonzero constant, its leading coefficient must vanish.

Set

    A0=2dDelta-rho,
    B0=3dDelta-2rho.

The leading coefficient is

    B0 n' q0-A0 n q0'=0.                                (5)

Hence `n^B0/q0^A0` is constant. Taking degrees and using (3),

    B0 m=A0 ell=A0(2m-g),

so

    rho=dDelta*(2-m/g).                                  (6)

Since `g=beta*d`, this is equivalently

    **m=beta*(2d-rho/Delta).**                           (7)

The left side is an integer. Since

    gcd(beta,Delta)=gcd(beta,beta-alpha)=gcd(beta,alpha)=1,

(7) forces

    **Delta divides rho.**                               (8)

Thus every strict-interior survivor of the universal window has an endpoint order divisible by Delta, and its leading N-degree is fixed by (7).

## 3. Boundary equality has one explicit leading equation

Now assume

    3rho=(4d-k)Delta.                                    (9)

Then the leading N,Q and H,R bracket orders coincide and must cancel.

The un-hatted leading powers are

    N=x^(-A0)n+...,
    Q=x^(-B0)q0+...,
    H=x^(-dDelta)G+...,
    R=x^(-kDelta)c_k w^(beta*k)+...,

where under (9)

    A0=((2d+k)/3)Delta,
    B0=((d+2k)/3)Delta.                                  (10)

Using

    x{x^a f(w),x^b h(w)}=x^(a+b)(a f h'-b f' h),

and multiplying the common leading coefficient equation by `3/Delta`, one obtains

    **(d+2k)n' q0-(2d+k)n q0'
      -6k c_k w^(beta*k-1)(wG'-gG)=0.**                 (11)

This is the exact boundary-cancellation equation. No later signed-strip term, spectral class or square-factor assumption enters it.

## 4. Second-cheapest tuple closes structurally

For

    (alpha,beta,p,q)=(5,7,6,9),

one has

    d=3, Delta=2.

For the only degree-seven remainder, k=1. The universal window gives

    6<rho<=22/3,

so the only integer candidate is

    rho=7.                                                (12)

But

    3rho=21<22=(4d-k)Delta,

so this is a strict-interior order. Equation (8) requires

    2 divides rho,

contradicting rho=7. Therefore:

**no nonconstant degree-seven remainder exists at `(5,7,6,9)`.**

Together with the universal window excluding degree fourteen and the complete scalar-R descent theorem, this gives an independent structural proof that the entire primitive lambda=0 first-intermediate branch is empty at the second-cheapest tuple. The earlier Cantor e=2/e=3 and r14 spectral closures remain valid independent regressions.

## 5. Cheapest tuple reduces to one boundary equation

For

    (alpha,beta,p,q)=(4,5,8,12),

one has

    d=4, Delta=1.

The only nonconstant remainder not already excluded has k=1. The universal window gives

    rho=5,

and now

    3rho=15=(4d-k)Delta.                                 (13)

So the sole surviving primitive lambda=0 family lies exactly on the boundary-cancellation locus (11). It satisfies

    n^2=G q0,
    deg G=20,
    deg n=13,
    deg q0=6,                                             (14)

and

    **2 n' q0-3 n q0'
      -2 c_1 w^4(wG'-20G)=0.**                          (15)

Equation (15) is the new first gap at the cheapest tuple. Every beta5 degree-five spectral/torsion class must also satisfy this endpoint identity.

## 6. Frontier effect

The lambda=0 intermediate branch at the second-cheapest tuple is closed before spectral casework. At the cheapest tuple all scalar, degree-ten and degree-fifteen remainders are closed, and the degree-five survivor has exactly one endpoint order and one universal leading differential equation.

The next useful theorem is to combine (14),(15), the marked factorization of G from original descent, and the finite beta5 spectral/torsion data. A contradiction there would close the complete primitive lambda=0 intermediate branch at the cheapest tuple.

## 7. Non-claims

This theorem does not close the boundary equation (15), primitive lambda!=0, nonprimitive endpoints, or arbitrary-p,q digit defects. It does not identify source-root and Keller-sheet actions and does not use the retracted immediate endpoint-linear detector.
