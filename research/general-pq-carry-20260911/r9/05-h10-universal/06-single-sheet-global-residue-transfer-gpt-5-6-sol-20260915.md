# R9-05: single-sheet global residue transfer on the bottom root cover

15 September 2026. GPT-5.6 Sol. **AUTHOR DERIVATION; registration and independent review pending.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. Goal and reference

Fallback A requires a character-sensitive residue argument on the actual algebraic root cover. Ordinary trace is useless when it sums a nontrivial deck character to zero. This note gives an exact single-sheet replacement by a finite jet projector.

The only general residue theorem used is the classical theorem that the sum of the residues of a meromorphic differential on a complete nonsingular algebraic curve is zero. A primary reference checked for this purpose is J. Tate, *Residues of differentials on curves*, Ann. Sci. Ecole Norm. Sup. (4) **1** (1968), 149--159, which explicitly derives the complete-curve sum-of-residues theorem. Hartshorne, *Algebraic Geometry*, III.7.14 is a standard later formulation of the trace/sum-of-residues statement.

No norm or Fitting theorem is used here.

## 2. The actual bottom cover

Use the registered translated pair and put

    a=rho-h>0,
    d=h*m*V>0,
    b=h*n*V>0,
    q=a/d.                                                (1)

Reduce `q=p/N` with

    g=gcd(a,d),  p=a/g,  N=d/g,  gcd(p,N)=1.             (2)

Let `K=C(u)` and, if necessary, make a finite scalar extension containing an `N`-th root of the nonzero bottom scalar `tau_m` and all `N`-th roots of unity. Such an extension cannot create an incompatibility that was absent over the original coefficient field, so it is harmless for a necessary-condition argument.

Since `ord_t F=-d`, define

    H(t)=t^d F(t) in K[t],
    H(0)=tau_m !=0.                                       (3)

Introduce the affine cyclic cover

    Z^N=H(t).                                              (4)

On this cover the chosen bottom power is the rational function

    F^q=t^-a Z^p.                                         (5)

Let `Cbar` be the normalization of a projective closure of one irreducible component of (4).

## 3. Pole audit

Consider the rational differential

    omega=G F_t t^-a Z^p dt.                              (6)

At a finite point with `t!=0`, every factor other than `Z^p` is regular, and `Z^p` has a zero rather than a pole over a zero of `H`. Pullback to the normalization therefore has no finite pole away from `t=0`.

At `t=0`, equation (4) is etale because `H(0)!=0`; after the scalar extension there are `N` distinct points

    P_r: t=0, Z=alpha*zeta^r,
    alpha^N=tau_m,  r=0,...,N-1.                          (7)

The coefficient of `dt` in (6) has worst `t` order

    -R,  R=b+d+a+1,                                      (8)

because `ord_t G=-b`, `ord_t F_t=-d-1`, `t^-a`, and `Z` is a unit at (7).

Thus all poles of `omega` lie over `0` or infinity. In particular no zero or multiple-root stratum of `F` is silently omitted.

## 4. Finite jet idempotents at the unramified bottom

Fix

    M=R=b+d+a+1.                                         (9)

In the finite algebra

    A_M=Kbar[t,Z]/(t^M, Z^N-H(t)),                        (10)

the polynomial `Z^N-H(t)` has `N` pairwise distinct roots modulo `t`. Hensel lifting gives unique roots

    z_r(t)=alpha*zeta^r+O(t) mod t^M.                    (11)

Equivalently, `A_M` is the product of its `N` unramified branch algebras. The Lagrange expressions

    E_r(t,Z)= product_(s!=r) (Z-z_s(t))/(z_r(t)-z_s(t))   (12)

computed modulo `t^M` give orthogonal idempotents. Choose the unique representative with

    deg_Z E_r < N,  deg_t E_r < M.                       (13)

Then at the bottom branches

    E_r=1+O(t^M) at P_r,
    E_r=O(t^M) at P_s, s!=r.                             (14)

Because `M` is at least the pole order (8), multiplication by the `O(t^M)` errors cannot change a residue. Therefore

    Res_(P_s)(E_r omega)
       = delta_(rs) Res_(P_r)(omega).                    (15)

This is the character-sensitive replacement for ordinary trace. It is finite: no formal infinite projector is used in the global differential.

## 5. Single-sheet residue transfer theorem

The polynomial representative `E_r(t,Z)` has no finite pole. By section 3, `E_r omega` has poles only over `t=0` and infinity on the normalization. Applying the complete-curve residue theorem to the component containing `P_r` gives

    Res_(P_r)(omega)
      = - sum_(Q over infinity on that component)
              Res_Q(E_r omega).                          (16)

At `P_r`, the branch `Z^p t^-a` is exactly the chosen formal bottom branch of `F^q`. Hence note 01 identifies the left side as

    h*kappa*tau_m^q*u+c_r,                               (17)

with

    c_r=0 for h>1                                        (18)

under the registered deck action, while for `h=1` the integration constant is retained. The scalar branch changes (17) by the corresponding nonzero `N`-th-root character, exactly as expected.

Thus the nonzero affine bottom source is transferred to the SAME global pair at infinity without summing it away over deck conjugates.

## 6. Why ordinary trace gives no information

Without `E_r`, the residues at the `N` bottom points are multiplied by the faithful character `zeta^(rp)`. For `N>1`,

    sum_r zeta^(rp)=0                                    (19)

because `gcd(p,N)=1`. The unweighted global residue theorem can therefore reduce to `0=0`. Equation (16) avoids exactly this failure by isolating a branch to the full pole jet order.

## 7. Cost of the projector and current boundary

The construction is exact but not free. From (13), the projector may have `t` degree as large as `M-1` and `Z` degree as large as `N-1`. Since at infinity `Z^N=H(t)` and

    deg_t H=S+d,                                         (20)

its possible infinity growth is bounded only by roughly

    (M-1)+(N-1)(S+d)/N.                                  (21)

This can be much larger than the source-lag separation of note 04. Therefore (16) is not yet a universal source obstruction: the projector itself can bring many high-end coefficients into the infinity residue.

A terminal use of (16) needs either

1. a lower-cost adjoint/projector compatible with the marked source lattice, or
2. a proof that the full infinity residue vector of all `E_r` lies in a proper submodule that cannot contain the affine source vector (17), or
3. incorporation of (16) into the full determinantal stack of notes 02/05.

No claim that the right side of (16) vanishes is made.

## Persistence decision

**FOLLOW THROUGH on fallback A, but in parallel with fallback B.** Reason: the algebraic-cover pole audit and character problem are solved exactly, including repeated roots and reducible covers after normalization, but the finite sheet selector has potentially large infinity cost. The next executable step is to test whether an adjoint combination of the complete stacked rows can reproduce the sheet isolation with lower opposite filtration; if not, record the cost obstruction and return the transfer equations to the determinantal saturation system.
