# Independent proof audit: G14 full-normalizer source critical values

**VERDICT: PASS** for the stated conditional identities and narrowed no-go; no source admission is proved. The source/Jacobian comparison is explicitly left open. Do not infer the quartic critical-point profile from the degree pair `(4,5)` alone.

## Freeze and reviewed scope

The candidate is `research/coord-20260924/G14-source-critical-value/result.md` at base `10ae014d99c57b35daf6bb5419780499d8106dfe`. I verified the candidate SHA-256 `4e30c5d7bbae6534202ae1d53feb01edfb1c181af3c397f5e42aaccbc9140aaf`, patch SHA-256 `a453246011de9ee3e96a5a0ca20371c235d4abde21eb9bc01db46744d80cce4e`, exact base `HEAD`, and all 25 dependency hashes recorded in `freeze.json` (zero mismatches).

I audited (i) the complete-carrier slice and Q-action claims, (ii) the full-normalizer DVR and trace-discriminant divisor identities, (iii) the normalization discriminant factorization, and (iv) the synthesis and stated conditional consumer. The cited carrier theorem, G08 ledger, source-Jacobian adapter, quartic-profile admission review, and earlier discriminant-child scope were inspected. No literature search was needed: the decisive steps are standard finite-module, DVR, and curve-different calculations, and no priority claim is made.

## Reconstructed valid implications

For the carrier, the entire-boundary length theorem gives `r = sum_i e_i f_i` at the generic point of the singleton `D`. Since `p` has degree four, `C[D]` is finite of generic rank four over `C[P]`. The finite pure carrier has no nonzero submodule supported at finitely many points. Thus its global module on `D` has no `C[P]` torsion: any torsion element would generate a submodule supported on finitely many fibers of the finite map `D -> A1_P`. It is consequently free over the PID `C[P]`, of rank `4r`, and every specialization modulo `P-a` has dimension `4r`, including at critical values.

Over `C(P)`, the carrier has a composition series of length `r` with each factor the degree-four function field `C(D)=C(P,Q)`. Birationality of `nu` gives `[C(t):C(p)]=4` and `C(p,q)=C(t)`, so the minimal polynomial `G` of `q` has degree four. Since `q` is integral over `C[P]` and `C[P]` is integrally closed, `G` has coefficients in `C[P]`. The characteristic polynomial of the Q action is therefore `G^r`, first over `C(P)` and then over `C[P]` by freeness.

For every height-one prime `E` above `(h)`, localizing the finite normalization at the DVR `R_(h)` gives a free module of rank `mu`. Its reduction has length `mu`; decomposition into the residue DVR factors proves `sum_E epsilon_E f_E=mu`. The map `rho_E:E^nu -> D^nu` has function-field degree `f_E`; composing with degree-four `p` makes `g_E` finite of degree `4f_E`. Hence `O_E=C[A/E]` is finite torsion-free, and therefore free, over `C[P]` of that rank.

Both curve normalizations are smooth in characteristic zero. The different composition formula gives `R_(p o rho_E)=R_rho_E+rho_E^*R_p`. Pushing to the P-line yields `f_E B_p+B_rho_E` as the discriminant divisor of the normalization. The inclusion of the curve order `O_E` in its normalization has finite-length cokernel; locally the determinant of an order basis change has valuation equal to that length, and discriminants change by its square. This gives the correction `2 I_E`, with the sign positive. Thus

`div(Delta_E)=f_E B_p+B_rho_E+2I_E`,

and weighting by `epsilon_E` and using the DVR sum proves (3). The argument includes all primes over `h`; it does not identify `I_E` with the distinct G08 source Euler excess.

Finally, birationality gives `G(P,Y)=prod_i(Y-q(t_i))` over the generic splitting field. The Vandermonde formula for each discriminant gives (2), up to a nonzero constant. Each divided difference `(q(t_i)-q(t_j))/(t_i-t_j)` is polynomial in the roots, so its full product is symmetric and descends to a polynomial in `P`. This factor records equal-Q contacts as well as the unmarked normalization discriminant; it does not isolate the marked folds.

## First unsupported source bridge and scope

**FIRST BAD BRIDGE:** none is asserted as proved in the candidate. Its expressly open next implication is: derive, from the actual Keller Jacobian and complete common-model ledger, a comparison that controls `sum epsilon_E(B_rho_E+2I_E)` and the contact factors sufficiently to force the two marked smooth-fold units in `B_p` to share support (or otherwise establish the required G14 profile). Equations (1)–(3), the branch-blind slice length, the Q-characteristic polynomial, and the reviewed divisorial/first-normal-jet ledger do not supply that comparison. The candidate correctly stops there.

**Source applicability:** the calculations apply to an actual source once the listed geometric hypotheses and the degree-four normalization map are present. The statement that `deg B_p=3` additionally uses three simple critical points; marking one as the A4 point and two as smooth folds uses the admitted target profile. The degree pair `(4,5)` alone does not establish either fact. The local quartic-profile review explicitly leaves the arrow from actual-source admission to three simple critical parameters, equal fold values, isolated A4, and the specified other contacts OPEN. Accordingly this packet establishes neither admission nor exclusion of an actual source with distinct fold values.

**Conditional suffix:** if an independent actual-source result supplies the full equal-fold/profile and exact contact, infinity, common-frame, and based-action hypotheses, the previously reviewed G14 consumer remains available. Neither the present identities nor the distinct-fold component control is an actual Keller realization or such an admission theorem.

**Novelty:** not assessed. This review establishes correctness and scope only; the packet makes no historical-priority claim. **Consumer:** conditional G14 mixed-fold consumer only under its separately reviewed full hypotheses. No unrestricted JC2 conclusion follows.

## Unnecessary dependencies and reopening condition

The carrier slice and Q-characteristic-polynomial calculation is independent of the normalizer trace-discriminant calculation; neither is needed to prove the other. In the normalizer identity, the same-Q label is contextual and does not enter the trace-discriminant proof itself. The G08 source ledger is needed to state the failed comparison target and source-scope limitation, not to derive (1)–(3).

Reopen the source bridge when an exact theorem or calculation compares the full common-model Jacobian with the complete normalizer discriminants, retaining all target-polar/completion contributions, actual-prime point excesses, residue branching, order-index/conductor terms, and marked fold labels. Reopen profile applicability separately only with an actual-source admission argument; degrees `(4,5)` are insufficient.
