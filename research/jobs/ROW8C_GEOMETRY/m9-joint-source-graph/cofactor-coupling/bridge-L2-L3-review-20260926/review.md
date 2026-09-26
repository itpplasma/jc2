# Scoped review of cross-lane L2-L3 for the m9 geometry route

26 September 2026. Review input is `research/coord-20260926/cross-lane-bridges/lemmas.md` at commit `32cdf24a3618b300882305bae842f84dda471cbe`, sections L2-L3. This review checks the stated identities and their use by the assigned cofactor-coupling and nonlinear-RH capsules; it does not promote either lemma or a graph edge.

## L2: identities check, missing incidence producer remains

For an actual source with constant nonzero Jacobian, the formal inverse makes the source map etale. Base change of the nodal target curve is therefore reduced and etale-locally the same ordinary node; normalization gives the two branches labelled by z=+i and z=-i. On each normalized factor, retained points are unramified over the z-line. Completing its map to projective curves then gives the stated count n_i-D_i(a) for the retained points in a finite fibre. Counting the +i and -i branches gives the row and column margins for the actual N_ij; no independent pairing of roots is used.

The cofactor zero count also checks: at a transverse crossing with a distinct factor, C_i has a simple zero on the i-branch; at a self-node it is a unit on both branches. Since C_i is regular on the affine normalization, its affine zero degree equals minus the sum of its orders at all omitted projective points, including omitted points over finite z. Finally, J(P,G)=2 kappa Q and G=h_i C_i give C_i J(P,h_i)=2 kappa Q on the factor. Along the factor dP=J(P,h_i) dx/(h_i)_y. With P=z^2 and Q=z(z^2+1), this yields kappa dx/(h_i)_y=C_i dz/(z^2+1).

These are useful, complete same-source constraints on an admitted component. They do not produce a forbidden edge or independent boundary budget. The margin inequality is elementary once an allowed edge relation E is known; with all edges allowed and balanced totals it has no contradiction. Disjointness of missing primes does not supply E, and the identity-coordinate Keller control confirms that a self-node need not create a cofactor zero. Thus L2 does not supply the missing M9-INCIDENCE producer for `cofactor-coupling`.

## L3: exactness consumer checks, nonexactness producer remains

For a polynomial Keller pair, d(P dQ-kappa x dy)=0. A closed polynomial one-form on affine two-space has a polynomial primitive K. On a normalized component, the target parameterization gives P dQ=d(3z^5/5+z^3/3), hence kappa x dy=d(3z^5/5+z^3/3-K). The exactness statement is therefore on the complete component function field, not only at selected branches. If the pole divisor of omega=x dy is known, any rational primitive has poles bounded by D_omega=sum max(-ord(omega)-1,0)b; exactness is then finite-dimensional membership in d L(D_omega). A complete Riemann-Roch basis and exact rank certificate can reject a proposed component profile.

L3 supplies no component's actual x,y pole orders, and it proves exactness rather than nonexactness for every admitted source component. No source argument here forces a residual component to fail the d L(D_omega) test. It is therefore a conditional M9-AREA consumer, not the missing nonexactness producer. It also gives no relation to the extreme Laurent coefficients requested by `nonlinear-rh`; that capsule's M9-ENDPOINT adapter remains open.

## Result and exact next adapter

Both L2 and L3 are consistent conditional tools within the stated actual-source hypotheses. Neither alone advances an exclusion. M9-INCIDENCE still needs a same-source derivation of a forbidden node edge or incompatible full cofactor boundary budget; M9-AREA needs an admitted component profile whose complete x dy form is proved nonexact; M9-ENDPOINT needs a uniform same-pair link to an extreme coefficient. All omitted finite and infinity contributions remain in scope. No m7 transfer, historical gate, or unrestricted conclusion follows.
