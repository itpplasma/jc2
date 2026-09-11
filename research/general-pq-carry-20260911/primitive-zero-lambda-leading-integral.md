# Leading-coefficient first integral in the primitive lambda=0 band

11 September 2026. AUTHOR PROOF; independent review pending. This sharpens
`primitive-zero-lambda-remainder-degree-collapse.md` in the non-descent branch.
It extracts the first exact coefficient relation from the finite square system
and couples it to the actual source-root character.

## 1. Setup

Keep

    A=H^2+N,
    N^2=HQ+R,
    [N,Q]-2[H,R]=(8/3)J,

with

    deg H=g,
    deg N=s,
    g/2 <= s < 2g/3,

and suppose the Euclidean remainder is nonconstant

    R=c t^r+lower,    c in C*,    r=beta*k >= beta.

The preceding theorem gives, unless the lower-degree Keller pair (N,Q) already
appears,

    r<=3s-g,
    deg H_z <= h:=3s-g-r.                                (1)

Write

    N=u(z)t^s+lower,      u!=0.                           (2)

Since H is monic, division of N^2 by H gives

    Q=u(z)^2 t^(2s-g)+lower.                              (3)

## 2. Highest bracket coefficient

Put

    M=3s-g-1.

The coefficient of t^M in [N,Q] is

    **-g u^2 u'.**                                       (4)

Indeed the two leading contributions are

    N_z Q_t:      u' (2s-g)u^2,
    -N_t Q_z:    -s u (2u u'),

whose sum is

    ((2s-g)-2s)u^2u'=-g u^2u'.

This formula remains valid at 2s=g, where the first displayed term is simply
zero.

Because R has constant coefficients,

    [H,R]=H_z R_t.                                        (5)

If deg H_z<h, then H_z R_t has degree strictly below M. The t^M coefficient of
the exact bracket identity therefore gives

    u'=0.                                                 (6)

The actual source-root symmetry of N is

    N(zeta z,zeta^alpha t)=N(z,t),
    zeta^beta=1,

so

    u(zeta z)=zeta^(-alpha*s)u(z).                        (7)

A nonzero constant u is compatible with (7) only if

    beta divides s.                                      (8)

Hence, whenever beta does not divide s, the bound (1) is automatically sharp:

    **deg H_z=h=3s-g-r.**                                (9)

## 3. Exact first integral when the bound is sharp

Assume deg H_z=h and write

    H=...+v(z)t^h+lower,
    v'(z)!=0.                                             (10)

The top term of H_z R_t is

    r c v' t^(h+r-1)=r c v' t^M.                         (11)

The right side (8/3)J has t-degree zero, while M>0 in the genuine residual
frontiers considered here. Therefore the t^M coefficient of the bracket
identity is

    -g u^2u' -2 r c v'=0.                                (12)

Equivalently

    d/dz ((g/3)u^3+2 r c v)=0.

Thus

    **(g/3)u^3+2 r c v = C0,   C0 in C.**                (13)

No division by u or v is used.

## 4. Source character kills the integration constant generically

From (7), u^3 has source character zeta^(-3 alpha s). The coefficient v of
t^h in the source-invariant H has character zeta^(-alpha h). But

    h=3s-g-r,

and both g and r are multiples of beta. Hence

    zeta^(-alpha h)=zeta^(-3 alpha s).                    (14)

So the entire left side of (13) has one source character. A nonzero complex
constant has trivial character. Since gcd(alpha,beta)=1,

    **if beta does not divide 3s, then C0=0.**            (15)

In that case

    **v=-(g/(6 r c))u^3.**                               (16)

Thus the highest z-dependent coefficient of H is not free: it is a fixed cubic
function of the leading coefficient of N.

## 5. Genuine frontier consequences

For beta=7,d=3,g=21 and s=11,12,13, beta divides neither s nor 3s. Therefore
every non-descent branch with nonconstant R has sharp H_z degree and satisfies
(16).

For beta=5,d=4,g=20, the same holds for s=11,12,13. The exceptional s=10 band
allows a trivial source character and must retain the constant C0 in (13).

Combined with the previous degree-collapse theorem, the non-descent branch in
these genuine frontiers is now controlled by:

- finitely many constants in R in C[t^beta];
- a low-degree variable part U of H;
- the leading coefficient u of N;
- the exact cubic relation (13), and usually its homogeneous form (16).

## 6. Next coefficient target

The next descending coefficient of

    [N,Q]-2H_zR_t=(8/3)J

should be taken after substituting (13). It either determines the next
z-dependent coefficient of H from the next coefficient of N, or forces another
coefficient of R to vanish. This gives a finite triangular coefficient attack,
not a new arbitrary-function carry hierarchy.

No unrestricted JC2 conclusion is asserted here.
