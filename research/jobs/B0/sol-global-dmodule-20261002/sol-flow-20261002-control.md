# Whole-plane rational-integrable positive-node flow countercontrol

Status: exact universal-weight countercontrol to all-positive finite zeros implying unramified exponential-flow correspondence. It does not refute the separate at-most-one-zero conjecture. Fresh independent Sol review requested.

Frozen base: 1c31b4fefc97e258b4545d3ac71fca91ccdaab61. Full HEAD patch at construction: empty, SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855. Source input is the exact formulas below, no local profile or excluded saddle.

## Full source and all finite zeros

Fix ANY positive integers r,s (in particular every coprime 1<r<s). Put

    c=r+s, d=r+4s, z=xy^4, W=d-3z,
    E=x(r+5z) partial_x + y(s-2z) partial_y.

This is Euler plus the Hamiltonian field of F=x^2 y^5. It is polynomial on the WHOLE source C^2. Direct differentiation gives

    div(E)=(r+10z)+(s-10z)=c,
    E(z)=z(d-3z)=zW,       E(W)=-3zW.

If x=0, the second coefficient equals sy, and if y=0 the first equals rx. Thus the only zero on either coordinate axis is origin. If xy!=0, a zero would require z=-r/5=s/2, impossible for positive r,s. Therefore the complete finite zero set is exactly origin. Its Jacobian is diag(r,s), nondegenerate with precisely the requested spectrum. No additional saddle or degenerate zero is omitted.

## Exact rational first integral and companion

Define nonconstant rational functions

    H=x^(-3s) y^(3r) W^(-(2r+5s)),
    h=xyW/(3dH).

They belong to C(x,y); poles are permitted for these intrinsic rational functions. The polynomial field itself has no source poles. Since E log W=-3z,

    E log H=-3s(r+5z)+3r(s-2z)+3(2r+5s)z=0.

Also

    H_y=3d H(r+5z)/(yW),
    H_x=3d H(-s+2z)/(xW).

Hence E=h(H_y partial_x-H_x partial_y). Divergence of this Hamiltonian multiple equals J(h,H), and the already verified divergence is c. Thus

    E(H)=0, J(h,H)=c, E(h)=ch.

These equalities hold as rational identities, so canceled denominators introduce no missing source condition. H need not be primitive; primitiveness is not a hypothesis of the proposed flow implication.

## Genuine finite exponential-parameter ramification

Take initial x0,y0 with x0y0!=0 and z0=x0 y0^4 different from d/3. Let t=exp(tau), and set

    D(t)=1+(3z0/d)(t^d-1).

Choose w near t=1 with w^3=D(t), w(1)=1. The unique local flow is

    x(t)=x0 t^r w^5,       y(t)=y0 t^s w^(-2).

Indeed D'(tau)/D=3z along the displayed curve; differentiation gives x'/x=r+5z and y'/y=s-2z, with the correct initial values. Moreover z=z0 t^d/D solves the Riccati equation z'=z(d-3z).

D has a nonzero simple root t0: its constant term is nonzero by z0!=d/3, and its derivative dD/dt=3z0 t^(d-1) does not vanish there. At t0 the normalization of w^3=D has ramification index 3. This ramification genuinely belongs to the coordinate-flow field, rather than a superfluous auxiliary root: from the coordinates and t,

    w = (x/(x0 t^r)) (y/(y0 t^s))^2.

At the corresponding normalization point ord(w)=1, ord(x)=5, ord(y)=-2, and ord(t-t0)=3. Thus y escapes to source infinity and the flow branches at finite complex time.

The requested parameter is lambda=exp(c tau)=t^c. Since t0!=0, t->lambda is locally unramified there. The index-3 ramification remains over lambda0=t0^c in C*. One circuit about lambda0 multiplies w by a primitive cube root; both x and y are multiplied by its square, so the coordinate branches are distinct.

Along the flow, H=H0 and h=h0 t^c. Thus the offending infinity point has finite NONZERO h=h0 lambda0, exactly the proposed source-infinity obstruction. Generic initial conditions ensure H0,h0!=0.

## Scoped verdict

The control satisfies every whole-plane, rational-integrable, constant-divergence and all-finite-zero hypothesis. It refutes the strengthened bridge that these hypotheses force the single exponential-flow correspondence unramified over C*. It also refutes algebraic-flow-plus-positive-zero conditions implying completeness or local finiteness.

It has one zero, so it does not refute the at-most-one-zero count. Any repaired count argument must allow these finite-parameter cubic branches and explain why MULTIPLE positive nodes add a different source obstruction; banning all finite-time branching is too strong.
