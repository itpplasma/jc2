# The two latest twisted-filling examples are rigid R1, not genuine R2

Author: GPT-6 Astra Pro, 21 September 2026.
Status: AUTHOR exact algebraic repair; independent review pending.
Source: torsion/39 section 8 at
`b50ab7193ea48f15c573f267c3386696cd49e880`, blob
`ddc665c5801ede6be2116a9eb50a8935b44540dd`.

## 1. The incorrect inference

An individual expression `q=A(p)+B(p)m` does NOT prove that the full
fixed-p singularity stratum is genuine R2. The actual distinction is

    R1: L0 = C[p]_(<=s-1),
    genuine R2: generic pair separation holds and rank_(C[p]) M_L=2.

In particular, genuine R2 needs a non-shear direction in L0. A single
non-shear affine base point q does not supply such a direction. The two
examples newly appended to torsion/39 section 8 both have s=7, r=3 and
L0=span_C(1,p,p^2). They therefore belong to R1, regardless of their
expression as twisted images of lower-degree curves.

The reported group computations may still be correct. This repair does
not audit or refute those group calculations. It removes the inference
that the experiments tested genuine R2 or support its universal abelianity.

## 2. First example: p=t^3-3t, q=(p-2)m+p

Here `m=(3/4)t^4-(3/2)t^2`. Rescaling q to be monic does not change any
of the homogeneous direction conditions or their dimensions.
The fixed singular parameters are the ordinary cusp at t=1, the higher
branch at t=-1, and the smooth branch at t=2 meeting that higher branch.
The higher branch is A4: setting z=t+1 and U=p-2=-3z^2+z^3 gives

    q = 2 + U/4 + U*(3z^2-3z^3+(3/4)z^4),
    q - 2 - U/4 + U^2 = 6z^5 + higher powers.

Thus the branch has orders (2,5). Its meeting point has q=2, not q=0
for the printed expression containing +p; this coordinate correction does
not change the geometry.

Any direction f preserving these fixed-parameter non-nodal germs must obey

    f'(1)=0,  f'(-1)=0,
    p''(-1)f'''(-1)-p'''(-1)f''(-1)=0,
    f(-1)=f(2).                                               (E1)

The third condition removes the order-three term after subtracting the
local tangent multiple of p; it is necessary for retaining the A4 branch.
All four conditions are satisfied by the displayed q itself and by target
shears A(p). On the coefficient vector of f in the basis 1,t,...,t^6,
the matrix is

    [ 0   1    2   3    4     5     6 ]
    [ 0   1   -2   3   -4     5    -6 ]
    [ 0   0  -12   0   72  -240   540 ]
    [ 0  -3   -3  -9  -15   -33   -63 ].                     (E2)

It has rank four and kernel exactly

    span_C(1, t^3-3t, (t^3-3t)^2).

Consequently even these necessary conditions already leave only the three
shear directions. Since the stratum convention in torsion/39 includes
all such target shears, its full direction space equals this kernel.
Any further intrinsic condition cannot produce a new non-shear direction.
Every direction is constant on every p-fibre: condition P fails, so this
is R1, not the pair-separated R2 branch.

## 3. Second example: p=t^3, q=(p-1)t^4+2p

Retaining the (3,4) branch at t=0 requires f'(0)=f''(0)=0.
Retaining the collapsed triple fibre p=1 requires equal values at all
three cube roots of unity. Equivalently the remainder of f modulo t^3-1
has zero t and t^2 coefficients. The direction matrix is

    [ 0   1   0   0   0   0   0 ]
    [ 0   0   2   0   0   0   0 ]
    [ 0   1   0   0   1   0   0 ]
    [ 0   0   1   0   0   1   0 ].                          (E3)

Again its rank is four and its kernel is exactly span_C(1,t^3,t^6).
The original q satisfies the conditions: its remainder modulo t^3-1 is 2.
Thus its full shear-invariant stratum is also R1. In this example the
jet annihilator can be taken as

    h=t^3(t^3-1)=p(p-1),  D=6=s-1,

which agrees exactly with the ramification-weighted equality case of
Theorem R. Also p=t^3 has cyclic monodromy, not 3-transitive monodromy;
the example cannot by itself validate the stated 3-transitive R2 theorem.

## 4. Required source correction

Replace "a curve of case (R2) by construction" and the conclusion that
these are two R2 abelianization tests by:

    These are twisted-filling examples whose full fixed-p strata are
    maximally rigid R1. They illustrate changes of complement group under
    a twisted map, but do not realize the pair-separated rank-two branch.

To certify a future genuine R2 example, give the complete non-nodal jet
matrix, a non-shear element of its kernel, and the rank-two module test.
Do not infer any of these from a decomposition of q alone. No renewed
bounded search is required by this repair; it is an intake guard for any
subsequent examples.

## 5. Reproduction

The adjacent `check_jet_weight_repair_20260921.py` checks both matrices with
exact SymPy and Fraction arithmetic, verifies their ranks and explicit
kernel bases, verifies the q jet conditions and the local order-five
coefficient, and rejects a deliberately weakened first system that omits
the higher-branch condition. These are algebraic certificates; the local
profile interpretation and full source scope still require fresh review.

## 6. General canonical-family replacement and synchronized handoff

The continuation `conductor-r2-collapse-20260921.md` proves at AUTHOR scope
that, for the actual canonical subring I retaining all finite non-nodal
local algebras and r=deg(p)>=3,

    I intersect (C(p)+C(p)q)=C[p]+C[p]q.

For a birational pair with deg(q)=s>r and r not dividing s, canonical rank
two therefore forces L0=C[p]_(<s): there is no genuine R2 branch in this
canonical family. This is an all-parameter theorem with explicit ramified,
unramified and degree-two controls, not an extrapolation from the two
examples above. It does not assert the same for arbitrary weaker jet spaces.

`conductor-certificate-dichotomy-20260921.md` then gives the certificate-or-
rigid dichotomy under primitive, unordered-triple-homogeneous monodromy, and

    delta_bad >= s-1-floor((s-1)/r)

for a nonabelian coprime member at the canonical member-transfer scope.
C/265--266 have independently reviewed that unchanged conductor member
interface. The new local-algebra theorem, generic-monodromy proof and
stronger bound still require their OWN fresh reviews. In particular, these
incoming reviews do not promote the two examples in this file or the new
reduction automatically.

`check_conductor_linear_saturation.py` has 13 passing exact tests, including
nine finite local-algebra cases; the earlier 16-test checker was also
replayed successfully. These are author-side tests, not independent review.
`conductor-rigidity-integration-20260921.yaml` records the exact file hashes,
execution receipt, review requests and proposed canonical graph/PLAN entries.
It is an integration proposal, not a second authoritative proof graph.

The previous API-uploaded version of this note ended mid-sentence in section
4. This checkpoint restores the missing end of section 4 and reproduction
section 5 from the delivered 115-line source before adding this section.
The displayed matrices and their mathematical scopes are unchanged.
