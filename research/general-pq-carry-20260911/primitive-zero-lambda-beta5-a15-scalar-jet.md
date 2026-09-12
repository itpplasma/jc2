# Scalar-jet obstruction for the beta5 a=15 odd balance

12 September 2026. AUTHOR PROOF / EXACT NEGATIVE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

At `a=15,rho=5`, the remainder-bearing square row and the scalar bracket row
arrive simultaneously. The scalar row integrates exactly, but a fresh `h5`
residue is invisible to the square equation at roots of `U` and can carry the
scalar affine term. This isolates the need for an opposite-end or degree
constraint rather than more undirected jet expansion. The companion
`primitive-zero-lambda-beta5-a15-full-closure.md` supplies that degree
constraint by an exact scalar-depth transport identity; the present file
remains the negative control for quotient-only and raw-row attempts.

## 1. Simultaneous fifth jets

Write

    Hhat=sum x^i h_i,
    Nhat=x^5 sum x^i n_i,
    Qhat=x^10 sum x^i q_i,
    Rhat=x^15 sum x^i r_i.                              (1)

The square rows with `k<5` are homogeneous in the leading core. At `k=5`,

    sum_(i+j=5)n_i n_j=sum_(i+j=5)h_i q_j+r_0.          (2)

This is also total x-order 20, the scalar bracket order.

## 2. Exact affine scalar primitive

For `i+j=5`, both coefficients of
`B_NQ(5+i,10+j;n_i,q_j)` equal `i-3`; both coefficients of
`B_HR(i,15+j;h_i,r_j)` equal `i-4`. Hence the scalar row is exactly

    **dF15/dw=(8/3)J,**                                 (3)

where

    **F15=sum_(i+j=5)(i-3)n_iq_j
       -2 sum_(i+j=5)(i-4)h_ir_j.**                    (4)

Thus `F15=cw+c0` with `c!=0`, up to the fixed hatted normalization.

## 3. The fresh h5 obstruction

For the odd core `q0=gamma D U^2` and `r0=D`. In (2), the fresh coefficient
`h5` appears only as

    h5 q0=gamma D U^2 h5.                               (5)

At a root of `U` outside `D`, this vanishes modulo `U`. In (4), however, its
coefficient is

    -2(5-4)h5 r0=-2D h5,                                (6)

a unit multiple of the unrestricted residue of `h5` modulo `U`. Therefore the
remainder-bearing square row cannot control the very residue that can supply
the affine scalar carrier.

This is an exact obstruction to transferring the `a=9` root-support proof.
At the stage isolated here, closing `a=15` requires an opposite-end or global
degree constraint on the fresh `h5` residue. Continuing raw rows without that
input merely renames the same freedom. The full scalar-depth transport
argument now provides such a constraint and closes the branch; it does not
invalidate this local obstruction.

## 4. Leading two-ended support is also non-discriminating

For a monomial `w^j`, `0<=j<=14`, in the leading normal coefficient
`Nhat=x^5 n(w)+...`, its global indices are

    k=40-j, e=j-15, m=j-35.                              (7)

The source character `e-4k=5m` holds identically. The opposite-end support
condition becomes

    theta < (35-j)/(40-j).                               (8)

The right side decreases on this interval and has minimum `21/26`, which is
strictly greater than every admissible beta5 slope `theta<4/5`. Therefore all
monomials of the leading `n=DU^4` survive every admissible quantized slope; the
monomial-infinity branch is not removed either.

So leading two-ended support cannot constrain the fresh scalar carrier. A
successful global route must transport factorization itself or control a later
normal coefficient.

## 5. The mod-U full scalar ideal has an exact survivor

The reduced quotient `K=C[w]/(U)` is also too thin for a CAS closure. Since
`D` is a unit there, take

    h1=D^3, q4=-D^-2,                                   (9)

and set the intervening `N,Q,H` jets to zero. Every square row below five is
zero, while the fifth has `h1q4+D=-D+D=0`. The first bracket vanishes exactly:

    B_HR(1,15;D^3,D)=-3D^3D'+(D^3)'D=0.                (10)

The remaining pre-scalar rows vanish modulo `U`; in particular `n'` is still
divisible by `U^3`. Finally choose `h5` in `K` so that

    -2(h5D)'=(8/3)J.                                    (11)

Thus the complete mod-`U` ideal through the scalar row is generically
nonempty. A discriminating CAS ideal must retain at least `U`-adic thickness
two and global degree/source coupling; quotient values alone cannot close the
branch.
