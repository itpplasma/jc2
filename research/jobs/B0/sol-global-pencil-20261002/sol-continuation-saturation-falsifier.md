# Complete triangularizable-family exclusion for saturation falsifiers

MODE / RESULT: DISCOVER / exact unbounded family theorem; genuine narrowing.
Consumer: B0_NEW_GLOBAL_INPUT. Worker evidence; independent review pending.
Base commit: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full tracked patch SHA256 (`git diff HEAD --binary`, including staged state):
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Exact input SHA256:
- `docs/agent/mathematical-contract.md`: `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`
- `research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-whole-multiple-fibers.md`: `e56eaab133272ce3d52b139c4b4cd9f3998669159735e0ca08d8ac31764dbb39`
- `research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-all-positive-review.md`: `f3ed736bce0467c6e8d0fa9e493f8252b9ee69b0c4ee116ed35ad9545a6343a4`

## Hypothesis ledger and theorem

Original universal hypotheses: E is polynomial on the ENTIRE C2;
div E=c=r+s; coprime integers 1<r<s; a finite NONEMPTY affine zero set;
EVERY zero is nondegenerate with eigenvalues {r,s}; nonconstant rational
first integral H=F/G in reduced presentation; H has checked connected
generic fibers on C2 minus its finite base set.

ADDITIONAL theorem hypothesis: E is polynomially triangularizable.
This means a polynomial AUTOMORPHISM puts it in the form

    E=A(x) partial_x+(B(x)y+C(x)) partial_y,
    A,B,C in C[x].

A polynomial automorphism has constant nonzero Jacobian, so it preserves
constant divergence, the complete zero set and its eigenvalues, generic
fiber connectedness, and the entire source. No curve is deleted.

THEOREM: Under these hypotheses, E is polynomially conjugate to
r u partial_u+s v partial_v (possibly interchanging r,s). Its complete
zero set has exactly one point. Every primitive rational first integral
is a Mobius reparametrization of v^r/u^s. Consequently it has exactly two
whole multiple members, of multiplicities r,s, and no partially repeated
additional member. There is no degree bound in this theorem.

This theorem excludes the whole polynomially triangularizable class
from BOTH requested falsifier searches. It does not establish the
universal implication or classify arbitrary integrable polynomial fields.

## 1. All roots, including roots with no zero of E

The divergence equation gives

    B(x)=c-A'(x).

A identically zero would give E=(cy+C(x))partial_y and an entire curve
of zeros, contrary to finiteness. A nonzero constant would give no zero,
contrary to nonemptiness. Thus A is nonconstant.

Let a be ANY root of A, with multiplicity retained. If A'(a)=0, then
B(a)=c!=0 and there is a unique zero (a,-C(a)/c); its derivative is
triangular with eigenvalues 0,c. Nondegeneracy excludes this. Thus EVERY
root of A is simple.

For each such root a there are exactly two cases:

* B(a)!=0: there is a unique zero (a,-C(a)/B(a)), with eigenvalues
  A'(a),B(a). The ALL-zero hypothesis forces A'(a) in {r,s}.
* B(a)=0: A'(a)=c. If C(a)=0, the whole vertical line is zero, contrary
  to finiteness. Hence C(a)!=0 and there is NO zero above this root.

Therefore all roots, not merely roots yielding selected nodes, satisfy

    A'(a) in {r,s,c} subset R_(>0).                    (1)

No rational-integrability assumption is needed for this reduction.

## 2. Complete infinity residue obstruction, arbitrary degree

For N=deg A, all finite poles of dx/A(x) are precisely its N simple
roots. Their residues are 1/A'(a). There are no other finite poles.
If N>=2, writing z=1/x gives

    dx/A(x) = -z^(N-2)/(leading(A)+O(z)) dz.

At the ONE complete infinity point of P1_x, its residue is zero and
its order is N-2. The complete residue theorem gives

    sum_(A(a)=0) 1/A'(a)=0.

Every summand is positive by (1), a contradiction. Hence N=1.
For N=1 the infinity residue is exactly -1/A'(a), balancing its sole
finite root; no infinity valuation was discarded.

Write u=x-a and A=alpha u. B=beta=c-alpha is constant. If beta=0,
the root either gives an entire line of zeros or no zero, already
excluded. Thus there is one zero, and {alpha,beta}={r,s}.

## 3. Polynomial shift, with every resonance checked

Expand C(a+u)=sum C_n u^n, a FINITE polynomial of arbitrary degree.
Define

    h(u)=sum C_n/(alpha*n-beta) * u^n.

All denominators are nonzero. At n=0 they equal -beta. For n>=1,
a zero would say beta=n alpha. If beta<alpha this is impossible;
if beta>alpha, coprimality and alpha>1 exclude divisibility. This checks
both possible eigenvalue orders and every polynomial degree.

The polynomial automorphism v=y-h(u) has determinant one and gives

    alpha*u*h'(u)-beta*h(u)=C(a+u),
    E(u)=alpha*u, E(v)=beta*v.

This is an exact whole-plane conjugacy, not a rational source change.

## 4. Primitive first integral, complete members and saturation

Assume alpha=r,beta=s after interchange. The rational invariant field of
weighted Euler is C(tau), tau=v^r/u^s: on the dense two-dimensional torus,
the weight-zero character lattice is generated by (-s,r). Thus H=phi(tau)
for a rational phi. A generic tau-fiber is the irreducible binomial
v^r-tau0*u^s=0, since gcd(r,s)=1.

If deg phi=k>1, a generic H value pulls back to k distinct such curves.
They meet only at (u,v)=(0,0), the removed base point. Hence the generic
H fiber on its actual morphism carrier has k connected components.
Checked generic connectedness forces k=1; phi is Mobius. The connectedness
hypothesis is used HERE, not inferred from local positive node data.

In the frame F=v^r,G=u^s, EVERY complete member is now accounted for:
zero is v^r (whole multiplicity r), infinity is u^s (whole multiplicity s),
and every other member v^r-t*u^s is irreducible and reduced. Their
whole-member gcds are r,s,1. Mobius reparametrization only relabels values.
The full polynomial gcd and unsaturated field are

    d=u^(s-1)v^(r-1),
    W=d (r*u,s*v),
    E=W/d,
    div W=2rs*d, E(d)=(2rs-c)d.

Thus d divW-W(d)=c*d^2 exactly, with every repeated component present.
Polynomial conjugacy transports this equality and its divisor through
the entire source, up to harmless nonzero scalar normalizations.

For a generic tau0!=0,infinity, the complete normalization is P1_t,
u=t^r,v=a*t^s with a^r=tau0. Its affine cusp normalization is A1_t.
There is precisely ONE infinity point. The time form is dt/t and the
rational divergence eigenfunction has h=constant*t^c; its orders are
+c at the retained node and -c at infinity. Every generic-leaf boundary
valuation is accounted for; there are no finite-nonzero h escape points.

## 5. Oracle, first remaining bridge, and surviving suffix

The decisive oracle is the COMPLETE rational differential dx/A on P1
and the exact all-roots case split. No search cutoff is used. A small
symbolic check at r=2,s=3,C=x^7+2x^3+5 returned the shift residual zero,
full gcd x^2*y, saturated components (2x,3y), and divergence-certificate
residual zero. Mutation A=x^2-1 gives derivatives 2,-2, explicitly
violating the required positive ALL-roots condition. These are identity
controls; the universal proof above carries the theorem.

FIRST REMAINING BRIDGE: the full hypotheses do not presently imply that
E is polynomially triangularizable. No such implication was assumed.
For nontriangularizable fields, the global primitive pencil may reconnect
multiple local node branches through infinity; connected generic fibers
alone do not ban local H=phi(v^r/u^s) of degree greater than one.

The controller's rational eigenfunction V=FG/d has E(V)=cV and
J(H,V)=-(c/lambda)H. A repeated component at a nonzero finite H value
can give V a pole. Such a rational pole is not itself an affine zero or
an affine pole of E. The needed universal bridge is exclusion of those
poles/partial members by the COMPLETE plane embedding and primitive
pencil, or an independent triangularization theorem. This theorem
supplies that exclusion only in the stated triangularizable class.

SURVIVING SUFFIX: any verified actual-source adapter to this class gives
one zero and exactly two whole multiple members. No such adapter is
claimed; actual Keller primitive replacement remains independently audited.
NON-CLAIMS: no universal all-positive theorem, no full-hypothesis
counterexample, no finite-ansatz extrapolation, no theorem promotion.
