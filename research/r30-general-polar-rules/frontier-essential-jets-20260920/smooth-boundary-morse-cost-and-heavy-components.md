# Smooth boundary costs and the non-Morse heavy-component alternative

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Initial read: main@9b3ed3380140fe2a10e8de64225b71eb356ed5ca.
Resynchronized through main@d1e2c019d6fb450fd79769c45cdca8d07c644848.
The concurrent algebraic-root adapter, maximal-cyclic/index-four note and
06-astra-g1-source-adapter.md were read and preserved. The root adapter
already supplies the algebraization argument considered in this run; this
note does not claim to rediscover or independently certify it.

CLAIM: exact local costs at smooth corank-one and Morse corank-two points,
and a conditional all-index restriction on actual missing components.
SOURCE: one original polynomial Keller source X=A2 inside its actual finite
normalizer Y, whenever a global application is made.
INPUTS: the local theorems have their own analytic hypotheses. Global
applications explicitly require the boundary classification, finite-flat
length inequalities, Euler identity and finite identification cycle at their
recorded scopes. The Euler identity and root adapter remain author inputs.
CONSUMER: the g=1 positive-jet lane, without assuming a monic key polynomial.

## 1. Notation and the exact global hypotheses

Let pi:Y->A2 be the actual finite normalization, degree N. A missing curve
E is smooth, its generic transverse index is e, and its degree over the
normalization of its target component D is f. At q in E write

    d_q = local degree of pi at q,
    k_q = local degree of E -> D^nu at q,
    epsilon_q = d_q-e*k_q.

For global conclusions assume the established/pending same-source package:

    epsilon_q >= 0,
    N-1 = sum_j e_j*f_j + sum_q epsilon_q,

and that missing curves are disjoint affine lines, their images have
normalization A1 and are not isomorphic to A1. If there is just one missing
curve, the reviewed finite identification cycle forces its target component
to have a finite self-identification. These are explicit dependencies, not
conclusions of the local arguments below.

Reference files in this directory:

- 02-polynomialization-kummer-and-boundary-points.md and review164;
- algebraic-root-realization-of-the-generic-chart.md;
- 04-simultaneous-missing-sheet-budget.md;
- 06-global-euler-missing-sheet-identity.md;
- maximal-cyclic-boundary-and-index-four-budget.md.

The last note already contains the e=4 corank-one calculation and an
index-four argument. Here the smooth rank-one calculation is made exact
for every e, and the smooth Morse corank-two argument is proved for every
e. No historical novelty is asserted for these local singularity facts.

## 2. Exact corank-one cusp cost at every index

Let (Y,q) be smooth and pi:(Y,q)->(C2,0) finite. Suppose the only critical
curve near q is a smooth E, with

    J(pi)=equation(E)^(e-1) * unit,   e>=2,

and d pi has rank one at q. Suppose the restriction of pi to E has zero
derivative at q. Then choose a target coordinate U with dU(q)!=0 and use
a=U as source coordinate. The tangent to E lies in ker(dU), so in a second
source coordinate b one has

    E: a=H(b),  H(b)=c*b^t+O(b^(t+1)),  c!=0, t>=2,
    pi=(a,V(a,b)),
    V_b=(a-H(b))^(e-1) A(a,b),  A(0,0)!=0.             (1)

Finiteness rules out H identically zero: in that case V_b vanishes on
E, so both target coordinates would be constant there.

**Theorem 1.** In this setting

    d_q=(e-1)*t+1,
    k_q=1,
    epsilon_q=(e-1)*(t-1),                             (2)

and the selected target branch has Puiseux pair

    (t, (e-1)*t+1).                                    (3)

Its delta invariant therefore satisfies

    2*delta = t*epsilon_q.                             (4)

**Proof.** Subtract the convergent target shear V(a,0) from V. Then

    V(a,b)=integral_0^b (a-H(s))^(e-1) A(a,s) ds.

On a=0 its order is exactly (e-1)t+1; this is the length of
C[[a,b]]/(a,V), proving the first equality in (2).

On E, set a=H(b) and substitute s=b*v in the integral. The first term is

    c^(e-1) A(0,0) b^((e-1)t+1)
       * integral_0^1 (1-v^t)^(e-1) dv.                (5)

The last integral is a positive rational number for integer e,t in the
specified ranges, hence nonzero. Equivalently it is the finite sum
sum_{j=0}^{e-1} (-1)^j binom(e-1,j)/(tj+1); this argument involves no
positivity assumption on c or on the complex source functions.

The two orders on E are t and (e-1)t+1, which are coprime. Thus its map
to the image normalization has degree one, and these orders form a single
Puiseux pair. This gives k_q=1 and the excess in (2). For a branch with
coprime first orders t and (e-1)t+1, the conductor is
(t-1)*(e-1)*t, giving (4). The conductor formula is not needed for the
sheet-budget conclusion. QED.

**Same-source consequence.** If this point occurs on an actual missing E,
its contribution to the global budget alone gives

    N >= e*f + (e-1)*(t-1) + 1 >= 2e.                  (6)

This conclusion holds in arbitrary field and polynomial degrees. It does
not say every singular image point has a corank-one preimage. Such a
coverage claim would be false without more information.

## 3. Smooth Morse corank-two points

Continue with a smooth source germ and J(pi)=E^(e-1)*unit, but suppose
rank(d pi_q)=0. Assume that a linear combination U of the target coordinates
has nondegenerate quadratic part. The holomorphic Morse normal form gives
local source coordinates a,b with

    U=ab.

Write k=e-1. The second coordinate satisfies

    (b partial_b-a partial_a)V=h(a,b)^k A(a,b),
    A(0,0)!=0,                                        (7)

where h=0 is the smooth curve E. Neither axis a=0 nor b=0 can equal E:
restricting (7) to that axis would make V constant, contradicting finiteness.
After interchanging a,b if needed, write

    E: a=H(b),  H(b)=c*b^ell+O(b^(ell+1)),
    c!=0, ell>=1.                                     (8)

**Theorem 2.** At this point the exact local degree is

    d_q=k*(ell+1) >= 2(e-1).                           (9)

Moreover ell+1 cannot divide k.

**Proof of the length.** On b=0, equation (7) becomes
-a V_a(a,0)=a^k times a unit, so ord_a V(a,0)=k after subtracting the
target value. On a=0 it becomes b V_b(0,b)=(-H(b))^k times a unit, so
ord_b V(0,b)=k*ell. The two axis factors of U=ab give

    I_0(U,V)=I_0(a,V)+I_0(b,V)=k*ell+k.

This is the local degree because the map is finite. QED.

**Proof of the resonance restriction.** Give a,b weights ell,1. The
lowest weighted part of the right side of (7) is

    A(0,0)*(a-c*b^ell)^k.

The operator on the left annihilates every diagonal monomial a^i b^i.
If ell+1 divides k, choose j=k/(ell+1). The term with b-power ell*j
and a-power k-j=ell*j has a nonzero binomial coefficient and is diagonal.
Higher weighted parts cannot cancel it. This is impossible. QED.

In particular the smallest contact ell=1 requires k odd (so e even).
The rank-zero assumption also rules out k=1, because the axis formula
would make V have a nonzero linear term.

Unlike Theorem 1, (9) by itself does not determine k_q. No equality
k_q=1 is inferred from a length computation. The global argument below
obtains k_q=1 from the separate condition f=1.

## 4. Conditional global theorem for a smooth missing component

**Theorem 3.** Assume the global package in Section 1. Let E be a missing
component, smooth in Y along the point under consideration. Suppose its
target D either has a finite self-identification, or has a singular branch
whose preimage q in E is of one of the two following kinds:

(a) corank one, as in Theorem 1;
(b) corank two with a Morse target coordinate, as in Theorem 2.

Then N>=2e.

**Proof.** If f>=2, the Euler identity already gives N>=ef+1>=2e+1.
It is therefore enough to treat f=1; the finite map E=A1->D^nu=A1 is
then an isomorphism and every k_q equals one.

A finite self-identification of D has two distinct preimages in E.
Each contributes local degree at least e to that target fiber, so N>=2e.
In case (a), (6) proves the assertion.

In case (b), (9) and the Euler identity give

    N-1 >= e+(d_q-e)=d_q >= 2e-2.

The only possibility below 2e is N=2e-1. All inequalities would then
be equalities: d_q=2e-2, E is the only missing component, and all other
excesses vanish. The finite identification cycle for the actual nonproper
set now forces D to have a finite self-identification. Its two distinct
E-preimages again require at least 2e local sheets, a contradiction. QED.

This theorem extends the smooth Morse part of the index-four budget
argument to arbitrary index. It does NOT generalize that argument to
all corank-two germs.

## 5. The precise remaining heavy g=1 class

Assume a component has g=1 in the root classification, so Y is smooth
all along E. Suppose e>N/2. The global package and Theorem 3 force:

- f=1;
- the normalization map A1->D is injective;
- D has at least one singular branch, since D is not isomorphic to A1;
- above EVERY singular branch, d pi has rank zero and no linear target
  coordinate has a nondegenerate quadratic part.

The last condition is algebraically precise. The pencil of quadratic
initial forms either vanishes identically or is spanned by a single
square of a linear form. Indeed two linearly independent rank-one binary
quadratic forms have a nondegenerate generic linear combination. Thus,
after a linear target change, the remaining germ has either

    ord U>=3 and ord V>=3,

or

    U_2=l^2 !=0,   ord V>=3.                            (10)

A heavy g=1 component cannot be removed by checking only rank-one cusps,
ordinary nodes, or Morse corank-two points. The degenerate quadratic case
in (10) is a genuine remaining class, not a technical choice of coordinates.
No universal N>=2e theorem is claimed here.

## 6. Controls and exact scope

The rank-one map obtained by setting H(b)=b^t and A=1 in (1) realizes
(2)--(3), so its local cost cannot be increased without a new hypothesis.
The explicit Euler-operator polynomial controls in the maximal-cyclic note
also check the mechanism in Section 3, but quotient local degree must not
be confused with the smooth-cover degree used here.

The nonmonic g=n=n0=1 polynomial control on current main supplies neither
a global constant Jacobian nor the actual finite-normalizer package.
Its first-order curve compatibility is not a counterexample to this note.
Localized J=1 controls have different source Euler data. Automorphisms
have no missing E. Cusps, multiple branches and special points are not
discarded: they enter at their own actual preimages and local degrees.

The surviving g=n=1 positive-jet realization problem is still open.
The new output is an all-index cost theorem with an exact non-Morse
exception, not a new assumption that every actual boundary point is Morse.

## 7. Review and execution

Review the integral leading coefficient (5), the two axis lengths in (9),
and especially the use of f=1 before replacing k_q by one. Separately
review the equality case in the global Euler budget and its use of the
actual finite identification cycle. Existing reviews are not edited or
promoted; all new statements remain AUTHOR-PROOF.

No CAS or repository-wide gate is claimed. A container git ls-remote
attempt failed with 'Could not resolve host: github.com', so a complete
checkout and the repository gate were unavailable. These are written
proofs integrated through the authorized GitHub connector, not replay
receipts. No canonical JC2 node is promoted by this commit.
