# Rank-one Gaussian twists retain the actual source defect

13 September 2026. PROVED HERE at the parameter and fiber scopes below;
independent Astra/max audit PASS. Extracted without mathematical changes
from section B of the frozen alternative-route wave; see
`source-reduction-wave-independent-review.md` for hashes and review evidence.
Unrestricted JC2 remains OPEN.

## Working packet

TERMINAL CLAIM: original unrestricted JC2 with all four polynomial inverse
identities. This theorem tests a proposed defect-acyclicity mechanism.

ESTABLISHED: R=C[P,Q] subset S=C[x,y] for an actual polynomial Keller pair;
the commuting polynomial dual frame D1(P)=D2(Q)=1, D1(Q)=D2(P)=0;
the actual defect N=S/R, not a localized or formal substitute.

FIRST GAP TESTED: whether a rank-one quadratic or mixed linear twist
annihilates N automatically. The lower bound below refutes that implication
whenever the displayed actual fiber index is positive.

FALSIFIER: invalid passage from a formal series to rational independence;
an omitted finite-Q puncture; or arbitrary numerical specialization.

CHECK: a universal formal Gaussian identity and complete curve-index proof,
with a separate inverse-coordinate and finite-puncture behavioral oracle.
No polynomial inverse or positive G0/G1 producer is supplied.

## 1. An exact rank-one Gaussian specialization map

Fix a value a for which C_a=Spec A_a, A_a=S/(P-a), is nonempty. All its
components are smooth because dP never vanishes. D2 preserves (P-a), and
induces a derivation delta on A_a. Its dual form is dQ, which trivializes
Omega^1(C_a), including on every component.

Let epsilon be an indeterminate and let lambda be either a fixed complex
number or an independent indeterminate. Write k=C in the first case and
k=C(lambda) in the second. Define

    V_(a,lambda)=(A_a tensor k)/(delta-lambda)(A_a tensor k),
    A=epsilon D1-(P-a),       B_lambda=D2-lambda.

The operators A and B_lambda commute. Complexes below are in degrees 0,1,2;
their top cohomology is the vector quotient by A and B_lambda images.

**Theorem B.** If V_(a,lambda) has finite dimension r over k, then

    dim_(k(epsilon)) H^2 K(A,B_lambda;N tensor k(epsilon)) >= r,
    N=S/R.

The dimension on the left is allowed to be infinite. No finiteness or base
change of the global twisted cohomology is assumed.

**Proof.** Put

    E_a(f)=sum_(j>=0) epsilon^j/(2^j j!) *
                    (D1^(2j)f mod(P-a)) in A_a[[epsilon]].       (B1)

This is a well-defined formal series for each polynomial f. Leibniz gives

    D1^(2j)((P-a)f) mod(P-a)=2j D1^(2j-1)f mod(P-a).

Shifting j in (B1), and using [D1,D2]=0, gives the exact formal identities

    E_a(Af)=0,
    E_a(B_lambda f)=(delta-lambda)E_a(f).                        (B2)

Extend coefficients from k[epsilon] to k(epsilon), embedded in k((epsilon)).
Taking the coefficientwise quotient by delta-lambda defines a k(epsilon)-
linear map

    S tensor k(epsilon) /(A S+B_lambda S) -->
                                      V_(a,lambda)((epsilon)).  (B3)

Choose a k-basis v_1,...,v_r of V and representatives f_i from A_a tensor k,
then lift f_i to S tensor k. The images E_a(f_i) are v_i+O(epsilon). Their
coefficient matrix in this basis is I+O(epsilon), invertible over
k[[epsilon]]. They are independent even over k((epsilon)), hence their
global classes are independent over k(epsilon). This proves the bound on S.

On R tensor k(epsilon), B_lambda=partial_Q-lambda is surjective. If lambda=0,
this is polynomial antiderivation in Q. If lambda is nonzero, its inverse
on each polynomial is the finite series

    -(1/lambda) sum_(j>=0) (partial_Q/lambda)^j.

Thus the target top cohomology is zero. The short exact sequence
0 -> R -> S -> N -> 0 of the commuting-operator complexes gives an
isomorphism on top cohomology from S to N. No pointwise inverse of F is used.
QED.

For lambda=0, r=dim H^1_dR(C_a). Consequently a rank-one quadratic mixed
complex is not automatically acyclic merely because the full-rank critical
point argument does not apply to it. It can retain an entire actual fiber's
cohomology.

## 2. Exact curve index, retaining every puncture

Suppose C_a is connected, with smooth projective completion of genus g,
s punctures, and pole divisor M of Q of degree m. Then

    dim V_(a,0)=2g+s-1,
    dim V_(a,lambda)=2g+s+m-2  for lambda nonzero.               (B4)

For several components, sum the formulas component by component. There is
no assumption that all punctures are poles of Q. In particular punctures
with finite Q remain in s.

Here is a proof of the nonzero-lambda formula, rather than an invocation of
stationary phase. On the complete curve let D be the reduced puncture
divisor and, for sufficiently large integer n, consider

    d-lambda dQ: H^0(O(nD)) --> H^0(Omega^1((n+1)D+M)).         (B5)

At a pole of Q of order m_p, the lambda term sends a new function pole of
order n+1 to a new differential pole of order n+m_p+2, with nonzero leading
coefficient. At a puncture where Q is finite, the ordinary derivative sends
the new pole to order n+2, again with nonzero coefficient. For large n,
Riemann-Roch gives all these independent principal parts. Thus the induced
map between the quotients when n is increased by one is an isomorphism.
The cokernels stabilize and their limit is the full affine cokernel.

The kernel is zero: df=lambda f dQ for nonzero rational f would make
dlog f=lambda dQ; at a pole of Q the right side has order at least two,
whereas a logarithmic derivative has at most a simple pole. The function Q
is nonconstant, so it has a pole on the completion. The large-n dimensions
of the two spaces in (B5) differ by 2g+s+m-2. This proves the second formula.

For lambda=0 use H^0(O(nD)) -> H^0(Omega^1((n+1)D)); the same stabilization
and its one-dimensional constant kernel give 2g+s-1.

The only quoted general input here is Riemann-Roch/duality for a smooth
projective curve. The exact hypotheses and dimension formulas were checked
in the primary Stacks references [0BS6](https://stacks.math.columbia.edu/tag/0BS6)
and [0BY6](https://stacks.math.columbia.edu/tag/0BY6). Smoothness, the complete
puncture divisor, and all Q pole orders are explicitly retained above.

If a is chosen with C_a connected and deg(Q:C_a->A^1)=mu, Theorem B gives

    dim H^2 K(A,B_lambda;N tensor k(epsilon))
       >= b1(C_a)+mu-1 >= mu-1    (lambda nonzero).             (B6)

The connected-fiber and degree hypotheses are stated, not silently removed.
They hold on the usual generic connected-fiber open of a reduced Keller
coordinate. The present theorem does not depend on choosing that reduction;
(B1)-(B5) apply at every nonempty fiber, with sums when disconnected.

## 3. Parameter and evidence boundaries

Theorem B holds over C(epsilon) for each FIXED lambda, including lambda=0,
and over C(epsilon,lambda) for independent lambda. In the latter case the
rational reparametrization b=epsilon*lambda identifies the complex, after
scaling B_lambda by epsilon, with the generic rank-one quadratic-plus-linear
pair

    epsilon D1-(P-a),       epsilon D2-b.

This does NOT establish specialization along lambda=c/epsilon for every
fixed nonzero c. The moving-pole formal series need not permit that
substitution. No claim about every numerical epsilon is made either.

For lambda=0 this is the natural rank-one quadratic counterpart of the
already banked full-rank Gaussian obstruction. For nonzero lambda it also
detects the missing-sheet term m-1 on the actual curve. These are lower
bounds and falsifiers of an automatic-acyclicity producer; they do not
remove the defect and do not prove mu=1.
