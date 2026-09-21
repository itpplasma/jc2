# Independent review: infinity-protected conductor adapter

21 September 2026. Frozen research `main@6398c0766d919b10a1c0b8e9b0873313d68a9508`.

## Verdict

**PASS, scoped; not a JC2 closure.**

Reviewed candidate SHA-256
`ab37848cce1cd3c5773f3c0ceb2521a9191f1cdcb314479d88a8fea7d6b3d134`
and checker SHA-256
`69ba7a69f52c6c2141cc6c80f99f78bea9562f7d3924b583c369fb90016bcd3f`.
The checker replay passed 15/15 tests under Python 3.14.7 and SymPy 1.14.0.

The radial substitution is valid: for `m/q` in the completed infinity ring,
`Phi(X,Z)=(X/(1+F),Z/(1+F))` is a formal automorphism for every parameter and
pulls back exactly to `(p/q_lambda,1/q_lambda)`. Equality of completed
infinity rings forces global normalization degree one: a hypothetical
degree-`e` normalization factor has local degree `e` at the unique point over
infinity, while equality of completed fraction fields forces `e=1`.

The finite delta budget plus conductor containment preserves the marked bad
branches and ordinary nodes near the actual member; it leaves no budget for
extra finite singularities.  In section 5 the resultant is monic in the line
coordinate and the generic projection discriminant has the asserted support,
so the actual member lies outside the exceptional set of the reviewed C/122
line lemma.  C/122 is a real dependency, not silently reproved here.

No bad bridge was found in sections 1--5. The adapter may identify the actual
complement with the universal-family complement. Subsequent cyclicity and
source exclusion still require the separately proved universal-space group
theorem and Keller-source consumer.

## Boundary

The theorem does not produce a useful non-shear direction; the protected
space can equal `span{1,p}`. It does not cover deepest special infinity with
no protected direction, reducible supports, or unrestricted JC2. The finite
checker verifies controls, not the universal theorem. Reopen if C/122 is
weakened, if nonbirational members enter the family, or if the adapter is
promoted without the separate group consumer.
