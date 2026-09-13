# Primitive order-one scalar-before-square obstruction

This closes one precise subfamily of the earlier-moving-jet boundary. It is
not a proof of unrestricted JC2.

Work in the primitive degree-bounded 2:3 saturated square core, with
coefficient variable `w` and series variable `x`:

    H=G+x*H1+O(x^2),  N=n+x*N1+O(x^2),
    Q=q+x*Q1+O(x^2),  R=r+x*R1+O(x^2).

At `(delta,rho,N0)=(2,3,1)`, the leading square and bracket equations are

    n^2=G*q,
    -n*q' + 4*G*r' + 2*G'*r = 0.

Assume `G` is nonconstant and primitive (the gcd of its positive prime
multiplicities is one), `n,q,r` are nonzero, and
`deg(r)<deg(G)`. The leading equations give, by the characteristic-zero UFD
calculation,

    G=D*T^3,  r=D*S^3,
    q=gamma*D*T*S^2,
    n=(gamma^2/6)*D*T^2*S,
    gamma^3=36,  gcd(T,S)=1.

The degree bound gives `deg(S)<deg(T)`, so `T` is nonconstant. Primitivity
excludes constant `D`, because then `G` would be a cube. Hence
`deg(D*T)>=2`. No squarefreeness or coprimality involving `D` is used.

The order-one square row is

    2*n*N1-H1*q-G*Q1=0.

All its polynomial solutions are

    H1=T*alpha,
    N1=(3/gamma)*S*alpha+T*lambda,
    Q1=(gamma^2/3)*S*lambda,

with arbitrary `alpha,lambda` in `C[w]`; zero corrections are included.
Put `F=2*H*R-N*Q/3`. Since the leading square row gives `F0=0`,

    F1=2*G*R1+2*H1*r-(n*Q1+N1*q)/3
      =D*T*(S^3*alpha-gamma*T*S^2*lambda+2*T^2*R1).

Direct coefficient extraction from the full bracket gives

    J1=-n*Q1'-n'*Q1+4*G*R1'+4*G'*R1
       +2*H1*r'+2*H1'*r
      =2*F1'.

Therefore a scalar row `J1=kappa`, `kappa != 0`, would force

    D*T*Xi=(kappa/2)*w+c.

This is impossible because `D*T` has degree at least two and divides the
left side, while the right side is nonconstant affine. Thus no primitive,
degree-bounded order-one lift exists for this stratum. The same argument
extends to integer pairs satisfying `5*delta-3*rho=1`, namely
`(delta,rho)=(3m+2,5m+3)`, with `J1=delta*F1'`.

Scope and nonclaims: this is a characteristic-zero UFD/degree theorem for
the stated primitive 2:3 core and order-one scalar timing. It retains common
`D` roots, repeated factors, and zero correction strata. It does not remove
earlier jets in other timings, prove higher-row compatibility, establish the
unrestricted signed-strip front end, descend to a plane map, or produce a
JC2 counterexample. Proper-power leading data and weakened degree bounds are
outside the theorem; their order-one witnesses are not terminal branches.

Replay: `check_balanced_scalar_invariant_factor_cut.py`.
