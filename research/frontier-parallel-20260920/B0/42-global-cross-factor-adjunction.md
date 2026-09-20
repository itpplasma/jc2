# B0: global cross-factor adjunction identity

20 September 2026. **AUTHOR PROOF; independent review required.**

This packet uses the literal factorization of the single source polynomial

    T=Q^r-beta^r P^s=prod_i T_i

instead of treating the target contact polynomials independently.  It gives an
exact source-divisor realization of every term in the normalized-base-change
ramification formula.

## 1. Setup

Let `J(P,Q)=kappa in C*`, let `gcd(r,s)=1`, and use a generic centred cusp as
in B0/25--35.  The polynomial `T` is squarefree.  For one irreducible factor
`T_i`, write

    H_i=T/T_i,

and let `Cbar_i` be the smooth projective normalization of `T_i=0`.  The
normalization parameter `z` satisfies

    P=z^r,                 Q=beta z^s

in `C(Cbar_i)`.  Its degree is the component degree `f_i`.

On `Cbar_i` define the rational Poincare-residue differential

    eta_i = dx/(partial_y T_i) = -dy/(partial_x T_i).       (1)

The two expressions agree in the function field, and `eta_i` is a nonzero
rational differential.  No smoothness of the affine plane model is assumed.

Put

    M=(r-1)(s-1).

## 2. The common-source identity

**Theorem 2.1 (cross-factor adjunction).**  On every `Cbar_i`,

    H_i dz = kappa beta^(r-1) z^M eta_i.                    (2)

Consequently, if `R_z` is the ramification divisor of
`z:Cbar_i -> P1`, and `Z_0,z^*(0)` and `Z_inf=z^*(infinity)`, then

    div(H_i)
      = div(eta_i)-R_z+M Z_0+(2-M) Z_inf.                  (3)

### Proof

The chain rule and the factorization give, after restriction to `T_i=0`,

    H_i J(P,T_i)=J(P,T)=r kappa Q^(r-1)
                         =r kappa beta^(r-1)z^(s(r-1)).    (4)

From (1),

    dP=J(P,T_i) eta_i.

Since `P=z^r`, multiplication of (4) by `eta_i` gives

    H_i r z^(r-1) dz
      =r kappa beta^(r-1) z^(s(r-1)) eta_i.

Cancellation in the function field proves (2), because
`s(r-1)-(r-1)=M`.

For a finite separable morphism to `P1`,

    div(dz)=R_z-2Z_inf.

Taking divisors in (2), and using `div(z)=Z_0-Z_inf`, proves (3).  QED.

The symmetric calculation from

    J(T,Q)=-beta^r s kappa P^(s-1)

gives the same equation (2).  Thus (2) is not tied to a choice between the
two target coordinates.

## 3. Exact contact multiplicities

Let `y` be a clean finite contact of the target cusp with a nonproper
component.  Let `I_y` be its contact multiplicity, and let a missing divisor
over that component have normal ramification index `e_j` and residue degree
`f_j`.  Put

    g=gcd(e_j,I_y).

Normalized base change gives `f_j g` boundary branches.  On every such branch
`p`, the map `z` has ramification index `e_j/g`.  The contact value is finite
and nonzero, so neither `Z_0` nor `Z_inf` contains `p`.  Formula (3) therefore
gives the branchwise identity

    ord_p(eta_i)-ord_p(H_i)=e_j/g-1.                       (5)

Summing (5) over the `f_j g` branches gives

    sum_p (ord_p(eta_i)-ord_p(H_i))
       = f_j(e_j-gcd(e_j,I_y)).                            (6)

The right side is exactly the reviewed normalized-base-change contribution
`R_(j,y)`.  Hence, over all clean finite contacts,

    R_fin
      = sum_p (ord_p(eta_i)-ord_p(prod_(k!=i) T_k)).        (7)

Here each `p` is placed on the normalization of the actual global factor
containing its branch.  Formula (7) is therefore a same-source equality, not
an inequality assembled from unrelated target curves.

## 4. Consequences

1. A ramified contact cannot be supported by the contact polynomial alone.
   It requires a positive defect of the adjoint differential `eta_i` against
   the product of every other global source factor.

2. Contact multiplicity enters only through the exact divisibility
   `gcd(e_j,I_y)`.  In particular, if `e_j` divides every contact
   multiplicity met by that divisor, then its contribution to (7) is zero.

3. Any source-global estimate

       ord_p(eta_i) <= ord_p(H_i)

   at all finite missing points would force `R_fin=0`, contradicting the
   reviewed generic-centre conclusion `R_fin>=1` for a nonbirational pair.
   The remaining B0 question is thus the sign of a concrete adjunction
   divisor, rather than a further Bezout estimate for the separate
   `G_alpha`.

4. Summing (3) over all points also supplies the consistency check

       0=(2g_i-2)-(2f_i+2g_i-2)+M f_i+(2-M)f_i.

   Thus no degree has been lost by passing to the local formula (5).

## 5. Scope

The theorem proves the requested global relation among the contact data, but
does not yet prove the sign in item 3.  Such a sign must use the literal RNS
support of the global factors `T_i` (or the source boundary tree); it is false
for arbitrary plane curves with an arbitrarily chosen rational differential.
No claim of B0 or JC2 closure is made.

