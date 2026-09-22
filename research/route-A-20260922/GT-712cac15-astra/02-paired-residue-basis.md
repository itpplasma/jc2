# Paired traces, a residue basis, and the lost source coordinates

22 September 2026. Astra author continuation. **AUTHOR-PROOF; independent
review pending.** Initial source main `712cac157cef9397eb4439c141eb3b1bd7db293c`;
checkpoint 1 published at `18a3e6c916655ad1408047f18eb9412bc0144e0e`.
Continuation dependency read: `2502d3cb33aeb71ba49df2e5f02f315bb0e4e913`.
Only this author's `GT-712cac15-astra/` packet is modified.

## 1. Statement on the same complete source

Keep exactly X, Y, M, U, V, F, D, and H(t) from 01. In particular this is
the specified non-plane Kulikov surface, not a hypothetical Keller plane.
Set

    Omega=dU wedge dV, h=1/F_t, g=t/F_t,
    ell=U+2V-1,
    W=U^2+7UV-U+2V^2-V.

Both h and g are globally regular on X. The full degree-three field trace is

    Tr(h)=Tr(g)=0,
    [Tr(h^2) Tr(hg); Tr(hg) Tr(g^2)]
       = (1/(12D))*[2V ell, W; W, 2U ell],                 (1)
    determinant = -1/(144D).

The three global regular two-forms

    omega_j=h^(2-j) g^j Omega, j=0,1,2,

have at most a simple logarithmic pole along M in the complete normalizer Y.
Their residues on the smooth rational curve M are

    rho_j= -t^j dt/(12H(t)),
    H(t)=t^4-2t^3+7t^2-4t+2.                              (2)

These three classes form a basis of H2_dR(X). Thus the pole in the traced
quadratic forms detects the source's actual second cohomology, not just the
trace-kernel cohomology of the earlier RE packet.

There is also an exact obstruction to calling h,g plane coordinates:

    dh wedge dg=12 Phi(h,g) Omega,
    Phi(h,g)=g^4-2g^3 h+7g^2 h^2-4g h^3+2h^4.             (3)

The pair (h,g) contracts four retained affine lines and has zero Jacobian on
those lines. This does not contradict that X -> A2_(U,V) is everywhere
etale. It distinguishes the target coframe from an imagined polynomial
coordinate presentation of the source.

## 2. Global functions and the full trace

The first note already proves global regularity of h. At infinite slope
w=1/t, G=w^3 F(1/w), the second function is

    g=-1/G_w.

Since G_w is a unit at every infinite-slope point of X, g also extends
there. Finite-slope regularity follows from F_t being a unit on X. No
exceptional parameter or retained point has been deleted in this argument.

For a cubic F=a3 t^3+b3 t^2+c3 t+d3 with distinct generic roots ri,
Lagrange interpolation gives sum 1/F'(ri)=sum ri/F'(ri)=0. With
Delta=disc(F), the identity

    Delta/F'(ri)^2=a3^2(rj-rk)^2

reduces all three quadratic traces to elementary symmetric polynomials:

    Tr(h^2) = 2(b3^2-3a3 c3)/Delta,
    Tr(hg)  = (9a3 d3-b3 c3)/Delta,
    Tr(g^2) = 2(c3^2-3b3 d3)/Delta.                        (4)

For example, sum ri(rj-rk)^2=e1 e2-9e3 and
sum ri^2(rj-rk)^2=2e2^2-6e1 e3. Substituting the coefficients in 01 and
Delta=-432D proves (1). Its determinant follows either by expanding (4),
which gives 3/Delta, or from the exact identity

    W^2-4UV ell^2=D.

These are identities in the complete function field. They are not traces
in an artificially isolated double-root branch. The retained third sheet
from 01 is included throughout. The temporary generic assumptions
Delta != 0 and a3 != 0 are only a way of computing rational field
identities, not restrictions on the global source or the final equation.

## 3. Residue calculation with its sign and ramification factor

At a generic point of M use F_V != 0 and local coordinates (t,U) on Y.
Implicit differentiation gives

    dV=-(F_t dt+F_U dU)/F_V,
    Omega=(F_t/F_V) dt wedge dU,
    omega_j=t^j dt wedge dU/(F_t F_V).

Let r=F_t be a local transverse equation of M. On Y,

    dr=F_tt dt+(F_tU-F_tV F_U/F_V)dU.

With the normal-first convention omega=(dr/r) wedge rho + regular, this
implies

    Res_M(omega_j)
       = -t^j dt/(F_V F_tU-F_U F_tV)|_M.

Direct polynomial differentiation, before any restriction to M, yields

    F_V F_tU-F_U F_tV=12H(t).

This proves (2). There is no extra factor two from the normal ramification
index. The index has already entered the vanishing order of Omega.

This calculation extends beyond its generic chart. Y and M are smooth, and
omega_j is regular outside M and has divisor at least -M; hence it is a
section of Omega_Y^2(M), the top logarithmic-form sheaf for the smooth
pair. Its residue is a global regular one-form on M. In fact (2) visibly
has no pole on M: its only finite poles are the four deleted roots of H,
and under t=1/w it becomes

    rho_j= w^(2-j) dw/(12 w^4 H(1/w)), j=0,1,2.

Thus it is regular at infinity, including the j=2 case. Claiming the same
for j=3 would be false; that mutation introduces a pole at retained slope
infinity.

## 4. Three nonzero periods, not just nonzero residue densities

Let r1,...,r4 be the four distinct roots of H; its discriminant is 16256.
For a positively oriented small loop gamma_i in M around ri,

    integral_(gamma_i) rho_j= -2 pi i * ri^j/(12H'(ri)).

The residue sum is zero for j<=2, as can also be seen from the absence of
a pole at infinity. The three residue vectors, j=0,1,2, are independent:
if a polynomial A0+A1 t+A2 t^2 has zero value at all four ri, it is zero.
Equivalently the matrix obtained from any three loops is a nonzero
Vandermonde determinant divided by the nonzero H'(ri).

This is an obstruction in the actual source. Take a small oriented circle
bundle in the normal direction over each gamma_i. It is a compact torus
T_i contained in X=Y minus M. The residue formula gives

    integral_(T_i) omega_j
       = -(2 pi i)^2 * ri^j/(12H'(ri)).                   (5)

An exact global form on X has zero integral over every such compact cycle
by Stokes' theorem. Equation (5) therefore proves that the three algebraic
de Rham classes are linearly independent; it does not confuse a nonzero
one-form with a nonzero cohomology class. Combined with the dimension-three
calculation in 01, they form the asserted basis. The period argument is
also a direct non-exactness proof independent of that upper bound.

In particular omega_0=h^2 Omega has no global regular primitive on X,
although Omega itself equals d(U dV). The extra source topology is not
being detected by an unrelated differential chosen after the fact.

## 5. The pair (h,g) is not a hidden plane coordinate chart

On the same chart let A=F_V F_tU-F_U F_tV=12H. Differentiating along Y gives

    partial_U h=-A/(F_V F_t^2).

Since g=t h, comparison with Omega then gives

    (dh wedge dg)/Omega=A/F_t^4=12H(t)h^4,

which is exactly (3).

There are genuine retained critical curves for this pair, not merely zeros
on the missing prime. Write F=F_U U+F_V V+F0 with F0=(t-1)^3. On F=0,

    F_t=(A U+B)/F_V,
    B=F_V F0'-F_tV F0=-12t^2(t-1)^2.

The two gcds gcd(H,F_V)=gcd(H,B)=1 are exact polynomial identities over QQ.
For each root ri of H, the fibre of the ruling has F_V != 0 and
F_t=B(ri)/F_V(ri) != 0. It is therefore retained and everywhere etale for
the original map (U,V). The conic and the ramification section meet on
that fibre at the same single point, so its intersection with X is A1.
On it, however, h=F_V(ri)/B(ri) and g=ri h are constant. Thus (h,g)
contracts four affine lines and does not generate the source coordinate
ring. An invertible constant linear change of h,g merely multiplies their
Jacobian by its determinant and cannot remove these critical curves.

This supplies a second explicit lost plane datum in addition to H2(X):
global regular functions, even two algebraically independent ones with the
paired trace system (1), are not a legal polynomial coordinate pair.

## 6. What this does and does not resolve

The prior global-etale control is strengthened to an explicit paired trace
system and an explicit basis of its source cohomology. It still excludes
no literal Route-A Keller source. In particular it supplies neither a
trace-regularity producer nor lawful coverage of the chart residuals.

One possible attempt to use the new period calculation on A2 stops at a
precise implication. Vanishing of H2_dR(A2) forces all periods of a regular
source two-form to vanish. It does NOT force every logarithmic residue
*density* in a compactification to be zero. A nonzero exact one-form on a
missing rational curve has zero periods. For instance, with local normal
coordinate r and tangent coordinate z,

    d(z dr/r)=-dr/r wedge dz

has the nonzero residue density -dz but is exact. This local identity is
not a Keller counterexample or a new source-global control; it records why
period vanishing does not by itself prove the desired scalar regularity.

To turn a trace pole on the actual plane into a contradiction, a proposed
period route must prove that the associated global source two-form has a
nonzero period, rather than only a nonzero local leading coefficient. The
one-prime/residue-one detector does not provide that step. On a smooth
missing A1, regular residue one-forms can all be exact, so that step needs
genuinely additional polynomial-source compatibility. No claim is made
that the new control renders such compatibility impossible.

## 7. Execution and review boundary

`check_paired_residues.py` derives the full trace via 3-by-3 multiplication
matrices over QQ(U,V), checks the normal-tangent determinant and four-root
residue identities over QQ[t]/H, verifies the paired Jacobian and its
retained critical fibres, and rejects sign/index/infinity mutations. The
Vandermonde proof and the source geometry, not finite sampling, establish
independence and coverage of this explicit model. `paired-receipt.json`
records the executed bytes and exact scope.

Fresh review must independently check the global g, complete-field trace,
normal-first residue convention, extension at slope infinity, compact tube
periods, and retained critical curves of the *different* pair (h,g). The
author's two algebraic computation methods are not independent review.
Canonical graph integration and literature novelty remain with the
coordinator. Full repository gate and Lean were NOT RUN.
