# R9-04: original-plane derivation of the H5 row transfer

Status: **AUTHOR PROOF; independent review pending** at the literal H5 marked-support scope. This is a row-coordinate lemma only; it does not yet assert A/B emptiness.

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.

## 1. Start from the original plane monomials

Use the literal H5 Laurent chart

    u = x y^2,       t = 1/y,
    x = u t^2,       y = t^(-1).

Thus

    x^a y^b = u^a t^(2a-b).

Fix a size-h spectral row `ell`. Its exact H5 row form is

    P(u)t^ell,
    P(u)=u^q (u-1)^v A(u-1),
    A(T)=sum_(r=0)^D a_r T^r,

with

    q=max(0,ceil(ell/2)),
    v=max(0,3ell-3h),
    D=6h+2ell-q-v.

For one basis coefficient `a_r=1`, the corresponding original-plane polynomial is obtained without any endpoint formula:

    u^q (u-1)^(v+r) t^ell
      = sum_(k=0)^(v+r)
          (-1)^(v+r-k) binom(v+r,k)
          x^(q+k) y^(2(q+k)-ell).                         (1)

Every exponent in (1) is the original plane exponent. The endpoint transforms below are now direct substitutions into (1), so no disputed row-transfer rule is imported.

## 2. Finite endpoint

The reviewed finite chart is

    u=1+delta,       t=z/delta^3.

Multiplying a size-h polynomial by the standard normalization `delta^(3h)` gives for the `z^ell` row

    delta^(3h-3ell) P(1+delta)
      = delta^base (1+delta)^q A(delta),                  (2)

where

    base=3h-3ell+v.

Equation (2) follows equally by substituting every original monomial in (1) and summing its binomial coefficients. Hence when `base=0`,

    F(delta)=(1+delta)^q A(delta),                         (3)

and therefore

    a_r=[delta^r](1+delta)^(-q)F(delta).                  (4)

This is an exact identity of the original plane row, not a local-model convention.

## 3. Polar endpoint

The opposite chart is

    u=epsilon^(-1),       t=epsilon^2 z.

Multiplying a size-h polynomial by `epsilon^(6h)` gives for the same `z^ell` row

    B(epsilon)
      =epsilon^(6h+2ell) P(epsilon^(-1)).                 (5)

Because

    q+v+D=6h+2ell,

substitution into (5) yields exactly

    B(epsilon)
      =(1-epsilon)^v
        sum_(r=0)^D a_r epsilon^(D-r)(1-epsilon)^r.       (6)

Again this may be read coefficientwise directly from (1): for the basis coefficient `a_r`, the coefficient of `epsilon^(D-r+j)` is the corresponding signed binomial coefficient of `(1-epsilon)^(v+r)`.

Now put

    X=epsilon/(1-epsilon),       epsilon=X/(1+X).

Then (6) gives the exact reversal

    (1+X)^(v+D) B(X/(1+X))
       =sum_(r=0)^D a_r X^(D-r).                          (7)

Thus the coefficient `a_r` occurs at reversed degree `D-r`. The outer factor in (7) is load-bearing; dropping part of it is exactly the normalization error exposed by the R9 adversarial audit.

## 4. The deficit-three H5 row

Put

    h=mn,
    K=h-m-n,
    E=3(m+n)-2,
    I=6(m+n)+1=2E+5,
    ell3=6K+1.

Direct substitution in the definitions gives

    q3=3K+1,
    v3=3ell3-3h,
    D3=3E+4,
    base3=0.                                               (8)

Therefore the finite window through order E reconstructs `a_0,...,a_E`, while at the polar end

    a_E = [X^(D3-E)] (1+X)^(v3+D3)B(X/(1+X)),

and

    D3-E=2E+4=I-1.                                        (9)

So the selected common coordinate `a_E` is exactly one reversed order before the direct polar source order `I`.

No family-A root, family-B parameter, source coefficient, or nonzero pivot was divided by in (1)-(9).

## 5. Independent coefficientwise replay

Before this proof was written, the worker recorded the prediction that (2),(6),(7) must follow from the original plane monomials. A first brute-force SymPy expansion exceeded the worker cap and was separately committed as a failed computation. The replacement checker uses only exact integer binomial dictionaries from (1), never expands a high-degree symbolic polynomial.

It replayed both endpoint dictionaries for representative rows in the pairs

    (m,n)=(2,7), (3,7), (3,11), (5,12)

and, for each pair, the basis positions

    r=0,1,E-1,E,D3.

Every finite dictionary agreed with (2), every polar dictionary agreed with (6), and all four cases satisfied

    D3=3E+4,       D3-E=2E+4,       base3=0.

These finite replays are regression evidence only. The proof of the quantified identities is the binomial derivation (1)-(9).

## Persistence decision

FOLLOW THROUGH. The original-plane normalization confirms the full outer reversal factor and therefore preserves, rather than removes, the R9 cubic correction. The next step is to classify every source-free homogeneous contribution that can reach `a_E` and link its scalar to the same global finite coefficient.
