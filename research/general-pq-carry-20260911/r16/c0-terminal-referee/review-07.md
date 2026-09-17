# R16-C0 review 07 — U5 rectangular reduction and marked (2,3) closure

Date: 2026-09-17. Controller baseline: `ac3fb702850ee72de56b0bdd9f344ddfc7868883`.

## Scope

All producer branches explicitly named in the controller contract are unchanged from checkpoint 6. The live repository nevertheless has two substantive adjacent publications that directly attack checkpoint-6 blockers: U5 positive-weight cancellation at `c41e72f079b67e90e7397ef42b6a97731115baec` and one-shot marked ramification at `4e9c1bfc0beec02d30c1c3f14ffeded3f65d8566`. Main also advanced to `1e72d05626576b0cdf9a91815dee31803e9c803c` by a PLAN-only provenance commit.

## U5 hostile reconstruction

INDEPENDENT-PASS: for a non-affine plane Keller pair, a target power cancellation at any strictly positive weight exists iff it exists at ordinary total weight, equivalently iff the ordinary component degrees divide in one direction. The forward direction uses the already independently passed U3 PW theorem; the reverse direction is the homogeneous top-Jacobian/Euler calculation.

INDEPENDENT-PASS: outside the triangular/divisible case, all positive faces have one coherent reduced exponent pair and glue to a single polynomial boundary root `H`. Writing `P=H^r+U`, `Q=beta H^s+V`, direct differentiation gives the exact full defect

    J(P,Q)=H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V).

The nonlinear mixed bracket is retained; `H` is not treated as a coordinate.

INDEPENDENT-PASS: the radial fixed-P coefficient calculation yields the all-index algebraic exactness hierarchy. Its first coefficient gives

    d*h*A' - 2*h'*A = d*h,

with `A` polynomial. Pole orders and degree comparison force at most two distinct ordinary leading lines; in the two-line case their multiplicities are unequal.

INDEPENDENT-PASS: for a coprime unequal positive weight `(a,b)`, a nonmonomial Keller face forces, after exchange, `a=1` and

    alpha*x^u*(y-c*x^b)^n,  u!=n.

The explicit polynomial shear `(x,y)->(x,y+c*x^b)` strictly lowers both ordinary component degrees at this guarded face. No degree claim is made for arbitrary source automorphisms.

INDEPENDENT-PASS: a degree-minimal hypothetical nonautomorphism therefore reduces by explicit legal moves to the rectangular form

    P=(x^u*y^v)^r+U,
    Q=beta*(x^u*y^v)^s+V,

with `u,v>0`, `u!=v`, coprime `r,s>1`, and literal lower rectangular supports. The surviving equation is

    H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa.    (RNS)

OPEN: no proof excludes all polynomial solutions of RNS. A full solution would itself be a polynomial Keller pair with nondivisible ordinary degrees and hence a genuine counterexample by the polynomial-automorphism degree theorem. Thus U5 sharpens the universal positive-move problem to an original-ring polynomial equation but does not close JC2.

CONDITIONAL: once universal positive cancellation or RNS exclusion is supplied, U5's recorded source/target moves terminate and its explicit inverse assembly proves all four identities separately.

## Marked-ramification hostile reconstruction

INDEPENDENT-PASS at exact surface scope: for square-free `T` of degree at least three, there is no constant-bracket pair on

    B_T=C[q,w,r]/(q^2 r-T(w))

with maximal weights `(2,3)`.

The decisive full-mate coefficient identities are

    R*c1=3*(b^2-gamma)/8,
    g3=(b^3-3*gamma*b)/16+R^2*K,
    g3'=kappa*R/2,

with `gamma!=0` and `gcd(R,T)=1`. A repeated root of `R` of multiplicity `m>=2` would force `ord(g3')>=2m-1`, contradicting the last identity's exact order `m`. Hence `R` is square-free. For `D=-8g3`, each root of `R` is a double zero of `D^2-1`, all remaining zeros are simple, and only two simple zeros remain by degree count. Every root of square-free `T` is one of those simple marked zeros, so `deg T<=2`.

The theorem does not close the original two-root surface: its Chebyshev scalar stratum remains, as do other maximal weights. It is therefore a scoped surface exclusion, not positive JD or arbitrary-plane coverage.

## Exact execution and terminal compositions

Checkpoint 7 independently executed 41 exact SymPy assertions: 30 U5 unequal-root certificate identities, five concrete RNS defect identities, one marked coefficient syzygy, and five repeated-root valuation calibrations; all passed. The producer-reported U5 636-assertion and marked-ramification 601-assertion suites were read but not replayed wholesale. No whole-repository gate or formal build was run.

The requested terminal compositions remain OPEN: U3/U4 still lack static arbitrary-plane coverage and positive JD; G1 lacks universal finite-end unramifiedness; D1 lacks global normalization stability/unit different; P3 lacks global attachment impossibility plus guarded exhaustion; HC3/U4 still leave the original two-root/composite residual regimes; X3 still has no actual bracket-one pair. U5 creates an additional direct plane route whose sole sharp blocker is RNS.

OPEN