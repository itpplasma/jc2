# R8 terminal: the source lag in native H6 corner data

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r8-jc2-terminal-adjoint-cokernel-gpt-5-6-sol-20260915`.

This note simplifies the deck-corrected lag invariant of
`r8-terminal-universal-source-lag-formula-gpt-5-6-sol-20260915.md` in the
literal native corner data.  It identifies exactly why the H5 one-row
cokernel is unusually favorable and gives an objective switch condition for
the universal fallback.

## 1. Native face and upper successor

Use the unshifted H6 spectral chart and write the size-one common starting
face as

    R(u)=u^r0 product_(i=1)^t (u^h-lambda_i)^e_i,
    L=sum_i e_i,
    W=rho r0-h s0,                                        (1)

with lower and upper plane endpoints

    A0'=(r0,s0),
    A0=(r0+hL, s0+rho L).                                 (2)

Let a selected nonzero root orbit have multiplicity `mu=e_j`.

Let the actual strict upper supporting line of the size-one source polygon be

    y-sigma x <= C,                                       (3)

and assume it lies below the starting-corner slope so

    c:=rho-h sigma>0.                                     (4)

Choose primitive positive integers A,B with

    A=B c.                                                 (5)

The adapted infinity normalization exponent of a size-one component is

    M1=B h C.                                              (6)

Define the nonnegative upper slack of the starting-face endpoint by

    S := C-[s0-sigma r0+cL] >=0.                          (7)

The bracket in (7) is exactly the value of `y-sigma x` at A0.

## 2. Opposite root-distance term

The deck-corrected lag theorem uses

    G_h=M1+B W-A h mu.                                     (8)

**Lemma 1.** In native corner data,

    G_h = A[r0+h(L-mu)] + B h S.                          (9)

Proof. Substitute (1),(5)--(7):

    M1+B W-Ahmu
      =Bh[s0-sigma r0+cL+S]
         +B(rho r0-hs0)-Bc hmu
      =B c r0+B h c(L-mu)+B h S,

which is (9). QED.

Thus the opposite distance splits into three transparent pieces: the origin
monomial `r0`, all unselected root-orbit multiplicity `L-mu`, and the slack
between the starting endpoint and the actual upper supporting face.

## 3. Exact minimal source exponent in the first mismatch row

Put `K=mn-m-n>=1` and `a=rho-h`.  The first source-mismatch row is

    L_*=K W+a.                                             (10)

The exponent

    i0=K r0+1                                             (11)

is always a descended monomial exponent in this row, because

    rho i0-L_*=h(K s0+1).                                 (12)

All allowed u-exponents in one fixed row differ by h.  Subtracting h from i
subtracts rho from the reconstructed y-exponent. Therefore the exact minimal
allowed exponent is

    d0=floor((K s0+1)/rho),
    i_min=K r0+1-h d0.                                    (13)

No source coefficient is assumed nonzero here; (13) is the exact image-lattice
minimum.

## 4. Closed native lag formula

The deck-corrected theorem gives

    Lag=A(i_min+h-1)-K G_h.                               (14)

Insert (9),(13).

**Theorem 2 (native source-lag identity).**

    Lag
      = A h [1-d0-K(L-mu)] - K B h S.                    (15)

This is exact for every integer label satisfying the hypotheses.

Since

    d0>=0,       L-mu>=0,       K>=1,       S>=0,          (16)

one obtains immediately:

**Corollary 3 (necessary conditions for a positive one-row lag).** If
`Lag>0`, then necessarily

    d0=0,
    mu=L.                                                  (17)

Thus the selected root orbit must carry the ENTIRE nonzero-root multiplicity
of the starting face, and the lower endpoint must satisfy

    K s0+1 < rho.                                          (18)

Under (17),

    Lag=h(A-K B S).                                        (19)

Hence positive lag additionally requires `A>K B S`.  In particular, if the
starting face itself reaches the strict upper supporting face (`S=0`), then

    Lag=A h>0.                                             (20)

Conversely any `d0>0` or any unselected root multiplicity makes the one-row
lag nonpositive before the upper slack is even used.

## 5. H5 is the extremal case

For H5,

    rho=2, h=1, r0=3, s0=0,
    L=mu=15,
    sigma=3/2, C=3,
    A=1, B=2, S=0.

Thus `d0=0` and (20) gives

    Lag=1,                                                 (21)

which is exactly the source-asymmetric overlap used in the A/B closure.

The calculation explains rather than assumes the H5 miracle: one selected
root carries all nonzero-root multiplicity, the lower face endpoint is on the
x-axis, and the starting upper endpoint is the global upper-support vertex.

## 6. Strategic consequence

The one-coordinate H5 proof is not a universal template by itself.  For a
general corner:

- if (17)--(19) give positive Lag, use the one-order/finite-lag source-cokernel
  strategy and then control secondary resonances;
- if `Lag<=0`, do NOT continue searching for the same one-row functional.
  The source is already visible at the opposite endpoint.  One must instead
  stack enough rows to eliminate the shared source column, or use a global
  divisor/support invariant.

This is a proved routing criterion for the terminal proof search, not terminal
emptiness in the nonpositive-lag sector.
