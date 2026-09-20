# B0 special cancellation: exact Suzuki--Gavrilov contact budget

20 September 2026. **AUTHOR-PROOF; independent review pending.**
Base: `32cb3009a869b86af01a1ec0fd653856800df551`.

This packet combines the exact finite contact polynomial of packet 33 with the
Euler-characteristic formula for a polynomial C^2 -> C having isolated
critical points. It supplies the source-global weighted contact statement that
the false unweighted inequality in B0/30 was trying to approximate.

## 1. Setup

Let

    F=(P,Q): A2 -> A2,       J(P,Q)=1,

and in the generic-centred special-cancellation frame put

    T = Q^r - beta^r P^s,       1 <= r < s, gcd(r,s)=1.

Assume the centred target origin is in the finite-etale open. Then
F^(-1)(0,0) has exactly mu points. In local etale coordinates at each such
point,

    T = q^r - beta^r p^s,

so the local Milnor number is

    (r-1)(s-1).

Hence the total affine Milnor number is

    mu_aff(T)=mu (r-1)(s-1).                              (1)

Let the irreducible components of the actual nonproper set A_F be D_alpha.
Write

    m_alpha = generic missing weight over D_alpha,

and use the Chau normalization

    D_alpha^nu=A1_xi,
    P=p_alpha(xi), Q=q_alpha(xi),
    deg p_alpha=m'_alpha r,
    deg q_alpha=m'_alpha s.

Set

    G_alpha(xi)=q_alpha(xi)^r-beta^r p_alpha(xi)^s,
    d_alpha=deg G_alpha.                                  (2)

Packet 33 proves

    d_alpha=I_fin(D_alpha,C_beta)
    <=m'_alpha r s.                                      (3)

Finally, let C_i be the irreducible components of the zero fibre T=0. On the
projective normalization Cbar_i use the reviewed map

    z:Cbar_i -> P1,       deg z=f_i.

Let B_i^fin be the set of boundary points of Cbar_i mapping to finite z, and
put

    b_i = sum_(p in B_i^fin) e_p,                         (4)
    B   = sum_i b_i.

Thus B is the degree-weighted number of finite missing punctures of the zero
fibre. In the all-f_i=1 branch every e_p=1, so B is literally the total number
of finite missing parameters:

    B = sum_i |M_i|.                                     (5)

## 2. Euler characteristic of the generic T-fibre

For t in a Zariski-open subset of C*, the target curve

    H_t : V^r-beta^r U^s=t

is smooth, has one place at infinity, genus (r-1)(s-1)/2, and therefore

    chi(H_t)=r+s-rs.                                     (6)

Choose t also so that H_t meets every D_alpha only at smooth generic points,
transversely to all special strata. The restriction

    T^(-1)(t) -> H_t

is the actual complement cover with the missing target points restored only
where the source has retained sheets. Euler additivity gives

    chi(T^(-1)(t))
      = mu chi(H_t)
        - sum_(y in H_t cap A_F) (mu-#F^(-1)(y)).         (7)

At a generic point of D_alpha, the fibre has exactly mu-m_alpha retained
affine sheets. Hence the defect is m_alpha. The polynomial G_alpha-t has
d_alpha distinct roots for generic t. Therefore

    chi(T_gen)
      = mu(r+s-rs) - D,                                  (8)

where

    D := sum_alpha m_alpha d_alpha.                       (9)

This is the missing-weighted finite cusp contact.

## 3. Euler characteristic of the zero fibre

The affine zero fibre is the disjoint union of the C_i. Away from z=0 each
component is smooth because the target cusp is smooth and F is etale. Above
z=0 every affine point is one unibranch (r,s)-cusp, so normalization is
topologically bijective there. Hence

    chi(C_i)
      = 2-2g_i-n_inf,i-n_fin,i.                          (10)

Riemann--Hurwitz for z:Cbar_i->P1 and the absence of affine ramification give

    R_fin,i=2g_i-2+f_i+n_inf,i
           =sum_(p in B_i^fin)(e_p-1).                   (11)

Combining (10)-(11),

    chi(C_i)
       = f_i - sum_(p in B_i^fin)e_p
       = f_i-b_i.                                        (12)

Since sum_i f_i=mu,

    chi(T_0)=mu-B.                                       (13)

This remains valid before imposing all f_i=1.

## 4. Suzuki--Gavrilov formula

For a polynomial f:C2->C with isolated critical points, write

    mu(f)     = total affine Milnor number,
    mu_t(f)   = affine Milnor number on f^(-1)(t),
    lambda(f) = total Milnor number at infinity,
    lambda_t(f)=the contribution at infinity over t.

The Suzuki--Gavrilov formula is

    chi(f^(-1)(t))
      =1-mu(f)-lambda(f)+mu_t(f)+lambda_t(f).             (14)

Equivalently the generic Euler characteristic is

    chi(f_gen)=1-mu(f)-lambda(f).                         (15)

For T all affine critical points lie over t=0, so

    mu_0(T)=mu(r-1)(s-1),       mu_t(T)=0 for t!=0.       (16)

Applying (14)-(16) to (8) and (13) yields the exact identities

    lambda(T) = D-mu+1,                                  (17)

    lambda_0(T) = D-B,                                   (18)

and therefore

    sum_(t!=0) lambda_t(T)
       = B-mu+1.                                         (19)

Every lambda_t is a nonnegative integer. Consequently

    D >= B >= mu-1.                                      (20)

This is the correct global weighted replacement for the false local estimate

    R_fin <= I_fin(A_F,C_beta).

Indeed B=R_fin,total+n_fin,total, while D weights each target contact component
by its actual generic missing weight m_alpha. The finite-normalizer control of
B0/30 is compatible with (20): transverse target contact one with missing
weight e contributes weight e to D.

## 5. All-degree-one branch

If every f_i=1, then the number of zero-fibre components is mu and

    B=sum_i |M_i|.                                       (21)

The reviewed B0/31 unit-lattice theorem says that every maximal-total-degree
factor has at least min(r,s) finite missing parameters. Formula (19) adds a
global requirement that was not present there:

    sum_i |M_i| >= mu-1.                                 (22)

Moreover equality in (22) is equivalent to

    lambda_t(T)=0 for every t!=0.                        (23)

Thus any independently proved nonzero infinity bifurcation away from zero
immediately strengthens (22) to

    sum_i |M_i| >= mu.                                   (24)

The Bodin-based packet 28 claims exactly such a nonzero infinity bifurcation,
but that application remains review-gated and is not consumed here.

## 6. Contact interpretation and next blocker

By packet 33,

    D = sum_alpha m_alpha
          deg(q_alpha^r-beta^r p_alpha^s),               (25)

so (18) is an exact source-global contact formula:

    lambda_0(T)
      = sum_alpha m_alpha I_fin(D_alpha,C_beta) - B.      (26)

In particular

    B <= sum_alpha m_alpha I_fin(D_alpha,C_beta).         (27)

Unlike the rejected unweighted inequality, (27) survives arbitrary local
ramification because the contact is weighted by the missing degree carried by
the target nonproper component.

The remaining B0 problem is now sharply one of the following equivalent
directions:

1. force the RNS equations to make D too small for (20);
2. force B too large using the all-f_i=1 unit lattices / finite-boundary
   structure;
3. force lambda_0=0 or control the nonzero infinity contributions and compare
   with (18)-(19);
4. obtain an RNS-specific degree drop in one or more G_alpha strong enough to
   violate D>=B.

No B0 or JC2 closure is claimed.

## 7. External theorem record

Formula (14) is stated explicitly as the Suzuki--Gavrilov formula in
Gwozdziewicz--Ploski, *Formulae for singularities at infinity*, Univ.
Iagellonicae Acta Math. 39 (2001), Section 4, citing Suzuki Proposition 2 and
Gavrilov. Broughton, Invent. Math. 92 (1988), 217--241, is the standard
isolated-critical-point/infinity-Milnor reference. The exact theorem should be
registered in the repository literature file before promotion.
