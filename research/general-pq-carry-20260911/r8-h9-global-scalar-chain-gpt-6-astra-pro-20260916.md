# R8-5: the GGV boundary chain fixes the defect scalar and kills beta

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
This uses the actual H6/GGV recorded successor chain; it does not assign a
chain to a necessary-envelope control which lacks one.

## 1. Scalar passport on a commuting Newton face

Let one exposed face of the SAME polynomial pair have

    P_face = c_P R^m,   Q_face = c_Q R^n,                (1)

with c_P c_Q != 0. Define its passport

    Lambda_face = c_Q^m/c_P^n.                           (2)

If a monomial R-vertex has coefficient r != 0, then the corresponding
coefficients p,q of P,Q satisfy

    p=c_P r^m, q=c_Q r^n,
    q^m/p^n=Lambda_face.                                 (3)

Hence two commuting common-power faces sharing an actual nonzero vertex have
the same passport. This statement is independent of the scaling chosen for R.

## 2. Propagation from the standard top vertex to the H6 starting face

For a B-attaining standard pair, H6 retains the actual GGV successor data, not
merely the finite necessary envelope. The common top vertex is

    T=(U,V),

with component vertices mT,nT. The strict upper successor gives the pure
highest-y monomials

    [y^(mV)]P=tau_m x^(mU),
    [y^(nV)]Q=tau_n x^(nU),                              (4)

so the passport at T is

    Lambda_T=tau_n^m/tau_m^n.                            (5)

The actual Newton-boundary chain from T (or, if A0=T, the chain of length
zero) to the positive H6 starting face consists of consecutive positive
regular/common-power faces. Adjacent faces share their boundary vertex.
Their leading brackets vanish: the original Jacobian is a nonzero constant,
whereas the face-bracket weight is positive on these recorded regular faces.
GGV Proposition 2.1 / the weighted Euler-UFD argument therefore gives (1) on
every face. Applying (3) at each shared vertex propagates one passport along
the whole chain.

The H6 starting face is

    in_(rho,-h) P=a_m R^m,
    in_(rho,-h) Q=a_n R^n,                               (6)

hence

    **Lambda := a_n^m/a_m^n = tau_n^m/tau_m^n.**         (7)

This is exactly the scalar Lambda transported through the later R7
continuation by `r8-h9-global-defect-passport-gpt-6-astra-pro-20260916.md`.
No target renormalization is inserted between the two ends.

If A0=T, (7) is immediate from the same vertex and no successor theorem is
needed. If A0!=T, the statement is applied to the ACTUAL full recorded chain;
H6's warning that its arithmetic finite envelope is not itself an actual
successor chain is respected.

## 3. The beta!=0 branch is empty

For the single global defect

    Delta = Q^m - Lambda P^n,                             (8)

the previous checkpoint defined

    beta=tau_n^m-Lambda tau_m^n.                          (9)

Equation (7) gives beta=0 identically. Therefore

    [y^(mnV)] Delta = 0,
    deg_y Delta <= mnV-1.                                (10)

After the fixed bridge translation x->x+1 the entire prescribed polar face
also cancels, not just its constant row.

Thus every terminal R7 contact belongs to a single global binomial defect
whose terminal rank-two valuation is the one already proved, while its
opposite top-y source face is absent.

## 4. Strict successor inherited by the defect

Let the standard strict successor be

    j-s*i <= r(V-sU),  s>1,                              (11)

for every monomial of P_r, with equality only at rT. Products add the
left-hand functional, so every monomial of P^n and Q^m obeys

    j-s*i <= mn(V-sU),                                   (12)

and equality can occur only at mnT. The coefficient at mnT cancels by (7).
Consequently every nonzero monomial of Delta satisfies the STRICT inequality

    j-s*i < mn(V-sU).                                    (13)

Both (10) and (13) are global source-polynomial marks available to the
terminal contact consumer. They are stronger than deck invariance and survive
the translated interface via the exact inverse binomial equations B3.

## 5. Scope

This closes the beta dichotomy and the top-to-start scalar ambiguity. It does
not yet prove that the terminal rank-two contact datum contradicts (10),(13):
the R7 adapters recenter at nonzero roots, so the terminal angular monomial
must be pulled back through the whole recorded chain before applying the
original strict successor. That pullback, not an assumed slope inequality, is
the remaining step.
