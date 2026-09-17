# Aggregate Fitting certificates without choosing an invertible minor

Status: AUTHOR PROOF; independent review pending. This strengthens the certificate consumer in 003. It does not assert that the required Fitting identities hold on every actual H9/H10 coefficient record.

## 1. The exact presentation and the supplied witnesses

Let R be a commutative ring and H its COMPLETE mark ideal. Let T be a p by a matrix, b in R^p, and u=(u_1,...,u_a). Set

    I=H*R[u]+(T*u-b),
    D_r=I_r(T), E_r=I_r([T | b]), 1<=r<=p.           (1)

I_r denotes the ideal of ALL r by r minors. It is the zero ideal if the matrix has too few columns. No column of the original T is dropped from these ideals.

Suppose the following exact finite data have been produced over R:

(a) for every r-minor d_i of T, a positive integer e_i and explicit coefficients expressing d_i^(e_i) in H;
(b) a prescribed unit c, an integer q>=1, and an explicit ideal identity c*kappa^q in H+E_r.

Let e=1+sum_i(e_i-1), or e=1 when there are no minors of T. These hypotheses retain nilpotent orders. They are stronger than a comparison of generic ranks or an observation about closed points. Crucially, (b) allows a polynomial COMBINATION of augmented minors: no individual augmented minor need be a unit.

## 2. Exact determinantal saturation theorem

**Theorem 8.** Under the supplied data (a)-(b),

    kappa^(q*e) in I,
    (I:kappa^infinity)=(1).                          (2)

There is an explicit polynomial certificate using only the given data, determinant expansion, and powers of c^(-1). No generic matrix minor is inverted.

Proof. Put w=b-T*u. Consider an r-minor of [T | b]. If it omits the source column it is already a generator of D_r. If it includes the source column, multilinearity in that column gives

    det(T_selected,b)=sum_j u_j*det(T_selected,T_j)
                      +det(T_selected,w),            (3)

with the appropriate common selected row set. Each determinant in the sum is zero or a signed r-minor of T. Expanding the last determinant in w gives an explicit polynomial combination of the complete incidence residuals. Thus

    E_r*R[u] subset D_r*R[u]+(T*u-b).                (4)

Substitute (3) into the certificate in (b). It gives

    c*kappa^q=A(u)+z(u),
    A(u) in D_r*R[u], z(u) in I.                     (5)

Every product of e generators of D_r contains one d_i to exponent at least e_i. Their specified power witnesses therefore give A(u)^e in H*R[u], with explicit coefficients obtained by multinomial expansion and assignment to the first qualifying d_i. Finally

    (c*kappa^q)^e
      =z(u)*sum_(j=0)^(e-1)(c*kappa^q)^(e-1-j)*A(u)^j
        +A(u)^e                                    (6)

is a literal I-combination. Divide only by the unit c^e. QED.

The resulting identity commutes with every base change of R: all operations are polynomial identities using specified units. The theorem does not say that computing an annihilator or a Fitting ideal alone produces (a) or (b).

## 3. Intrinsic Fitting formulation

For the FINITELY PRESENTED marked module M=coker(T) and its distinguished source class beta=[b],

    Fitt_(p-r)(M)=D_r,
    Fitt_(p-r)(M/R*beta)=E_r.                         (7)

These are the defining determinant ideals of the two presentations. Fitting ideals are presentation-independent; see the Stacks Project, tags 07Z6 and 07ZA. The proof of Theorem 8 uses the literal presentations in (1) and (3), so its certificate does not depend on a field-valued interpretation of (7).

Thus an explicitly nilpotent Fitting ideal of M, together with a kappa-power certificate in the corresponding Fitting ideal after killing the source class, proves exact source nonmembership on the kappa-open incidence scheme. This is a source-sensitive Fitting criterion; it is not a property of the ambient free row cokernel from 001.

## 4. Regression with no individually invertible source minor

Over R=Q[p,epsilon,kappa], with H=(epsilon^2), take

    T = [ p  1-p ], b = [ 0     ].
        [ 0  eps ]     [ kappa ]

The sole 2-minor of T is D=p*epsilon and D^2 lies in H. The two minors involving b are p*kappa and (1-p)*kappa. Their SUM is kappa, although neither p nor 1-p is a unit in R/H. Therefore Theorem 8 gives kappa^2 in the incidence ideal without localizing at p or 1-p.

For a fully displayed certificate, set

    w1=-p*u-(1-p)*v, w2=kappa-epsilon*v,
    A=D*(v-u).

A direct calculation gives

    kappa-A=w2-epsilon*w1,
    kappa^2=(kappa+A)*(w2-epsilon*w1)
              +p^2*epsilon^2*(v-u)^2.               (8)

Every residual and the complete nilpotent mark is present. This example does not use a generic-rank stratum or replace H by (epsilon).

## 5. Map to H10 and H9; producer remains open

For H10, use the complete raw marked U1 matrix as T and its actual source b. A producer of (a)-(b), with the prescribed coefficient units only, for every actual admissible record implies H10_ALL_STRATA via (2). Rank-drop and nonreduced records are not discarded, but the required identities must actually be proved on them. No such universal producer is claimed here.

For H9, the nonlinear version of 003 and the exact canonical/direct ideal transport in 001 remain the applicable consumer; a linear presentation must retain the nonlinear marks in H rather than remove them to manufacture (a).

## Predictions frozen before the additional checker

P11. The displayed matrix has minors D=p*epsilon, p*kappa and (1-p)*kappa, and the full identity (8) holds symbolically before quotienting.
P12. In arbitrary symbolic 3-row data, multilinearity (3) expresses a source-column determinant as a polynomial combination of original T-minors and ALL three residuals, with no choice of an invertible pivot.
P13. The nilpotent power assignment and difference-of-powers identity in Theorem 8 hold on exact polynomial examples with two generators and unequal power exponents. The smaller incorrect exponent remains nonzero as a control.
