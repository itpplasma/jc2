# R9-05: a global Euler potential with a forced terminal linear row

16 September 2026. GPT-5.6 Sol. **AUTHOR PROOF.** The terminal-row statement is conditional on the exact radial H9 contact interface. This is not yet universal H10 emptiness.

Branch: `worker/r9-05-h10-universal-20260915`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.

## 1. A canonical closed polynomial one-form on the original plane

Let

    P,Q in C[x,y],  J(P,Q)=kappa !=0,
    1<m<n.                                                 (1)

Define

    omega=n*Q*dP-m*P*dQ.                                  (2)

Since

    d omega=-(m+n)*dP wedge dQ
           =-(m+n)*kappa*dx wedge dy,                     (3)

the polynomial one-form

    omega+(m+n)*kappa*x*dy                                (4)

is closed. Polynomial de Rham H^1 of `A^2` is zero by direct coefficient integration, so there is a polynomial `S(x,y)`, unique up to an additive constant, such that

    dS=n*Q*dP-m*P*dQ+(m+n)*kappa*x*dy.                   (5)

No inverse of the Keller map is used.

Equivalently,

    S_x=n*Q*P_x-m*P*Q_x,
    S_y=n*Q*P_y-m*P*Q_y+(m+n)*kappa*x.                   (6)

## 2. Exact source support bound and cancellation of the highest-y row

Assume the standard source rectangles

    supp P subset [0,mU]x[0,mV],
    supp Q subset [0,nU]x[0,nV],                          (7)

with `U,V>0`. Equation (6) gives

    deg_x S <= (m+n)U,
    deg_y S <= (m+n)V.                                    (8)

Proof. Integrate `S_x` in `x`; its x degree is at most `(m+n)U-1` and y degree at most `(m+n)V`. The integration constant is a polynomial in y. At x=0, `S_y` has y degree at most `(m+n)V-1`, so that constant has y degree at most `(m+n)V`. QED.

Now use the pure highest-y rows supplied by the reviewed translated bridge before translation,

    [y^(mV)]P=tau_m*x^(mU),
    [y^(nV)]Q=tau_n*x^(nU),                              (9)

with nonzero `tau_m,tau_n`.

The coefficient of `y^((m+n)V)` in `S_x` is

    tau_m*tau_n*x^((m+n)U-1)
       *[ n*(mU)-m*(nU) ]=0.                              (10)

Hence that highest-y coefficient of `S` is independent of x. The coefficient one row lower in `S_y` coming from the two product terms is likewise

    tau_m*tau_n*x^((m+n)U)
       *[ n*(mV)-m*(nV) ]=0.                              (11)

The extra `(m+n)kappa*x` has y-degree zero. Since `(m+n)V>0`, differentiation of a nonzero constant multiple of `y^((m+n)V)` would not vanish. Therefore

    [y^((m+n)V)]S=0,                                     (12)

and in fact

    deg_y S <= (m+n)V-1.                                 (13)

Thus `S` is a genuine original-plane polynomial of the next combined size but lies strictly below the common highest-y face.

## 3. Poisson identities

Direct substitution of (6) gives

    J(P,S)=kappa*((m+n)*x*P_x-m*P),                      (14)
    J(Q,S)=kappa*((m+n)*x*Q_x-n*Q).                      (15)

These are complete polynomial identities. They show that `S` is not being asserted to be a second Keller mate; its source is an exact Euler defect.

## 4. Pullback to the terminal radial chart

Assume the exact H9 terminal chart

    x=A(tau)+v*tau^R,
    y=tau^(-H),
    R-H=T=(m+n)D,                                         (16)

with every nonconstant exponent actually present in `A(tau)` strictly greater than `R`. Put

    F=P(x,y), G=Q(x,y), Sbar=S(x,y).                       (17)

The terminal top rows are

    F=h(v)*tau^(mD)+lower,
    G=k(v)*tau^(nD)+lower,
    n*h'*k-m*h*k'=C,                                      (18)

where

    D*C=-H*kappa.                                         (19)

Pulling back (5) gives

    d Sbar=n*G*dF-m*F*dG+(m+n)*kappa*x*dy.               (20)

Define the contact one-form

    omega_bar=n*G*dF-m*F*dG.                              (21)

Its top `dv` coefficient is

    C*tau^T,                                              (22)

while its top `d tau` coefficient cancels because `n*mD-m*nD=0`.

The form

    omega_bar-C*tau^T*dv                                  (23)

is closed: both it and (20) have differential zero after the displayed source primitive is accounted for. Let `S_contact` be a Laurent-polynomial primitive of (23), chosen with no additive constant. Since the `tau^T` `dv` coefficient was removed and the `d tau` top cancels,

    deg_tau S_contact <= T-1.                             (24)

Here degree means highest Laurent exponent; finiteness follows from the complete finite pair.

## 5. Exact chart correction

The source correction in (20) is

    (m+n)*kappa*x*dy
      =-(m+n)*H*kappa*A(tau)*tau^(-H-1)d tau
       -(m+n)*H*kappa*v*tau^(T-1)d tau.                  (25)

Using `C=-H*kappa/D` and `T=(m+n)D`,

    d(C*v*tau^T)
      =C*tau^T*dv
       -(m+n)*H*kappa*v*tau^(T-1)d tau.                  (26)

Choose a Laurent-polynomial primitive

    I_A(tau)=integral A(tau)*tau^(-H-1)d tau.             (27)

It has no logarithm because `A` contains only its constant term and nonconstant exponents strictly greater than `R>H`; in particular no `tau^H` term occurs.

Equations (20)--(27) give, up to an additive scalar,

    Sbar=S_contact+C*v*tau^T
          -(m+n)*H*kappa*I_A(tau).                        (28)

This is an exact identity on the SAME terminal chart.

## 6. Forced radial row

Every nonconstant exponent `a_j` of A satisfies `a_j>R`, so every corresponding exponent in `I_A` is

    a_j-H > R-H=T.                                       (29)

The constant term of A contributes exponent `-H`, below T. Therefore the one-variable correction in (28) has **no** `tau^T` term.

Together with (24), this proves

    [tau^T] Sbar = C*v = -(H*kappa/D)*v.                  (30)

In particular this row is nonzero, has angular degree exactly one, and has no constant term.

Moreover every radial row of `Sbar` strictly above `T` is independent of `v`; it comes entirely from the nonconstant center terms through `I_A`.

This is a global original-polynomial mark forced by the terminal contact, not an auxiliary local primitive.

## 7. Relation to source monomials

The distinguished monomial in (30) has a transparent source-coordinate interpretation:

    x*y = A(tau)*tau^(-H)+v*tau^(R-H)
         = A(tau)*tau^(-H)+v*tau^T.                      (31)

Thus the forced terminal row is precisely the radial signature of an `xy` contribution, while the additional center terms in (28) are one-variable corrections. This explains why the local source primitive resembles the H6 auxiliary eigenform: both are manifestations of the same global closed one-form (5).

Equation (31) is an interpretation, not a claim that `S` equals `C*x*y` modulo a polynomial in y; the center primitive need not descend separately.

## 8. Why this is stronger than the local auxiliary equation but not yet a contradiction

The polynomial `S` simultaneously has:

1. the original-plane support bound (8) and strict highest-y cancellation (13);
2. the complete Poisson identities (14)--(15);
3. the exact terminal linear row (30);
4. all original polynomial descent automatically, because it was constructed before any chart change.

No local source-normalization choice or fractional root is present.

However `v*tau^T` itself is compatible with the source image through the monomial `xy`, so (30) alone does not contradict polynomial descent. A terminal proof must also use the remaining source marks or the relation of `S` to the weighted-tree defect of note 17.

## 9. Next exact route

At a white leaf of the terminal weighted tree, the incident multiplicity is `m`. The global potential gives a distinguished degree-one angular row while the scalar defect gives the squarefree third fibre. The next step is to combine (14)--(15) with the leaf cut to derive the algebraic pruning relation on `h,k,d`; if this produces a lower pair with margins `(m,n-m)`, its lift through (5) supplies the required strictly decreasing marked reduction.

If no such pruning identity exists, the failure can be stated exactly in terms of the Euler source `(m+n)xP_x-mP`, and the route must return to the finite marked defect consumer rather than claim a dessin-only contradiction.

## 10. Persistence decision

**FOLLOW THROUGH.** The local auxiliary source has been globalized to an actual original polynomial with strict source support and a forced terminal row. Continue by deriving the leaf-pruning algebra directly from the constant Wronskian and the weighted-tree cut; do not stop at the existence of the potential.