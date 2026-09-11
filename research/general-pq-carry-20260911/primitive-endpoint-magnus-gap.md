# Magnus gap forced by a primitive 2:3 endpoint

11 September 2026. AUTHOR PROOF; independent review pending. This combines the genuine proper-power endpoint mode theorem with the exact hatted Magnus-jet decomposition. It applies to a normalized 2:3 residual endpoint whose common root is primitive.

## 1. Setup

Let

    p=2d,
    q=3d,

and suppose at a proper-power endpoint

    A_0=G^2,
    B_0=G^3,                                             (1)

where G is NOT a proper power. Thus the maximal perfect-power index in `proper-power-endpoint-modes.md` is

    e=1.                                                  (2)

Normalize polynomial target shears so that the A-column coefficient

    a_p=a_(2d)=0,                                        (3)

and likewise ignore the constant target shear at r=0. The top coefficient is a_q=1.

The exact hatted Magnus expansion is

    Bhat=sum_r a_r x^((q-r)Delta) Chat_r.                (4)

A new positive column r=q-k begins at x^(kDelta).

## 2. Primitive endpoint mode spacing

The genuine proper-power mode theorem says that, before the forced Jacobian order, the first noncomposition defect can occur only when

    d divides k,                                         (5)

because e=1. At k=d,2d,3d the possible defects are proportional to

    G^2, G, 1,                                            (6)

respectively.

The k=d mode corresponds to

    r=q-d=2d=p,

hence exactly to the polynomial A target shear removed in (3). The k=3d mode is the constant target shear. Thus the FIRST genuine effective lower positive mode is at

    k=2d,
    r=d,                                                  (7)

and it is proportional to G.

## 3. Vanishing before the first genuine mode

We prove inductively that every effective positive Magnus coefficient starting before k=2d vanishes.

For 1<=k<d, no noncomposition mode is allowed by (5). All earlier corrections are composition-tangent and can be absorbed into the already chosen common-root jet G(x,w). At order kDelta the only new fixed column in (4) is

    a_(q-k) (A_0^((q-k)/p))_+.

Its polynomial part is nonzero: its leading w-degree is q-k>0. Since no noncomposition polynomial mode exists at this order, its coefficient must vanish:

    a_(q-k)=0,            1<=k<d.                        (8)

At k=d the only allowed new direction is the A shear, whose coefficient has been normalized to zero by (3). Thus no genuine noncomposition mode has appeared through k=d.

The same induction applies for

    d<k<2d:                                               (9)

there is still no allowed genuine mode, because the next multiple of d is 2d. Hence

    a_(q-k)=0,            d<k<2d.                        (10)

Combining (8),(10),

    **a_r=0 for every effective positive r with d<r<3d.** (11)

The only omitted point in this interval is r=2d=p, the normalized polynomial shear.

## 4. Surviving positive Magnus part

Therefore, at a primitive 2:3 endpoint, after target shears the positive-power part of the normalized Magnus series has the form

    **A^(3/2) + a_d A^(1/2)**                             (12)

plus terms with r<d and the negative-power columns. There are NO effective positive powers with exponents strictly between 1/2 and 3/2.

For the cheapest genuine tuple p=8,q=12,d=4 this forces

    a_11=a_10=a_9=a_7=a_6=a_5=0,                         (13)

while a_8 is the removed A shear and the first genuine lower positive coefficient is a_4.

For p=6,q=9,d=3 it forces

    a_8=a_7=a_5=a_4=0,                                   (14)

with a_6 the removed A shear and first genuine lower positive coefficient a_3.

## 5. Why the induction is legitimate

The statement is about the FIRST noncomposition jet. Before k=2d, the only allowed multiple-of-d order is k=d, whose entire new direction is the normalized target shear. Hence after removing that shear there is no earlier genuine mode capable of producing nonlinear inhomogeneous forcing in the composition-defect equation. All remaining earlier corrections are tangent and are absorbed into G(x,w).

At k=2d a genuine mode may appear and the homogeneous induction stops. No vanishing is claimed for columns starting later.

## 6. Scope and next use

The theorem is conditional on the endpoint common root G being primitive. If G=J^e with e>1, allowed modes are more frequent and the corresponding gap is shorter.

This gives a sharp case split for the genuine frontier:

- primitive G: the normalized positive Magnus series starts only with A^(3/2) and possibly A^(1/2);
- nonprimitive G: the gcd-root digit defects have additional algebraic structure and the perfect-power index e>1.

The next task is to feed (12) into the canonical D-adic pre-scalar system. It is especially close to the three-power calibration sectors, but now at the genuine (72,108) degrees.
