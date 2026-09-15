# R9-05: independent source-lag routing on the native marked H6 corner

15 September 2026. GPT-5.6 Sol. **AUTHOR DERIVATION; registration and independent review pending.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

This note reconstructs the source-lag arithmetic demanded by R9-05 from the marked H6 chart, the monomial Jacobian and elementary Newton/infinity bookkeeping. The unregistered R8 source-lag notes at commits `ef6f439871371ab2ff5d90efbe57122ad8847855` and `37fa406661c6b7669e7da063ef8b15802fa4d287` are used only as post-derivation adversarial cross-checks.

## 1. Native data and notation

Use the unshifted marked H6 chart

    x=u*t^rho,  y=t^-h,
    rho>h>=1,  gcd(rho,h)=1,

with

    J_(u,t)(F,G)=-h*kappa*t^(a-1),  a=rho-h>0,
    F=R(u)^m*t^(mW)+lower,
    G=R(u)^n*t^(nW)+lower,                              (1)

and normalized nonzero top scalars. Write

    R(u)=u^r0 product_i (u^h-lambda_i)^e_i,
    L=sum_i e_i,
    W=rho*r0-h*s0,
    K=mn-m-n.                                             (2)

Here `1<m<n` are coprime, hence `K>=1`. Select a nonzero root orbit `lambda=beta^h` of multiplicity `mu` among the `e_i`.

All source-support and face marks are retained. The derivation below concerns exponent positions only; it does not assert nonvanishing of an arbitrary coefficient unless explicitly forced by the monomial source.

## 2. First sourced row of the scalar-adjusted binomial defect

Choose the nonzero scalar `Lambda` so the top terms cancel in

    Dcal=G^m-Lambda*F^n.                                  (3)

The exact bracket identity is

    J(F,Dcal)=m*G^(m-1)*J(F,G).                           (4)

The right side has a nonzero top `t` term of degree

    (m-1)nW+a-1.                                         (5)

Suppose all higher rows of `Dcal` have been removed by their exact homogeneous completion modes, as in the source-primitive/equality-operator construction. If `L_*` is the first row at which the nonzero source can enter, bracketing that row with the top `R^m t^(mW)` of `F` has degree `mW+L_*-1`. Equating with (5) gives

    L_*=(mn-m-n)W+a=K W+a.                               (6)

The coefficient on the right of (4) is nonzero because the top of `G` and `kappa` are nonzero. Thus (6) is the first *sourced* spectral row after the higher homogeneous modes are removed; it is not merely a dimensional guess.

## 3. Local source order at a selected finite root

Put

    u=beta+delta^qN,
    t=delta^(-pN) z,                                     (7)

with coprime positive integers `pN,qN`, and assume the common-power Newton deficit

    D=pN*W-qN*mu>0.                                      (8)

The coordinate determinant is

    det d(u,t)/d(delta,z)=qN*delta^(qN-pN-1).

Hence the explicit monomial source in (1) becomes

    -h*kappa*qN * delta^(qN-pN*a-1) z^(a-1).             (9)

After normalizing the size-`m` and size-`n` components by `delta^(mD)` and `delta^(nD)`, respectively, the external source term occurs at normalized order

    E-1,
    E=(m+n)D+qN-pN*a.                                    (10)

The derivative in the bracket lowers the coefficient order by one. Let `k_*` be the local `(u-beta)` order of the first sourced coefficient of the size-`mn` defect in row `L_*`. Its normalized delta order is therefore determined by

    mnD+qN*k_*-pN*L_*=E.                                 (11)

Substitute (6), (8), (10):

    qN*k_*
      =(m+n-mn)D+qN-pN*a+pN(KW+a)
      =qN-KD+pN*K W
      =qN+K(pN W-D)
      =qN(1+K mu).

Thus

    k_*=K*mu+1.                                           (12)

No generic root or squarefree hypothesis occurs. Equation (12) is local at the selected nonzero root orbit and retains its actual multiplicity.

## 4. Deck completion of the sourced row

A plane monomial `x^i y^j` maps to spectral degree

    L=rho*i-h*j.                                         (13)

Therefore a coefficient in fixed row `L` can contain exactly exponents `i` with

    rho*i-L in h*Z_(>=0).                                (14)

For `L=L_*`, the exponent

    i0=K*r0+1                                            (15)

is always allowed because

    rho*i0-L_*=h(K*s0+1).                                (16)

Subtracting `h` from `i` subtracts `rho` from the reconstructed plane `y` exponent. Hence the exact minimum allowed `u` exponent in the row is

    d0=floor((K*s0+1)/rho),
    i_min=K*r0+1-h*d0.                                   (17)

The inequality `r0>s0` and `rho>h` also gives `i_min>=0`.

At the selected nonzero root `beta`, local order `k` is equivalently order `k` in `u^h-lambda`, since its linear term at `beta` is nonzero. The deck-completed source basis vector therefore has the form

    u^i_min (u^h-lambda)^k_* + lower global u degrees,

and its highest global `u` degree is

    i_src=i_min+h(K*mu+1).                               (18)

This is the required deck factor; one local Taylor order costs `h` global `u` degrees when `h>1`.

## 5. Exact opposite-end source distance

Let the actual strict upper supporting line for a size-one source polygon be

    y-sigma*x <= C,
    c=rho-h*sigma>0.                                     (19)

Choose primitive positive integers `A,B` with

    A=B*c.                                                (20)

The infinity chart

    u=epsilon^(-A),  t=z*epsilon^B                       (21)

is adapted to (19). Indeed (13) and (19) give

    A*i-B*L <= B*h*C.

Thus the size-one normalization exponent is

    M1=B*h*C.                                             (22)

The direct monomial Jacobian source, after normalizing the size-`m,n` pair at infinity, occurs at epsilon order `I-1`, with

    I=(m+n)M1+B*a-A.                                     (23)

This follows directly from the coordinate determinant `-A epsilon^(B-A-1)` and `t^(a-1)`.

The finite-end sourced defect coefficient (18), normalized as a size-`mn` object at the same infinity face, has opposite distance

    R_opp=mn*M1+B*L_*-A*i_src.                           (24)

Subtract (23), insert (6),(18), and define

    G_h=M1+B*W-A*h*mu.                                   (25)

Then

    R_opp-I=K*G_h-A(i_min+h-1),                          (26)

or equivalently

    Lag:=I-R_opp
       =A(i_min+h-1)-K*G_h.                              (27)

`Lag>0` means the transported finite source coordinate is exposed before the direct opposite source; `Lag=0` means simultaneous arrival; `Lag<0` means the direct opposite source appears earlier. This is exponent bookkeeping only. A positive lag still needs all secondary homogeneous resonances controlled before it becomes an obstruction.

## 6. Native closed formula

The upper endpoint of the starting face is

    (r0+hL, s0+rho L).

Define its nonnegative slack below (19) by

    Sslack=C-[s0-sigma*r0+c*L] >=0.                      (28)

Using `W=rho*r0-h*s0`, `A=Bc` and (22), direct algebra gives

    G_h
      =A[r0+h(L-mu)]+B*h*Sslack.                        (29)

Substitute (17),(29) into (27):

    Lag
      =A*h[1-d0-K(L-mu)]-K*B*h*Sslack.                   (30)

This is the exact native source-lag identity under the displayed source-primitive/Newton setup.

## 7. Positive-lag sector is exceptionally narrow

All quantities

    d0, L-mu, K, Sslack

are nonnegative, with the first three integral and `K>=1`. If `Lag>0`, the bracket in the first term of (30) must be positive. Therefore necessarily

    d0=0,
    mu=L.                                                 (31)

Then

    Lag=h(A-K*B*Ssslack)                                  (32)

where `Ssslack` denotes `Sslack`; in particular if the starting upper endpoint lies on the strict upper support (`Sslack=0`),

    Lag=A*h>0.                                            (33)

Conversely, any `d0>0` or any unselected nonzero-root multiplicity `L-mu>0` forces `Lag<=0` before the slack term can help. Thus no universal positive-lag theorem is possible from the H6 axioms alone.

## 8. Translation and same-variable warning

The registered `x -> x+1` bridge is the preferred universal two-ended interface, but it mixes `u` coefficients by a unitriangular inverse-binomial transform. Formula (30) is a native-corner statement. When it is used after translation, the source coordinate must be pulled through the exact inverse mark transform onto the SAME raw coefficient vector of note 02. Deck invariance cannot be substituted for that lost monomial factor.

## 9. Cross-check against the unregistered R8 leads

Only after deriving (6)--(33), compare with commits `ef6f439871371ab2ff5d90efbe57122ad8847855` and `37fa406661c6b7669e7da063ef8b15802fa4d287`. Their corrected deck formula and native simplification agree exactly with (27) and (30), including the factor `h`, the floor `d0`, and the necessary conditions (31). This agreement is not used as proof provenance.

## What remains

Positive lag is only a routing condition; secondary resonances and the complete source marks must still show that the exposed coordinate cannot be supplied by a homogeneous completion column. More importantly, the universal mission necessarily includes `Lag<=0` corners. Those cannot be closed by the H5-style one-coordinate argument.

## Persistence decision

**PIVOT TO FALLBACK B for the universal core.** Reason: (30) proves that nonpositive-lag strata are unavoidable whenever the selected orbit does not carry all nonzero-root multiplicity, when `d0>0`, or when upper slack is large. The next executable step is to freeze an explicitly exhaustive stacked row window from the registered translated two-projection theorem and formulate its source-membership test in the complete coefficient-ring presentation. Positive-lag strata remain a specialized subroute, not the universal proof.
