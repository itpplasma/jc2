# Next forced differential on an unbounded residual profile

Disposition: author narrowing, pending independent review. This gives a new
necessary constraint on the same coefficient array, not an excluded complete
profile or a constructed pair.

## Frozen frontier and scope

Work over C in the reviewed selected q_chart=1,n=3,beta=s carrier. Assume one
finite polynomial pair P=t^p A(s,z), Q=t^q B(s,z), z=1/t, satisfies all of the
reviewed power, Jacobian and literal membership equations. Fix, for any integer
d>=4,

    h=2, k=3, p=2d, q=3d,
    R=s^(d+1)(s-1)^(d-1), A0=R^2, B0=R^3,
    w=2d, D=4d, delta=d-1, G0=R^2.

Thus D+delta=p+q-1, delta>=3, and gcd(d,deg R)=d>=4: the source-degree
screen does not remove this family. Degrees are unbounded. The leading term
G0 is consistent with the order-zero delayed equation. Existence of a full
pair with these data is an assumption, not asserted here.

Established input: the reviewed delayed system and Kummer exactness theorem.
First gap: constraints beyond the exactness of ds/R^(1/d).
Falsifier: failure of the same-array coordinate computation below.
Forbidden inferences: no finite prefix is a pair; no source admission or q>1
transfer; passing the new row is not sufficient.

## First exactness passes identically in d

Let T=R^(1/d) and introduce v with

    v^d=(s-1)/s,  s=1/(1-v^d),  T=s^2*v^(d-1).

Then K=C(s,T)=C(v): conversely v=T/(s(s-1)). Direct differentiation gives

    ds/T=d*dv.

This is an exact differential on the complete rational curve, including its
places at infinity. The Kummer extension has degree d since gcd(d,d+1,d-1)=1.
The first resonance index is d, so all homogeneous coefficients below
delta=d-1 vanish.

## Exact moving-coordinate equation retaining the same array

Write xi=z*A^(-1/p), and define E=G/A (here w=p and G0=A0).
The same finite A,B,G satisfy

    B^2=A^3+z^(4d)G,
    V(log E)=-2*kappa*z^delta*B/(A*G),
    V=(p-z*A_z/A)*partial_s + z*(A_s/A)*partial_z.

As in the reviewed proof, V(xi)=0. Multiplication by E and the power identity,
using the square-root branch B0=A0^(3/2), give the exact identity

    partial_s|xi E
      = (kappa/d)*xi^(delta+2)*partial_xi(1/z)
          * (1+z^(4d)*G/A^3)^(1/2).                         (A)

Indeed A^(-1/p)/(1-z*A_z/(p*A))=-xi^2*partial_xi(1/z);
the remaining exponent of A cancels because delta=d-1 and p=2d, so (delta+1)/p=1/2.
More explicitly z^delta*A^(-1/2)=xi^delta*A^(-1/p).
No independently chosen G or B is used in (A).

Set a=A1/A0 and b=A2/A0, using raw A coefficients rather than logarithmic
coefficients. Formal inversion, valid in K[[xi]], gives

    1/z = 1/(T*xi) - a/p + L1*xi + L2*xi^2 + ...,
    L1 = T*((p-1)*a^2/(2*p^2)-b/p).                        (B)

The square-root factor in (A) is 1+O(xi^(4d)). Hence, writing
E=sum e_r(s) xi^r with e0=1, coefficient comparison proves

    e_delta'     = -kappa/(d*T),
    e_(delta+1)' = 0,
    e_(delta+2)' = (kappa/d)*L1.                           (C)

In particular the apparent next row delta+1 cancels exactly, regardless of
A1. The next genuinely forced row is delta+2=d+1. Because kappa is nonzero,

    T*((p-1)*A1^2/(2*p^2*A0^2)-A2/(p*A0))*ds              (D)

must be exact in K. It is a constraint on coefficients of the same finite A
array. It cannot be reduced to the already passed differential ds/T: its
residues depend quadratically on A1 and linearly on A2.

For comparison with the reviewed logarithmic notation, E=exp(ell).
Since ell begins at delta>=3 and delta+2<2*delta, e_(delta+2)=C_(delta+2).
Thus (C) is also exactly the requested next logarithmic coefficient equation.

## Pole and period test, and an explicit rejected coefficient slice

Because K=C(v), (D) is exact if and only if its rational pullback has zero
residue at every place. This includes all roots of 1-v^d, v=0, v=infinity,
and any further poles from A1/A0,A2/A0. There are no independent positive-genus
periods. The test is global, not merely a check at finite roots of R.

For example, at A1=0, A2=A0, L1=-T/p. The differential T ds has, near v=1,
with local coordinate x=v^d,

    T ds = x^(1-1/d)/(1-x)^4 dx.

Its residue is

    (1-1/d)*(-1/d)*(-1-1/d)/6 = (d^2-1)/(6*d^3),

which is nonzero for every d>=4. Therefore this coefficient slice cannot
satisfy the full exact-J system with kappa!=0, irrespective of all higher
coefficients. This is an illustration of (D), not a claim that the slice
passes all earlier polynomiality or membership equations.

By contrast A1=A2=0 gives L1=0 and passes this row together with the first
exactness equation. In that slice e_delta=-kappa*v (the integration constant
is removed by the nontrivial Kummer character). Its forced z coefficient is

    G_delta = -kappa*s^(d+2)*(s-1)^d,

which is polynomial. e_d may be a homogeneous constant; e_(d+1)=0 is
compatible with this differential row. These are compatible coefficient
rows only. In particular fixing every positive A coefficient to zero would
fail B polynomiality at order D, where B_D=1/(2R). No full pair is claimed.

## First remaining row and exact open boundary

The first subsequent moving differential is

    e_(delta+3)'=(2*kappa/d)*L2,
    L2=-(T^2/p)*(A3/A0+(2/p-1)*a*b
                    + (2/p-1)*(2/p-2)*a^3/6).

This follows either by inversion or Lagrange's formula
L_j=-(1/j)*[z^(j+1)] A^(j/p) for j>=1. All equations up to but not including
order delta+D have the same linear form from (A); at delta+D the square-root
factor first contributes. Independently, every coefficient must descend to
rational z coefficients and meet polynomiality, the full power convolution,
all Jacobian rows, and every membership row for the unchanged P,Q.

The result narrows the same-array problem to a new explicit quadratic-linear
residue constraint for an unbounded G>=3 family. It does not exclude that
family: the stated zero choice passes this particular new row. The missing
step is coupling these conditions to all remaining finite-array equations.
No claim about q>1, actual chart entrance, W16 or JC2 is made.
