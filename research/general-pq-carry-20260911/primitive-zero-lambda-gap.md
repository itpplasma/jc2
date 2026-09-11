# Complete positive Magnus gap in the primitive lambda=0 branch

11 September 2026. AUTHOR PROOF; independent review pending. This strengthens `primitive-endpoint-magnus-gap.md` in the case where the first genuine primitive endpoint mode is absent.

## 1. Setup

Let

    p=2d,
    q=3d,

and assume a proper-power endpoint

    A_0=G^2,
    B_0=G^3,

with G primitive. Normalize the polynomial target shears

    a_(2d)=0,
    a_0=0,

and put

    lambda=a_d.

The genuine proper-power endpoint mode theorem says that before the forced Jacobian order, a first noncomposition mode can occur only at

    k=d, 2d, 3d,

corresponding respectively to endpoint defects proportional to

    G^2, G, 1.

The k=d direction is exactly the A target shear and k=3d is the constant target shear.

## 2. Assume lambda=0

Suppose

    **a_d=0.**

Then the only non-shear primitive endpoint mode, the k=2d direction proportional to G, is absent.

For 1<=k<d the endpoint mode theorem permits no noncomposition direction. Therefore the exact hatted Magnus-jet recursion forces every newly starting effective positive column to have zero coefficient.

At k=d the only permitted new direction is the already removed A shear.

For d<k<2d there is again no permitted mode, so every newly starting effective positive coefficient vanishes.

At k=2d the permitted G mode has coefficient a_d=lambda=0, so no genuine mode has appeared.

For 2d<k<3d there is no further permitted primitive mode. The same induction therefore continues: every newly starting effective positive coefficient vanishes.

At k=3d the only mode is the removed constant target shear.

Consequently

    **a_r=0 for every effective positive r<q**

except for the normalized-away polynomial A column r=p.

## 3. Normalized positive part

After the target shears, the entire positive part of the normalized Magnus series is therefore

    **S_+^{positive}=A^(3/2).**

All remaining non-top contributions come from negative Magnus powers.

For the cheapest genuine tuple p=8,q=12,d=4 this kills

    a_11,a_10,a_9,a_7,a_6,a_5,a_4,a_3,a_2,a_1.

For the p=6,q=9,d=3 genuine tuples it kills

    a_8,a_7,a_5,a_4,a_3,a_2,a_1.

## 4. Why no hidden nonlinear forcing appears

The induction is performed on the FIRST noncomposition endpoint order after all lower composition-tangent corrections have been absorbed into the common-root jet G(x,w). As long as no genuine mode has occurred, there is no earlier noncomposition datum from which an inhomogeneous endpoint-mode equation could be generated.

The only potentially genuine primitive mode before the constant shear is k=2d. Under lambda=0 it is absent, so the induction reaches k=3d without interruption.

No statement is made beyond the constant-shear order.

## 5. Consequence for the proof split

The primitive endpoint now has two sharply different cases:

1. lambda!=0: exactly one genuine lower positive mode A^(1/2) can occur before the negative columns;
2. lambda=0: no lower positive effective Magnus mode remains at all.

Thus every primitive genuine 2:3 endpoint is controlled by at most one lower positive Magnus coefficient.

The lambda=0 branch should be attacked directly through the negative-power tail and forced scalar; it no longer has a positive-column parameter that can absorb endpoint normal defects.

## 6. Scope

This is an endpoint coefficient-gap theorem. It does not say that negative Magnus coefficients vanish or that the full Laurent branch is impossible. It uses the endpoint-mode and exact hatted Magnus-jet theorems at their stated author-proof scope.
