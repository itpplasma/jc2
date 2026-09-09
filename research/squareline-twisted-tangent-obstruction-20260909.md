# A natural squareline-to-twisted-cubic smoothing has no Hessian lift

9 September 2026. The complete proof and checker passed independent
Sol-low review. Frozen proof SHA256:
`6cae39f16606658efc6395b5032791277ca587ef1142025062c0fd27d5f4a1eb`.
This excludes ONE specified net deformation, not all smoothings.
Unrestricted JC2 remains open; no historical novelty is claimed.

The new HC4 theorem RT3 at `hc4@994229f67f3eede93f985f72a17cd8a1eb98cd5c`
requires the twisted-cubic quadratic net and a reduced three-root leading
kernel. An actual full-seven doubled Keller potential instead has the
nonradical ideal (b,c)^2. A constant congruence cannot identify those ideals.
We test the natural flat interpolation instead of assuming compatibility.

Use symbols a,b,c,d dual to coordinates A,B,C,D and a parameter t. Set

    I_t=(b^2-t ac, bc-t^2 ad, c^2-t bd).                 (1)

At t=0 this is (b,c)^2; after b=t b', c=t c', every nonzero-t fiber is the
twisted cubic. The quotient is free over C[t,a,d] on 1,b,c: the displayed
relations reduce all higher b,c monomials, and the only overlap identities
are b^2 c=b(bc) and b c^2=(bc)c, which give the same results. Equivalently
those relations define associative multiplication on that free module.
Thus this is a flat net degeneration with the nonreduced special fiber kept.

Use the EXISTING full-seven three-shear control, renamed as follows:

    U=A+D^2, V=D+U^3, P=U+V^2, Q=V,
    f0=B P+C Q.                                       (2)

The plane pair is an explicit polynomial automorphism with Jacobian one:
from (r,s), recover U=r-s^2, D=s-U^3, A=U-D^2. The doubled Hessian has
determinant one. Its varying span is exactly seven: the existing mixed
Jacobian coefficient minor is -432 and the base Hessian minor is 1440;
their coefficient supports are disjoint. The three pure B,C second
derivatives vanish. Hence its actual quadratic annihilator is exactly
(b,c)^2, not a larger small-rank ideal used in place of the target sector.

CLAIM: There is no first-order family f_t=f0+t g modulo t^2, with arbitrary
polynomial g and arbitrary varying quadratic Taylor part, for which I_t
annihilates the degree-at-least-three tail and

    det Hess(f_t)=1+t delta1 mod t^2, delta1 in C.       (3)

Consequently no formal or polynomial family with this prescribed I_t and
initial potential (2) satisfies the constant-Hessian equation.

The first-order apolar equations, with all quadratic constants retained,
give exactly

    g_BB=Q_A+alpha,   g_BC=beta,   g_CC=P_D+gamma.

Their COMPLETE polynomial solution space is

    g=(B^2 Q_A+C^2 P_D)/2 + B P1(A,D)+C Q1(A,D)+R1(A,D)
          +alpha B^2/2+beta BC+gamma C^2/2,             (4)

where P1,Q1,R1 are arbitrary polynomials and alpha,beta,gamma are arbitrary
scalars. Indeed subtract the displayed pure-quadratic terms; the three
remaining B,C second derivatives vanish, giving the affine B,C remainder.
There is no degree bound on these free polynomials.

Put J=Jac(P,Q) and H=Hess(f0), ordering coordinates as (A,D,B,C). Then

    H=[[B Hess(P)+C Hess(Q), J^T],[J,0]],
    H^-1=[[0,J^-1],[J^-T,-J^-T(B Hess(P)+C Hess(Q))J^-1]].

Since det H=1, the coefficient of t in the determinant is
L(g)=tr(H^-1 Hess(g)). The free BP1+CQ1 term changes the underlying Keller
pair to (P+tP1,Q+tQ1); the doubled determinant is its squared Jacobian.
Its first variation therefore depends only on A,D. The base term R1 has
zero variation (the upper-left block of H^-1 is zero). Thus neither can
alter any coefficient containing B or C.

It remains to compute the forced part and ALL constant quadratic freedom.
At D=0,

    J0=[[1+6A^5,2A^3],[3A^2,1]],
    M=J0^-T (Hess(P)|D=0) J0^-1,
    M11=108A^9+30A^4,
    M12=-216A^12-96A^7-6A^2,
    M22=432A^15+264A^10+36A^5+4.

The coefficient of B in L(g)|D=C=0 is exactly

    12A-(3A^2+alpha)M11-2beta M12-(2A^3+gamma)M22.

Its A^18 coefficient is -864, independent of all three scalar choices.
Thus [B A^18 D^0 C^0]L(g)=-864 for EVERY solution (4), contradicting (3).
This is a coefficient functional on the entire first-order solution space,
not merely a failed choice P1=Q1=R1=0.

The independent symbolic oracle in
`research/check_squareline_twisted_tangent_20260909.py` computes the first
determinant variation by replacing one column at a time, without using the
inverse-matrix trace formula. It also checks the two full-seven minors and
the apolar forcing formulas. Executed:

    uv run --no-project --with sympy==1.14.0 python -I research/check_squareline_twisted_tangent_20260909.py

PASS, nine exact assertions. Its SHA256 is
`f8e529a5391893c0fe28275c8f5b9f2f629a862cd81d827b653c3c01c8f3e535`.
The unbounded free-function assertion is proved by the block identity above,
not certified by sampling those functions.

Provenance: (2) is the existing HB fixture in
`jc2/research/check_cubic_shear_bridge.py`, actual blob
`8940140cc22316c071fb533d3a243ad2059a73e2` at inspected head
`06ebdb543ab77b4a8588f509cc9733a763b68ee3`. Its invertibility or span is not
claimed as new. The new mathematical object is the tangent obstruction for
the particular net (1). HC4's RT3 file SHA256 is
`952ba11af6a368a3a6f5c363612f051000ab685e9bd56eb0ee2bdb01a085615a`;
the three-strategy file SHA256 is
`81e404faadf12c9845580b99dccb0cf45947f9700040e631d8feda7040597e53`.
Their worktree patches against the cited head were empty. The latter file's
D1 equation motivates retaining all first-order determinant constraints.
No external theorem is needed for the obstruction calculation.

FIRST SCOPE BLOCKER: the reduced twisted-cubic result misses the actual
nonreduced squareline; the natural flat bridge (1) fails even at its first
constant-Hessian tangent equation on an invertible full-seven input.
NON-CLAIMS: RT3 is not refuted; general compatible smoothing is not refuted;
other moving nets or prerequisite source/target transformations were not
excluded. No positive JC2 producer follows from this calculation.
