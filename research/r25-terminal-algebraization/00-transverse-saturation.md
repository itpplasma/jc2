# R25 terminal transverse saturation and the algebraization frontier

17 September 2026. **AUTHOR-PROOF / NEGATIVE-CONTROL.** Terminal verdict **OPEN**.

This note consumes the R23 terminal-scale setup and the R24 polynomial-prefix theorem. It does **not** prove JC2. Its purpose is to decide which part of the advertised terminal Newton programme can still carry a contradiction.

## Working packet

**TERMINAL CLAIM.** Exclude every literal RNS survivor, hence the degree-minimal hypothetical nonautomorphism, or construct an exact polynomial Keller survivor with a certified collision.

**ESTABLISHED.** In the strongest reviewed simple-cluster sector, R23 reaches a terminal normalization

    P=A(W)+O(t),   Q=B(W)+O(t),
    deg A=r,       deg B=s,       C(A,B)=C(W),

with

    J_(t,W)(P,Q)=kappa*t^(delta-2)/z(t,W),
    z(t,W)=z_*(t)+t^delta W,       z_*(0)=alpha != 0.

R24 globalizes the common prefix to actual polynomial approximate roots in C[x,y] through two rows beyond the requested range, and identifies the first possible native-root failure: at root row j=delta+2 the lowest allowed term t^2 z pulls back to 1/y.

**FIRST GAP.** Turn the formal/transverse terminal equations into a contradiction with the *original native polynomial support*, or algebraize them to an actual polynomial survivor. A bare Bezout relation or a bound only on degree in W is not enough.

**FALSIFIER.** The explicit nodal formal control in Section 3 satisfies the exact terminal Jacobian equation to all orders, has coprime terminal degrees (2,3), is birational and immersed, yet has an off-diagonal self-intersection. It fails only algebraization/native polynomiality.

## 1. Exact transverse recurrence

Let A,B in C[W], and write a formal transverse deformation

    P=A+sum_(n>=1) a_n(W) eps^n,
    Q=B+sum_(n>=1) b_n(W) eps^n.

For a prescribed determinant

    C(eps,W)=sum_(m>=0) c_m(W) eps^m,

coefficient extraction from

    P_eps Q_W - P_W Q_eps = C

gives, for every n>=1,

    n (a_n B' - A' b_n) + F_n = c_(n-1),             (1)

where

    F_n = sum_(i=1)^(n-1)
          [ i a_i b_(n-i)' - (n-i) a_i' b_(n-i) ].  (2)

This is an identity, not a truncation assumption. In particular the first genuinely transverse row is a Bezout equation for A' and B'. If its right-hand side is a nonzero constant, then any polynomial solution forces

    gcd(A',B')=1.                                      (3)

Thus the terminal normalization is immersed. But (3) is not terminal: immersed polynomial normalizations may have affine self-intersections.

Conversely, once gcd(A',B')=1, (1) has a polynomial solution at every order for **arbitrary polynomial right-hand sides**. Indeed Bezout gives u B'-A'v=h for every h in C[W], and (1) can be solved recursively. Therefore there is no formal obstruction in the one-variable transverse equations themselves.

## 2. Bounded Bezout saturation

The preceding observation remains true under the natural one-variable degree caps.

### Theorem

Assume

    deg A=r>=2,   deg B=s>=2,   gcd(A',B')=1.

For every k>=0 the map

    T_k : C[W]_(<=r-2+k) x C[W]_(<=s-2+k)
          -> C[W]_(<=r+s-3+k),

    T_k(u,v)=u B'-A' v,

is surjective.

### Proof

The displayed degree caps make T_k well-defined. If T_k(u,v)=0, coprimality of A' and B' gives

    u=A' h,   v=B' h.

For k=0 the degree bounds force h=0. For k>=1 they force deg h<=k-1, so the kernel has dimension k. The domain has dimension

    (r-1+k)+(s-1+k)=r+s-2+2k,

hence the image has dimension r+s-2+k, exactly the dimension of the codomain. Therefore T_k is onto. QED.

### Corollary: fixed W-degree caps still do not close

Suppose every coefficient c_m of the prescribed determinant has degree at most r+s-3. Starting with n=1, solve (1) with

    deg a_n <= r-2,   deg b_n <= s-2                  (4)

for **every** n. If (4) holds below n, then every term of F_n has degree at most r+s-5, so T_0 supplies the next pair with the same fixed bounds.

Thus neither an all-order formal computation nor a one-variable W-degree count can eliminate the terminal survivor. Any closing argument has to use information lost by passage to C[W][[eps]]: the original two-dimensional native lattice/support, target-ring membership, or a genuinely global collision/conductor invariant.

This is the precise reason not to spend another wave on unrestricted terminal rows.

## 3. All-order nodal control with the exact terminal Jacobian

Take

    A(W)=W^2-1,
    B(W)=W^3-W=W A(W).

Then

    deg A=2,  deg B=3,  C(A,B)=C(W),
    gcd(A',B')=1,

but

    (A(1),B(1))=(A(-1),B(-1))=(0,0).                (5)

So this is exactly a birational immersed terminal curve with a self-intersection.

Introduce a formal variable rho and the branch S=(1+3 rho)^(1/2) with S(0)=1. Set

    P_0(rho,W)=A(W)+(2/3)(1-S),
    Q_0(rho,W)=B(W)+(1-S)W.                          (6)

A direct differentiation gives the **exact identity**

    J_(rho,W)(P_0,Q_0)=1.                            (7)

Indeed P_(0,rho)=-1/S, Q_(0,rho)=-3W/(2S),
Q_(0,W)=3W^2-S and P_(0,W)=2W, so the W^2 terms cancel.
All rho-coefficients added to P have W-degree 0 and all those added to Q have W-degree 1.

Now take the actual terminal source factor

    z(t,W)=z_*(t)+t^delta W,  z_*(0)=alpha != 0,
    m=delta-2,

and define, coefficientwise in C[W][[t]],

    rho(t,W)= integral_0^t [ kappa tau^m / z(tau,W) ] d tau.   (8)

The integrand is a well-defined formal series because z is a unit. The change
(t,W)->(rho,W) has Jacobian rho_t=kappa t^m/z. Composing (6) with (8) therefore yields

    J_(t,W)(P_0(rho(t,W),W), Q_0(rho(t,W),W))
      = kappa*t^(delta-2)/z(t,W)                     (9)

**to all orders**, while the terminal curve remains the nodal curve (5).

This is not a polynomial plane Keller counterexample. The square-root series and the formal rho(t,W) need not algebraize to the original C[x,y] support. That failure is exactly the point: the complete local terminal Keller PDE, field equality C(A,B)=C(W), immersion, coprime degrees, and a nodal target curve are mutually compatible in the formal category.

Therefore any inference

    terminal transverse equations + W-degree control
        => no self-intersection / degree one / JC2

is refuted by (5)-(9).

## 4. The new producer: restricted native Bezout cokernel

R24 already identifies where the missing information first becomes visible. Its selected r-th root is an actual polynomial through j=delta+1. At

    j=delta+2

the lowest allowed root monomial is

    t^2 z = 1/y,

so the local Laurent/formal root can leave C[x,y] for the first time.

The next calculation should therefore keep the *native* admissible subspaces, not just W-degree. After all common-prefix/tangent terms are quotiented at a terminal order n, define exact finite-dimensional spaces

    V_n^P, V_n^Q subset C[W]

consisting of coefficients that actually arise from the literal original P- and Q-rectangles after the R23/R24 recentering. The relevant operator is

    T_n : V_n^P x V_n^Q -> C[W],
    T_n(u,v)=u B'-A'v.                               (10)

The obstruction is the **restricted cokernel class**

    [ c_(n-1)-F_n ] in C[W] / im(T_n).               (11)

This passes the repository uniformity filter: unlike a weight-homogeneous row identity, the subspaces V_n^P,V_n^Q and the class (11) depend on the actual prefix/support coefficients. It also has symmetric outcomes:

1. if (11) is nonzero at the first native defect, that sector is excluded;
2. if (11) always vanishes, the solutions reconstruct an algebraization algorithm and become a counterexample-producing lane rather than another conditional reduction.

### Immediate tactical order

1. Derive V_n^P and V_n^Q **exactly** from the native rectangles for the first order touched by R24's j=delta+2 boundary term. Do not replace them by degree intervals.
2. Compute the rank/cokernel of (10) symbolically before inserting the Keller right-hand side. Preregister the expected codimension.
3. Evaluate the exact endpoint class (11). A nonzero scalar functional is a genuine exclusion; zero means solve and advance one native boundary row.
4. Keep the `(r,s)=(2,3)` nodal model above as the hostile control. Any proposed functional that already kills it for reasons visible only in C[W][[t]] is not using native algebraization and is invalid.
5. If the restricted native cokernel remains zero through the first several boundary rows, stop row work and pass to the global collision/conductor object of the terminal non-proper component. Once immersion is known, an embedded A^1 component is forbidden for a nonsingular polynomial map by the existing Chau/Abhyankar-Moh interface, so a survivor must retain an off-diagonal collision; that collision is instance-varying data suitable for a global producer.

## 5. Strategic verdict

R24's polynomial approximate root is genuine progress, but it does not make a legal Keller descent. R25 now shows that the next advertised local step, taken in the unrestricted formal terminal category, is **too flexible even at all orders**. The frontier is narrower:

    native algebraization / restricted-support cokernel
        OR
    global collision-conductor obstruction.

The first is cheaper and should be attempted first because R24 has already exposed its first missing basis vector. More low-row, pure W-degree, or bare Bezout calculations are parked by the all-order control above.

Checker: `check_terminal_saturation.py`. It verifies the exact nodal Jacobian identity, a long exact jet of (9) for delta=4, the collision/birational/immersion properties, and bounded-Bezout ranks on independent samples. Finite checks corroborate the written proofs; they do not supply their universal quantifiers.

**OPEN.**
