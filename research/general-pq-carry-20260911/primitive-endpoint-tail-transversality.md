# Tail transversality to the square-convolution endpoint

11 September 2026. AUTHOR PROOF; independent review pending. This is a linearized theorem at a primitive 2:3 proper-power endpoint with nonzero first genuine Magnus coefficient. It proves that the zero-tail equations kill exactly the normal digit directions to the gcd-root square locus.

## 1. Endpoint and normalized positive Magnus part

Let

    p=2d,
    q=3d,
    n=beta*p=2 beta d,

and suppose at a proper-power endpoint

    A_0=G^2,
    B_0=G^3,                                             (1)

with G primitive (not a proper power), monic of degree

    g=beta*d=n/2.                                       (2)

By `primitive-endpoint-magnus-gap.md`, after polynomial target shears the positive Magnus part through the first genuine mode is

    A^(3/2)+lambda A^(1/2),                              (3)

where

    lambda=a_d.                                          (4)

Assume

    **lambda!=0.**                                       (5)

All columns with exponent below 1/2 start at higher x-order and do not enter the endpoint fiber linearization considered here.

## 2. Linearized negative tail

Vary A at the endpoint by a polynomial delta A while keeping the approximate p-th root D fixed. The top column varies as

    delta(A^(3/2))=(3/2)G delta A,                       (6)

which is polynomial in t and has no negative Laurent tail.

The first genuine lower positive column varies as

    delta(lambda A^(1/2))
      =(lambda/2) delta A/G.                             (7)

Therefore the linearized negative tail in the endpoint fiber is exactly

    **delta S_-=(lambda/2)(delta A/G)_-.**               (8)

No lower Magnus column contributes at this endpoint x-order.

## 3. The first high tails detect every nonzero proper remainder

Divide

    delta A=G Q+R,
    deg R<g.                                              (9)

Then

    (delta A/G)_-= (R/G)_-.                              (10)

If R is nonzero, the Laurent expansion of the proper rational function R/G has a nonzero coefficient among its first g negative powers. Indeed, if

    R/G=O(t^(-g-1)),

then multiplying by the monic degree-g polynomial G would give the polynomial R=O(t^-1), forcing R=0.

The zero-root tail system contains the first

    n-2=2g-2                                             (11)

negative coefficients, and g<=2g-2 for g>=2. Hence all linearized pre-scalar tails vanish if and only if

    R=0.                                                  (12)

Using lambda!=0,

    **delta(high tails)=0  iff  G divides delta A.**      (13)

## 4. Kernel equals the square-locus tangent space

Because characteristic zero,

    G divides delta A

is equivalent to writing

    delta A=2G delta G.                                  (14)

Holding D fixed, digit variations satisfy

    deg delta A < n-beta=2g-beta.                        (15)

Therefore (14) implies

    deg delta G<g-beta.                                  (16)

But this is exactly the tangent space to the gcd-root digit representation

    G=D^d+sum_(j=0)^(d-2) g_jD^j,
    deg g_j<beta.                                        (17)

Thus

    **ker(d tail/d digits at the endpoint)
       = tangent space to the square-convolution digit variety.** (18)

Its dimension is

    beta(d-1).                                            (19)

The full digit space for p=2d has dimension

    beta(2d-1).                                           (20)

Hence the endpoint digit-tail Jacobian has exact rank

    **beta*d=g.**                                        (21)

So every normal direction to the square-convolution endpoint is detected linearly by the zero high tails.

## 5. Genuine examples

### (alpha,beta,p,q)=(4,5,8,12)

Here d=4,g=20. The digit space has dimension

    5*(8-1)=35.

The square-convolution tangent space has dimension

    5*(4-1)=15,

and the endpoint digit-tail Jacobian has exact rank

    **20.**                                               (22)

### (alpha,beta,p,q)=(5,7,6,9)

Here d=3,g=21. The digit space has dimension 35, the square tangent has dimension 14, and the endpoint rank is

    **21.**                                               (23)

## 6. Geometric interpretation

On the primitive endpoint with lambda!=0, the proper-power digit locus is not an arbitrary singular part of the zero-tail system. The zero-tail equations are TRANSVERSE to it in every normal digit direction; the only first-order freedoms are actual deformations of the common gcd root G.

Consequently any residual branch approaching such an endpoint can leave the square-convolution locus only at second or higher x-order in the normal defect variables. The two-ended digit defects of `two-ended-digit-defects.md` therefore acquire positive vanishing order for structural, not merely degree-counting, reasons.

This supplies the missing linear producer at the endpoint. A full contradiction still requires controlling the higher-order normal forcing or showing that the endpoint transversality propagates globally.

## 7. The lambda=0 branch

If lambda=a_d=0, equation (8) vanishes and the linear normal detection disappears. The primitive Magnus-gap argument then extends farther because no genuine mode has appeared at k=2d. That branch requires a higher-order analysis and is not claimed here.
