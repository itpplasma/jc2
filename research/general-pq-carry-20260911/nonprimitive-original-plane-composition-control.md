# Original-plane nonprimitive source/descent composition control

12 September 2026. PROVED-HERE-scoped hostile control. Original unrestricted
JC2 remains OPEN.

## Working packet

TERMINAL CLAIM: source-root invariance, aggregate marked jets, isolated
non-coprime endpoint modes and original-plane polynomial descent must force a
nonzero Jacobian obstruction or a mode-producing relation.

ESTABLISHED: the two-ended mode lattice permits non-coprime retained columns;
source-root action fixes the hatted coordinates; marked descent is exactly
saturated by those columns.

FIRST GAP: whether those data alone force a retained coefficient to vanish.

FALSIFIER: an explicit original-plane polynomial family satisfying all those
local conditions while remaining composition-degenerate.

CHECK: exact polynomial replay for the smallest `p=d` non-coprime instance.

## Exact family

Let `p=d`, `q=db`, `Delta=beta-alpha`, `gcd(alpha,beta)=1`, and choose
`1<=k<q` with

    ell=q-k,
    g=gcd(d,ell)>1.

Put

    K(w)=w^(g*Delta)*(w^(g*alpha)+1),
    G=K^(d/g),

and define the hatted endpoint pair

    Ahat=G,
    Bhat=G^b+c*x^(k*Delta)*K^(ell/g),    c in C^*.

The source action `(z,t)->(zeta*z,zeta^alpha*t)`, `zeta^beta=1`, fixes
`x=z^beta` and `w=z^Delta*t`. At `x=0`, the endpoint rows are `G,G^b`.
Moreover

    ord_(w=0)(G)=d*Delta,
    ord_(w=0)(K^(ell/g))=ell*Delta=q*Delta-k*Delta,

so the retained column exactly saturates the marked descent bound.

With `kappa=0`, set

    R(X,Y)=Y^(g*Delta)*((X*Y)^(g*alpha)+1),
    P=R^(d/g),
    Q=R^(q/g)+c*R^(ell/g).

Then

    Ahat(X,X*Y)=X^(d*Delta)*P(X,Y),
    Bhat(X,X*Y)=X^(q*Delta)*Q(X,Y),

so the hatted data descend to genuine plane polynomials. Both `P` and `Q`
are polynomials in the single polynomial `R`; hence `[P,Q]=0` identically.
This is not a Keller pair.

## No-tail instance

For `alpha=1,beta=2,d=2,b=3,k=2`, one has `Delta=1`, `ell=4`, `g=2`,

    K=G=w^2*(w^2+1),
    H=w^2+1/2,
    K^2=(H^2-1/4)^2.

Thus the retained `F=G^(ell/d)=K^2` is polynomial in the monic approximate
square root `H`; its negative `H`-tail is zero in this explicit instance.
The control therefore survives even the isolated no-tail test, while its
plane completion remains composition-degenerate.

## Scope

This refutes only the bridge

    source character + aggregate marked jets + isolated non-coprime tail
    + original-plane polynomial descent  =>  retained mode vanishes.

It does not satisfy the Keller equation. A terminal producer still needs the
nonzero scalar Jacobian, nonlinear row collisions, or a genuine relation
between the two endpoint jets.
