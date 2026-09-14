# Cubic `x=0` boundary gcd and the remaining cusp bridge

13 September 2026. **PROVED-HERE-scoped; exact symbolic replay PASS.** This
record isolates a genuine original-plane consequence of the cubic source
chart. It does not identify the boundary derivative gcd with the source cusp
gcd, and it does not close JC2.

## Working packet

TERMINAL CLAIM: exclude or genuinely reduce every cuspidal squarefree or
triple-root cubic in the active `g*Delta=2` chart.

ESTABLISHED: use the cubic chart

    r=x*y^3-c*y,  w=1/y,  c != 0,
    J_(r,w)(F,G)=-kappa*w,

with `P,Q` original polynomials, `F,G` polynomial in `(r,w)`, pure leading
coefficients `[x^p]P=y^(3p)`, `[x^q]Q=y^(3q)`, and the same-chart depression
`[r^(p-1)]F in C`. Write

    F=f(r)+sum_(i>=1) F_i(r) w^i,
    G=g(r)+sum_(i>=1) G_i(r) w^i.

FIRST GAP: connect the gcd of the source derivatives
`d=gcd(f',g')`, which carries the cusp multiplier `L`, to the original
`x=0` boundary data.

FALSIFIER: an exact original-plane pair satisfying the displayed chart
hypotheses with a nontrivial common factor in the boundary derivatives, or a
valid argument that the boundary identities force `L=0` without an extra
descent theorem.

FORBIDDEN INFERENCES: `gcd(P(0,y)',Q(0,y)')=1` is not `gcd(f',g')=1`;
finite rows do not imply the all-row descent condition; no endpoint-flux or
generic-factor shortcut is used.

## Exact boundary identities

Let `P(x,y)=F(r,w)` and `Q(x,y)=G(r,w)` be original polynomials. On `x=0`,

    r=-c*y,  w=y^(-1),
    P_0=P(0,y),  Q_0=Q(0,y),

and define

    S_P=y*F_w(-c*y,y^(-1)),
    S_Q=y*G_w(-c*y,y^(-1)).

The chain rule and the coefficient of `x` give

    P_1=-(y^3*P_0' + S_P)/c,
    Q_1=-(y^3*Q_0' + S_Q)/c,

where `P_1=P_x(0,y)` and `Q_1=Q_x(0,y)`. Since the original Jacobian is
`kappa`, substitution into

    P_1*Q_0' - P_0'*Q_1 = kappa

gives the exact identity

    P_0'*S_Q - S_P*Q_0' = c*kappa.                 (1)

Original polynomiality makes `S_P,S_Q` polynomials through the displayed
formulas. Therefore (1) implies

    gcd(P(0,y)', Q(0,y)')=1.                         (2)

This is a new boundary restriction on every actual cubic chart. It is not a
source-cusp exclusion: the tails `E_P=P_0-f(-c*y)` and
`E_Q=Q_0-g(-c*y)` alter the boundary derivatives, so (2) does not imply
`gcd(f',g')=1`.

Under these explicit hypotheses, pure leading coefficients first give
`deg F_i <= p-1` and `deg G_i <= q-1` for `i>=1`. The same-chart depression
makes `[r^(p-1)]F` independent of `w`; the coefficient of `r^(p+q-2)` in
the full determinant then makes `[r^(q-1)]G` independent of `w`. Hence the
improved positive-row bounds are

    deg F_i <= p-2,  deg G_i <= q-2.

Equivalently, on `x=0`,

    P_0=f(-c*y)+E_P(y),  deg E_P <= p-3,
    Q_0=g(-c*y)+E_Q(y),  deg E_Q <= q-3.

These bounds do not remove the boundary tails. Without the same-chart
depression hypothesis, full rectangles alone do not imply the improved row
bounds; a `w`-dependent `r`-translation changes the boundary locus and is
outside this calculation.

## Exact terminal-tail control at `p=2,q=3`

The smallest cusp normalization is an exact low-degree closure. Set
`f=r^2`, `g=r^3` and use the row bounds above. Then

    F=r^2+A(w),
    G=r^3+B(w)r+C(w),

with `A(0)=B(0)=C(0)=0`. The coefficient of `r^2` in the full determinant
forces `B=(3/2)A`; the coefficient of `r` forces `C=0`; and the constant
coefficient gives

    -(3/2) A'(w)A(w)=-kappa*w.

Finite support and `A(0)=0` therefore force

    A(w)=a*w,  B(w)=(3/2)*a*w,  a^2=2*kappa/3.

In the `z=r*w` coordinates, original-plane descent requires every
nonnegative `w^n` coefficient to be divisible by `(c+z)^(ceil(n/2))`.
The coefficient of `w` in the displayed `F` is the nonzero constant `a`, so
this terminal exact solution is not in `C[x,y]`. Thus the `p=2,q=3` cusp
is excluded under original descent.

This is only a low-degree control. The live bridge is the general statement

    (1), the finite-support descent identities, and the full determinant
    rows  =>  L=0 or a genuine smaller Keller pair,

which remains OPEN.

## Sol audit: exact failure of the direct boundary transfer

Put `d=gcd(f',g')`, `f'=d*U`, `g'=d*V`, and
`D(y)=d(-c*y)`. Writing

    P_0'=-c*D*U(-c*y)+E_P',
    Q_0'=-c*D*V(-c*y)+E_Q',

the boundary identity reduces modulo `D` to

    E_P'*S_Q-S_P*E_Q' = c*kappa  (mod D).

The exact conclusion is only

    (D,E_P',E_Q')=(1).

It does not imply `D` divides both boundary tails, nor does it force `d=1`
or `L=0`. This missing inference is now explicitly blacklisted.

Geometrically, the source cusp divisor is `w=0`, while the original
`x=0` divisor is `r*w+c=0`; these are disjoint because

    (r*w+c)-r*w=c.

On `r*w+c=0`, `w` is invertible and `J_(r,w)=-kappa*w` is a unit. Thus the
boundary gcd records etaleness on a different divisor. Any future bridge
must propagate finite-support data between these loci or use a genuinely new
invariant; repeating boundary coprimality cannot close the cusp.

## Astra audit: directional derivative ideals do not bridge the divisors

For every scalar `lambda`, set

    A_lambda=F_r+lambda*F_w,
    B_lambda=G_r+lambda*G_w.

The full determinant gives

    F_w*B_lambda-G_w*A_lambda = kappa*w,

so `w` belongs to `(A_lambda,B_lambda)`. Modulo `w`, the two generators are

    (d+lambda*L)*U,  (d+lambda*L)*V,

where `f'=d*U`, `g'=d*V` and `gcd(U,V)=1`. Bezout therefore lifts to the exact
ideal identity

    (A_lambda,B_lambda)=(w,d+lambda*L).              (3)

All multiplicities and zero first-row strata are retained. Every common-zero
scheme of these directional derivatives lies on `w=0`, hence cannot meet the
`x=0` divisor `r*w+c=0`. This rules out derivative-ideal or directional-flow
variants of the blacklisted boundary transfer. The remaining live bridge is
strictly global: finite support plus every original-descent divisibility
condition, coupled to all determinant rows, must force `L=0` or a genuine
degree reduction.

## Verification

`check_cubic_x0_boundary_gcd_bridge.py` replays (1), the chain-rule formulas,
the directional witness cancellation, the `p=2,q=3` coefficient closure,
and the failed `(c+z)` descent test. Finite replay is not a universal proof.
