# Frozen predictions before R11 structural regression

2026-09-16. These predictions are recorded before executing the checker.

For symbolic polynomial fixtures `P,Q` with constant Jacobian `kappa`, define

    dP=(Q_y dx-Q_x dy)/kappa,
    dQ=(-P_y dx+P_x dy)/kappa,
    EP=P dP, EQ=Q dQ,
    V=m EP+n EQ,
    A=(m P Q_x-n Q P_x)/kappa,
    B=(m P Q_y-n Q P_y)/kappa.

Predictions:

P1. `dP(P)=1,dP(Q)=0,dQ(P)=0,dQ(Q)=1` and `[dP,dQ]=0` on x,y for every tested genuine Keller fixture.

P2. `[V,dP]=-m dP`, `[V,dQ]=-n dQ`, `V(P)=mP`, `V(Q)=nQ`, and `B_x-A_y=m+n`.

P3. For formal symbols `c,sigma` with `sigma=m+n`, if a polynomial S is defined through `S_x=A/c-y` and `S_y=(B-(sigma+c)x)/c`, then the cross derivatives agree exactly and

    V=(sigma+c)x dx-c y dy+c(S_y dx-S_x dy).

P4. For `D0=(sigma+c)x dx-cy dy` and `X_F=F_y dx-F_x dy`, the commutator on x,y is exactly `X_(D0(F)-sigma F)`.

P5. If integers a,b satisfy `a*m+b*n=1`, then with `W=-b EP+a EQ`, `r=P^a Q^b`, `zeta=Q^m/P^n`, one gets

    [V,W]=0,
    V(r)=r, W(r)=0,
    V(zeta)=0, W(zeta)=zeta

as rational identities wherever the monomial expressions are defined.

P6. For an abstract simultaneous differential relation `V(Y)=alpha Y`, commutation gives `V(W(Y)/Y)=0` exactly.

P7. Minimal-polynomial coefficient sign: applying V to `F(Y)=0`, `F=T^r+sum_{i<r} a_i T^i`, yields

    E(a_i)=alpha*(r-i)*a_i.

A checker PASS only validates these algebraic identities/sign conventions; it does not prove global algebraization, integrality, H9, H10 or JC2.