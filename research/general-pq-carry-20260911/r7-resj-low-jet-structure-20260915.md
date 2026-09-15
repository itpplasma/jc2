# R7 continuation: the actual residual algebra has growing embedding dimension

**AUTHOR PROOF, independent review pending.** This note uses the complete
R5/T9 ideal, not a different polynomial, a generic fibre, or a saturation.
Read against main 1910a598bc8958cb9edd6c4c0e58aab9cd73dca2.
The finite-colength/prefix worker is not duplicated. The result below does
not prove finite colength or (Res_j). Checker: `check_r7_resj_low_jet.py`.

## Frozen question

TERMINAL CLAIM: determine a uniform intrinsic obstruction to excessively
small presentations of the full residual algebra.
ESTABLISHED: R5 miner sections 1-3 and 8: weights 1,...,d-2,d; every row
R_e has weight e, 2d<=e<=4d-4; the coefficient eta_d of c^2 in R_(2d)
is a unit for every d>=4 at both leading roots.
FIRST GAP IN THE FINITE-COLENGTH ROUTE: the height of the actual prefix,
not the existence of its auxiliary complete-intersection comparison model.
FALSIFIER: a linear residual relation, another ordinary quadratic term,
or a vanishing eta_d at a leading root for d>=4.
FORBIDDEN INFERENCE: a fixed number of module generators implies a fixed
number of algebra generators; it does not.
CHECK: the proof by weights below and an independent symbolic expansion of
the original equation on the q_i=0 slice, including the d=3 exception.

## Theorem: the first two ordinary tangent layers, all d>=4

Let K be either characteristic-zero leading-root field, or work componentwise
in the complete etale root algebra. Put

    R=K[q1,...,q_(d-2),c], m=(q1,...,q_(d-2),c),
    I=(R_(2d),...,R_(4d-4)), A=R/I, n=m/I.

The weights are wt(q_i)=i and wt(c)=d. Then

    I subset m^2,
    (I+m^3)/m^3 = K*c^2,
    dim_K n/n^2 = d-1,
    dim_K n^2/n^3 = d(d-1)/2 - 1.                       (1)

The second equality regards the image of I in m^2/m^3, and is not an
assertion about the entire tangent-cone ideal. In particular, the first
three ordinary Hilbert-Samuel coefficients of A at the origin are

    1, d-1, d(d-1)/2-1.                                 (2)

### Proof

Every nonzero row has weighted degree at least 2d. Every variable has
weight at most d, so no constant or linear term occurs. Among ordinary
quadratic monomials, the only one with weight at least 2d is c^2:
q_i*q_j has weight at most 2d-4 and c*q_i has weight at most 2d-2.
Consequently the ordinary quadratic part of R_(2d) is eta_d*c^2,
and every later row belongs to m^3. Since eta_d is a scalar unit,
the image of I in m^2/m^3 is exactly K*c^2; multiplying a row by a
nonconstant cofactor cannot add another quadratic term. This proves the
first two assertions. The remaining assertions follow by taking the
quotients of the free vector spaces of linear and quadratic monomials.
There are d-1 linear monomials and d(d-1)/2 quadratic monomials. QED.

The unit used here is not conjectural. With k=6-8d and
k*lambda^2-3*lambda+3/8=0, R5 section 8 gives

    g=((16d-12)*lambda-1)/(4*(3d-4)),
    eta_d=(6-4d)*g^2+(2d-3)*lambda+3/4-3*g,
    Norm(eta_d)=-(d-3)*(27d^3-64d^2+48d-9)
               /(4*(3d-4)^2*(4d-3)).                    (3)

For d>=4 every denominator and d-3 is nonzero, and
27d^3-64d^2+48d-9=d^2*(27d-64)+48d-9>0. Thus the norm is nonzero.
The checker rederives eta_d from the original square equation after
q=y^d+c, A=lambda*y^(2d)+g*c*y^d-c^2/4, rather than simply accepting (3).
The symbolic identity proves the all-d assertion; the finite loop is a
regression only. It retains Norm(eta_3)=0 instead of suppressing that case.

## Consequences and hostile degrees

Any set of algebra generators of A, localized at its distinguished origin
when necessary, must span n/n^2 after subtracting their scalar residues.
It therefore has at least d-1 elements. This excludes a uniform two-generator
algebra presentation for every d>=4, and any fixed algebra-generator bound
independent of d. It does NOT exclude a finite module over a two-generator
subalgebra, a two-row companion module, or a fixed-rank relative module.
Nor does it exclude a regular sequence contained in I.

    d                    4   5   6   7   8   9  10
    dim n/n^2            3   4   5   6   7   8   9
    dim n^2/n^3          5   9  14  20  27  35  44

The proof includes the hostile d=7 case and every larger d; no extrapolation
from d<=6 is used. The b^3 pattern is not proposed: the current T9 note
`t9-resj-module-membership-20260915.md`, section 3, already records the exact
d=7 certificate b^3 not in I_7 and b^4 in I_7 at both roots. This is imported
evidence, not a certificate rerun by this checker.

The next viable structure remains a contained regular sequence or the exact
companion-module support mechanism, with all d-1 cotangent directions retained.
Equations (1)-(3) do not close their remaining height/support obligation.
