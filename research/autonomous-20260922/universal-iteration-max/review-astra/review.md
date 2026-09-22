# Independent flow audit

VERDICT: PASS

REVIEWED SCOPE: The autonomous local obstruction, polynomial time-dependent
Hamiltonian construction conditional on existence through time one for every
initial point, and almost-everywhere real-periodicity counterexample. Evidence
is INDEPENDENT-PASS-WITH-SCOPE; no unrestricted JC2 conclusion follows.

Frozen inputs: base `f43084fb6918dff2ad4623461d145d5da48d1c9d`;
`proof.md` SHA256 `c098a15642768a15c2012487866c2f349d6b66aae34c2947b42724aa44b0f201`;
addition patch `/tmp/jc2-flow-proof.patch` SHA256
`f2bc50b622bf8847ac49c1688537a4599f342c7fa2fc3d44b979c5fa8ff0a1d4`.
Both hashes were independently recomputed. Review date: 2026-09-22.
Reviewer: fresh `audit_flow_control_low`, independent of the author.

FIRST BAD BRIDGE: none.

## Independent reconstruction

The only fixed point of F is zero, and DF-I has determinant four. Any
autonomous local flow satisfies D(phi_1)X=X composed with phi_1, by uniqueness
of solutions and the local flow law. This identity remains valid when the
trajectory leaves the starting neighborhood, provided the stipulated flow
exists along the whole interval. Hence X(0)=0. In particular a nonstationary
periodic orbit through zero is impossible: its tangent would give an
 eigenvector of DF with eigenvalue one.

Here is a separate algebraic certificate for the crucial logarithm
obstruction. Write M=-I+N, N=[[0,1],[0,0]]. If exp(A)=M then A commutes with M
and therefore N. Direct multiplication gives A=[[a,b],[0,a]]. Divergence
zero implies 2a=0, so A=bN and exp(A)=I+bN, whose diagonal entries are one,
contradicting M. This proves the obstruction for every holomorphic
 divergence-free autonomous vector field; Hamiltonianity supplies precisely
that necessary hypothesis. No classification of matrix logarithms is needed.

The inverse of F and its Liouville primitive follow by substitution:
(-x+y)(-dy)-x dy=-y dy. Under the stated contraction convention the
primitive -y^2/2 generates (-y,0), giving the stated complete shear.

For the time-dependent construction, each homogeneous degree-d part of G
contributes t^(d-1), so G_t extends polynomially to t=0 with G_0=id.
Differentiation in z gives DG_t(z)=DG(tz); thus its determinant is one even
at t=0. Its adjugate is polynomial. Expanding div(DG_t^-1 dot(G_t)) cancels
all mixed second derivatives and leaves exactly the time derivative of its
Jacobian determinant. The resulting polynomial closed one-form has a
polynomial primitive, including polynomial dependence on t. The chain rule
gives d(G_t(z(t)))/dt=0. Existence through one at every initial point then
gives a holomorphic endpoint map S with G composed with S=id: local
holomorphic dependence along each compact trajectory interval suffices.
This argument supplies no such existence bound and claims no polynomiality
of S.

For the recurrence example, set n=x_0 cos(t)+sin(t), d=cos(t)-x_0 sin(t).
Then n'=d, d'=-n, giving (n/d)'=1+(n/d)^2 and
(y_0 d^2)'=-2(n/d)y_0 d^2. This independently verifies the ODE and its
initial data. A real-time zero of d would require x_0=cot(t) real;
therefore every nonreal x_0 gives an everywhere-defined pi-periodic
trajectory (both n,d change sign). For real x_0 a positive zero exists,
and n^2+d^2=1+x_0^2>0 rules out simultaneous numerator cancellation.
The real-x_0 exceptional set has real dimension three in C^2 and measure
zero. This is real-time almost-everywhere periodicity, not complex-time
completeness or completeness of the distinguished V_t family.

EVIDENCE: Exact symbolic identities reconstructed above, including a
separate commutant certificate. No numerical experiment, finite search, or
external theorem requiring a source adapter was used. No executable check
is necessary for these explicit certificates.

REPLACEMENT ARGUMENT: none required; the commutant proof is an alternative.

CONDITIONAL SUFFIX THAT SURVIVES: The time-dependent inverse construction,
with existence through time one for every initial point retained explicitly.

UNNECESSARY DEPENDENCIES: The higher-dimensional cotangent control and all
older iteration claims are motivational only. The matrix obstruction uses
only divergence zero, not global Hamiltonianity or polynomiality.

NON-CLAIMS: No new classification of Keller maps, no completeness theorem,
no obstruction to time-dependent flows, and no universal JC2 resolution.
The affine normalization does not transfer the autonomous obstruction into
an obstruction for all normalized maps tangent to the identity.

REOPENING CONDITION: A route through the special V_t needs a genuine
all-initial-point existence argument or another global inverse producer.
