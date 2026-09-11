# Universal refinement of the constant-tail endpoint resonance

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This sharpens the exceptional endpoint type from `primitive-zero-lambda-universal-endpoint-order-trichotomy.md` and repairs the constant-term scope in the beta7,s14 closure packet.

## 1. Universal constant-tail resonance

Keep the primitive lambda=0 hatted endpoint setup and put

    delta=d*(beta-alpha),
    a=ord_x Rhat,
    rho=ord_x Nhat.

Assume the exceptional sub-scalar resonance

    **a=4delta**

with leading remainder coefficient

    **r(w)=c in C*.**                                    (1)

The leading H,R coefficient is

    -delta G r' +(4delta-a)G' r,

which vanishes identically under (1).

We prove that every actual survivor must satisfy

    **rho>4delta/3.**                                    (2)

### Case 3rho<a

If `3rho<a=4delta`, then necessarily `2rho<a` and the leading square equation gives

    n^2=Gq.

The N,Q bracket is uniquely leading below scalar order. Section 2 of the universal trichotomy theorem proves that this is impossible by the logarithmic/UFD/primitivity argument.

### Case 3rho=a

Now

    rho=4delta/3.                                        (3)

The H,R leading coefficient is zero by (1), so the N,Q coefficient at the same x-order must vanish by itself. The same logarithmic calculation gives

    n^delta=C G^(2delta-rho)
           =C G^(2delta/3).                              (4)

If (3) is integral, write `delta=3e`; then `rho=4e` and (4) is

    n^(3e)=C G^(2e).

Unique factorization forces every multiplicity of G to be divisible by three, so G is a proper cube. This contradicts the primitive endpoint hypothesis. If `3` does not divide delta, (3) is not an integer x-order in the first place.

Thus neither `3rho<a` nor `3rho=a` survives, proving (2).

## 2. Frontier consequence

The constant-tail exception is therefore not an arbitrary new branch. It has the strict normal-order lower bound

    rho>4delta/3.                                        (5)

For the live beta5 endpoint, `delta=4`, so the exceptional `a=16` branch must have

    **rho>=6.**                                          (6)

This places it directly next to the sole beta5 balance resonance `a=18,rho=6`; the remaining beta5 endpoint problem is concentrated at one narrow normal order rather than seven unrelated cases.

## 3. Repair of the beta7,s14 constant-term step

The AUTHOR-PROOF packet

- `primitive-zero-lambda-beta7-s14-plane-descent.md`,
- `primitive-zero-lambda-beta7-s14-closure.md`

reduces the beta7,d=3,Delta=2,g=21,s=14 branch to plane polynomials with

    R=r(x),

then proves by resultant parity and Mason--Stothers that

    r=s(x)^2,
    u=a T(x)^2,
    s=b T(x)^3,
    a^3=6b^2,                                            (7)

where u is the top y/t coefficient of N.

The earlier plane-descent prose moved the complex constant term between `P(t^7)` and `r(x)` and then stated `r in x C[x]`; taken literally, that bookkeeping does not by itself prove the constant term zero. The closure can be repaired without assuming it.

Suppose instead

    T(0)!=0.                                             (8)

Then `r(0)=b^2T(0)^6!=0`. In the beta7 signed-strip scaling

    delta=d*Delta=6,
    Rhat=x^24 R,

so the first remainder order is exactly

    a=24=4delta

with nonzero constant leading coefficient. Thus Section 1 applies and requires

    rho>8.                                                (9)

But the top coefficient `u=aT^2` is nonzero at x=0. The `t^14` term of N becomes a `w^14` term of Nhat at x-order

    2delta - Delta*s/beta
      =12-2*14/7
      =8.                                                 (10)

Therefore

    rho<=8,                                               (11)

contradicting (9).

Hence

    **T(0)=0.**                                          (12)

Consequently `r=s^2` has positive x-order exactly as required by the later endpoint-order part of the beta7 closure. This repairs the constant-term normalization gap without changing the remainder of that proof.

## 4. Non-claims

This theorem does not close the beta5 `a=16` branch; it only forces `rho>=6`. It does not prove the beta7 closure independently in every other step, which remains AUTHOR PROOF pending independent review. It uses no exact-marked-multiplicity assumption.
