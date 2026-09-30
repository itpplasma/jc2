VERDICT: REPAIR

REVIEWED SCOPE:
Independent audit of the frozen result.md theorem and its claimed implication for a field-degree-only conductor bound. Input base is 9cb2c96276ba387c380de5693222082adaa5a142; the three artifact hashes and the sorted-path patch digest match freeze.json. No prior research packet was used as a premise. The finite etale open, polynomial Luroth step, Hermite interpolation, and monogenic trace-dual calculation were checked directly.

FIRST BAD BRIDGE:
The construction theorem assumes mu>1. The “reject a field-degree-only bound” globality wording can be read as an unconditional refutation, but the construction only proves that such a bound would force the absence of every noninverse map. Also, the global phrase “every hypothetical plane Keller noninverse” uses the degree-one reduction without stating it. These are scope/exposition gaps; no bad bridge was found in the stated mu>1 construction theorem.

EVIDENCE:
For a fixed Keller map with mu>1, the proof consistently keeps F and R fixed and varies only the source coordinate t. A generic linear x separates the finitely many complete etale-fibre points and has nonzero values on the selected tangent vectors. Hermite interpolation, followed by adding c h^2, gives one graph through exactly the chosen two points in each complete fibre with the required first derivatives. The leading coefficient gamma(c) is a nonzero polynomial, so c can also be chosen to make P(s,t-f(s)) have fixed positive degree D and nonzero constant leading coefficient. This proves finiteness over C[t,P], hence over R[t].

Over C(t), polynomial Luroth gives a polynomial parameter h for C(t)(P,Q). Since h_s divides both P_s and Q_s, and their gcd in C[t,s] is one by the full Keller identity, h is linear. The same argument after every specialization t=z proves C(p_z,q_z)=C(s), with p_z of degree D; it justifies both primitivity and the specialized minimal relation at every z. Thus each selected target point has exactly two normalization preimages, and the two prescribed image tangents are independent, giving an ordinary node.

For A=C[t,P], the monogenic trace-dual identity gives the conductor factor H_V/G_s, where G_s=P_s/gamma is the derivative of the monic minimal polynomial of s over A. Differentiating H(t,P,Q)=0 and using the Keller identity yields H_V=H_T P_s/kappa_new. Since gamma and kappa_new are nonzero constants, the full conductor is Delta S. The same calculation applies after every t=z because the specialized relation remains minimal of degree D. The conductor of an ordinary node has order one on each of its two normalization branches; the 2N distinct branch parameters therefore force deg_s Delta(0,s)>=2N. The frozen checker is correctly labelled as finite corroboration only.

REPLACEMENT ARGUMENT:
Replace the gain/no-go sentence with:

“For each fixed plane Keller map of field degree mu>1, the construction gives finite primitive source-coordinate projections with conductor degree at least 2N for every N. Consequently, a bound b(mu) uniform over all such projections and depending only on mu would imply that no noninverse plane Keller map exists. The construction does not unconditionally refute that bound: if JC2 holds, every Keller map is an automorphism, R=S, and R[t]=S for every source coordinate t, so the conductor is the unit ideal and degree zero.”

To retain “every noninverse,” add the standard degree-one reduction: if mu=1, F is birational; the Keller condition makes F etale and quasi-finite. Zariski Main over the normal target A2 makes F an open immersion U≅A2 into A2. A proper such U cannot have only codimension-two complement, since Hartogs gives Gamma(U,O)=C[x,y], forcing the affine open immersion to be an isomorphism. If the complement has a divisorial part, factoriality gives a nonconstant f whose zero set is its divisorial support; U differs from D(f) only by codimension-two points. Hartogs then gives Gamma(U,O)=C[x,y,1/f], which has a nonconstant unit, impossible for A2. Hence U=A2 and F is an automorphism. Thus every noninverse has mu>1.

CONDITIONAL SUFFIX THAT SURVIVES:
The full coordinate-fibre conductor amplification theorem for every fixed map with mu>1 survives. The trace-dual and specialization equalities, the 2N lower bound, and the separate valuation argument about a regular missing-prime coordinate are valid under their stated hypotheses. The construction concerns retained source-line nodes and makes no claim about missing-boundary nodes.

UNNECESSARY DEPENDENCIES:
The finite exact checker and the earlier source packets are not needed for the proof. No numerical Keller control, prior theorem packet, or claimed novelty was used.

NON-CLAIMS:
No noninverse plane Keller map is constructed. The existence of a uniform field-degree-only bound is not disproved unconditionally; its universal validity over all finite source-coordinate projections is equivalent to JC2 (with the degree-one reduction above). No U1/U2/U3 closure or missing-boundary node-bound refutation follows.

REOPENING CONDITION:
Any stronger unconditional rejection of the uniform bound would require independent evidence that a noninverse plane Keller map exists. A proof that such a bound holds uniformly would instead settle JC2 by the displayed implication.
