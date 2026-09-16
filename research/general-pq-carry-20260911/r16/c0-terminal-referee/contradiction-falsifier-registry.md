# R16-C0 contradiction and falsifier registry

2026-09-16. Checkpoint 4. One label per record. Sources and exact pins are in review-02.md, review-04.md and branch-sha-table.md. A false inference is rejected at its stated scope, not inflated into a counterexample to polynomial-plane JC2. This refresh supersedes the stale S3 descriptions of working packets; it preserves their historical evidence in prior commits.

| ID | Label | Exact control or rejected inference |
|---|---|---|
| F01 | NEGATIVE-CONTROL | A sum of brackets equals one, and beta(xi)=1 with xi^2!=0. Neither is one decomposable bracket-one pair. The short exterior certificate does not solve the nonlinear Pluecker intersection. R01-R02. |
| F02 | NEGATIVE-CONTROL | F=q^2 w^2+q^-1, G=-(2/3)q^3 w^3-w have bracket one in the rational chart, but the negative coefficient 1 fails T divisibility. Not a B2 JD falsifier. R06. |
| F03 | NEGATIVE-CONTROL | F=q^b w, G=F^m+q^(-(b+n-1))/(b+n-1) have divisible top weights and true finite-end index b+n-1>=2; they fail B_n membership. Top-weight divisibility is not a local ramification formula. R08. |
| F04 | NEGATIVE-CONTROL | P=x+y^d,Q=y is a genuine automorphism with a ramified x-projection. Projection ramification is not ramification of Q on the normalized generic P-fibre. |
| F05 | NEGATIVE-CONTROL | t -> (t^2,t^3) is birational onto its image and induces the identity on normalization despite its vanishing plane differential. This does not supply a generic-Q ramification index. R08. |
| F06 | NEGATIVE-CONTROL | O^vee dQ=O dt at Q-a=t^e. Every inverse-different differential principal part vanishes. Strict trace-dual enlargement need not create a P1 obstruction. R15,R20. |
| F07 | NEGATIVE-CONTROL | P=x+x^(e+1)y, q0=1/(e x^e) gives genuine finite-q0 ramification in the original field, but q0 is not a native polynomial. Locality and original-field membership do not replace polynomiality of BOTH coordinates. R20-R21. |
| F08 | NEGATIVE-CONTROL | Derivative saturation can have unbounded negative valuations; Gamma_r is not its O-linear span and Gamma_infinity need not be an algebra. A stable localization or finite number of punctures does not give a finite full lattice. R20. |
| F09 | NEGATIVE-CONTROL | For P=x,Q=y in the uv=zL model, missing restrictions of P are constant and Q can have missing-component poles. U2 extension needs EVERY nonconstant restriction. Its n=1 bracket dual cannot be transferred to n>=2. R03. |
| F10 | NEGATIVE-CONTROL | P=y(2y-1)^r+3x,Q=y is an automorphism. It falsifies deleting the nonconstant-L guard from the repeated-block theorem, not the guarded theorem. R05. |
| F11 | NEGATIVE-CONTROL | Actual B2 elements F=q+r,G=q^3+qr have G-width 4, but G-F^3 has width 6. They are not asserted to have constant bracket. Unconditional width monotonicity fails; fixed positive top-sum descent remains valid conditionally. R07. |
| F12 | AUTHOR-PROOF | P2's identity-map forced-minimal family has its selected component mapping to infinity, not a finite curve. Its full cluster was not replayed. It cannot refute a genuinely finite-image exclusion. R13. |
| F13 | NEGATIVE-CONTROL | P3's exact finite-image chart now has independent symbolic verification, but its native original-plane P,Q have poles of orders 6 and 8. This upgrades only the explicit control, not its full resolution package. R23-chart. |
| F14 | NEGATIVE-CONTROL | Individual residues +1 and -1 can sum to zero without either vanishing. Keep P1's individual residue fields and same-value punctures; an aggregate is not componentwise control. R11. |
| F15 | INVALID | Rejected inference: one actual top type (2,3), or numerical division of weights by their gcd, covers every minimal surface or original-plane pair. No legal source operation establishing that coverage is supplied. R06-R07,R18. |
| F16 | INVALID | Rejected inference: PN's nodal cubics are components isomorphic to A1, or exhaust the nonproper set. Their normalizations have two points above the node and exhaustion is unproved. R12b. |
| F17 | INVALID | Rejected inference: P1's native transverse identity or finite-P boundary values imply finite-Q missing-end unramifiedness in the original generic field. These are distinct fields and ramification problems. R09-R11,R20. |
| F18 | INVALID | Rejected inference: a committed contract, result file or author's verdict is a proved theorem. At S3 several heads were contracts only; at S4 U3,U4,G1,D1,X3,P3 have new results reviewed at their own scopes. HC3 still has provenance only. |
| F19 | DUPLICATE | The degree-one to four-inverse consumer appears in P1,P2,U3. It is independently reconstructed once in R14; repetition does not produce degree one or constitute three terminal advances. |
| F20 | OPEN | At frozen main 9da00616268507be84b6c548bdf1ef222c43dde5 the graph's X2 decoder path returned 404. The exact worker file was retrieved instead. Reconcile the source path before a full integration gate consumes it. |
| F21 | NEGATIVE-CONTROL | U4's regular bottom-(4,6) algebraic reciprocal certificates survive all stated endpoint restrictions but have bracket ZERO. Endpoint exactness is not a finite global bracket-one solution. R18-control. |
| F22 | NEGATIVE-CONTROL | The identity-plane divisorial chart has maximum weights (2,3) and regular end volume, but actual Poisson factor q^2/H^2, not q^2, and fails B2 negative-row membership. Invariant-only plane transfer fails. R18-control. |
| F23 | NEGATIVE-CONTROL | The exceptional trinomial A(Z^E+B/(2A))^2 has only double nonzero roots. R19's graph obstruction does not apply without further literal splitting; a formal root of its leading face is not a polynomial coordinate. |
| F24 | DUPLICATE | X3's valid bottom-(2,3) direct proof is subsumed by U4's gcd-of-negative-depths obstruction. Different proof method, same excluded stratum; neither is a positive-top-(2,3) closure. R18,R22. |
| F25 | DUPLICATE | D1 and G1 both compute the same family's exact annihilator (P^e). Do not count the shared family as two universal FE advances. G1's gluing and rational-pullback obstruction are separately reviewed in R21. |
| F26 | INVALID | Rejected inference: a rational top form makes the canonical divisor class principal or torsion. P3 only gives a conditional canonical-class diagnostic and explicitly does not prove torsion. R23. |

## Decisive new exact equations

For F21, with T=w(w-1) and g=2, both R=T^3,A=-2T(2w-1) and R=w^3(w-1),A=2T satisfy

    2RA'-R'A=2R.

Yet F=q^-4R^2 and G=q^-6R^3 satisfy {F,G}=0. The missing intermediate rows and the constant bracket are genuine remaining conditions, not omitted bookkeeping.

For F22, H=1+w/q^6, X=q^2H,Y=q^3H^2 satisfy

    J_(q,w)(X,Y)=q^-2H^2,
    q=X^2/Y, w=X^9/Y^4-X^12/Y^6.

Using the wrong surface bracket gives {X,Y}=H^2, not one. A rational chart can faithfully expose a divisorial control without being a permitted polynomial source change.

For F07/F25, local primitives on D(x),D(1+x^e y) differ by 1/(eP^e). At the two affine components of P=0 their leading pole coefficients differ, so a single rational h(P) cannot remove both. The exact native unit-class annihilator is (P^e); this exponent is specific to the family, not a universal equality with a different length.

For F13, P=u+w^3-3w,Q=uw+3w^4/4-3w^2/2 satisfy J_(u,w)=u, but the chart w=(xy-1)/x^2 has native pole orders 6,8. The local geometry is not a polynomial-plane counterexample even after its determinant identity is exactly verified.

## Registry execution scope

The first 2,761-assertion referee run covers the earlier decoder, exterior certificate, row and rational controls. The 470-assertion supplement covers the new explicit equations, including F13,F21-F23 and the D1/G1 family identities. Written geometric packages not fully audited retain AUTHOR-PROOF. No finite test or independent proof of a control changes any missing terminal premise.

OPEN
