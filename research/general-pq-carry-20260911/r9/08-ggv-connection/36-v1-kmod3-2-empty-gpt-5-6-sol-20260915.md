# R9-08 theorem: the v=1 next band is empty for k == 2 mod 3

Status: AUTHOR PROOF. This is an infinite arithmetic subfamily of the remaining v=1 next band. It uses the exact cubic/value system of checkpoint 34 at the unramified quadratic 3-adic place; no finite resultant is used.

Assume

    theta^2=k,
    s=2k-2,
    k=2 (mod 3),

and use the 3-adic valuation normalized by v(3)=1. Then theta is a unit in the unramified quadratic extension and its residue satisfies

    theta_bar^2=2=-1 in F_9.

In particular theta_bar is not in F_3.

Put

    p=theta A/B,
    delta=the Laguerre/contact parameter.

The exact v=1 equations from checkpoint 34 are

    Q(p,delta,theta)=0,                                    (1)

and

    12(4theta^2-3) delta^3(delta-p) B^3
      =theta^2[-6delta theta^2+2delta-2p-2theta^2+theta]^2. (2)

All structural factors delta, A, B and gamma are nonzero over C, but their 3-adic valuations are not assumed zero.

## 1. The value equation forces one residual linear relation

Because k=2 mod 3, both theta and `4theta^2-3` are 3-adic units. The left side of (2) has the explicit factor 12 and hence positive valuation. Therefore the square bracket on the right must have positive valuation. Reduction modulo the maximal ideal gives

    -delta+p+k+theta=0,

or

    p = delta-k-theta.                                    (3)

## 2. The root cubic then forces delta to be nonunit

Reduce the exact cubic Q modulo 3, using theta^2=k=2. Substituting (3) gives

    delta(theta-1)=0                                      (4)

in the residue field.

Since theta_bar is not 1, `theta-1` is a unit. Hence

    v(delta)>0.                                           (5)

## 3. The Laguerre ratio at delta=0 contradicts (3)

Scale the Laguerre polynomials by s!:

    B_0(X)=s! L_s^(theta-s)(X),
    A_0(X)=s! L_s^(theta-s-1)(X).                         (6)

Their coefficients are integral at the unramified 3-adic place. Indeed every falling-factor numerator in the coefficient formula is a product of terms `theta-j`, or `theta-1-j`; because theta_bar is not in F_3, every such factor is a unit. Multiplication by s! clears the factorial denominators.

The constant coefficients are

    B_0(0)=prod_(j=0)^(s-1)(theta-j),
    A_0(0)=prod_(j=0)^(s-1)(theta-1-j),                   (7)

and both are units. Since v(delta)>0, all positive powers of delta vanish after reduction, so

    A/B = A_0(delta)/B_0(delta)
          =A_0(0)/B_0(0)  (mod maximal ideal).           (8)

The product telescopes:

    A_0(0)/B_0(0)=(theta-s)/theta.                        (9)

Therefore

    p=theta A/B = theta-s.                                (10)

Now `s=2k-2=2 mod 3`, so (10) gives

    p=theta+1.                                            (11)

But (3) with delta=0 and k=2 gives

    p=1-theta.                                            (12)

Equations (11)-(12) imply `2theta=0` in characteristic three, hence theta=0, contradicting theta_bar^2=2.

## Theorem

No full corrected `m=c=0`, one-contact, `s=2k-2`, `v=1` solution exists for any integer

    k ==2 mod 3,

for either complex leading root theta=+-sqrt(k), any root locations, or either defect placement (new V-root or repetition at an S-root).

The proof uses only the necessary accessory-free root/value system. The stronger residual-quotient condition of checkpoint 35 is not needed here.

## Remaining v=1 arithmetic

It remains to treat

    k==0 mod 3,
    k==1 mod 3.

For k==1 mod 3 the two 3-adic square-root branches reduce to theta=+1 and theta=-1 and behave differently; they must not be conflated. For k==0, theta has positive 3-adic valuation and checkpoint 34's theta=0 initial cubic applies.

## Persistence decision

**FOLLOW THROUGH.** Treat k==0 next using theta as a positive-valuation uniformizer; `s=1 mod 3` is a unit, which makes the differentiated Laguerre recurrence favorable. Then handle the two k==1 residue branches separately, using Galois conjugation only when k is nonsquare and a separate argument for rational square k.
