# Fixed cusp, unbounded local ramification: the primitive-retention gap

21 September 2026. FALSIFY / REPAIR, with a scoped positive consumer.
AUTHOR mathematical work; fresh independent review pending.
Source checkpoint 70ce200e2245df4efee33012b6b126dbb4f0937b; the actual
C/31 local counting interface and T123 branch-budget ancestors are unchanged.
The canonical universal source-forcing and T123 parents remain OPEN.

## 1. A tempting local closure and its precise failure

One possible route to bound the remaining T123 tail parameter would bound
every missing local orbit's retained defect solely by the target branch's
Milnor number. Smoothness of the normalizer, a single smooth ramification
curve, and degree one on its normalization do NOT suffice for that claim.
The target cusp can stay fixed while normal ramification and defect grow
without bound. Here is an explicit polynomial family proving this.

For every integer k>=1 put

    F_k(s,t)=(P,Q),
    P=t^2+s^(2k), Q=t^3+(3/2)s^(2k)t.                         (1)

Direct differentiation and polynomial expansion give

    J(F_k)=3k*s^(4k-1),
    Q^2-P^3=-(1/4)s^(4k)*(3t^2+4s^(2k)).                     (2)

The entire critical locus is the smooth line M={s=0}. It maps bijectively
on normalizations to the FIXED target cusp C={v^2=u^3} by t->(t^2,t^3).
Its generic normal ramification index is e=4k.

The map is finite. Indeed t satisfies the monic equation

    t^3-3Pt+2Q=0,

and s satisfies s^(2k)=P-t^2. Thus C[s,t] is integral over C[P,Q]. At a
generic target point the cubic has three distinct roots and each has 2k
distinct nonzero s-solutions, so the exact generic/local germ degree is 6k.
The origin is the unique point over the target origin: P=0 gives
s^(2k)=-t^2, and Q=0 then gives t=0, hence s=0.

The remaining preimage of C consists of TWO distinct smooth retained germs

    t=c_+ s^k, t=c_- s^k,    3c_+^2+4=3c_-^2+4=0.

On either of them the map is

    P=-(1/3)s^(2k), Q=(c_+/6)s^(3k)

with the corresponding sign. Its map to the cusp NORMALIZATION has degree k.
For example the normalization parameter Q/P is a nonzero multiple of s^k.
It is NOT degree one when k>1, although the missing branch has degree one.

Consequently the one missing local orbit has

    surface degree=6k, missing degree=4k, retained defect=2k.   (3)

The target branch has Milnor number two for every k. Taking k>1 disproves
an unqualified defect<=Milnor bound under just the smooth/missing-degree-one
premises. Normal index 4k is also unbounded for the fixed cusp.

## 2. This is an actual finite normalization control, not JC2

The restriction X=C2\M -> C2 is etale; X is C* x C, so

    pi_1(X)=Z, chi(X)=0.

It therefore does not satisfy T1 or T2 for an affine-plane source. Its
normalizer is already the smooth affine plane and it has no isolated
omissions. The corrected branch-defect Euler identity gives exactly

    chi(X)=6k-4k-2k=0,

so the control respects that identity rather than contradicting it.
The local correction is genuine retained degree, not a count of two
retained irreducible germs: each contributes k sheets.

The construction can also be seen as composing the k=1 map with
(s,t)->(s^k,t). The additional ramification lies on the same already
critical line, hence it introduces no new target discriminant component.
This explains why bounding only the number/type of target branches misses it.
The deck maps s->zeta*s for zeta^(2k)=1 preserve the union of retained
labels; the Euler divisibility theorem in packet 01 correctly sees no
contradiction with Euler zero. That deck subgroup is not asserted to extend
as a global deck group when this germ is embedded in a different source.

## 3. A valid Milnor bound with the missing hypothesis retained

Orevkov, On germs of mappings C2->C2, arXiv:2512.07986v1, fixes a monomial
branch u^a=v^b with coprime a,b>1. Its Section 1 assumption (A1) is a smooth
analytic source. Assumption (A2) requires bijectivity on EVERY irreducible
component over that branch, not merely on the ramification component.
The ramification curve in the setting is irreducible.

Under exactly those hypotheses let n be the local surface degree and e
the normal ramification index. Lemma 3.1, equations (3.1)--(3.4), gives

    n <= a*b,
    l_1+l_2=e+1,
    l_1>=n/a, l_2>=n/b.

The first bound follows from n times a product of positive integer chain
determinants equalling a*b. The last two follow because each summand in
the degree-n partition is at most a or b, respectively. Therefore

    n-e <= n*(1-1/a-1/b)+1 <= (a-1)*(b-1).                (4)

The second inequality uses 1-1/a-1/b>0 for coprime a,b>1. Under (A2) the
local missing tangential degree is one, so n-e is precisely the retained
defect. Thus the Milnor bound IS valid at this explicitly stronger scope.
No genericity, finite scan, or extrapolation is used in this derivation.

For (1), (A2) holds at k=1 and fails at every k>1. It is therefore invalid
to use the published classification at k>1 while checking bijectivity only
on M. The source-degree bound n<=a*b fails there for the same reason.
This does not refute Orevkov's theorem or any version preserving (A2).

## 4. A conditional finite-source consumer that is actually useful

Suppose a complete irreducible polynomial divisor has normalization A1,
generic retained degree d and c missing primes, all of normalized degree
one over the target normalization. In addition, at EVERY missing point
which contributes positive defect, suppose the analytic target branch is
literally a coprime monomial branch and the local cover has Orevkov's smooth
source and full (A2) hypotheses. Let H be the sum of (a-1)(b-1) over all
intrinsically singular analytic target branches.

A fixed missing prime has at most one preimage of each such normalization
point, because its normalized map is degree one. Summing (4) gives

    sum_p Delta_p <= c*H.

The actual source Euler equation gives d-1=sum Delta. Combining with the
separately proved complete-irreducible collision bound mu<=2d gives

    mu <= 2*(1+c*H).                                    (5)

This is a finite cover-degree bound in the stated clean-local category,
not a universal assertion. A prior bound on c from actual cap geometry
then removes the previously unbounded semilinear parameter even when
2(p+q)-pq is negative. Missing cyclic-quotient points, nonbijective retained
branches, nonmonomial singularities and multi-piece infinity are NOT
silently included. The actual source must supply every listed hypothesis.
The family (1) proves that deleting the retained-bijectivity hypothesis
cannot be justified by missing residue degree one or a fixed target cusp.

## 5. Execution, read depth and handoff

Executed locally with Python 3.13.5 and SymPy 1.14.0:

    python check_fixed_cusp.py
    python -m py_compile check_fixed_cusp.py

The checker verifies (2), the integral equations, restrictions to all three
preimage branches and the exact counts for k=1,...,30. It also verifies
(4) on 3363 legal parameter rows of Orevkov's two displayed families.
Those finite rows are a cross-check, not the proof of the bound. No
independent mathematical reviewer, Lean run or repository gate is claimed.

Primary read: https://arxiv.org/pdf/2512.07986, version 1 (8 December 2025).
Section 1 (A1),(A2), Lemma 3.1 and equations (3.1)--(3.4), and Theorem 2
were read in parsed text; PDF pages 1,3,4 were visually checked. The theorem
is used only at its explicitly stated hypotheses. The present elementary
polynomial control and implication (4) are derived above. Novelty is unresolved.

The existing UNIFORM/local-ramification/01-small-index-local-templates.md
was read at blob e098d53f4a385a63d3c3cf9d5fb0825c9261d2c4. It treats
indices at most three and an endpoint chart; this control has e=4k and
is not a duplicate of those classifications. Its geometry is preserved.

Proposed author evidence: T123_FIXED_CUSP_UNBOUNDED_RETAINED_DEGREE and
T123_PRIMITIVE_LOCAL_MILNOR_BUDGET. The failed inference is marked as a
control, not as a retraction of the universal JC2 target. The live producer
is now exact: establish the relevant retained local degrees, or treat
nonprimitive local covers without using (A2). The universal source-forcing
parent in PLAN and the graph remains OPEN; no authoritative status is promoted.
