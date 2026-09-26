# Which recursion is legitimate? Two exact guards

23 September 2026. **AUTHOR-PROOF; independent review required.**
These guards correct an overly optimistic suggestion in the preceding
conversation. They do not say that every possible descent is impossible.
They identify what the suggested operations actually preserve.

## 1. Coordinate changes cannot lower the intrinsic normalization defects

Let F=(P,Q):A^2->A^2 be any Keller map, R=C[P,Q] subset S=C[x,y], L=Frac(S),
and A the integral closure of R in L. For source/target polynomial
automorphisms alpha,beta put F'=beta o F o alpha.

**Lemma I.** The finite normalizations and original-source embeddings of
F,F' are isomorphic, after the corresponding target/source identifications.
Their nonproper divisors have the same number of components. The missing
primes, their normal and residue degrees, and singularities of the marked
pair (Y,Y\X) are carried bijectively. The intrinsic multiplicity excess of
the target divisor is unchanged.

Proof. Target postcomposition changes the generating pair, not the
subring: C[beta_1(P,Q),beta_2(P,Q)]=C[P,Q], by beta^{-1}. A source
automorphism induces an automorphism of S and L and transports R. Integral
closure is functorial under a ring isomorphism, because monic integral
equations and their inverses transport. Thus A and the open immersion
Spec(S)->Spec(A) are transported. The discrete valuations at prime divisors,
the residue-field extensions and the local rings are isomorphic. Finally
beta is proper and alpha is a homeomorphism, so the nonproper set is
beta(S_F). Its branch multiplicities are invariant under the induced local
analytic isomorphisms. QED.

Consequently the earlier tuple (number of components, singularities of Y,
missing residue defects, number of missing primes, intrinsic excess) does
not decrease under coordinate changes. Polynomial degrees and their gcd can
change, but a degree simplification does not remove the invariant R5/R7
defects. This blocks that particular claim of a counterexample descent.

## 2. Resolution and filling do not automatically preserve an A^2 source

Resolving a singular normalizer keeps the original A^2 open subset, but the
resolved surface is not a new finite normalization: its exceptional curves
are contracted by the composite map to the target. A finite map cannot have
a positive-dimensional fibre. The resolved surface also contains complete
curves, so it is not affine, let alone A^2. Local uniformizing covers are
local analytic constructions, not new global polynomial Keller maps.

Likewise adding omitted curves changes the open source. The smooth affine
surface Y={xz=y(y-1)} contains X=Y\{x=0,y=1} isomorphic to A^2 through

    (a,t) -> (a,a t,t(a t-1)).

But Y is not A^2: divisor localization gives Pic(Y)=Z[M], since X has
trivial Picard group and both X and Y have only constant units. Filling M
therefore changes the plane even though it simplifies a missing-divisor
list. This is a geometry control, not a Keller counterexample.

An actual new-counterexample descent must separately prove the new carrier
is A^2, the map is polynomial with nonzero constant Jacobian, noninvertibility
is preserved, and a well-founded invariant strictly decreases. None follows
from resolution or component erasure alone.

## 3. Why formal fixed points are not a polynomial endpoint

The operator T(f)=1+u f is contractive in the u-adic topology. Starting at 1
produces the polynomial iterates 1+u+...+u^n. Its unique formal fixed point
is 1/(1-u), which is not polynomial. Thus formal convergence, even with a
unique fixed point and polynomial approximants, does not yield polynomial
inverse identities or literal-ring integrality.

Our Newton solver in check_descent.py uses this distinction correctly: it
constructs only exact finite jets for the end. The all-depth termination
proof comes instead from primitivity and a strict chain of finite cyclic
stabilizers. It does not assert that the convergent Puiseux series terminates.

## 4. The positive recursion retained here

The map F, the original source and the finite normalization never change.
The information to be processed has stabilizers

    mu_(d_0) > mu_(d_1) > ... > mu_(d_g)={1}.

At each step we preserve the term that breaks the current symmetry and
then continue on the remaining stabilizer. No information is discarded at a
step where it still distinguishes two sheets. The terminal fixed condition
is that no unresolved rotational identification remains. It certifies a
marked boundary description, not invertibility.

To upgrade such a recursion to JC2, a separate global exclusion must be
proved for the terminal *actual marked source configuration*. Hiding that
condition behind the word "fixed point" would simply rename the old blocker.
