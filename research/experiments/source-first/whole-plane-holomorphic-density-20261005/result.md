# Holomorphic multiplication can fail density on the whole polynomial plane

2026-10-05. One bounded proof attempt. Author proof; independent review is
separate. No JC2 proof, mathematical promotion, or historical priority claim.
Read base: `ab97b324e` (the full revision is recorded in `freeze.json`).

The attempted closing step was that the literal source `C^2` should exclude
boundary poles through density of holomorphic operator domains, or through
weighted holomorphic division. The counterexample below keeps that source,
a polynomial strictly plurisubharmonic weight, finite Gaussian mass, and
a uniformly positive Levi determinant. Both proposed general implications
fail. Its weight has four polynomial components and its Jacobian determinant
is not constant; that precise distinction remains essential for JC2.

## Statement

On the ORIGINAL source `C^2_(x,y)`, put

    p=x+x^3*y,  q=y,  a=x*y,  b=1+x^2*y,
    G=(p,q,a,b),
    Phi=|p|^2+|q|^2+|a|^2+|b|^2.

For every real `lambda>0`, let

    H_lambda={f entire on C^2: ||f||_lambda^2
               = integral_C2 |f|^2 exp(-lambda*Phi) dV < infinity}.

This is the usual Hilbert space of square-integrable holomorphic functions.
Let `H_poly` be the closure in `H_lambda` of its source polynomials. Define

    Dom(M_x)={f in H_lambda: x*f in H_lambda},   M_x(f)=x*f.

**Theorem.** For every `lambda>0`:

1. `Phi` is a smooth polynomial strictly plurisubharmonic function on ALL
   of `C^2`. Its complex Levi matrix `L_Phi` satisfies

       det(L_Phi) >= 1/10

   at EVERY source point. In particular, `G` is an everywhere immersion.
2. The Gaussian mass is finite. More precisely, for every real `s>=0`,

       integral_C2 |x|^(2s) exp(-lambda*Phi) dV < infinity
                   if and only if s<2.

   Thus `1,x in H_lambda`, but `x^2 not in H_lambda`.
   Every polynomial in `p,q,a,b` belongs to `H_lambda`.
3. `Dom(M_x)` is NOT dense in `H_lambda`. Also

       {f in C[x,y] intersect H_lambda: x*f in H_lambda}

   is NOT dense in `H_poly`. A bounded linear functional on `H_lambda`
   vanishes on both domains and takes the value one on `x`.
4. Although `(a,b)=C[x,y]`, there are NO entire holomorphic `u,v` with

       a*u+b*v=1,
       integral_C2 (|u|^4+|v|^4) exp(-lambda*Phi) dV < infinity.

   The polynomial solution `u=-x,v=1` has finite second moments. Thus
   the failure at fourth moments is an exact threshold obstruction.

## Positive Levi determinant

Use the source bracket `J(f,g)=f_x*g_y-f_y*g_x`. Direct differentiation gives

    J(p,q)=3*b-2,          J(p,a)=x*(2*b-1),
    J(p,b)=x^2*b,          J(q,a)=-y,
    J(q,b)=-2*a,           J(a,b)=1-b.

In particular,

    J(p,q)+3*J(a,b)=1.                                    (1)

For a sum of squared moduli of holomorphic functions, `L_Phi` is the Gram
matrix of their first derivatives. The two-column Cauchy--Binet identity gives

    det(L_Phi)=sum_(i<j) |J(G_i,G_j)|^2.

Cauchy--Schwarz applied to (1) implies

    1 <= 10*(|J(p,q)|^2+|J(a,b)|^2) <= 10*det(L_Phi).

The Gram matrix is positive semidefinite and has strictly positive
determinant, so it is positive definite everywhere. No compactness or
behavior at source infinity is used for this conclusion.

## Exact moment threshold

Since `Phi>=|p|^2+|y|^2`, completing the square in `y` gives

    integral_C exp[-lambda*(|x+x^3*y|^2+|y|^2)] d^2y
      = pi/[lambda*(1+|x|^6)]
          * exp[-lambda*|x|^2/(1+|x|^6)].                 (2)

After polar integration in `x`, the moment with exponent `s` is bounded
above by

    (2*pi^2/lambda) integral_0^infinity
        r^(2*s+1)/(1+r^6) * exp[-lambda*r^2/(1+r^6)] dr.

This converges at zero and, when `s<2`, at infinity. It proves the finite
mass assertion and every claimed finite `x` moment.

For divergence and the density obstruction, use the following explicit
change of variables on an open subset of the ORIGINAL plane:

    x=1/t,  y=t^2*(t*z-1),  t!=0.

It is biholomorphic onto `{x!=0}`; its inverse is `t=1/x,z=p`. There,

    p=z,  q=t^2*(t*z-1),  a=t*(t*z-1),  b=t*z,
    dx wedge dy=-t*dt wedge dz,
    dV=|t|^2 d^2t d^2z.                                 (3)

For `0<|t|<epsilon` and `|z|<1`, all four components of `G` remain
bounded, so `exp(-lambda*Phi)` is bounded below by a positive constant.
The `x` moment therefore dominates a positive multiple of

    integral_0^epsilon r^(3-2*s) dr,

which diverges for `s>=2`. This proves the exact equivalence. Finally
any polynomial `h(G)` has polynomial growth in `|G|`. Its squared modulus
times `exp(-lambda*Phi)` is bounded by a constant times
`exp(-(lambda/2)*Phi)`, whose mass is finite by (2).

## A bounded functional that detects the excluded coefficient

For entire `f` define on `t!=0`

    h_f(t,z)=f(1/t,t^2*(t*z-1)).

For fixed `z`, its Laurent coefficient at `t^-1` is

    c_f(z)=(1/(2*pi*i)) integral_(|t|=r) h_f(t,z) dt.     (4)

The integral is independent of `r>0`, and `c_f` is holomorphic in `z`.
For every such circle, Cauchy--Schwarz gives

    |c_f(z)|^2 <= r^2/(2*pi) integral_0^(2*pi)
                               |h_f(r*exp(i*theta),z)|^2 dtheta.

Integrate this inequality against `dr/r` over a FIXED annulus
`rho<|t|<2*rho`, and then over `|z|<1`. It follows that

    log(2) integral_(|z|<1) |c_f(z)|^2 d^2z
      <= (1/(2*pi)) integral_(annulus x disk) |h_f|^2 d^2t d^2z
      <= C_(rho,lambda) ||f||_lambda^2.                  (5)

The last inequality uses (3): on this compact annulus times the closed
disk, `|t|^2*exp(-lambda*Phi)` has a positive minimum. Therefore

    ell(f)=(1/pi) integral_(|z|<1) c_f(z) d^2z           (6)

is a bounded complex linear functional on `H_lambda`. In particular,
`h_x=t^-1`, so `ell(x)=1`.

If `f in Dom(M_x)`, then `h_(xf)=h_f/t`. Its coefficient at `t^-2` is
`c_f(z)`. The angular mean square of a Laurent series is at least the
squared modulus of any one coefficient times its radial power. Hence

    (1/(2*pi)) integral_0^(2*pi)
        |h_(xf)(r*exp(i*theta),z)|^2 dtheta
                         >= |c_f(z)|^2*r^-4.

Using the positive lower bound for the weight near `t=0`, its local
norm dominates a constant times

    integral_(|z|<1) |c_f(z)|^2 d^2z * integral_0^epsilon dr/r.

Finiteness forces `c_f=0` on the disk. Thus `ell` vanishes on `Dom(M_x)`.
Since it is continuous and `ell(x)=1`, that domain cannot be dense. The
same functional restricts to `H_poly`, which contains `x`, proving the
polynomial assertion. No density of polynomials in the full space is assumed.

## Holomorphic division fails at the critical moment

The polynomial identity `b-x*a=1` proves `(a,b)=C[x,y]`. Nevertheless,
in the chart (3) and on the same bounded disk,

    |a|^2+|b|^2 <= C*|t|^2.

If `a*u+b*v=1`, pointwise Cauchy--Schwarz implies

    |u|^2+|v|^2 >= C^-1*|t|^-2,
    |u|^4+|v|^4 >= (1/2)*(|u|^2+|v|^2)^2
                  >= (1/(2*C^2))*|t|^-4.

Together with (3) and the lower bound for the Gaussian, this gives a
logarithmically divergent integral. The argument even applies to
measurable coefficients satisfying the identity pointwise. For the stated
polynomial solution, finiteness of the second moments follows from part 2.

## Scope and the first unsupported bridge

This is a literal whole-plane control, with no removed source points and
only constant polynomial source units. It defeats the implication

    whole polynomial plane + polynomial strictly PSH weight
    + finite Gaussian mass + uniformly positive Levi determinant
      => dense holomorphic coordinate-multiplication domain,

and the corresponding assertion of fourth-moment holomorphic division.
These assumptions alone cannot close the Gaussian approach to JC2.

For an actual Keller pair the weight has TWO components and satisfies
`det(L_(|P|^2+|Q|^2))=|kappa|^2` EXACTLY. Its pulled-back Euclidean
metric is also flat. The present example has four components and neither
exact property is asserted. It is not a polynomial Keller counterexample.
For `p,q` itself, the retained critical polynomial is `3*b-2`.

The first unsupported step in the attempted JC2 proof remains a global
domain or division theorem genuinely using the simultaneous, pointwise
Keller identity. No such theorem is proved here. No conclusion
`C[P,Q]=C[x,y]` or polynomial inverse is obtained.

## Provenance and verification

The source chart (3), formula (2), and identity (1) specialize the earlier
packet `../full-normalizer-moment-control-20261004/result.md` at `n=2`.
They are reconstructed above; no unreviewed normalization theorem from
that packet is required. The added result is the bounded Laurent
coefficient functional, its nondensity consequence for entire functions,
and the division obstruction under the uniformly positive Levi weight.

The refresh also brought in
`../dirichlet-escape-20261004/result.md`, which already characterizes the
finite-energy polynomial domain by normalization, and
`../keller-compactness-mass-escape-20261005/result.md`, which supplies an
automorphism-family obstruction to uniform compactness estimates.
Neither statement is claimed as new or used as a premise here.

`verify.py` checks the exact chart, brackets, Gram determinant, unit identity,
and radial threshold. It does not certify the analytic proof or JC2.
`review.md` records the fresh independent audit at the frozen author inputs.
