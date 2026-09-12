# Original-plane nonprimitive family surviving endpoint and scalar tests

12 September 2026. PROVED-HERE scoped exact hostile control. Original
unrestricted JC2 remains OPEN.

This is an original-plane polynomial family, not a Keller pair. It defeats the
tempting bridge from two nonprimitive endpoint powers, source invariance,
marked descent, and the scalar row to global power/composition or degree loss.
The missing constraint is the nonscalar bracket/fixed-Magnus system.

## 1. Exact family

Take coprime integers

    2<=alpha<beta,
    Delta=beta-alpha,

and an even integer `d>=2`. Put `p=2d`, `q=3d`, and in original plane
coordinates `(X,Y)` define

    T=X^alpha*(Y^beta+Y^(beta-2))+Y^Delta,
    P=T^p+X,
    Q=T^q+Y.                                           (1)

Writing `w=XY`, one has the exact Laurent factorization

    T=X^(-Delta)*K,
    K=w^beta+X^2*w^(beta-2)+w^Delta.                   (2)

The hatted forms are therefore

    Ahat=X^(p*Delta)*P=K^p+X^(p*Delta+1),
    Bhat=X^(q*Delta)*Q=K^q+X^(q*Delta-1)*w.             (3)

The original square normal form already has

    P=(T^d)^2+X,

so its normal defect is the nonzero polynomial `N=X`.

## 2. Endpoint and source checks

Use the unshifted source chart

    X=z^beta,
    t=z^alpha*Y,
    w=z^Delta*t=X*Y.

At the zero chart, `K_0=w^beta+w^Delta=w^Delta(w^alpha+1)` is nonmonomial
and primitive because its nonzero roots are simple. The endpoint pair is
`(G_0^2,G_0^3)` with

    G_0=K_0^d,
    ord_(w=0)G_0=d*Delta.                              (4)

At infinity put `tau=1/X` and `v=w/X=Y`. Then

    L=v^beta+v^(beta-2)+tau^alpha*v^Delta,
    A_inf=L^p+tau^(alpha*p-1),
    B_inf=L^q+tau^(alpha*q)*v.                          (5)

The infinity endpoint pair is `(G_inf^2,G_inf^3)` with

    G_inf=[v^(beta-2)(v^2+1)]^d.                        (6)

Both `G_0` and `G_inf` are nonmonomial and have maximal proper-power index
`d`, so `c_*=gcd(d,e_0,e_inf)=d>1`. The marked root order need not be the
same in the two charts; the exact statement is coefficientwise descent, not
an invented common marked multiplicity.

Indeed, every original monomial `X^aY^b` becomes
`X^(p*Delta+a-b)w^b` in `Ahat` (and analogously in `Bhat`), so

    w^max(p*Delta-r,0) | [X^r]Ahat,
    w^max(q*Delta-r,0) | [X^r]Bhat.                    (7)

The source-root action fixes `X=z^beta` and `Y=z^(-alpha)t`, hence also `w`;
(3) is source invariant. The retained endpoint symbols are polynomial and
meet the exact chart-wise descent bounds. Thus this family realizes the
endpoint/source/descent boundary without conflating the two endpoint covers.

## 3. Exact scalar diagonal

Write

    Ahat=sum_i A_i X^i,
    Bhat=sum_j B_j X^j,
    u=p*Delta,
    v=q*Delta,
    M=u+v.

The scalar diagonal is

    F=sum_(i+j=M)(i-u) A_i B_j.                         (8)

For the family (3), exact coefficient extraction gives

    **F=w.**                                             (9)

The `K^p,K^q` composition terms cancel because `M=(p+q)*Delta`; the mixed
terms have odd `X`-degree while every term of `K` has even `X`-degree because
`d` is even, and the two added terms contribute exactly `X^M*w` with
coefficient one. Hence `F'=1`, the required raw scalar row, survives exactly.

The scalar calculation is not special to the `2:3` ratio. For any coprime
`1<=a<b` and even `d`, take `p=a*d`, `q=b*d` with the same `T`, `P`, and `Q`.
Then (3) remains valid with these `p,q`, the endpoint pair is
`(G_epsilon^a,G_epsilon^b)` with the same `G_epsilon`, and the same exact
coefficient extraction gives `F=w`. The source/descent and non-global-
`d`-th-power checks also remain valid. Thus this is an arbitrary aligned
`p,q` scalar hostile family, not merely a `2:3` example.

## 4. Not a global d-th power or Keller pair

The Jacobian is

    [P,Q]=1+p*T^(p-1)*T_X+q*T^(q-1)*T_Y,                (10)

which is nonconstant; at `X=0`, the last term already has the nonconstant
monomial `q*Delta*Y^(q*Delta-1)` with positive coefficient.

Also `P` is not a global `d`-th power. At `X=0`, any hypothetical root would
have value a scalar multiple of `Y^(2*Delta)`, so its `X`-derivative in the
identity `P=R^d` would be divisible by `Y^(2*Delta*(d-1))`. But

    P_X(0,Y)=1+2d*Y^(Delta*(2d-1))*T_X(0,Y)

has constant term one. This is impossible. The family is therefore an
original-plane non-Keller control, not a counterexample to JC2.

## 5. First remaining implication

The first nonscalar hatted bracket row appears at order `X^(p*Delta+1)`,
strictly before the scalar diagonal `X^M`. Therefore the endpoint tests,
source action, and scalar carrier leave a nonscalar fixed-Magnus/bracket
condition that is not encoded by the endpoint lattice. A terminal argument
must control that condition while preserving all zero strata and the original
plane regularity requirement.
