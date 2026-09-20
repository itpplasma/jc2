# Hermitian orbit exclusions and finite refinements

AUTHOR PROOF; independent review pending. Sol-low discovery with controller
derivation and exact checks. Source pin: `eae8d02e`; integration follows
`618e17f3`. The source Euler adapter C/31 remains author evidence.

## Two refinement lemmas

Let Omega -> Lambda be an equivariant surjection of transitive finite G-sets.
Every fiber has the same size k. For any meridian a, write f_O and f_L for
its fixed-point counts. A fixed point upstairs maps to a fixed point below,
so f_O <= k f_L. Consequently

    |Omega|-3 f_O >= k (|Lambda|-3 f_L).                 (1)

Thus a quotient action whose Euler lower bound exceeds one excludes every
transitive refinement as actual canonical-quartic Keller monodromy. This
uses C/31 and d<=f_O; it does not assert that the quotient itself is a
plane-source complement cover.

There is a separate rational C4 refinement lemma. Let H<=K<=G be finite
index and let chi:K->Q be nonzero and vanish on all ambient conjugate
meridians belonging to K. Then chi restricted to H remains nonzero and
vanishes on every such meridian in H. To see nonvanishing, choose g in K
with chi(g)!=0; some positive power g^n lies in H, and chi(g^n)!=0.
Therefore a rational all-half-twist obstruction for a quotient action
excludes every transitive refinement, including when (1) gives no bound.

## Hermitian projective strata

Let W be a nondegenerate three-dimensional Hermitian space over F_(s^2).
Suppose an action of B4 preserves its form and a standard meridian acts
as a reflection with eigenvalues 1,1,lambda, where lambda!=1 has norm one.
This applies to a unitary reduced Burau specialization with lambda=-t
when these stated hypotheses hold. No generic-form specialization or
finite-image theorem is assumed implicitly.

The fixed plane and exceptional eigenline are orthogonal and nondegenerate.
The eigenline is anisotropic. The following exact counts hold:

    projective stratum      size                   meridian fixed
    isotropic               s^3+1                  s+1
    anisotropic             s^2(s^2-s+1)            s^2-s+1.

For completeness, diagonalize the Hermitian form. In dimension d let a_d
be the number of zero-norm vectors including zero, and b_d the number
with one specified nonzero norm. The norm map on the field has one zero
preimage and s+1 preimages of each nonzero value. Hence

    a_1=1, b_1=s+1,
    a_(d+1)=a_d+(s^2-1)b_d,
    b_(d+1)=(s+1)a_d+[1+(s-2)(s+1)]b_d.

Evaluating at d=2,3 and dividing nonzero-vector counts by s^2-1 gives
s+1 isotropic points in the fixed plane and s^3+1 in W. The full fixed
projective locus consists of that plane's points AND the exceptional
eigenline. Thus its anisotropic fixed count is s^2-s+1, not s^2-s.
Subtracting isotropic points from all projective points gives the table.

The two Euler differences are

    isotropic:   (s-2)(s+1)^2,
    anisotropic: (s^2-3)(s^2-s+1).

If the projective image is transitive on the entire indicated stratum,
every transitive refinement is excluded by (1) for isotropic s>=3 and
anisotropic s>=2. In particular this covers any vector orbit projecting
onto that stratum, without requiring a whole norm fiber to be one orbit.
Preservation of the form alone does not prove projective transitivity.

For comparison the nonzero norm vector fibers have size s^2(s^3+1) and
meridian fixed count s(s^2-1); the nonzero isotropic vectors have size
(s^3+1)(s^2-1) and fixed count (s+1)(s^2-1). These yield the same exclusions
when those entire vector sets are transitive orbits.

## The small-field Burau boundary

For s=2 the isotropic projective count is degree nine with three fixed
points; its Euler difference is zero. For the actual reduced Burau matrices
over F4 with primitive parameter t, the action is nevertheless excluded.

Write F4=F2[w]/(w^2+w+1), t=w. The matrices are

    M1=[w,1,0; 0,1,0; 0,0,1],
    M2=[1,0,0; w,w,1; 0,0,1],
    M3=[1,0,0; 0,1,0; 0,w,w].

For column vectors an invariant Hermitian matrix is

    H=[1,w,0; w^2,1,w; 0,w^2,1],  det(H)=1,
    Mi^* H Mi=H.

For the right-row convention used by Fable, the form matrix is H^-1:
Mi H^-1 Mi^*=H^-1. The nine isotropic projective points carry a labelled
action simultaneously conjugate to the reviewed C/24 modulus-three action

    a(x,y)=(x,y+x), b(x,y)=(x-y,y), c(x,y)=(x,y+x-1).

The accompanying checker verifies the right-row conjugacy directly over
Sage's finite field, testing all 27 labelled intertwining identities.
Field conjugation treats the other primitive parameter t=w^2.

C/24 and its independent review C/25 give a nonzero rational character of
the degree-nine stabilizer killing all contained half-twists. The second
refinement lemma therefore excludes every transitive vector orbit above
this projective action too. This small-field exclusion needs neither
C/31's local singular counts nor the repaired C/30 peripheral transport.

## Verification and remaining scope

Run `sage research/frontier-global-20260920/C/check_hermitian_euler.py`.
The checker enumerates vectors over finite fields for s=2,3,4,5, counts
norm and fixed loci independently of the displayed formulas, and includes
a mutation guard against omitting the exceptional eigenline. It also
checks the small-field right-row form and labelled conjugacy. These exact
runs test the formulas and certificate, not their universal geometric
applicability or projective orbit fullness.

This excludes full Hermitian projective-stratum actions and their finite
refinements at the stated scope. Arbitrary proper projective suborbits,
degenerate forms, and nonsemisimple t=-1 reflections remain outside the
argument. No classification of finite Burau images, universal B4 exclusion,
or unrestricted JC2 proof follows.
