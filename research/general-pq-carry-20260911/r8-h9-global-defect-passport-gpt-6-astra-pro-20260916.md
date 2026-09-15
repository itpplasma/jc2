# R8-5: one global binomial defect survives every R7 continuation

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
This checkpoint removes another same-pair ambiguity in the general-corner H9
lane. It does not by itself prove universal H9 collapse.

## Packet

TERMINAL CLAIM: exclude every globally marked completion of the finite sourced
contacts left by R7.

ESTABLISHED: R7 transports the SAME complete Laurent pair through strict
common-power faces by injective monomial/recentring adapters; the terminal
contact has highest monomials inherited from the incoming common vertex.
`r8-h9-selected-defect-transport-gpt-6-astra-pro-20260916.md` proves the exact
rank-two terminal datum for the scalar-adjusted defect, but allowed its scalar
to look contact-local.

FIRST GAP AFTER THIS NOTE: use the two endpoint/image marks of the one global
defect below to exclude its terminal rank-two datum. No rational whole-contact
factorization is available or assumed.

FALSIFIER: a strict common-power adapter changing the scalar passport; a
terminal highest monomial not inherited from the incoming common vertex; a
translated lower face whose direct expansion disagrees with section 3.

CHECK: `check_r8_h9_global_defect_passport_gpt_6_astra_pro.py`, exact symbolic
identities and hostile descent control; no Groebner basis.

## 1. Scalar passport of a common-power state

At any R7 commuting state write the incoming common vertex, with all scalar
normalisations retained, as

    F = c_F A(u)^m t^(mW) + lower,
    G = c_G A(u)^n t^(nW) + lower,                         (1)

where c_F c_G != 0 and gcd(m,n)=1. Define

    Lambda = c_G^m / c_F^n.                               (2)

This number is independent of the arbitrary scaling chosen for A.

**Theorem G1 (passport invariance).** Lambda is unchanged by every strict
common-power continuation step of R7. At the first sourced contact, if the
unique highest angular monomials are

    H = h z^(mE) T^(mW') + lower-z terms,
    K = k z^(nE) T^(nW') + lower-z terms,                 (3)

then

    k^m / h^n = Lambda.                                   (4)

Hence the terminal scalar-adjusted defect is the pullback of the SINGLE defect
already defined at the incoming global H6 state,

    Delta_Lambda = G^m - Lambda F^n.                      (5)

**Proof.** A strict commuting face has weighted degrees mD,nD and zero
Jacobian. The usual weighted-Euler/UFD argument writes it

    H0 = d_F Q^m,    K0 = d_G Q^n.                        (6)

Choose the scale of Q so its monomial at the incoming common vertex has
coefficient a. The coefficients of that shared vertex are therefore d_F a^m
and d_G a^n. They are also the coefficients inherited from (1), say
c_F b^m and c_G b^n for the coefficient b of the current A. Consequently

    d_G^m/d_F^n = c_G^m/c_F^n = Lambda.                   (7)

Under the exact adapter

    u=alpha+v tau^(-a0),   t=tau^b0,

(6) becomes d_F q(v)^m tau^(mD), d_G q(v)^n tau^(nD).
Recentring at ANY root beta of q merely replaces q by its expansion in
v-beta. The coefficient r of the newly selected highest monomial therefore
multiplies the two component coefficients by r^m and r^n, so the quotient
(7) is unchanged. Induction proves invariance through every strict step.

At a source contact the face is no longer a common power, but its highest
angular monomials are exactly the inherited incoming common-vertex monomials;
no lower row has that exponent pair. Thus h=d_F r^m and k=d_G r^n for the same
r, and (4) follows. Substitution commutes with forming (5), proving the last
claim. QED.

This theorem does NOT say the entire terminal pair factors through its contact
face. Mixed radial corrections and all lower rows remain present.

## 2. Terminal datum belongs to this same global polynomial

Combine G1 with T1--T2 of the selected-defect checkpoint. Put

    Z=(p+1)E-W',   g0=gcd(E,W').                           (8)

For the COMPLETE global defect (5), pulled through the actual R7 chain, the
terminal contact has

    nu(Delta_Lambda)=(mnD, Z/g0),                          (9)

and its first contact face has the unique largest-z monomial

    (C k^(m-1)/(h Z))
      z^((mn-m-n)E+1) T^((mn-m-n)W'+p+1).                (10)

The coefficient is nonzero. In particular the exact escape order Z/g0>1 is a
property of one global polynomial, not a choice of a new binomial combination
at the final chart.

## 3. Exact opposite translated face of the same defect

Use the reviewed R7 bridge translation and write r=m,n:

    F_r(u,t)=P_r(1+u t^rho,t^(-h)).                       (11)

The original standard-pair highest-y coefficients are

    [y^(rV)] P_r = tau_r x^(rU),   tau_r != 0.            (12)

Thus the COMPLETE contribution of that source face after (11) is

    tau_r (1+u t^rho)^(rU) t^(-h rV).                    (13)

Let

    beta = tau_n^m - Lambda tau_m^n.                      (14)

**Theorem G2 (lower-face dichotomy).** The y^(mnV) face of the global source
polynomial Delta_Lambda is exactly

    beta x^(mnU) y^(mnV),                                (15)

and after the bridge translation it is exactly

    beta (1+u t^rho)^(mnU) t^(-h mnV).                   (16)

Therefore precisely one of the following occurs:

1. beta != 0. The defect has y-degree mnV; its translated lowest t row is
   the nonzero constant beta at exponent -h mnV, and every coefficient in
   (16) is fixed by the same binomial face.
2. beta = 0. The entire y^(mnV) source face cancels and

       deg_y Delta_Lambda <= mnV-1.                       (17)

No coefficient-genericity assumption is used.

**Proof.** Only the highest-y term of each factor can contribute to y^(mnV)
in G^m or F^n. Equation (12) gives respectively tau_n^m x^(mnU) and
Lambda tau_m^n x^(mnU), proving (15). Substitution gives (16). If beta is
zero the entire face is absent; if nonzero, k=0 in its binomial expansion is
the unique t^(-h mnV) term and has coefficient beta. QED.

The exact inverse-translation formula from the bridge remains in force on all
other rows, so (16) is not a replacement for the other H6 marks.

## 4. Fixed Jacobian identities for the global defect

For later consumers the SAME Delta_Lambda obeys, identically before or after
any source substitution,

    J(F,Delta_Lambda)=m G^(m-1) J(F,G),                   (18)
    J(G,Delta_Lambda)=Lambda n F^(n-1) J(F,G).            (19)

These follow by the product rule. They show that the defect carries the full
nonzero source and cannot be replaced by an arbitrary polynomial having the
same Newton polygon.

## 5. Exact descent mark and hostile control

For the unshifted H6 chart x=u t^rho, y=t^(-h), a descended source monomial
x^a y^b gives

    u^a t^(rho a-hb),  a,b>=0.                            (20)

Thus a u^0 t^j coefficient with j>0 is forbidden, and more generally a row
j has precisely the congruence/nonnegative-inverse-exponent marks recorded in
H6. These marks apply to Delta_Lambda because it is a polynomial in the SAME
original P,Q.

The R7 hostile same-pair control

    Z0=1+u t^3,
    F=Z0^4/t^2+Z0,
    G=Z0^6/t^3+(3/2)Z0^3/t+(3/8)t

has J(F,G)=(3/8)t^3 and satisfies both endpoint root projections, but
G(0,t) contains (3/8)t. It therefore fails (20), exactly where the global
marked theorem must reject it. G1--G2 do not misclassify this Laurent control
as descended.

## 6. What is and is not closed

The contact-local scalar ambiguity is closed: every terminal contact selected
by the R7 continuation belongs to one fixed global polynomial
Delta_Lambda, and its opposite translated face is exactly (16), with the
complete beta=0 stratum retained.

The remaining terminal problem is now a two-case SAME-POLYNOMIAL problem:
combine (9)--(10), (16)--(17), the inverse translated marks, and (18)--(19).
A proof must exclude both beta strata. Endpoint-window constancy alone does
not do this, and the false inequality Z>=V-U is not used.
