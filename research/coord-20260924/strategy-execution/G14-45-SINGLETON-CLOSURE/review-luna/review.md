# Independent review: G14 distinct-fold component control

**VERDICT: PASS WITH SCOPE.** The stated component-level curve claim is correct. It is a non-Keller control only; it gives no actual-source admission result and does not refute any source-specific implication.

## Freeze and method

The checkout is at the frozen context commit `67437d63ddfd2cb5b5b9182b9365fee6d95db0a8`. The candidate patch digest is `0e0a709aa983346855394b8b681d75cba57f3d2c1fe3d830aa0269334c348a04`, as specified. Every path/hash in `freeze.json`, including the Chau source-screen dependencies and canonical PDF, was recomputed and matches. The source-admission result/review state the Chau conclusion used here: an actual common-frame component may have primitive degrees `(4,5)` and invariant `b^4/a^5`; this control has ratio `1`. This establishes compatibility with that numerical gate only, not applicability of Chau to this curve as a Keller source.

I independently recomputed the symmetric pair equations, eliminant and gcd/resultant certificates with exact rational arithmetic. The original `profile-check.py` was not used as the verification oracle.

## Component claims

For `p=t^4-(16/3)t^3+6t^2` and `q=p+t^5`, direct differentiation gives `p'=4t(t-1)(t-3)` and `q'=p'+5t^4`. Thus `p` has precisely the three simple critical roots `0,1,3`; their values are `0,5/3,-9`. At roots 1 and 3, `q'=5t^4` is nonzero, so the parametrization is immersive and the projection has a simple fold. The critical image fibers are isolated: exact gcds of `p(T)-p(c)` and `q(T)-q(c)` are `T^2`, `T-1`, `T-3` respectively. Hence the three critical image values are pairwise distinct.

At zero, the target shear `(x,y) -> (x,y-x)` gives coordinates `(p,t^5)` with orders `(2,5)`. Since the order-2 coefficient of `p` is nonzero, an analytic reparametrization and unit adjustment give the plane branch type `(2,5)`, namely `A4`. This shear is only a local analytic coordinate change for classifying the germ. The degree pair, critical values, and infinity data are all asserted in the original ordered target coordinates `(p,q)`; no global target change is being used to place the control in the S10 carrier.

The map is finite since `t` satisfies the monic relation `T^5-(q-p)=0` over `C[p,q]`. It is birational: `[C(t):C(t^5)]=5` is prime, and `p` is not in `C(t^5)` (its nonzero terms have exponents 2, 3, and 4). Thus `C(t^5,p)=C(t)`. The polynomial coordinate degrees are `(4,5)`, and birationality makes the projective image a quintic.

At infinity the projective parametrization has unique preimage `t=infinity`, mapping to `[0:1:0]`. With `w=1/t`, the local target coordinates `x/y=p/q` and `z/y=1/q` have orders 1 and 5. Order 1 proves the branch is smooth and there is one place at infinity, of type `(1,5)`.

For distinct parameters, dividing the equal-image equations by `t-z` and putting `s=t+z`, `r=tz` gives

`A=s^3-(16/3)s^2+6s+(16/3-2s)r`,

`B-A=s^4-3rs^2+r^2`.

Exact elimination gives `Res_r(A,B)=-s^2 H(s)/9`, where `H=9s^4-144s^3+472s^2-288s-324`. Its discriminant is `8651888640000`, so it is squarefree. The `s=0` case forces `r=0` and hence `t=z=0`, not a distinct pair. For roots of `H`, solving gives `r=s(3s^2-16s+18)/(2(3s-8))` and `(t-z)^2=-3s(s-2)(s-6)/(3s-8)`. Exact gcds give `gcd(H,s(s-2)(s-6)(3s-8))=1`. Therefore all four roots yield distinct unordered parameter pairs with `t != z`; there are exactly four double fibers unless a triple fiber occurs.

A triple fiber is impossible. Equal `q-p=t^5` forces three nonzero parameters to be `t,ζt,ζ^kt` for a primitive fifth root `ζ` and `k=2,3,4`. Equality of `p` for the first two and first/third parameters would make the corresponding two quadratics in `t` have a common root. Recomputed resultants reduced modulo `Φ5=ζ^4+ζ^3+ζ^2+ζ+1` are, for `k=2,3,4`, respectively `20ζ(229ζ^2+47ζ+229)`, `-20(229ζ^2+182ζ+229)`, and `-20(229ζ^3+229ζ^2+182)`. Each has field norm `595262404000000 != 0`; thus no common root exists.

The tangent determinant at a pair, divided by `t-z` and expressed using its `s,r(s)`, is

`-5s^2(3s^2-16s+18)(9s^5-168s^4+994s^3-2176s^2+1152s+864)/(2(3s-8)^3)`.

Its numerator is coprime to `H` (independently recomputed gcd is 1), so each double fiber is transverse and is an ordinary node. The `p`-critical fibers were already shown to have no second preimage, so the node branches are `p`-regular. Away from 0, 1, and 3, `p'` is nonzero; at 1 and 3, `q'` is nonzero. Thus the parametrization is immersive elsewhere, and the only remaining finite singularity is the A4 at 0. The delta count is consistent: the rational quintic has arithmetic genus 6; A4 contributes 2 and the four nodes contribute 4.

The stated degree and infinity data therefore lie in the component-level numerical carrier, while the distinct critical values separate this control from the equal-fold-value G14 profile. The local shear does not change that comparison.

## Scope and retained suffix

**First bad bridge: none within the stated component-level claim.** The proof establishes the exact curve profile and its compatibility with the degree/infinity data at that scope. The Chau screen is used only for the reviewed common-ratio/common-invariant compatibility statement.

The valid conditional suffix is that these component-level data alone do not force the equal-fold profile on normalized curves. The next actual-source question remains open: whether the full Keller equation and complete source impose additional restrictions on the normalization profile, critical values, singularities, and marked action. This control supplies no `P,Q` with nonzero constant Jacobian, no source-complement action, and no counterexample to JC2 or any actual-source implication.
