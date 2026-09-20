# The nonmonic valuation surface and its exact volume form

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.**
Initial synchronized main: `1065c75372db9dd85f0a9ff4d1984dbafe67debe`.
Prewriting synchronization: `c4b2a8f4e09efd39a45d19d6a9c037c6a9ad3914`.
The new odd-pole Luna review and concurrent branch/semigroup work were
read and preserved. No CAS, independent review, or gate receipt is claimed
by this author. Only this note is changed.

## 1. Exact input audit

Work in B=C[x,y] with the FIXED injective substitution

    x=z^-2, y=z^-3+z+z^6w, v=ord_z,
    H=y^2-x^3-2x, K=xH-1,
    L=xK^2, U=yK^3, V=yHK, W=yH^2,
    S=A_v={f in B:v(f)>=0}=C[H,K,L,U,V,W].                (1)

The normal-basis/generator result is an input from the nonmonic and
odd-pole notes, now carrying the paired odd-pole Luna review. Its exact
scope is all polynomial support, not a finite box. The basis monomials
x^i y^j H^ell K^a have j=0 or 1 and i*ell=0; their exact values are
-2i-3j+2ell+a. Fixed a and value determine the remaining indices by
parity, while distinct a have independent initials (2w)^a. This is why
coefficient cancellation cannot invalidate membership in (1).

The supplied relation list is not assumed to be a presentation ideal.
Every use below is an identity of the original source polynomials. S is
normal: it is the intersection of the two integrally closed rings B and
the valuation ring in their common field. Finite generation is supplied
by (1). At this point there is NO P,Q, target map or actual retained prime.

## 2. Three mechanisms and their exact outcomes

### A. The complete valuation filtration and a linear Poisson obstruction

The known associated graded is C[z,w], with initial W=z and V=2w.
For f=z^a f_a(w)+higher and g=z^b g_b(w)+higher, direct use of the
source volume gives the leading candidate

    J(f,g)=-1/2 z^(a+b-4)
              [a f_a g_b'-b f_a' g_b]+higher.            (2)

If the bracket in square brackets vanishes, (2) is not an equality of
orders; the next terms must be retained. In particular a=b=0 kills it.
The formal regular chart functions w,z^4/2 satisfy the required volume
equation, but have not been lifted to S. A polynomial associated graded
does not perform that lift.

One proposed repair is a linear functional separating 1 from every
Jacobian J(S,S), after all negative valuation orders cancel. The theorem
below falsifies this repair exactly:

    1 belongs to span_C{J(f,g):f,g in S}.                 (3)

In fact six summands suffice. This does NOT supply one pair with J=1.
Verdict: linear Poisson/volume separation fails; single-pair cancellation
and decomposability remain open.

### B. All target moments of the explicit period

Use the reviewed functional

    Lambda(F)=2[z^2] integral_0^(z^-3+z) F(z^-2,s) ds.

It vanishes on every even-in-y source polynomial. Thus the actual pair

    P_*=L=xK^2, Q_*=H                                    (4)

satisfies Lambda(P_*^a Q_*^b)=0 for ALL a,b>=0, and its boundary image
is nonconstant. Section 4 proves that it is quasi-finite of degree six
and that S is its full finite normalization. Its exact failure is

    J(P_*,Q_*)=2yK(3K+2),                                (5)

which vanishes on actual source curves. The weighted-period identities
therefore cannot by themselves exclude all pairs in this specific S.
The odd-pole diagnostic correctly catches the earlier control06, but
does not catch (4). Verdict: retain periods as necessary tests; their
sufficiency for the present algebra is falsified.

### C. Construct the actual surface before testing a target pair

Let Y=Spec S. The theorem below derives its source open, boundary,
smoothness and canonical divisor directly. It also derives, rather than
assumes, how Y embeds into the actual finite normalization of ANY
hypothetical Keller pair in S with nonconstant boundary image.
This is the chosen mechanism. It gives a concrete source adapter and
simultaneously shows why exactness of the extended source volume cannot
be the final obstruction. It does not prove that the single-pair volume
equation has or lacks a solution.

## 3. Surface and exact-volume theorem

**Theorem.** For S in (1), the natural map X=Spec B -> Y is an open
immersion, Y is smooth affine, and Y minus X is one smooth affine line E.
Moreover

    Pic(Y)=Z[E],  O(Y)^*=C^*,  div_Y(dx wedge dy)=3E.       (6)

Despite (6), dx wedge dy is globally exact on Y. Consequently there
exist six elements a_H,a_K,a_L,a_U,a_V,a_W in S such that

    1=sum_(G in {H,K,L,U,V,W}) J(a_G,G).                  (7)

**Source open and boundary.** On D(H), x=(1+K)/H and y=W/H^2; on
D(K), x=L/K^2 and y=U/K^3. Thus

    S_H=B_H, S_K=B_K, X=D_Y(H) union D_Y(K),

since H and K have no common zero on X. The complement is the reduced
set H=K=0. Set

    A=(1+K)^3+2(1+K)H^2+H^4.

The exact relations needed are

    W^2=HA, WV=KA, HL=K^2(1+K),
    V^2=(1+K)^2L+H^3K^2+2(1+K)HK^2,
    VL=(1+K)U.                                          (8)

At H=K=0 these imply W=0, L=V^2, U=V^3. The residue map V->2w
shows there is no additional reduced equation on V. Hence E=A1_V.

**Smoothness, including V=0.** At every point of E, A and 1+K are units.
Equations (8) give H=W^2/A and K=WV/A. They then express L in terms
of V,W,H,K and U=VL/(1+K). At E's point V=v_0 the maximal ideal is
therefore generated by W,V-v_0. The local dimension is two, so Y is
regular there. It is already smooth on X. The reduced E is locally W=0.
The rational root chart defines an algebraic map A2_(z,w)->Y because
every generator in (1) polynomializes. On its axis, V=2w+O(z), W=z+O(z^2),
so this map is etale at every axis point and covers all of E.

**Divisors.** The source volume is nowhere zero on X, and its pullback
is -2z^3 dz wedge dw. The just-proved etale axis calculation therefore
gives its divisor 3E, including the point V=0. Since X is factorial,
every divisor class of Y is represented by a multiple of E. If a
nonzero multiple were principal, the rational defining function would
restrict to a unit on X, hence a constant; its divisor would be zero.
Thus Cl(Y)=Z[E]. Smoothness gives Pic(Y)=Cl(Y). Similarly every unit of
S is a unit of B, proving the units assertion. In particular Y is NOT
an affine plane, despite its polynomial associated graded.

**Exactness.** Define the ORIGINAL polynomial

    R_0=(3/5)xy-(8/5)yH,
    alpha=x dy-dR_0.                                    (9)

Alpha is regular on X. In the root chart the entire negative part of
R_0 is (3/5)z^-5-z^-1, independent of w. The negative part of x dy
is (-3z^-6+z^-2)dz, exactly its derivative. The remaining terms are
polynomial in z,w; hence alpha pulls back regularly at every axis point.
Etale descent, or the absence of divisorial poles on the smooth Y,
makes alpha a global regular one-form on Y. Now d alpha=dx wedge dy.

Because Y is smooth affine, global regular one-forms are Omega^1_(S/C).
This module is generated by dH,dK,dL,dU,dV,dW. Expressing alpha as
sum a_G dG and differentiating proves (7). This is a finite-existence
proof; explicit coefficients a_G have not been computed. QED.

## 4. An exact finite-normalizer control for the same surface

For (4), a fiber with H=q satisfies

    q^2 x^3-2q x^2+x-P_*=0,
    y^2=q+x^3+2x.                                       (10)

The first polynomial is cubic for q!=0 and linear for q=0, never zero
identically. Thus every source fiber is finite. The generic field degree
is six: C(x,H)/C(L,H) has degree three, and adjoining y has degree two
because y^2=H+x^3+2x is not a square in C(x,H).

Every generator of S is integral over C[L,H]. First K obeys the monic
equation K^3+K^2-HL=0. Equations (8) make W,V integral after K, and

    U^2=HK^6+L^3+2LK^4                                  (11)

makes U integral too. Therefore S is finite over C[L,H]. Normality and
the common fraction field prove it is exactly the integral closure.
The finite normalization of this polynomial source is thus the SAME Y,
with actual missing E and E->target given by (L,H)=(V^2,0).
Every point of H=0 is an actual nonproper value: use z->0 and fixed w
in the displayed root chart. There are no others, since the full missing
boundary has already been computed. Its nonproper curve is one line.

Equation (5) follows by differentiating K=xH-1. In particular this map
has critical curves inside X, unlike a Keller map. Along E, v(J)=-2;
its actual transverse target index is therefore 2, and E has curve
degree 2 over H=0. The chart volume exponent 4 is NOT that index here.
This is a degree-six non-Keller normalization control, not a JC2 example.

All moments in Section 2B vanish by parity, without a finite cutoff.
For the particular actual fiber P_*=0, its reduced source components
are x=0 and K=0. On x=0 the form H_ab dx restricts to zero. On the
normalization of K=0, an even-in-y multiplier has an odd-in-z y-primitive;
multiplication by dx=-2z^-3 dz cannot produce a z^-1 term. The resulting
Laurent form has no finite poles on C*, so residues at BOTH ends vanish.
Thus this entire fiber passes these branchwise tests. No statement is
made about every translated fiber or about source-labelled filling.

## 5. The adapter for a hypothetical Keller pair in S

Suppose now P,Q in S have J(P,Q)=1 and at least one restriction to E is
nonconstant. They define F_Y:Y->A2. Its Jacobian divisor is exactly 3E
by (6), so its restriction to X is etale. A positive-dimensional fiber
cannot meet X and cannot be E, whose image is nonconstant. Hence F_Y
is quasi-finite.

Let S_F be the actual finite normalization of C[P,Q] in C(x,y).
Every s in S_F lies in B, since B is normal, and in the valuation ring,
since that ring contains P,Q. Thus S_F is contained in S. The induced
map Y->Spec S_F is quasi-finite and birational, hence an open immersion
into that normal surface. This derives an actual source adapter; it is
not an assumption that S itself is finite over C[P,Q].

Since E=A1 and its target restrictions are polynomials, at least one
nonconstant, E->A2 is finite onto its image. Its image in Spec S_F is
therefore a closed missing divisor, with transverse index 4. Other
missing components may lie outside Y. They and their retained primes
have not been constructed or discarded.

**FIRST UNSUPPORTED IMPLICATION:** the single exact-wedge equation
dP wedge dQ=dx wedge dy on Y forces both restrictions P|E,Q|E to be
constant. No argument for this assertion was obtained. Equation (7) and
the moment conditions do not prove it. A pair violating it would be an
actual polynomial Keller counterexample; (4) does not violate it because
of its explicit source critical divisor.

## 6. Mandatory controls and uncovered scope

| Control | Filtration / moments / surface mechanism |
| --- | --- |
| Note156 positive polynomial control | Its global Jacobian is nonconstant; another valuation is not automatically (1). No negative local claim is imposed. |
| Reviewed nonmonic control06 | Lies in this S; ordinary curve agreement does not give J=1. The odd-pole moment diagnostic still detects it. |
| Localized J=1 and B_* | Can satisfy formal volume laws; rational targets need not lie in S. Neither the source open nor the units argument is transplanted to them. |
| Coherent x^r y^s-y shadows | Finite/coherent normal solutions do not turn the formal map in 2A into two elements of S with exact J=1. |
| F_m/G_N | Non-Keller; G_N may contract curves. No finite-map or exact-wedge hypothesis is inferred. |
| Cyclic/separate-cyclic nodes | Local compatibility is preserved. This note derives an algebraic source open, not labels from anonymous cover blocks. |
| Cubic/unibranch cusps | No two-cycle is inferred from a cusp. The period calculation in 4 uses its explicit normalized source components only. |
| Boundary-unit surfaces | A boundary and nontrivial divisor class are compatible with an affine-plane open; (6) is no contradiction by itself. |
| Triangular automorphisms | Cannot have both coordinates in S, as their polynomial inverse would put x in S despite v(x)=-2. |
| Multiboundary non-Keller control | Its other primes are retained at their own scope; one S does not combine them into a source record. |
| Blind all-K period family | Demonstrates why vanishing at one end is insufficient; (4) gives an independent exact blind algebra and specified whole-fiber test. |
| Non-Morse deleted A1 x G_m germ | Its localized source and critical-axis deletion do not supply X=Spec B in the theorem. |
| Semigroup-gap source-line families | Their signed coordinates have not been identified with (1); their exceptional gaps and marked critical values are not removed. |

The theorem covers all points of this E, including V=0, and the entire
original source. It does not cover arbitrary positive jets, other e,
multiple key stages, all other missing divisors, target infinity, every
retained/missing collision, branch-switch data, or the remaining full
normalizer. Ramified-cycle and low-cost-quadratic results retain their
own source hypotheses and are not applied to the non-Keller control.

Finite Luna tasks: verify (8), (11), the two localizations and E-local
regularity; expand (9); replay (5), (10) and the residue calculation;
optionally produce the six coefficients in (7) by exact module membership.
That last computation supplies a linear-span certificate only. Review the
quasi-finite/open-immersion step in Section 5 separately. No larger degree
box, theorem search or promotion is requested.

NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE
