# Exact finite global consumer: one defect, canonical source, all source marks

Status: AUTHOR PROOF, unreviewed, for the equivalence below; universal
positive-contact emptiness remains OPEN. All hypotheses on the actual adapter
and source marks are explicit.

## 1. Scalar passport at the consumed scope

At a strict common-power state write the actual face coefficients as
`c_F A^m`, `c_G A^n`. At a nonzero shared vertex with coefficient `a` in A,

    (c_G a^n)^m/(c_F a^m)^n=c_G^m/c_F^n=:Lambda.       (1)

If the next strict common-power face is `d_F Q^m,d_G Q^n` and shares that
actual vertex, equality of the inherited pair coefficients gives
`d_G^m/d_F^n=Lambda`. Recentring at a root or sliding to another nonzero
coefficient of the same Q multiplies the two selected pair coefficients by
`r^m,r^n` for the same r, so the quotient is unchanged. The terminal contact
inherits the incoming common vertex and therefore the same Lambda.

Substitution is a ring homomorphism, hence the terminal binomial is the
pullback of ONE global polynomial

    Delta=Q_source^m-Lambda P_source^n.                 (2)

This algebra proves passport transport along an actual chain with the stated
shared vertices. It does not prove existence of that chain; the independently
reviewed R10-08 result supplies the radial boundary routing at its exact H6
input scope, not positive-contact exclusion.

## 2. Exact complete marked image

Fix the actual finite radial composite

    Phi: x=A(t)+z*t^R, y=t^(-H),
    A in K[t], R>H>=1, R-H=S.                           (3)

The original source record carries finite supports `S_P,S_Q` and every
starting-face, endpoint, normalization, coefficient-zero, inverse-polynomial
and deck equation. For a source polynomial `sum c_ij x^i y^j`,

    [z^a t^ell] Phi(P)
      =sum_(i,j) binom(i,a)
         [t^(ell-Ra+Hj)] A(t)^(i-a) c_ij.               (4)

Conversely substitute

    z=(x-A(t))*t^(-R).                                  (5)

A finite Laurent expression belongs to the marked source image iff this
inverse contains only `x^i t^(-Hj)` with the permitted integral `(i,j)` and
its recovered coefficients satisfy every original mark. This is necessary
and sufficient. It retains negative rows and coefficient-zero strata and is
strictly stronger than deck invariance.

In particular, for source rectangles with y-bounds mV,nV,

    ord_t F >= -H*mV,       ord_t G >= -H*nV.           (6)

## 3. Proved finite stopping bounds

Let the terminal contact tops have radial degrees `mD,nD`; put
`M=mnD`, `S=(m+n)D`. If the actual upper radial degrees are those contact
degrees and the source rectangles are as above, define

    N_F=mD+H*mV,
    N_G=nD+H*nV,
    N_Delta=M+H*mnV,
    N_source=S+H*(m+n)V.                                (7)

Since `mn>m+n`, the defect bound dominates the source bound. By (6) the pair
has no component row after `N_F,N_G`. Consequently its binomial has no row
after `N_Delta`, and its Jacobian has no possible normalized source row after
`N_source`. These are support bounds, not stabilization guesses.

## 4. Exact defect-only equivalence

**Theorem 13.1.** Fix the complete terminal contact record, radial map (3),
Lambda and ALL original marks. A candidate original polynomial defect delta
comes from a complete marked Keller pair with this contact and this same
Lambda iff the following finite conditions hold:

1. `Phi(delta)` has terminal top row `t^M B(z)` and no higher radial row.
2. Apply the canonical reconstruction of `012-canonical-source-of-global-defect.md`
   through row `N_Delta`; every canonical source coefficient in that window
   is zero.
3. Reconstructed F rows vanish beyond `N_F` through `N_Delta`, and G rows
   vanish beyond `N_G` through `N_Delta`.
4. The resulting finite F,G pass the complete inverse-image test (4)--(5),
   including every original H6/U1 mark.

For a given delta and contact there is at most one resulting pair.

Proof, necessity. Any marked Keller pair has the exact monomial chart source,
so by the canonical-source theorem it equals the canonical pair of its exact
global defect. The support bounds force conditions 2--3 and its actual inverse
record gives 4. The contact gives 1.

Proof, sufficiency. Construct finite F,G from the canonical rows retained by
2--3. The recursive identities give

    G^m-Lambda F^n=Phi(delta),
    J(F,G)=-H*kappa*t^(S-1)                             (8)

through every row up to `N_Delta`. The support bounds show that no further
defect or source row can exist, so (8) is a complete Laurent identity. The
inverse-image condition reconstructs actual source polynomials P,Q carrying
every retained mark. The determinant of (3) is
`-H*t^(R-H-1)=-H*t^(S-1)`, hence the chain rule and injectivity give
`J(P,Q)=kappa` and `Q^m-Lambda P^n=delta`. QED.

This is a finite criterion for each actual finite marked record, uniformly
stated in its integer parameters. It is not a finite parameter table and
contains no generic-rank step.

## 5. Both opposite-face strata are retained

If the recorded highest-y source coefficients are
`tau_m x^(mU)` and `tau_n x^(nU)`, the whole `y^(mnV)` face of delta is

    beta_opp*x^(mnU)*y^(mnV),
    beta_opp=tau_n^m-Lambda*tau_m^n.                    (9)

After the bridge translation it is

    beta_opp*(1+u*t^rho)^(mnU)*t^(-h*mnV).             (10)

For `beta_opp=0` the entire face cancels; for `beta_opp!=0` it remains.
Theorem 13.1 imposes the complete corresponding inverse-source equations in
both cases. Neither stratum is discarded or declared empty here.

## 6. Exact remaining H9 statement

With the R10-08 radial boundary theorem accepted at its independently reviewed
scope, universal H9 positive-contact exclusion is now exactly the assertion:

> For every actual terminal contact produced by that routing theorem with
> `kappa!=0`, no original polynomial delta satisfies conditions 1--4 of
> Theorem 13.1.

A proof of this statement gives the required UniversalCollapse consequence:
every complete marked H6/U1 solution would route to a terminal contact and
then contradict Theorem 13.1. The assembly document then consumes that
collapse at its stated reviewed/quoted front-end assumptions.

The equivalence above proves that this target is sufficient and loses no
source coefficient. It does NOT prove the universal emptiness assertion.
