# R30 frontier — a changed-partition Hermite cokernel at order six

20 September 2026. **DISCOVER/FALSIFY; EXACT-COMPUTATION-SCOPED.** This is a
small result for the Hermite-absorption gap. It does not change PLAN or the
proof graph, and JC2 remains open.

## Frontier packet

**TERMINAL CLAIM.** In the literal normalized q=3, ell=0, r=2 packet with
opposite-face partition [2,2,1,1], the legal simultaneous-g5 control
from R30 note 30 has a nonzero order-six residual difference between its two
double-root branches. Consequently an added order-six native band constrained
to be constant cannot absorb both residuals. An order-six band of degree one
does interpolate them, so this is a degree-zero cokernel certificate only.

**ESTABLISHED INPUT.** Freeze origin/main at
50cd171e07a0998f36b6d0c71d1b97f9ccca5188. Use the literal packet bands

    A0 = u^2 (u-1)^2 (u^2+p),       B0 = b u(u-1),
    C0 = c0+c1 u+c2 u^2-2(p+1)u^3+4u^4-2u^5,
    D0 = d0-bu,
    E0 = u^4-2u^3+(p+1)u^2-(c2-2p)u-(c1+p),

on the exact legal slice

    f(p)=9p^3+13p^2-9p-1=0,
    b^2=-2p^2(p+1)^2(p+2),
    c0=-p(p+1)^2(p+2)/2,
    c1=-p(p^2+2p+2),
    c2=p(3p^2+7p+10)/2,
    d0=b(p^2+2p+2)/2.

The root-separation factors and leakage are nonzero on this slice; in
particular lambda=d0-b=b*p*(p+2)/2 is nonzero. The independent contact
replay gives g0=...=g5=0 at u=0,1, so both contacts are exactly six.

**FIRST GAP.** There is no established native-source theorem saying that the
next order-six band has degree zero after the earlier row equations. If its
degree is at least one, the two-root value map is surjective and this
cokernel vanishes. Thus this calculation does not provide a source-uniform
absorption gap.

**FALSIFIER.** A legal point on the displayed slice with

    17774 p^2 + 33505 p - 1614 = 0

would make the constant-band obstruction vanish. Exact gcd computation rules
this out modulo f. A legal degree-one order-six band is instead an explicit
Hermite survivor of this test, with values determined by the two residuals.

## Actual residual vector

The exact Hensel replay of the literal packet gives

    g6(0) = -(17932 p^2 + 33831 p - 1585)/108,
    g6(1) = -(158 p^2 + 326 p + 29)/108,

and, as an additional later-row check,

    g7(0) =  b(4709 p^2 + 783 p - 16070)/24,
    g7(1) = -b(2997 p^2 + 6394 p + 569)/864.

The order-six residual difference is therefore

    g6(0)-g6(1)
      = -(17774 p^2 + 33505 p - 1614)/108.             (1)

For a hypothetical new band s^6 R(u), the smooth newest-band identity is

    delta(g6 at rho) = (4-6) R(rho) = -2 R(rho).

The degree-zero evaluation matrix at the two marked roots is the column
(1,1)^T; its left-null vector is (1,-1). Applying it to the forced
correction data gives exactly (1), which is nonzero because

    gcd(9p^3+13p^2-9p-1, 17774p^2+33505p-1614) = 1.

Thus no constant R solves both order-six equations. For a linear band
R(u)=r0+r1u, the evaluation matrix at 0,1 is
(1 0; 1 1), of determinant one; choosing

    r0 = g6(0)/2,
    r1 = (g6(1)-g6(0))/2

does solve both equations. This is the precise degree boundary; it is not a
dimension-count argument.

The resonant critical values on the same control are distinct,

    K0-K1=(45p^2+95p+16)/12,

with gcd one against f. The changed partition therefore also falsifies
the shortcut that simultaneous early contacts must lie on one critical-value
fiber.

## ell=0/1 and neighboring partition controls

The frozen R24 multiple-root checker returns 36/36 exact checks PASS for the
weighted ell=0,1 chains and the sharp (e,ell,q)=(2,1,3) control. The frozen
R30 controls replay as follows:

    check_three_root_confluent_hermite.py          PASS
    check_q3_two-two-two_next_contacts.py          PASS
    check_triple_root_3_3_Bzero_coupling.py        PASS
    check_triple_root_3_3_nonzero_B_accounting.py  PASS
    check_four_two_allocation_ledger.py            PASS

The interpretation is deliberately narrow. In [2,2,2], the literal
zero-band branch leaks at g3=lambda, while nonzero B0 can retain later g5
strata. In [3,3], the two triple roots are singular critical graphs rather
than smooth Hermite nodes; the B=0 coupled k2 certificate and the nonzero-B
allocation ledger are separate controls. In [4,2], only the double-root
branch is smooth, so there is no two-node Hermite cokernel to apply across
the fourfold root. None of these controls supplies the missing native degree
adapter.

## Scope and nonclaims

This note establishes one exact changed-partition residual vector and one
degree-zero left-nullspace obstruction. It does not establish a
critical-point-free source, a Keller pair, a uniform q=3 theorem, the
ell=1 native source bridge, or unrestricted JC2. The displayed legal control
itself has contacts 6+6<24, so it is a falsifier of a g5-only emptiness
claim, not a survivor of the full polar budget.

The first unsupported implication is exactly:

> later native order-six coefficient support in every legal q=3,
> ell=0,1 source is degree zero (or otherwise has an explicit cokernel
> containing the residual vector).

Without that support statement, the Hermite absorption route remains open.

## Verification

    python3 research/r30-general-polar-rules/frontier-hermite-absorption-20260920/check_2211_constant_band_cokernel.py
    python3 research/r24-common-prefix/check_multiple_root_leakage_jet_filter.py

Only this note and its companion checker are new files; PLAN, the proof graph,
and frozen inputs were not edited.
