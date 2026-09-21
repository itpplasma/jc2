# One exceptional member: a boundary repair beyond strict normal order

21 September 2026. Author: GPT-6 Astra Pro. **AUTHOR-PROOF / REVIEW PENDING.**
Companion to this directory's frozen `proof.md`, not an amendment of its
strict all-parameter delta theorem. Neither paper closes universal JC2.
A pre-publication endpoint check caught and removed the invalid s=n+1
case from the second explicit producer in (B7); the principal theorem did
not change. This repair has its own exact regression check.

## EXACT TARGET

For every actual monic birational polynomial parametrization `(p,q)` with
`2<=n=deg p<s=deg q`, retain the actual finite normalization and define
`a=s-n`, `X=p(1/w)/q(1/w)`, `Z=1/q(1/w)`, `v=X^(1/a)=w+...`, and
`z(v)=Z`. For `a>=2` put

    k(zeta)=ord_v(z(v)-z(zeta*v)),  B=max_(1!=zeta in mu_a) k(zeta),
    D=2s-B.

For `a=1` put `B=s`. Let `I` impose membership in the actual embedded
completed local algebra at every finite nonnode, exactly as in `proof.md`.
Let `W_inf={r:deg r<s, r/q in C[[X,Z]]}`. Suppose there is a specified
polynomial direction

    m=r+l in I minus C[p],  r in W_inf,  deg l<=D,  deg m<s.       (B1)

When `D<0`, the low part is zero; when `D>=s` it is clipped to degrees `<s`.
If `deg l<D`, the strict theorem already applies. In the only new case,
`deg l=D<s`, write `b=[t^D]l != 0` and define

    lambda_* = -a*z_B/(n*b),  z_B=[v^B]z(v).                    (B2)

**Theorem B.** If the single actual pair `(p,q+lambda_* m)` is birational,
then `pi_1(C^2 minus image(p,q))=Z`. Consequently this image cannot be the
COMPLETE reduced irreducible nonproper divisor of an actual polynomial
Keller map of original field degree greater than one.

All coordinate degrees here concern the parametrized target curve, not the
original source sheet number. The source application uses the actual finite
normalization, retained sheet, primitive meridian and original action from
`proof.md` section 7. No component-only or reducible-complement conclusion
is made. The theorem makes unnecessary the stronger requirement that delta
at infinity stay fixed at every deformation parameter, but it does NOT drop
all-member birationality. The downstream chain is the marked cyclicity and
actual-member argument of `proof.md` sections 5--7, reconstructing C/290,
C/301 and the C/122 monic line lemma at this explicitly larger scope.

## FIRST UNSUPPORTED BRIDGE

The first new bridge is that at the boundary degree only ONE parameter can
lose primitive, unchanged infinity separation. The second is that a change
of infinity delta at that parameter does not invalidate the marked cyclicity
consumer if the member remains birational. Both are proved below. The
extension remains author-level: existing reviews of the strict/protected
consumer are not independent reviews of this new application.

## 1. Falsification first; what the repair must preserve

The earlier exact (8,10), five-cusp example in `proof.md` section 8, deformed
in direction `t^7`, has exceptional parameter `4/7`. At that parameter the
first odd infinity order moves from 13 to 15 and delta rises from 6 to 7.
This refutes weak degree inequality as an all-parameter delta statement.
It does not refute the present theorem, whose conclusion has weaker
intermediate requirements. The original strict theorem and its mutation
remain unchanged.

Nor is all-member birationality automatic at the weak cutoff. Two exact
negative controls, starting with birational pairs, are

    p=t^2, q=t^4+t, m=t;     p=t^4, q=t^6+t, m=t.

Both have `D=1=deg m`. At `lambda=-1` they become `(t^2,t^4)` and
`(t^4,t^6)`, respectively, with parametrization degree two. The first p is
indecomposable but n divides s; the second has n not dividing s but p is
decomposable. These controls refute deletion of the exceptional-member
check, or of either guard in section 4. They are not Keller counterexamples.

## 2. There is exactly one candidate bad parameter

In the new boundary case, `a>=2` and `B>s`, so `e=B-s=s-D>0`. First suppose
r=0. In the original w-coordinate, the leading perturbation caused by
`q+lambda*l` is exactly

    X_lambda-X = -lambda*b*w^(a+e)+O(w^(a+e+1)),
    Z_lambda-Z = -lambda*b*w^(s+e)+O(w^(s+e+1)).               (B3)

For general r, choose a lift `F(X,Z)` of `r/q` in the maximal ideal of the
actual infinity ring. For every finite lambda the formal radial map

    Phi_lambda(X,Z)=(X/(1+lambda*F), Z/(1+lambda*F))

is invertible and takes the original branch to that for `q+lambda*r`.
Its inverse is radial with common unit having constant coefficient one.
Adding `lambda*l` to this member gives the same leading error (B3), since
`q+lambda*r` is still monic of degree s. Applying `Phi_lambda^(-1)` preserves
not just the error bounds but their leading coefficients: the common unit
is one modulo the maximal ideal, and its variation under (B3) has order at
least a+e. Multiplication by X or Z adds a or s, putting this variation
strictly above the respective leading errors. Thus the formally transported
branch is the original branch plus (B3). This is an invertible formal germ
map, not a global polynomial coordinate transformation of a Keller pair.

After normalizing its first coordinate, one has

    v_new = v-(lambda*b/a)*v^(e+1)+O(v^(e+2)).

Substitution into the second coordinate changes no coefficient below B and
changes its coefficient in degree B to

    z_B+(s/a-1)*lambda*b = z_B+(n/a)*lambda*b.                 (B4)

Only the leading term `v^s` of z contributes to this correction: every term
of larger degree contributes strictly above `s+e=B`. The same estimates
show that lower terms of l do not contribute. Thus (B4) is exact in lambda,
not a first-order expansion in a small parameter.

For completeness, consider the subgroup H of `mu_a` fixing the prefix of z
strictly below degree B. It is nontrivial, because some first separation
order equals B. Every nonidentity element of H fails to fix `v^B`: otherwise
its first separation would exceed B, contrary to the definition of B.
For roots outside H their earlier separation coefficients are unchanged.
Therefore every separation order is unchanged whenever (B4) is nonzero.
In particular `z_B!=0`, so the unique possible exception (B2) is finite and
nonzero. Primitivity and the trace-discriminant formula

    2*delta_inf = sum_(zeta!=1) k(zeta)-a+1

from `proof.md` section 2 show that every `lambda!=lambda_*` gives primitive
infinity and the original delta. The unique infinity preimage then gives
global birationality by `proof.md` section 4. The remaining parameter is
precisely the birationality test assumed in Theorem B. This proves exhaustive
coverage of all lambda, not an inference from a finite parameter sample.

An exact way to check the remaining pair is to compute, in `C(t)[T]`,

    gcd(p(T)-p(t), q_*(T)-q_*(t)),  q_*=q+lambda_* m.           (B5)

Its degree is the generic number of parameters with the same `(p,q_*)`
values, equivalently `[C(t):C(p,q_*)]`: after base change to the algebraic
closure of C(t), its distinct roots are exactly the generic fibre, and
characteristic zero makes that fibre separable. Thus the answer is birational
exactly when this monic gcd is `T-t`. Euclidean division terminates because
the degrees strictly decrease. This is a proved finite test for ONE pair,
not an unbounded search. A certified primitive local infinity expansion is
another sufficient way to verify the pair, as used in section 5.

## 3. Why local delta constancy is sufficient for the consumer

All members are now birational, and there is an analytic neighborhood of
zero avoiding `lambda_*` in which infinity delta is constant. Throughout
that neighborhood the projective degree is s and the normalization is the
original P1. The finite delta budget is therefore constant there. Since
`m in I`, the new algebras of the marked nonnode branches are contained in
the original actual algebras; their deltas cannot decrease. Ordinary nodes
persist by the implicit function theorem. They already exhaust the finite
delta budget at zero, hence in a sufficiently small neighborhood. There are
no extra singularities, branches, or losses. The branch multiplicities and
embedded marked local algebras are unchanged. Nothing in this argument
requires finite-profile or delta constancy at `lambda_*`.

Here are the exact two uses of the family in the marked cyclicity argument.
A triple of root-fibre lines persistently concurrent at a CONSTANT parameter
would give infinitely many identifications for that one polynomial member;
all-member birationality excludes it, including `lambda_*`. A NONCONSTANT
concurrence parameter has cofinite image on an irreducible algebraic root
cover, even after deleting the finitely many marked bad p-values. It thus
produces extra triples arbitrarily close to zero, contradicting the local
profile just established. It is immaterial that some triples or additional
singularities might occur at `lambda_*` itself.

Consequently one generic p-fibre gives the same parallel-class arrangement
with distinct finite cross-class double intersections as in `proof.md`
section 5. The natural forgetting map, the Hopfian upgrade of Oka--Sakamoto's
abstract product, monic fibre surjection, common outer section, normal class
factors and full p-cycle block fusion give the total complement group Z.
No connectors are independently rewhiskered and no abstract group is being
substituted for a marked factor image.

For member transfer, the degree-s directional resultant is monic for ALL
parameters. All-member birationality rules out a whole directional base
line inside its discriminant at every parameter, including `lambda_*`.
Near zero, the finite profile and fixed degree/leading coefficient of the
residual derivative give the actual original member's disjoint bifurcation
graphs with no escape. Hence zero avoids the literal reduced-discriminant
exceptional set used by C/122. That line lemma identifies the original
member group with the total group, as proved in `proof.md` section 6.
The exceptional parameter is allowed to lie in the exceptional set: it is
not the member to which the line lemma is being applied.

Finally keep the original polynomial Keller source and its finite
normalization, as in `proof.md` section 7. A component of the pullback of a
reduced equation of the complete irreducible divisor dominates it because
the source map is etale. Its generic retained point supplies a fixed sheet
for a primitive meridian. On the original connected finite-etale cover,
cyclicity makes that generator a transitive cycle, which cannot have a fixed
sheet unless the original field degree is one. This proves Theorem B.
The four inverse identities follow only for this established sector by the
pole-removal argument in `proof.md` section 7; universal coverage is absent.

## 4. Automatic birationality and an all-degree explicit producer

**Guard lemma.** If p is polynomially indecomposable and `n does not divide s`,
every degree-s polynomial q0 satisfies `C(p,q0)=C(t)`.

Indeed every field between `C(p)` and `C(t)` is `C(h)` for a polynomial h,
with `p=P(h)`. Here is the polynomial aspect: Luroth gives a rational h;
a fractional-linear change makes `h(infinity)=infinity`. Since p is a
polynomial with a unique pole, both h and the rational outer P can have no
other pole. Thus h and P are polynomials. Indecomposability leaves only
`C(h)=C(t)` or `C(h)=C(p)`. In the latter case q0 is a rational function of
p without finite poles, hence a polynomial in p. Its degree s would be a
multiple of n, a contradiction. This proves the guard for all coefficients
and every deformation parameter.

Primary source checked: Michael E. Zieve and Peter Muller, *On Ritt's
polynomial decomposition theorems*, arXiv:0807.3578v1, Lemma 2.2, printed
page 6 (PDF page index 5). Its statement and proof were read and that page
rendered. It proves precisely the polynomial intermediate-field result
used here. No classification of monodromy or Ritt-move enumeration is used.

Put `L_<=D={l:deg l<=D, deg l<s}`, zero for D<0, and

    E_inf^+=W_inf+L_<=D,  E^+=I intersect E_inf^+.

Under the guard, Theorem B applies to every non-shear m in E^+ (including
strict-degree ones). Thus `E^+ not subset C[p]` proves cyclicity. The usual
finite-algebra codimension bound gives the sufficient condition

    delta_bad < dim E_inf^+ - dim(E_inf^+ intersect C[p]).      (B6)

This remains a sufficient condition, not an equality or a source-forced
bound. In particular it must not be promoted using a table of rank examples.

There is an explicit producer for every member with exactly c ordinary
finite cusps and otherwise ordinary nodes, assuming the guard. Let g be
the monic gcd of p' and q'. Ordinary cusp parameters are simple, so g is
squarefree of degree `c<=n-1`. The actual finite-algebra conditions are
exactly `g divides m'`. One may take

    m=integral g(t) dt,    if c<=n-2 and B<=2s-c-1;
    m=integral t*g(t) dt,  if c=n-1, s>=n+2 and B<=2s-n-1.       (B7)

Constants of integration can be chosen zero. The derivatives meet every
finite condition. The degrees c+1<n and n+1, respectively, are not positive
multiples of n, so these are non-shears. The displayed inequalities put their
degrees at most D. The extra condition s>=n+2 in the second case is necessary
to keep deg m=n+1 strictly below s. In particular the maximal-cusp case
s=n+1 is NOT claimed here: although the weak numerical bound holds when
a=1 and B=s, that direction would change the leading coefficient of q.
The cusp (t^2,t^3) is an exact clipping control. These formulas improve each
previous strict producer by one boundary degree, with this endpoint
explicitly excluded, uniformly in all members meeting the hypotheses.

## 5. A new exact member where even the strict enlargement is shear-only

With zero integration constants set

    g=t^6+t^3+1,
    p=8 integral t*g(t) dt=t^8+(8/5)t^5+4t^2,
    q=10 integral (t^3+1)*g(t) dt=t^10+(20/7)t^7+5t^4+10t,
    m=integral g(t) dt=t^7/7+t^4/4+t.

An exact expansion gives

    Z_lambda-X_lambda^5=(4/7)(lambda+6)w^13+O(w^14).

Thus `a=2, B=13, D=7, z_B=24/7, b=1/7` and `lambda_*=-6`.
At that exceptional member, in its normalized coordinate, all odd
coefficients in degrees 11,13,15,17 vanish and the coefficient in degree 19
is `368/25`, nonzero. Its infinity branch is therefore primitive of type
(2,19), although its delta is 9 rather than the original 6. This explicitly
verifies the one-member test without assuming delta constancy at the boundary.

For an independent algebraic guard, p is indecomposable. Every proper degree
factorization of 8 is 2*4 or 4*2. For a quadratic inner component normalize
it to `t^2+u*t`; the t^7 coefficient of the monic quartic outer composition
is 4u, hence u=0. The result would be even, contrary to p's t^5 coefficient.
For a quadratic outer component, completing the square writes p as `h^2+C`
with h a monic quartic. The t^7,t^6,t^4 coefficients force, successively,
the cubic, quadratic and constant coefficients of h to vanish. Its linear
coefficient is `p_5/2=4/5`. Then p_2 would be 16/25, not 4. Both possible
degree pairs are excluded, and 8 does not divide 10.

Here is the complete finite singularity check. The common derivative factor
g is squarefree and coprime to `t(t^3+1)`. The residual derivative Wronskian
`1-2t^3` is coprime to g, so all six critical parameters are ordinary cusps.
The primitive resultant of the two denominator-cleared divided differences
is `g(x)^2 H48(x)`, with H48 squarefree and coprime to g. The penultimate
subresultant is `A(x)y+B(x)`; its leading coefficient is coprime to the full
resultant. The common specialized gcd thus has degree exactly one for each
candidate x. Its partner is x at the cusp parameters and is never x at the
H48 roots. This excludes extra branches at cusps, cusp identifications and
triple fibres. The original y-leading coefficients are nonzero constants,
so specialization causes no y-infinity exception.

For transversality, `boundary-certificate.json` records exact integer H48,A,B
and modular inverse vectors at prime 1009. H48 has leading coefficient 723
modulo 1009, hence its monic quotient algebra over `Z_(1009)` is finite free
of rank 48. A and the tangent determinant
`J=p'(x)q'(y)-q'(x)p'(y)`, evaluated at `y=-B/A`, are units modulo H48 at this
prime. Their multiplication determinants are therefore units over the local
ring and nonzero over Q. J is nonzero at every complex root of H48. Thus all
48 parameters are paired into exactly 24 transverse nodes. The critical and
collision eliminants exhaust every finite singularity. Their delta is
`6+24=30=(10-1)(10-2)/2-6`, confirming the global budget.

The type (2,13) certifies infinity conductor 12. Exact membership matrices
using that certified exponent, combined with the six conditions `g|f'`, give

    dim W_inf=4,               I intersect W_inf=span(1,p),
    dim E_inf=8,               I intersect E_inf=span(1,p),
    dim E_inf^+=9,             I intersect E_inf^+=span(1,p,m).

The coefficient-degree bounds give shear intersection span(1,p) in all
three spaces; m is not infinity-protected. Thus the strict producer fails
at equality `delta_bad=6=8-2`, whereas the boundary inequality is
`6<9-2`. This is not just another example already reached by Theorem R:
both the protected and its first strict enlargement are shear-only here.
Theorem B and (B7) nevertheless exclude this curve as a complete irreducible
nonproper divisor of an actual higher-degree Keller source, at author-proof
status. No novelty relative to all other literature routes is claimed.

## 6. Evidence, scope, and exact residual

`check_boundary.py` checks the frozen helper's SHA256 before using its exact
series and jet routines. Its 30 checks, including the coefficient formula,
exceptional primitive member, both decomposition degree pairs, matrix ranks,
full finite resultant and modular tangent certificate, the degree-s clipping control, and the two deleted-
guard controls, passed under Python 3.13.5 / SymPy 1.14.0. The companion
strict checker has 39 checks. These are author computations, not independent
verification; two scripts by the same author are not two reviewers.

The strict-cutoff mutation is retained at its correct scope: all-parameter
delta constancy fails. The boundary repair uses all-member birationality
plus only local delta constancy, and explicitly verifies their different
roles. The deeply rigid control `p=t^4+t, q=t^6+(3/2)t^3` has B=15, D=-3;
the boundary space adds nothing there. No universal non-shear claim survives.

At refresh `38d9ed8bb5171767ae32ba188ca2f94af72216f4`, the new worker preamble,
PLAN changes, torsion/48 and the adjacent cubic-composite checkpoint were
read. Their all-parameter conjugate-separation and explicit cubic-composite
producers are distinct ongoing work, not assumptions of this boundary
application. INFINITY-CORE's current regional/cusp-core packet was also read
for coordination; no open corridor conclusion is used or overwritten.

**First still-open implication:** actual polynomial Keller-source geometry
has not been shown to produce either a strict non-shear direction, or a
boundary non-shear with a birational exceptional member, or an independent
contradiction for the residual. Precisely, after applying this lane's results,
remaining actual members may have `I intersect (W_inf+L_<=D)` contained in
C[p], or have every available boundary non-shear fail the exceptional-member
birationality test. Under the indecomposable/nondivisibility guard only the
first alternative remains. Other workers' reviewed exclusions may further
shrink it; this paper does not claim their coverage.

Theorem B closes one explicit all-member implication with an exhaustive
one-parameter exception test, and (B7) closes its quantified finite-ordinary
subclass. The universal source producer, arbitrary deeper degree increments,
arbitrary reducible complete supports, and full JC2 remain OPEN. Freeze this
paper and its specification/checkers for fresh Luna Max reconstruction; do
not turn a parent green from its author proof or exact receipts.
