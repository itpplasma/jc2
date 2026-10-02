# All-positive Euler pencils: complete resolution divisor and ramified-exit narrowing

2 October 2026. Exact reduction and genuine narrowing; no zero-bound promotion.
No children, shared-state mutation, commit, push, host or cluster operation.

## Frozen specification and inputs

Base and observed HEAD: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
SHA256 of full tracked `git diff --binary HEAD` at initial read:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(empty tracked patch; untracked worker packets are not represented by it).
Inputs read, with independently measured SHA256:

- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-all-positive-proof.md`:
  `fb0a52c7a3b99c501a957bb1b33c00f968e7783e4b7712a59003a8903659a383`.
- Same directory, `sol-20261002-bounded-outcome.md`:
  `5699daa29a4b9205f09b0758e2dc02bbcd65af93aa2f2e772647f40a13b06d02`.

Work over C. E=A*d/dx+B*d/dy is polynomial, div E=c=r+s,
1<r<s coprime, its zero set is finite nonempty, and EVERY zero is
nondegenerate with eigenvalues (r,s). H=F/G is reduced and primitive
(connected generic fibres). All degrees, all finite basepoints and all
infinity components are retained. No completeness or infinity sign assumed.

Use the supplied exact identities i_E Omega=h dH,
dh wedge dH=c Omega, E(h)=c h, and theta=dh/(c h).
Use the supplied saturation E=lambda W/d, lambda constant nonzero,
W=(G F_y-F G_y,F G_x-G F_x), d=gcd(W). These give

    h=lambda G^2/d.                                      (1)

No fresh free-divisor-class-group or polynomial-logarithmic-form argument
is used. The calculations below are resolution valuations and intersection.

## 1. Complete saturation divisor on the resolved pencil

Resolve P2 rationally to a smooth projective surface X on which
f=H:X->P1 is a morphism, also resolving the support needed for divisor
calculations. Include every exceptional divisor over a finite basepoint
and the full infinity boundary. Let F_infinity=f^*(infinity), and let

    R_f=sum_vertical_D (m_D-1)D,

where m_D is the multiplicity of D in its COMPLETE resolved fibre.
At a generic point of a finite vertical D, H-a=t^m*u and dH has
saturated order m-1. At an infinity-fibre D, H=t^(-m)*u and the order
is -m-1. At a horizontal D, the saturated order is zero. Thus the
saturated rational conormal section dH has divisor R_f-2F_infinity.
Isolated differential zeroes are retained as foliation singular points;
they are not extra divisorial terms in R_f.

Write K_Omega=div_X(Omega), n_D=ord_D(h), k_D=ord_D(Omega).
Let Z_E be the signed divisor measuring divisorial order of the rational
lift of E as a section of the saturated foliation tangent line. Then

    Z_E=div_X(h)+R_f-2F_infinity-K_Omega.                 (2)

This is an equality of actual divisors, not only classes. In particular

    div_X(h)=2 div_X(G)-div_X(d),                         (3)

using the pulled-back rational functions, including every infinity term.
On the original affine plane, a finite member component of multiplicity
m has ord(d)=m-1, ord(h)=1-m and ord(E)=0. A denominator component
of multiplicity m has ord(d)=m-1, ord(h)=m+1 and ord(E)=0.
These are generic-component statements and do not erase intersection flags.

The resolved fibre multiplicities include exceptional and infinity
components. They must not be identified with the gcd multiplicity of
the complete AFFINE fibre used in the orbifold suffix.

## 2. Exact valuation formula at every vertical divisor

At a generic point of vertical D take coordinates (t,z),
Omega=t^k*a(t,z) dt wedge dz, h=t^n*v(t,z), and either
H-a=t^q*u(t,z) with q=m>0 or H=t^q*u with q=-m<0.
Here a,u,v are t-adic units with rational coefficients in C(D).
Set

    L=(n*v+t*v_t)*u_z-v_z*(q*u+t*u_t),
    ell=ord_t(L)>=0.

The constant-Jacobian equation gives EXACTLY

    k=n+q-1+ell.                                        (4)

L cannot vanish identically. Cancellation ell is not assumed zero;
its leading coefficient vanishes precisely when
n*v_0*(u_0)' - q*u_0*(v_0)'=0. Equation (4) covers pole fibres,
finite special fibres, exceptional divisors and infinity divisors.
It supplies no universal sign for n at infinity.

At a horizontal divisor, H|D is nonconstant. If n!=0, the leading
Jacobian coefficient cannot cancel and

    k=n-1,          ord_D(E)=1.                         (5)

If n=0, both h and H are regular generically, and

    k>=0,           ord_D(E)=-k.                        (6)

In particular a horizontal D with k=-1 is impossible for this pair.
These conclusions hold only generically on D; crossings are resolved
and included in the complete divisors and intersection calculation.

At each positive affine node the local weighted dicritical has
k=c-1, n=c and ord_D(E)=1. The degree of H|D is the generic local
branch count b_z; primitivity globally does not alone set b_z=1.
Further blowups after f is a morphism create vertical exceptional curves.

## 3. Horizontal flag identity and cancellation of multiplicities

For horizontal D with n!=0, write h=t^n*v, H|D=f_D(z).
With k=n-1 the leading equation is

    n*v_0*d(f_D)=c*a_0 dz.                              (7)

Its divisor retains zeros, poles and ramification of f_D, including every
flag on D. Globally the factors are sections of N_D^(-n), K_D, and
K_D tensor N_D^(-n), respectively. Thus their degrees agree as

    -n D^2+(2g(D)-2)=2g(D)-2-n D^2.

This is a flag compatibility equation; it does not identify branches
of different affine components after they leave D.

Intersect (2) with a smooth vertical component D_i of the complete
resolved fibre sum_j m_j D_j. Principal div(h) has intersection zero,
F_infinity.D_i=0, and adjunction gives

    Z_E.D_i=R_f.D_i-K_X.D_i
           =2-2g(D_i)-sum_(j!=i) D_j.D_i.               (8)

Indeed sum_j m_j D_j.D_i=0 cancels every m_j. If two components meet
more than once, retain their intersection multiplicities in this sum.
This is a scoped obstruction to the intersection-only assembly route:
the exact scalar component intersection equality contains no remaining
fibre multiplicity information. It is NOT a proof that the full
source equations and flag configuration cannot force assembly.

All-positive does add a genuine affine restriction. Away from the finite
base set, E is nonzero and its flowbox makes H a one-variable meromorphic
function of a transverse coordinate. Every reduced fibre germ there is
one smooth branch, even for a multiple component. Consequently distinct
affine fibre components cannot meet away from the positive basepoints.
They may still connect through retained basepoint or infinity flags.
No theorem assembling all these components into whole multiple affine
fibres follows from (2), (7), (8) alone.

## 4. Independent ramified-exit audit and sharper first bridge

On a complete normalized generic fibre Cbar let N=sum_z b_z. Let P be
the NUMBER of points with ord(h)!=0, counting every node slot and every
infinity slot once, and let R be the total zero order of theta.
Theta has a simple pole at every such nonzero-order point. Its only
zeros occur at omitted infinity points where h is finite nonzero:
if h-h(p) has order e, theta has order e-1. No regular affine point
contributes a zero or pole. Therefore

    R=P+2g(Cbar)-2.                                    (9)

Every node slot has ord(h)=c>0. The principal divisor of h requires
at least one negative-order infinity point. Hence

    P>=N+1,       R>=N-1+2g(Cbar),       N>=|Z(E)|.     (10)

Thus two affine positive zeros FORCE a ramified finite-nonzero-h
infinity exit. Unramified exits e=1 contribute nothing to R.
This independently verifies the graph worker's proposed sharpening.

The corresponding complete-resolution criterion is exact. For horizontal
infinity D with n=0, choose a generic leaf value H=a and use H as one
local coordinate. In the transverse coordinate t, dh wedge dH=c Omega
forces h-h|D(a) to have order e=k+1. Therefore ramified exits are exactly
horizontal infinity components with

    ord_D(h)=0,       ord_D(Omega)>=1,
    ord_D(E)=-ord_D(Omega)<=-1.                         (11)

The generic-fibre zero sum is

    R=sum_(horizontal infinity D, n_D=0) k_D deg(H|D).

Nonzero n horizontal components contribute deg(H|D) to P; the positive
node dicriticals contribute their b_z. Exceptional nongeneric values are
excluded only to select a generic leaf, never as a source hypothesis.

A theorem excluding (11) under the literal ALL-positive source hypotheses
would prove |Z(E)|=1 without excluding unramified exits or proving
completeness. It would also force g=0, N=1, P=2 and degree(h|Cbar)=c.
This exclusion is the first unproved bridge of this sharper zero-bound
route. Polynomiality and ALL positivity have NOT been shown to exclude it.

## 5. Exact dropped-hypothesis control, independently reconstructed

Take r=2,s=3 and

    E=(x^3-x) partial_x+(6-3x^2)y partial_y,
    H=x^12 y^2/(x^2-1)^3.

Its divergence is exactly 5 and E(H)=0. Its COMPLETE affine zero set
is (1,0),(-1,0),(0,0). The first two Jacobians have eigenvalues (2,3),
the third (-1,6). Thus it fails precisely EVERY-zero positivity/type.
It has finite nonempty zeros and is a primitive rational pencil: the
polynomial x^12 y^2-a(x^2-1)^3 is primitive in y and irreducible over
C(x), since a(x^2-1)^3/x^12 has odd valuations at x=1,-1.

For generic a!=0 put z=x^6 y/(x^2-1). The complete generic normalization
is the smooth conic z^2=a(x^2-1), genus zero; the inverse map is
y=z(x^2-1)/x^6. Independently from saturation,

    h=(x^2-1)^3/(2x^5 z),
    theta=dx/[x(x^2-1)].

The two points x=1,-1 have local x-offset order 2 and y order 3;
ord(h)=5 and time residue +1 at each. The two points over x=0 have
ord(h)=-5 and residue -1. At the TWO conic infinity points, q=1/x,

    h= +/- (2 sqrt(a))^(-1) (1-q^2)^(5/2),

so h is a unit and h-h(infinity) has order 2. Thus P=4,R=2,g=0,
and both ramified infinity exits are retained. There are no other
boundary points of this generic plane curve after the node slots.

A direct infinity chart w=x^3 y gives

    Omega=-q dq wedge dw,
    H=w^2/(1-q^2)^3,       h=(1-q^2)^4/(2w),
    E=(-q^(-1)+q) partial_q+3w partial_w.

The horizontal infinity divisor q=0 has ord(Omega)=1, unit h and a
first-order pole of the lifted E. Its degree H|D is 2, exactly supplying
R=2. This control falsifies any ramified-exit exclusion based only on
polynomiality, constant divergence, primitivity and SELECTED positive
nodes. It does not falsify the ALL-positive conjecture or the proposed
exclusion (11) under that missing hypothesis.

## Bounded outcome

Gain: actual complete divisor identity (2); vertical cancellation formula
(8); affine noncrossing restriction; and the sharper necessary obstruction
(11) for any ALL-positive counterexample with at least two zeros.
No complete source counterexample was obtained. Whole affine-fibre assembly
and exclusion of ramified unit-h horizontal infinity divisors remain open.
Only the controller may integrate/promote this mathematics after required
review. No source transfer to an actual Keller pair is asserted here.

## Fresh independent audit of the frozen graph packet

Read all 211 lines of `sol-20261002-positive-graph.md`, independently
measured SHA256
`fa9d77ea85fc228208f2c432c69dbae254f7cd80a15409eea660922b1451640a`,
with the same base and empty tracked patch frozen above.
APPROVE its exact reductions (1)-(6), ramified-exit necessary condition,
and dropped-hypothesis polynomial control. The reconstruction in sections
4-5 preceded reading that packet. It independently retains every conic
flag and distinguishes its two positive nodes from its affine saddle.
Supplemental exact SymPy rational residual checks independently gave
zero for div(E)-5, E(H), E(h)-5h and J(h,H)-5; solving A=B=0 gave
exactly the three stated zeroes and the stated eigenpairs.
No invalid bridge was found in this frozen graph packet. Its unsupported
producer remains ALL positivity => exclusion of horizontal infinity
unit-h components with positive volume order. APPROVAL is restricted
to the reduction and control, not that unproved producer, completeness,
whole affine-fibre assembly, or an ALL-positive at-most-one theorem.
