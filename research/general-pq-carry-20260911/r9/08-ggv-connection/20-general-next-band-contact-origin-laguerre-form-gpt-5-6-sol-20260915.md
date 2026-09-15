# R9-08: general contact/origin compatibility for the next one-contact band

Status: AUTHOR DERIVATION / compatibility checkpoint. This note derives the formulas needed for the remaining `v=1,2` families directly from the next-band divisor equation and the reviewed contact/origin coefficients. It makes no exclusion claim and does not promote the unregistered R8 catalogue.

Assume the corrected full scalar hypotheses

`m=q(0)=0`, `c=[y^2]A=0`, `b!=0`,

with one simple nonzero contact scaled to

`H=y-1`,

and the next pole band

`s=deg S=2k-2`, `k=ord_0(q)>=2`.

Write

`q=y^k H S V`, `v=deg V`,                                      (1)

where S is the monic squarefree simple-A factor and V is monic. No condition `gcd(S,V)=1` is imposed: repeated q-multiplicity at an S-root is retained. The reviewed full-residual degree bound gives `0<=v<=3` in this band, and infinity gives

`d=3k-1+v`, `theta^2=k+(v-1)/3`.                              (2)

The reduced rational function has

`P=H^2 S`,
`N=y^s(gamma+theta y)`.                                        (3)

Residue one at every S-root is equivalent to the polynomial divisor equation

`H^2 S'+[(theta-s)H+delta]S=N`.                               (4)

## 1. Laguerre parametrization, rederived algebraically

Put

`A(delta)=L_s^(theta-s-1)(delta)`,
`B(delta)=L_s^(theta-s)(delta)`,                               (5)

where the generalized Laguerre polynomials are defined by their finite coefficient formula

`L_n^a(x)=sum_(j=0)^n (-1)^j binom(n+a,n-j) x^j/j!`.          (6)

Coefficient comparison in (4) below degree s gives

`S(y)=A(delta)^(-1) sum_(n=0)^s L_n^(theta-s-1)(delta)y^n`,   (7)

with `A(delta)!=0`, and the top row gives

`gamma+theta=delta B/A`.                                      (8)

In particular

`S(0)=1/A`, `S(1)=B/A`.                                      (9)

The finite contiguous/derivative identity gives

`delta B'=theta A-(theta-s)B`.                                (10)

All statements are identities over `Q(theta,delta)`; no real-root theorem is used.

## 2. General contact equation with arbitrary V

Set

`V0=V(0)`, `V1=V(1)`, `g=V'(1)/V1`.                          (11)

For an actual profile, `V0 V1 !=0`; p-adically these quantities need not be units, so all reductions below will retain their valuations.

The exact contact principal-part equation is

`2delta(3k-2+theta/(gamma+theta)+g)=theta-2k`.                (12)

Substitute (8), multiply by B, and use (10). One obtains the equivalent derivative form

`2delta B'`
` +[2delta(3k-2+g)+theta-2k+4]B=0`.                          (13)

Without dividing by V1, the preferred cleared form is

`2delta V1 B'`
` +[2delta(3k-2)V1+2delta V'(1)+(theta-2k+4)V1]B=0`.          (14)

For `V=1`, (13) is exactly the contact equation used in checkpoint 18. For the saturated cubic V of checkpoint 19, substitution of its exact `g` reduces to that checkpoint's `4delta B'+H3B=0` after multiplication by the nonzero scalar supplied by the cubic normalization.

## 3. General source/contact square and origin equation

At the contact,

`q'(1)=S(1)V1=(B/A)V1`.                                      (15)

The exact contact square relation therefore gives

`b=-(3delta/2) (B^2/A^2) V1^2`.                              (16)

At the origin,

`eta=[y^k]q=-S(0)V0=-V0/A`.                                  (17)

The reviewed first nonzero origin coefficient is

`[y^s]T=-k eta^2/[2b(4k-3)]`.                               (18)

But from (3),(7),

`[y^s]T=gamma/S(0)=gamma A=delta B-theta A`.                (19)

Substituting (16)-(19), with no removal of a zero coefficient other than the displayed structural units, gives the exact origin equation

`3delta(4k-3) B^2 V1^2 (delta B-theta A)=k V0^2`.            (20)

This is the general next-band counterpart of the `O0` and `O3` equations.

## 4. Value equation after imposing the contact equation

From (12), or equivalently from (13), one gets at a contact root

`2(delta B-theta A)`
` = B[2delta(3k-1+g)+2k-theta]`.                            (21)

Define

`Q_V=2delta(3k-1+g)+2k-theta`.                              (22)

Then every full next-band solution satisfies

`3(4k-3) delta B^3 V1^2 Q_V = 2k V0^2`.                    (23)

The cleared version, avoiding `g`, is

`3(4k-3) delta B^3 V1`
` *[2delta(3k-1)V1+2delta V'(1)+(2k-theta)V1]`
` =2k V0^2`.                                               (24)

Checks of specialization:

- `v=0`, `V=1`: (23) is exactly the value equation closed in checkpoint 18.
- saturated `v=3`: substituting `V=K/[theta(2theta-1)]` and the exact contact/cubic relations reduces (23) to the value equation used in checkpoint 19.

Thus (13),(20) or equivalently (13),(23) are the correct accessory-factor equations for `v=1,2`; neither extreme-family proof may be copied without retaining `V0,V1,V'(1)`.

## 5. Remaining cubic-defect information

The residual defect polynomial is

`K(y)=theta(2theta-1)y^3`
` +(2delta theta+2gamma theta-3gamma-4k theta-2theta^2+2theta)y^2`
` +(2delta gamma-4gamma k-2gamma theta+6gamma+4k theta-theta)y`
` +gamma(4k-3)`.                                           (25)

The full residual forces the multiplicity defect

`D_J=J^2/(rad(J)S)`, `J=SV`,

to divide K. For the remaining degrees this retains all placements:

- `v=1`: either the V-root is new and `D_J=V`, or it repeats an S-root and `D_J=V^2`; both divide K.
- `v=2`: squarefree regular case `D_J=V`; or degree-three defect cases, including a double new V-root or one V-root repeating an S-root plus one new root. No generic coprimality is assumed.

## 6. Prediction before the v=2 ramified-place analysis

The v=2 field is

`theta^2=k+1/3=(3k+1)/3`,                                  (26)

so the unique place above 3 again has `v(theta)=-1`. Put

`pi=theta^-1`, `delta=theta z`, `gamma=theta x`.            (27)

Direct scaling of (25) predicts the cubic initial form

`theta^(-2) K(y) = 2 y (y+x)(y+z-1)  (mod pi)`.            (28)

This must be proved before using it. The v=2 divisor catalogue must then be reduced against (28) with every stratum retained. In particular a reduction with `V1=0 mod pi` is NOT discarded merely because the complex number V(1) is nonzero: positive 3-adic valuation of V1 is a genuine branch and changes (13),(23).

For a branch with `V0,V1` 3-adic units and `z!=1`, (8) predicts `x+1=z` modulo pi, so (28) degenerates to a square factor. Whether that forces `z`, and whether the derivative-ratio mechanism of checkpoints 18-19 survives the V contribution, are the next falsifiable questions.

## Adversarial controls

- No use of `g=V'/V` after reduction is legal unless the valuation of V1 is retained; (14),(24) are the safe forms.
- Repetition of a V-root at an S-root is retained.
- The cubic defect is necessary full-residual data, not by itself a classification of K's roots.
- No modular or p-adic initial form proves a complex solution absent until every lifted valuation branch is covered.
- The v=1 field `theta^2=k` is arithmetically different and will be treated separately; no v=2 ramification argument is silently transferred to it.

## Persistence decision

**FOLLOW THROUGH on v=2 first.** Reason: the fixed ramified prime above 3 gives the same valuation framework that closed v=0 and v=3, while the finite defect catalogue keeps the accessory polynomial degree two. Next executable step: prove (28), enumerate every possible reduction of `D_J|K` according to whether `V0,V1` are units, and derive the corresponding reduced contact equation from (14) before any finite computation. If a branch remains valuation-compatible, refine it by the derivative-ratio recurrence; only after v=2 is exhausted pivot to the arithmetically distinct v=1 family.
