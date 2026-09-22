# Independent connection-orbit audit

VERDICT: PASS WITH SCOPE (INDEPENDENT-PASS-WITH-SCOPE).

REVIEWED SCOPE: The canonical connection on the literal quotient H=S/delta(S); the actual Keller positive-orbit residue-zero and generic rank bounds; the exact rational-slice eigenconnection control; and the distinct full-boundary double-cover residue-growth control. Neither finiteness of the actual B-orbit nor absence of B-torsion is concluded.

FIRST BAD BRIDGE: none in the asserted results. The candidate explicitly leaves the uniform actual-source denominator bound and localization-kernel control unproved.

## Frozen provenance

Base: `28f19566fb3eeab8d2a34c99e74668c6b950328e`.
Patch SHA256: `d0fed0005e540e63b32dcb189831558eeb2ab44d195c48cca7872c86288a4c16`.
Proof SHA256: `ef16346996748a917c16491dd3543c28e5a2007a69be76f6c485cd690f7057b6`.
Checker SHA256: `bb33bd39bac1ffe9e491a254096c33dc933646c03fa38b2f8d181ffa672e70bd`.
All candidate-file, dependency-file and patch digests in freeze.json were recomputed successfully. I reused the unchanged independent reviews of the rational-slice full space, the Briancon double cover, the actual constant residues, and logarithmic exact-image avoidance at their stated scopes. I read the two control proofs for the new connection applications. No authority or author file was changed.

## Connection and actual-source reconstruction

Write omega=dx wedge dy. With delta=(-u_y,u_x), the relative frame satisfying du wedge alpha=omega gives dh=delta(h)alpha. A horizontal lift E satisfies E(u)=1. Lie differentiation of du wedge alpha shows that the coefficient of the induced relative Lie derivative is E(a)+div(E)a, with the plus sign. Directly, [E,delta]=-div(E)delta, so this operator sends delta(h) to delta(Eh). This establishes descent on the literal quotient before localization; it does not assume that quotient torsion-free.

The partial derivatives form a unimodular pair, so every two polynomial lifts differ by h delta with h polynomial. The difference of the coefficient operators is delta(ha), hence zero in H. For normalized Jac(u,v)=1, epsilon=Jac(-v,-) has epsilon(u)=1 and divergence zero. Thus the connection is exactly [epsilon(a)], not its negative and not an uncorrected arbitrary horizontal derivative.

On the smooth affine generic curve, alpha is a regular nowhere-vanishing relative differential: the unimodular gradient trivializes the relative cotangent module. Algebraic de Rham H1 of an affine curve is its regular differentials modulo exact differentials, identifying it with H_K. The same lift-difference calculation works for lifts regular on this generic affine curve.

Residue commutes with the connection after extending constants and the base derivation to geometric punctures. Changing horizontal lift contributes an exact differential, of zero residue. The actual fixed marked sections have constant residues at mate poles by the reviewed theorem and zero residues at all other omitted points because they are regular there. Therefore every positive iterate has zero residues everywhere. The residue exact sequence for the punctured smooth proper curve identifies the kernel with proper-curve H1_dR of dimension 2g. This bounds the positive generic orbit by 2g. The residue image of the full orbit has dimension at most k-1 because only the initial classes contribute, supported on k mate poles with total residue zero. Thus the full generic bound is 2g+k-1 even if the source has more punctures. The positive orbit need not itself be nonzero. The full orbit is nonzero when U_D is nonzero, by generic exact-image avoidance.

This reasoning is exclusively generic and makes no finite-lattice inference. Local integration of higher polar terms does not construct a simultaneous global primitive regular on the affine source. Nor does a bound after localization resolve the possible kernel H -> H_K.

## Rational-slice quotient control

In coordinates (x,z), source volume is x^(-g-1) dx wedge dz and the transported source bracket is x^(g+1) times the coordinate Jacobian. The Euler lift has E(x)=x/(ju), E(z)=gz/(ju). It satisfies E(u)=1, E(v)=-v/u, and its divergence relative to source volume is -1/u. The two coordinates u,v are independent because Jac(u,v)=1. Consequently epsilon=E+(v/u)delta, and the corrected lift coefficient is

`E(x^n)+div(E)x^n = ((n-j)/j) x^n/u`.

The difference to epsilon(x^n) is exactly delta(x^n v/u). This proves the identity universally in g and n, including its correction sign. Since x*(z^2+x^(2g))=u, x is a unit in S_K; hence x^n v/u is in S_K. The reduction is genuinely modulo delta(S_K), not merely modulo derivatives of arbitrary rational functions.

The associated differentials are a basis of holomorphic differentials on the proper genus-g curve. No nonzero holomorphic differential can be an exact rational differential: a pole of a primitive would create a pole of its derivative, and a pole-free primitive on a proper integral curve is constant. This independently establishes the nonzero, independent quotient classes needed for the pole argument.

The Leibniz rule yields falling factorials of lambda=(n-j)/j, rather than powers of lambda. Here -1<lambda<0, so all factorial coefficients are nonzero. In any fixed generic vector-space basis extending these independent classes, the corresponding u=0 poles are unbounded. A finitely generated B-submodule has bounded poles in every fixed rational basis. Thus this orbit is not finite even as a B-submodule of H_K. This conclusion does not assert that rational epsilon is an operator on the entire unlocalized source H. The control has the rational primitive and full mate-polar space, but has proper source ideal and no polynomial mate.

## Full-boundary double-cover control

For a=xp, the given volume cancels x to give -(3/2)p dp/w. With t=1/p and w~A/t^2, A^2=64+36u, its differential is +(3/(2A))dt/t to leading order. The old infinity valuations of X are -2, so the double cover x^2=X is unramified there; over geometric constants the two lifts preserve that residue. This proves the claimed signs and factors.

At c=-16/9, each chosen residue is a nonzero constant times (u-c)^(-1/2). Extend the derivation to the algebraic function field containing that branch. Its n-th derivative has valuation -n-1/2 and nonzero coefficient. Exact differentials have zero residue; hence these are cohomological obstructions. Any finite B-module has residue images of uniformly bounded valuation since every polynomial in u has nonnegative valuation at c. Therefore the connection orbit cannot be finite over B. No extension of the curve or its marking over c is needed: the valuation is applied to the generic algebraic residue functions.

This control has the full source-boundary space and source unit ideal, but lacks a rational primitive and actual constant residues. Its separate single-pole zero-residue marking is not substituted into this argument. Combining it with the other control would be invalid; the candidate does not do so.

## Computation

The author's check.py ran successfully. The independent oracle.py instead transports the volume and bracket to (x,z), checks the divergence correction and quotient identity for g=1,2,4, rejects the opposite correction sign, and checks five falling-factorial iterates. It also tests the canonical formula on a non-Hamiltonian polynomial horizontal lift with nonzero divergence, rejecting the uncorrected operator. A local t=1/p expression independently checks the infinity residue and its derivative valuations, with constant residue as a zero-derivative control. All final checks pass. The first oracle run failed on structural equality of differently presented rational expressions; replacing that comparison by exact rational cancellation resolved the test-code issue. No mathematical identity was changed. Finite replay supplements, rather than replaces, the universal derivations above.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: Both controls and the actual generic rank statement pass. Actual B-finiteness remains open, including denominator and any localization-kernel obligations.

UNNECESSARY DEPENDENCIES: Holomorphic nonexactness directly establishes the needed nonzero eigenclasses; no special-fibre cohomology injection is needed. The residue-growth proof needs only one explicitly nonconstant residue, not computation of the entire connection matrix.

NON-CLAIMS: No actual-source nonfiniteness, uniform denominator bound, global torsion theorem, finite B-lattice, unrestricted JC2 proof, or novelty certification. The geometric argument is about curve fibres; it gives no surface-fibre conclusion for the C3 control.

REOPENING CONDITION: A changed connection normalization, primitive carrier, marking, residue formula, or actual-source finiteness claim requires review of that changed implication.
