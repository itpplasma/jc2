# Independent review: exact-J squarefreeness continuation

**Verdict: PASS.** I found no invalid bridge in the squarefreeness argument or in the resulting signed valuation ledger. The frozen `candidate.patch` and result hashes both match `freeze.json`.

**Exact first gap:** none in the stated argument.

The differential calculation is correct:
\[
dG(P,Q)\wedge dP=2Q\,dQ\wedge dP=-2\lambda Q\,dx\wedge dy.
\]
If an irreducible \(h\) occurs in \(G(P,Q)\) to multiplicity \(m\ge2\), differentiating a factorization by \(h^m\) shows that the left side is divisible by \(h^{m-1}\), hence so is \(Q\). Then \(h\mid G(P,Q)\) and \(h\mid Q\) imply \(h\mid P(P+1)^2\), so \(h\mid P\) or \(h\mid P+1\). Either contradicts the unit Jacobian, since a common irreducible divisor of either pair with \(Q\) would divide its Jacobian. Thus the source polynomial is squarefree.

The two stated boundary substitutions give the displayed nonzero restrictions, so both chart orders of \(G\) are zero. In particular no irreducible factor maps identically to zero on either chart, and additivity gives the two unweighted signed sums. A negative factor order therefore requires a positive order in that same column; no individual sign follows. The continuation correctly keeps these as valuations of source-ring factors and leaves their identification with normalizer primes, the full divisor ledger, and the m=9/JC2 conclusions open.

Scope note: the squarefreeness lemma uses only \(\lambda\ne0\). The fixed-boundary ledger still applies to pairs satisfying the stated frozen boundary maps; an arbitrary affine target change need not preserve those maps. The sentence about affine changes is safe when read as explaining the allowed Jacobian scalar, not as extending the fixed-boundary assertion to transformed boundary data.

The required `proof_context.py job ...` command could not load the live job because `docs/proof-graph.yaml` currently has a YAML scanner error at line 1245, column 72. I reviewed the frozen job artifacts directly; I made no changes to them or to shared state.
