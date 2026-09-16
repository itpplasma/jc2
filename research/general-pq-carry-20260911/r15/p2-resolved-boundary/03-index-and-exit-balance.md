# All resolved zero-fibre indices and the finite-image exit balance

2026-09-16. AUTHOR-PROOF; independent review pending. Same fixed X as note 01.
The formulas below are unbounded statements, not extrapolations from a finite
search. They do not establish an impossible global boundary configuration.

## 1. Complete local index calculation

Let E be a component of g^*(0) with multiplicity m>0. Near D its support is SNC.
At a corner with another zero-fibre component C of multiplicity n>0, there are
analytic local coordinates u,v in which

    E={u=0}, C={v=0}, G=u^m v^n.

A nonvanishing unit has been absorbed by an analytic m-th root; this is a LOCAL
operation and asserts no global algebraic root. The saturated foliation is

    m v du+n u dv=0,

represented by n u partial_u-m v partial_v. Its transverse/tangential eigenvalue
ratio on E, and hence its Camacho-Sad index, is exactly

    CS(E,C)=-n/m.                                      (I1)

At a smooth point of the zero-fibre support the saturated foliation is du=0 and
is nonsingular. In particular a corner of E with a g-horizontal boundary
component has index ZERO, unless another zero-fibre component is present; the
latter triple point is excluded by the chosen SNC condition.

Thus every singularity on E relevant to this sum is accounted for. There are
no saddle-nodes on this resolved fibre support. The same local calculation
applies to a pole fibre by using 1/G. A zero component and a pole component
cannot meet on a surface on which g is a morphism.

## 2. What the global sum actually says

Since g^*(0) is a fibre, it has intersection zero with E. Therefore

    m E^2 + sum_(C != E) m_C (C.E)=0,
    sum CS(E,C)=E^2.                                   (I2)

This also proves the Camacho-Sad sum directly in this first-integral situation.
It is the same identity as the fibre intersection equation, not a second
independent numerical inequality. Its extra usefulness compared with a
calculation that had not tracked the transverse multiplicities is real, but it
cannot be counted twice after the complete multiplicity vector is already known.

In the reduced-d setting of note 02, all affine strict zero components have
multiplicity one. Put c_E=sum_(affine strict C)(C.E), and for every boundary
neighbor B put m_B=ord_B(G). Such a neighbor is either in the zero fibre
(m_B>0), or g-horizontal (m_B=0). Then

    m_E E^2+c_E+sum_(B adjacent E) m_B=0.               (I3)

The familiar upper bound E^2<=-c_E/m_E follows. No opposite bound occurs in the
local index classification: -m_B/m_E is not restricted to a fixed finite set
without an independent restriction on the adjacent multiplicities.

## 3. A joint constraint using BOTH P and Q

Now let E be a selected noncontracted finite-image boundary component with
m_E=a_E=e, as in (D6). Subtract (I3) from boundary adjunction (D5). This gives

    sum_(B adjacent E) (a_B-m_B)=c_E+val_D(E)-2.        (I4)

This is a canonical/fibre exit identity on the actual source, not on the affine
finite normalization and not on an auxiliary covering surface.

In particular, if c_E>=2, at least one adjacent component satisfies

    a_B-m_B>0.                                        (I5)

Indeed val_D(E)>=1 and the right side of (I4) is positive. Consequently a
configuration in which all adjacent canonical labels obey a_B<=m_B is
IMPOSSIBLE. This is a scoped exclusion, not proof that all configurations have
that property.

When E is a boundary leaf, write B for its sole neighbor and t=-E^2. Then

    m_B=e t-c_E >=0,
    a_B=e t-1,
    CS_infinity=-m_B/e.                               (I6)

If B is g-horizontal, these specialize to

    e divides c_E, t=c_E/e, a_B=c_E-1, CS_infinity=0.  (I7)

If B is a zero component, (I6) gives all the necessary arithmetic possibilities
as t varies with e t>c_E. In either case gcd(e,a_B)=1 AUTOMATICALLY. Thus the
adjacent-label coprimality imposed by the actual blowup tree gives no extra
contradiction in this leaf calculation: a_B is already -1 modulo e.

## 4. Why free finite-target blowups are not a solution

For a blowup at a point on r=1 or r=2 boundary components, let c be the sum of
multiplicities of the strict zero-fibre branches through the point. Put
b_i=a_i-m_i. The new component has

    b_new=sum b_i+2-r-c.                               (I8)

This follows from the canonical pullback formula and the order of a total
transform of G. In particular, starting with b_i<=0, a smooth-boundary blowup
centered on a strict zero branch has b_new<=0, as does a node blowup. An
unmarked smooth-boundary point with no such branch instead gives b_new=b_i+1.

Minimality can forbid the latter operation when it is unnecessary for ALL the
fixed maps and the fixed source model. It does not forbid it merely because
it is unnecessary for g alone. Base points of P,Q or of the comparison with
the original P2 may still force it. No deletion of a positive exit is justified
without checking that entire model contract.

## 5. Next decisive test

The upper-bound argument will be tested on a family whose resolution is forced
by genuine base points, with no arbitrary extra blowups. The test must retain
U=A2, a genuine polynomial Keller frame, reduced polynomial d, m_E=a_E>0,
and all finite affine zero branches. It must also state separately whether E
maps to a finite target curve. That last property may not be silently inferred
from the equalities m_E=a_E or from the index sum.

Primary context: Camacho-Sad's index theorem for invariant curves; compare
J. V. Pereira, Closed Meromorphic 1-Forms, 2024,
https://doi.org/10.1007/978-3-031-52481-3_9 . The local and global identities
needed here were derived above; no unverified theorem from a compactification
paper is being used to close JC2.
