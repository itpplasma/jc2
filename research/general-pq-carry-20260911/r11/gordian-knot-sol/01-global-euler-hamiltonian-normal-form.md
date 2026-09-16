# Global Euler-Hamiltonian normal form behind the terminal H9 key

2026-09-16. Evidence: AUTHOR PROOF, independent review pending.
Decision: FOLLOW THROUGH.

This note reconstructs only identities from an actual polynomial Keller pair and the supplied R10 terminal radial contact interface. It does not claim H9/H10/JC2 closure.

## 1. Global coordinate derivations and Lie algebra

Let `P,Q in C[x,y]` satisfy

    J(P,Q)=P_x Q_y-P_y Q_x=kappa in C^*.

Define the two polynomial derivations

    dP = (Q_y d/dx-Q_x d/dy)/kappa,
    dQ = (-P_y d/dx+P_x d/dy)/kappa.                    (1)

Then exactly

    dP(P)=1,   dP(Q)=0,
    dQ(P)=0,   dQ(Q)=1.                                  (2)

Since a derivation of C[x,y] is determined by its values on x,y, and both commutator derivations `[dP,dQ]` kill P and Q, the unit Jacobian matrix gives

    [dP,dQ]=0.                                            (3)

Equivalently this follows by conjugating the commuting target coordinate derivations through the etale differential frame.

For coprime positive terminal labels `m<n`, define

    V=m P dP+n Q dQ.                                     (4)

Then

    V(P)=mP,   V(Q)=nQ,                                  (5)

and the standard `fD,gE` commutator formula with (2)-(3) gives

    [V,dP]=-m dP,
    [V,dQ]=-n dQ.                                        (6)

Thus `(dP,dQ,V)` is an exact three-dimensional solvable Lie-algebra representation on the original polynomial source ring.

Writing

    A=(m P Q_x-n Q P_x)/kappa,
    B=(m P Q_y-n Q P_y)/kappa,                           (7)

we have

    V=B d/dx-A d/dy.                                     (8)

Direct differentiation gives the constant-divergence identity

    B_x-A_y=m+n.                                         (9)

No terminal chart is needed for (1)-(9).

## 2. Polynomial conformal-Hamiltonian potential

Put `sigma=m+n`. Equation (9) implies the polynomial one-form

    kappa*A dx + kappa*(B-sigma*x) dy                    (10)

is closed, because

    d/dy(kappa A)=d/dx(kappa(B-sigma x)).

Hence there is a polynomial `T in C[x,y]`, unique up to a constant, with

    T_x=kappa A,
    T_y=kappa(B-sigma x).                                (11)

This is the same polynomial potential as the Liouville primitive used in R10-07, but (11) alone is enough here.

Now suppose a supplied terminal radial H9 contact has integers `D,H>0` and

    c=H/D>0,                                             (12)

and use R10-07's exact original-plane key

    K=A/c-y.                                              (13)

Define

    S=T/(kappa*c)-x*y.                                   (14)

Then from (11)-(14)

    S_x=K,                                                (15)
    B=(sigma+c)x+c S_y.                                  (16)

Consequently

    V=(sigma+c)x d/dx-c y d/dy
        +c(S_y d/dx-S_x d/dy).                           (17)

Let

    D0=(sigma+c)x d/dx-c y d/dy,
    X_S=S_y d/dx-S_x d/dy.                               (18)

Then

    V=D0+c X_S,                                          (19)

with

    div D0=sigma,
    div X_S=0,
    div V=sigma.                                         (20)

The terminal key equation is simply

    (V+c)y=-c K.                                         (21)

Thus the surviving H9 key is the x-derivative of the Hamiltonian perturbation of a conformal Euler field.

## 3. Exact Hamiltonian homological operator

For any polynomial `F`, write

    X_F=F_y d/dx-F_x d/dy.                               (22)

Since `D0` is conformally symplectic with factor `sigma`, direct coordinate calculation (or Cartan's formula for `dx wedge dy`) gives

    [D0,X_F]=X_(D0(F)-sigma F).                          (23)

Therefore the Hamiltonian homological operator is

    H0(F)=D0(F)-sigma F.                                 (24)

A monomial `x^i y^j` is Hamiltonian-resonant exactly when

    (sigma+c)i-c j=sigma.                                (25)

The familiar `x y` term is resonant; it was removed explicitly in the definition (14).

## 4. Terminal radial arithmetic identifies the same homological grading

At the supplied terminal positive contact R10-07 has

    R-H=sigma*D,
    c=H/D.                                               (26)

Hence

    sigma+c=R/D                                         (27)

and therefore

    D*D0=R x d/dx-H y d/dy.                              (28)

So `D0` is not an arbitrary auxiliary grading: it is exactly the original-plane `(R,-H)` radial Euler operator divided by D.

For a source monomial `x^i y^j`, (25) is equivalent to

    R i-H j=R-H.                                         (29)

Thus Hamiltonian resonance is literally the terminal radial weight `R-H`.

This gives a precise normal-form interpretation of R10-07's triangular terminal operator: the formal correction of y is the negative-weight eigenvector problem for the conformally Hamiltonian perturbation (19).

## 5. Exact equations for the simultaneous eigenpolynomials

Because `V(P)=mP,V(Q)=nQ`, (17) yields

    c J(S,P)=D0(P)-m P,                                  (30)
    c J(S,Q)=D0(Q)-n Q,                                  (31)

where `J(S,P)=S_x P_y-S_y P_x`.

Multiplying by D and using (28):

    H J(S,P)=R x P_x-H y P_y-mD P,                       (32)
    H J(S,Q)=R x Q_x-H y Q_y-nD Q.                       (33)

These are global polynomial identities. They say that S simultaneously measures the failure of P and Q to be homogeneous for the terminal radial grading.

## 6. Highest-x common-power constraint forced by a nontrivial key

R10-07 Theorem 14.1 supplies `K !=0` and `deg_x K=d>=1`. By (15), write

    s=d+1=deg_x S>=2,
    S=s0(y) x^s+lower_x,
    P=p0(y) x^p+lower_x,
    Q=q0(y) x^q+lower_x,                                 (34)

with `p=deg_x P`, `q=deg_x Q`.

The terms of x-degree `p+s-1` in `V(P)=mP` can only come from `c X_S(P)` and must vanish. Their coefficient is

    c*(p*s0'(y)*p0(y)-s*s0(y)*p0'(y)).                  (35)

Hence

    p*s0'*p0-s*s0*p0'=0.                                (36)

Similarly

    q*s0'*q0-s*s0*q0'=0.                                (37)

The top x row of `J(P,Q)=kappa` gives independently

    p*p0*q0'-q*p0'*q0=0.                                (38)

On every root/zero stratum these identities are literal polynomial identities; no generic root is inverted.

In divisor language, (36)-(37) imply

    p div(s0)=s div(p0),
    q div(s0)=s div(q0),                                (39)

including multiplicities. In particular, if `p=mU,q=nU` as in the H6 source rectangle, then

    U * s0'/s0 = s * h'/h                              (40)

for the common highest-x root polynomial `h` defined by `p0=a h^m, q0=b h^n` on the usual nonzero top-x stratum. Equivalently, with `g=gcd(U,s)`,

    h = unit * r^(U/g),
    s0=unit * r^(s/g)                                   (41)

for a polynomial r after absorbing constants.

Equation (41) is a new exact link between the terminal key potential and the original highest-x common root.

## 7. Terminal radial bound gives a large zero of the top key coefficient

Let

    K=k_d(y) x^d+lower_x,
    d=s-1.                                               (42)

From `K=S_x`,

    k_d=s*s0.                                            (43)

Under the terminal radial substitution

    X=A0(t)+z t^R,
    Y=t^(-H),                                            (44)

the coefficient of z^d in `K(X,Y)` is exactly

    k_d(t^-H) t^(dR).                                    (45)

R10-07 gives

    maxdeg_t K(X,Y)<-H.                                  (46)

Therefore every monomial `y^j` occurring in `k_d` satisfies

    dR-jH<-H,

so

    H(j-1)>dR.                                           (47)

Thus

    ord_(y=0) k_d >= floor(dR/H)+2,                     (48)

and the same holds for `s0`.

Combining (39) with (48) transfers this large zero to the original top-x coefficients. For example

    ord_0 p0=(p/s) ord_0 s0,
    ord_0 q0=(q/s) ord_0 s0                             (49)

whenever the coefficients are nonzero. Since `deg p0<=mV, deg q0<=nV` in the H6 rectangle, any surviving contact must satisfy the numerical necessary bound

    U * ord_0(s0) <= s V.                               (50)

Together with (48):

    U*(floor((s-1)R/H)+2) <= s V.                       (51)

This is not claimed to be contradictory on all corners. It is the first exact integer constraint coupling the new key degree `s`, terminal radial slope `R/H`, and the original H6 rectangle.

## 8. Exact boundary / next step

The new structural statement is (17), (32)-(33), (41), and (48)-(51). No formal-to-polynomial step was used.

The remaining question is whether the strict H6 successor/corner arithmetic strengthens (51) enough to force either:

1. impossibility; or
2. a new key/root state with strictly smaller integer complexity.

If that fails, the same conformally Hamiltonian form will be compared to R10-09's final sourced moment and R10-05's stable-lattice/different criterion.

A dangerous inference is explicitly NOT made: `S_x` having terminal order below y does not by itself imply every source monomial of S has nonresonant `(R,-H)` weight, because the polynomial center `A0(t)` can mix lower x-degrees into the same terminal rows.