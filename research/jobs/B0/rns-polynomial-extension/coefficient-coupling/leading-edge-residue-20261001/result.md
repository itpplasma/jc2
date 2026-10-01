# One full-source Laurent row at a marked boundary

Bounded worker candidate, 1 October 2026. No repository changes or promotion.
MODE: DISCOVER / exact necessary coefficient row and precise conductor block.

## Frozen inputs and scope

Observed HEAD: `50077d222d4c8cd8eb3abc66d97922414791d322`.
Tracked worktree binary-diff SHA256 at observation:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The unrelated untracked files were neither read nor changed.

Input SHA256:

- rectangle-source.md: `7fdefba08b1dd11a547bfc8c815a570985212109480022e42a138cbd5945ce67`.
- b0-path.md: `ada024153c083463da4f872b92d5260276696044be732a094e3334f4a3f097ae`.
- mathematical-contract.md: `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- rules.md: `e06e96f35cf299c36e953818644a4273e25923c15162a2c4f2cdc2fa9e6f253a`.

Quantifiers: ONE actual polynomial Keller pair in C[x,y],

    P=x^(ru)y^(rv)+U, Q=beta*x^(su)y^(sv)+V,
    gcd(r,s)=1, 1<r<s, u,v>0, beta*kappa!=0,
    J(P,Q)=kappa,

with the literal coefficient rectangles and generic finite-etale target
center from the frozen entrance. The source rings remain
R=C[P,Q] inside S=C[x,y], with their original fields. No cover is substituted
for this source. Put m=ru, n=su. The already-known complete top-x row gives

    P=x^m*f(y)^r+lower x powers,
    Q=beta*x^n*f(y)^s+lower x powers,

where f is monic of degree v. The lemma below uses every coefficient through
a finite source-derived residue, not only this top row.

## Exact BOTH-output coefficient lemma

There exists b in C[y] such that

    u*f*b' - f'*b = (kappa/r)*f.                         (1)

This is a necessary condition on the actual leading x edge. In particular:

1. Every root eta of f is a simple root of b, its multiplicity k in f is
   different from u, and b'(eta)=kappa/(r*(u-k)).
2. If u=v, no such polynomial pair exists.
3. If u does not divide v, or if u>v, then

       f=(y-eta)^v,
       b=kappa/(r*(u-v))*(y-eta).                        (2)

4. The only remaining degree possibility is v=u*d with d=deg b>=2.
   Equation (1) by itself does not exclude that possibility.

### Formal residue construction with all denominators exhibited

Use the coefficient-residue convention res_x(H dx)=[x^-1]H, not the
geometric residue at infinity. Let K0=C(y), adjoin w with w^u=f(y),
and work in E((x^-1)), E=K0(w), with the unique derivation extending
d/dy. Define the binomial series

    C0=(P/(x^m*f^r))^(-1/m) in K0[[x^-1]], C0=1+O(x^-1),
    L=P^(-1/m):=x^-1*w^-1*C0.

This definition selects a formal root; it makes no claim that P^(1/m)
lies in the actual source field. All denominators of C0 are powers of f.
Its formal identities are

    L_x=-(1/m)*P^(-1)*P_x*L,
    L_y=-(1/m)*P^(-1)*P_y*L.

Define, using the original polynomial P and Q,

    b=(1/m)*res_x[Q*x^-1*C0*P_x dx] in K0,
    a=b/w=(1/m)*res_x[Q*L*P_x dx] in E.                 (3)

Since deg_x(Q*P_x)=n+m-1, only the binomial coefficients of C0
through x^-(m+n-1) contribute. Thus (3) is a finite rational expression
in the literal source coefficients, with denominators powers of f and
the nonzero integer m. It is not a limit or an infinite-jet assertion.

Differentiate (3) in y and subtract the coefficient residue of the
formal x derivative of Q*L*P_y. Such a derivative has zero coefficient
residue, including for Laurent series. The P_xy terms and the L-derivative
terms cancel, giving

    m*a' = res_x[(P_x*Q_y-P_y*Q_x)*L dx]
         = kappa*res_x[L dx]
         = kappa/w.                                   (4)

As w'/w=f'/(u*f), equation (4) becomes exactly (1).
This proof avoids Galois-character, formal inverse, and constant-field
assumptions. An algebraic extension was used only to abbreviate one formal
root; b is explicitly in K0 before that extension.

### Absence of finite residue poles

Divide (1) by f:

    u*b'-(f'/f)*b=kappa/r.                             (5)

At a root eta of f of multiplicity k, suppose b has a pole with leading
term B*(y-eta)^(-h), h>0. The leading left-side term of (5) is
(-u*h-k)*B*(y-eta)^(-h-1), which is nonzero. This contradicts the constant
right side. At a point outside f=0 the same argument has k=0. Thus b has
no finite poles and belongs to C[y]. At every root of f, b must vanish.
Writing its first nonzero term as B*(y-eta)^l shows l=1, since l>1 makes
the left side vanish at eta. For l=1, (u-k)*B=kappa/r, proving item 1.

The polynomial b is nonconstant. If d=deg b>1, the top-degree term of
(1) is (u*d-v)*b_d*y^(v+d-1); comparison with the degree-v right side
forces v=u*d. If d=1, comparison gives b'=kappa/(r*(u-v)); then (5)
forces f'/f=v/(y-eta), so (2) follows. If u=v, neither case can hold.

## Actual marked branch equations

An omitted branch with finite P,Q values cannot have both x and y poles:
for ord_t x<0 and ord_t y<0, the northeast monomial of P uniquely has
smallest valuation among its literal rectangle, so P has a pole.
Hence a finite-target omitted branch has an x pole and finite y, or the
symmetric situation. In the x-pole case write

    X=1/x, Y=y-eta,
    F=X^m*P(1/X,eta+Y), G=X^n*Q(1/X,eta+Y).

These are actual polynomials. They satisfy the fully cleared Keller row

    (X*F_X-m*F)*G_Y-(X*G_X-n*G)*F_Y
       =-kappa*X^(m+n-1).                              (6)

At a marked branch of T=Q^r-beta^r*P^s with
P=z^r,Q=beta*z^s,z0!=0, the same source gives

    T_y*dz=kappa*beta^(r-1)*z^M*dx,
    T_x*dz=-kappa*beta^(r-1)*z^M*dy,
    M=(r-1)*(s-1).                                    (7)

There is no division by T_y in (7). If alpha=ord_t X>0 and
e=ord_t(z-z0)>=1, the right coefficient is a unit, so

    ord_t T_y=-alpha-e.                               (8)

For delta=actual deg_x T, use the MINIMAL cleared reduced closure
h(X,Y)=X^delta*T(1/X,eta+Y), not an arbitrary larger exponent. Then

    h_Y*dz=-kappa*beta^(r-1)*z^M*X^(delta-2)*dX,
    ord_t h_Y=(delta-1)*alpha-e.                       (9)

If f(eta)!=0 then F(0,0)!=0, contradicting finite P. Thus eta is an
actual root of f. The full-source row (1) restricts that root as above.
When u does not divide v, all such x-pole branches share the one eta in
(2). This is a new boundary-location restriction, not an e=1 theorem.

## First precise unresolved bridge

Equation (9) fixes the full reduced reciprocal-chart polar order, but
does not prove e=1. For the full local chart conductor c_chart, including
every local component contact, the usual plane-curve conductor identity
would give

    c_chart=(delta-2)*alpha-e+1.

This is only an identity; nonnegativity gives an upper bound on e and
does not supply B0's marked conductor lower bound. The projective-plane
conductor is a different quantity and must be transported with all other
branches, exceptional multiplicities, and original degree retained.

The first missing coefficient implication is:

    (1) + all remaining actual source rows of (6)
    => ord_t h_Y=(delta-1)*alpha-1 at EVERY marked branch,

or an aggregate equivalent sufficient for the marked conductor budget.
No argument here controls that order. In particular, evaluating the
formal binomial series C0 on such a branch is unjustified: its j-th
normalized source coefficient has valuation

    j*alpha + ord_t P_(m-j)(eta+Y) - r*k*ord_t Y,

where k=mult_eta f. Those numbers need not tend to positive infinity;
the exact finite residue does not make the full series t-adically valid.
The next mechanism must control the actual lower coefficients in this
mixed valuation, or compute h and its full marked polar order directly.

## Evidence status and non-claims

The residue identity and polynomial ODE were independently reconstructed
by a same-model child; that child also reports an independent ODE check.
This is evidence only, not the required fresh independent Luna promotion
review. The controller owns integration and any state change.

No conductor allocation, ramification prohibition, properness, finite map,
or JC2 conclusion is claimed. Suitably shaped rational-in-x controls can
also obey the residue row; it must not be asserted that a named rational
control fails (1) without checking its coefficients. The row is necessary,
not a construction of a polynomial Keller source.
