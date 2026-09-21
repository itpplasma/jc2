# Exact controls and the first failed stronger implication

21 September 2026. AUTHOR controls; not independent mathematical review.

## 1. A scalar record that prevents a false arithmetic closure

The claim that the existing scalar local-degree, finite-axis, cap, Euler,
genus, planar-orbifold and signed-determinant conditions are incompatible
already for trigonal T=2 is FALSE. The following single exact record satisfies
the raw system implemented by validate_record in check_collision.py:

    p=3, q=8, L=11, mu=528, M=244, d=284;
    intrinsic pairs (2,3),(2,9), two ordinary nodes;
    no inherited cones; missing (H,e,A) triples:
    (1,10,1), (1,10,1), (13,142,1), (15,82,2).

The last two quotient points are assigned to the second cusp; the first
cusp is smooth on every missing source pair. Each canonical equation
is e*A=11*H-1. There are three regular added caps and one order-two cap.

The local degree/defect table, in the order of those four caps, is

| cap | (2,3): degree, defect | (2,9): degree, defect |
|---|---|---|
| 1 | 15,5 | 18,8 |
| 2 | 15,5 | 18,8 |
| 3 | 213,71 | 234,92 |
| 4 | 123,41 | 135,53 |

Thus the two total defects are 122 and 161, summing to 283=d-1.
The source-point counts assigned by the ledger are 162 and 123 at the
cusps and 40 at each smooth double point. The raw orbifold equation is

    528*11/24=242=244-4+2.

The rational filling coefficient is

    528/24-(1+1+13+15/2)=-1/2,

and multiplying by the cone product two gives absolute determinant one.
The genus equation is 1+4+2=7=(3-1)(8-1)/2. The ordinary projection-cycle
integrality tests also pass. The local degree formula, finite-axis test,
polar congruence and cap-polar inequality all pass; the full values are
in checks-summary.json and the regenerated checks.json.

This record is NOT an actual curve-complement cover, original sheet action,
C4 source stabilizer, analytic realization of all local germs, actual
exterior cover, or simultaneous actual cap assembly. It is not a Keller
counterexample. The checker's arbitrary records are deliberately restricted
to this no-inherited-cone specification. It is not a universal recognizer
of Seifert source data.

The record neither refutes CI2 nor SC: its two intrinsic values are separate,
and its only multibranch values have smooth branches. It refutes only the
stronger scalar-only claim with exactly the listed equations as premises.
The actual (3,8) geometric task remains with the current R1 owner.

Four mutated records are rejected after changing H=13 to14, e=142 to143,
A=1 to2, or mu=528 to529. The checker recomputes conditions instead of
comparing a list of expected labels. See checks-summary.json for failures.

## 2. Saturation genuinely occurs

For all integers m,e>=2 let

    G(x,t)=integral_0^t (x-z^m)^(e-1) dz.

The map (x,t)->(x,G) is finite, since G has degree m(e-1)+1 in t with
constant nonzero leading coefficient. Its critical curve x=t^m is smooth,
and its branch pair is (m,m(e-1)+1). Its retained defect is
(m-1)(e-1), attaining the bound in proof.md. No local impossibility should
be inferred from equality itself.

The finite map (x,t)->(x,t^3-3x^3*t), on the other hand, has singular
critical curve t^2=x^3. Its branch pair is (2,9), while its degree-three,
index-two defect still saturates the m=2 capacity. This is the exact
mutation showing why smoothness of the critical axis is needed for (7).
Neither finite map has constant nonzero Jacobian globally.

## 3. Double smooth contacts need not be nodes

The reduced germ y*(y-x^2)=0 consists of two smooth branches with
intersection multiplicity two. Its local quotient by their two equations
has length two. CI2 leaves it available. No claim of ordinary-node-only
coverage follows from collision isolation.

## 4. The source-centre hypothesis must retain other defects

The finite birational polynomial normalization

    u=t^3-3t,
    v=3t^5/5+6t^4/5-t^3-12t^2/5

has its two intrinsic parameters at +1 and -1. The cusp at +1 collides
with the smooth parameter -2, but the other cusp has a different image.
It fails SC's single-centre premise; the source formula must retain its
outside defect. This is an actual target curve, not a claimed Keller map.

Likewise b_z=1 gives n_z=1, not a contradiction, in the all-other-defects-zero
formula. E=1 gives the numerical b=2,n=0 exception until the complete
irreducible actual-source meridian gate is applied. These are separate
load-bearing hypotheses, tested by check_single_centre.py.

The explicit all-a family from single-centre-source.md satisfies the required
premises by symbolic differentiation/resultant and degree calculations,
not by promoting any of these negative controls into sources.
