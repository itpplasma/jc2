# REFUTED: leading degree is not the first Laurent-tail order

11 September 2026. This file records and retires a false proposed strengthening
of `distinct-orders.md`. It was committed before the error was found and is
preserved here with the FIRST FAILED INFERENCE. None of its campaign exclusions
may be used. Original unrestricted JC2 remains OPEN.

## 1. The false proposal

For

    A=D^p+R,

with D monic of degree beta and delta=deg R, put g=p*beta-delta. The proposed
proxy examined the j-th binomial term

    binom(r/p,j) D^(r-pj) R^j

only through its LEADING t-degree

    r*beta-j*g.                                           (1)

It then selected the first j for which (1) became negative and declared the
corresponding positive number to be the first negative tail row.

That inference is false once r-pj<0.

## 2. First failed inference

A negative power of a nonmonomial D is already an infinite Laurent series at
infinity. Therefore

    leading t-degree >= 0

DOES NOT imply that the term has no negative t-powers. It merely says that the
series begins at a nonnegative degree. Its lower Laurent coefficients can enter
the tail much earlier than the first j whose leading degree is negative.

The older `distinct-orders.md` theorem avoids this mistake: it uses the first
negative D-power and a range in which its leading order itself supplies the
triangular certificate. The attempted all-remainder extrapolation silently
replaced polynomiality by nonnegative leading degree.

## 3. Exact countercontrol

Take

    p=6, beta=9, D=t^9+1, R=t^16,

and inspect the effective positive column r=5. Already its j=1 term contains

    (5/6) D^(-1) R
      =(5/6) t^7/(1+t^(-9))
      =(5/6)(t^7-t^(-2)+t^(-11)-...).                    (2)

Thus this single binomial term contributes at tail row 2.

The false proxy instead looks at leading degrees

    j=1:  5*9-(6*9-16)=7 >=0,
    j=2:  5*9-2*(6*9-16)=-31,

and incorrectly reports row 31. Equation (2) is an exact counterexample to the
claimed first-order formula.

It follows that the proposed triangular matrices for (beta,delta)=(9,16) and
(11,20), and the claimed collision classifications for beta11 and p8q12,
are NOT proved by this method.

## 4. Retracted conclusions

The following statements from the previous version are RETRACTED:

* scalar-tail exclusion of p=6,q=9,beta=9,deg R=16;
* scalar-tail exclusion of p=6,q=9,beta=11,deg R=20;
* the claim that beta11 has only collision degrees 11,22,33,44;
* the claim that p=8,q=12,beta=13 has only the six collision degrees that are
  multiples of 13;
* every deduction based on the proxy formula
  j=floor(r*beta/g)+1 as an actual first-tail row.

These families return to OPEN unless covered by another independent theorem.

## 5. What survives

The following results in this directory are unaffected:

1. the universal block rule

       k=(p-1)i+p*j-r;

2. the universal exact syzygy

       F_p=-(L/p)F_1;

3. the universal differential chain

       partial_L F_k = partial_E F_(k+1);

4. the exact placement of the fixed A^(3/2) quadratic chain for p=2d,q=3d.

Those statements are coefficient identities in the D-block expansion and do
not rely on the false leading-degree-to-tail inference.

The correct next p=6,q=9 work must retain the Laurent tails of every negative
D-power and continue the quotient/carry equations. In particular the
(beta,deg R)=(9,16),(11,20) families remain the next campaign targets at the
scope recorded before this refuted proposal.

## 6. Evidence discipline

`check_actual_orders.py` is rewritten as a REFUTATION checker. It verifies the
arithmetic proxy itself and the explicit discrepancy (2); it must not be cited
as evidence for a positive theorem. Recording this countercontrol is more
important than preserving the apparent range extension.
