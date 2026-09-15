# R9-07 actual-source dictionary audit

Base: `main@2eee20e8262c66033c8242ba76061f175d71436d`.
Status: AUTHOR PROOF of the algebraic orbit/fibre statement below; the plane-counterexample coverage is consumed only at the exact reviewed scopes named here.

## Provenance and namespace

The reviewed node `direct-h2ii-resj-ggv-dictionary` is represented by `h2ii-family-resj-astra-20260914.md`. At its reviewed dictionary scope the full source equations are

    mu2 = xi^2,
    mu1 = mu3*xi^2,
    mu0 = -xi^4,

for either retained leading root `xi` of the family leading equation, while the corrected low-jet identities are

    mu3 = m0,
    mu2 = b = A'(0),
    mu1 = -m0*c/3,
    mu0 = b*c/3,

where throughout this packet

    m0 = q(0),
    b  = A'(0),
    c  = [y^2]A = A''(0)/2.

This deliberately avoids the historical collision between the residual-miner constant and Route-B's coefficient `c`.

The chart implication of the dictionary remains at its reviewed scope: B16 chart coverage plus the reviewed d=4 r-collapse and family reduction. This note does not infer that an arbitrary ODE solution comes from a plane Keller pair.

## Lemma 1: the actual source fixes the Route-B jet

Every actual source point in the reviewed B16 family satisfies

    b = xi^2 != 0,
    c = -3*xi^2 = -3b.

Proof. The first equality is `mu2=xi^2`. Comparing `mu0=-xi^4` with `mu0=bc/3` gives `c=-3xi^2`. Then

    -m0*c/3 = m0*xi^2,

so the `mu1` source relation is reproduced identically, including the stratum `m0=0`. No division by `m0` occurs. The leading roots are nonzero at the reviewed family parameters, so `b!=0` on every actual source point. QED.

## Lemma 2: exact weighted orbit invariant

Put

    p = 2d-1.

The corrected GGV grading gives

    wt(m0)=d,
    wt(b)=p,
    wt(c)=p-1.

Thus under the monic-preserving scaling parameter `t`

    b -> b_t=t^p b,
    c -> c_t=t^(p-1)c,

and

    psi = c^p/b^(p-1)

is weight zero on `D(b)`. Because `p` is odd, an actual source point has

    psi = (-3)^p*xi^2.

Conversely, fix one leading root `xi` and let a corrected normalized ODE solution satisfy `b!=0` and

    psi = (-3)^p*xi^2.

Set

    t = -c/(3b).

The fibre equation has nonzero right hand side, hence `c!=0` and `t!=0`. Then

    c_t/b_t = c/(t b) = -3,

and

    b_t = t^p b
        = -c^p/(3^p b^(p-1))
        = -psi/3^p
        = xi^2.

Therefore `c_t=-3xi^2`; the corrected scalar identities give

    mu2_t=xi^2,
    mu1_t=m0_t*xi^2,
    mu0_t=-xi^4.

This is exactly the reviewed source triple. The scaling is unique because `c_t=-3b_t` forces `t=-c/(3b)`.

Hence, at the ODE level only, the weighted orbit meets the reviewed source normalization if and only if it lies on this fixed invariant fibre. This converse is NOT a plane-realization statement.

## Corollary 3: weakest fixed-source ideal target

Let `I_d` be the complete corrected residual ideal in the full residual parameter ring over the leading-root algebra, and let the reconstructed elements `b,c` denote `A'(0),[y^2]A`. For each retained root define

    psi_(d,xi)=(-3)^(2d-1)*xi^2.

To exclude every ODE point which can be the normalized image of an actual B16 source it is enough, and at the reviewed chart/dictionary scope exactly necessary, to prove

    1 in (I_d, c^p-psi_(d,xi)*b^(p-1)) : b^infinity

for each remaining degree and each root separately.

Only `b` is localized. Since `psi_(d,xi)!=0`, the fixed-fibre equation itself forces `c!=0` after localizing at `b`. In particular neither `m0` nor `c` is separately inverted, so the `m0=0` source stratum remains.

For the B16 family, the already reviewed small-degree work removes the previously settled low degrees; the uniform unresolved source-fibre obligation begins at `d>=5`. Those small-degree inputs are not reproved here and no finite computation is extrapolated.

## Necessary coverage versus converse

The logical directions used downstream are:

1. actual B16 counterexample
2. reviewed chart/family/r-collapse/source-dictionary image
3. corrected ODE solution with `b=xi^2,c=-3b`
4. fixed invariant fibre above.

The reverse implication from step 4 to step 1 is neither needed nor asserted. Lemma 2 supplies only the equivalence between a corrected ODE weighted orbit on the fixed fibre and an ODE representative satisfying the source triple.

## Falsifiers and retained strata

This checkpoint is falsified by any one of:

- a reviewed source equation with a different sign or scalar in `mu0,mu1,mu2`;
- a legal leading root with `xi=0`;
- a different scaling weight for `b` or `c`;
- an actual B16 source point not covered by the reviewed chart/dictionary implication.

Retained explicitly: both leading roots, `m0=0`, `m0!=0`, every coefficient-zero stratum of the residual ring, and points at which later relation matrices drop rank.

## PERSISTENCE DECISION

FOLLOW THROUGH. The fixed-source dictionary survives the audit. Next executable step: split the exact fixed fibre into `m0=0` and `m0!=0`, first test the unregistered scaling-quotient finiteness premise against the registered residual-module theorem, then attack the fixed value in the quadratic-cover/differential system rather than arbitrary `psi`.
