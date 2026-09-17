# R16-C0 contradiction and falsifier registry

17 September 2026. Checkpoint 19. F01-F156 from checkpoint 18 and its ancestry remain operative at their published scopes. Rational/formal controls are never polynomial JC2 counterexamples; finite checks are never universal proofs.

| ID | Label | Exact result, control, or rejected inference |
|---|---|---|
| F157 | INDEPENDENT-PASS | Zero-root closure: under the shared signed-face and source-line hypotheses, the first face polynomial `C(X)=H_E(X,1)` is nonmonomial and therefore has a nonzero complex root. The pure `cX^h` gap from checkpoint 18 is closed. |
| F158 | INDEPENDENT-PASS | Split-cluster finite limits: every normalized subbranch satisfies `ord_sigma(dQ/dsigma)=e(q+A-B)-1`, with `q>=delta/(r mu)>B-A`, hence original polynomial Q has a finite limit on every split subbranch. No total ramification is assumed. |
| F159 | CONDITIONAL | Target monodromy: the limit field degree satisfies `ell<=r mu`; imported CHAU04-T1 would force `ell=mr`. The repository's own literature interface still carries a frame-transfer caveat for the RNS monomial-leading frame, so this is not promoted unconditionally. |
| F160 | NEGATIVE-CONTROL | Rational Kummer exact-Jacobian families realize the allowed orbit degree `r` and curve `q^r=p^s`; simultaneous original polynomiality is exactly the missing hypothesis. |
| F161 | INDEPENDENT-PASS | Low-digit quarantine: canonical `C_0,...,C_(r-1)` use only bottom D-adic coefficients; beta and far Q digits are absent by exact index count. |
| F162 | INDEPENDENT-PASS | Legal target-shear action: resonant `Q->Q+cP^k` induces `e_j->e_j+c digit_j(R^k)` for `j<r`; in nonresonant sectors every legal `Q->Q+F(P)` has top digit <=s-2 and cannot alter `e_(s-1)`. |
| F163 | INVALID | The statement 'the literal RNS rectangle has no low-digit consequence sharper than total degree' is not established by falsifying one proposed bidegree bound. Only that specific bound is dead. |
| F164 | INDEPENDENT-PASS | Scalar-Faber associated graded: with `h=(u+v)/gcd(u,v)` and `c=min(su,sv)`, every mode `m>c` with `h∤m` has all native degree-m monomials present and therefore violates the Q rectangle; its scalar coefficient must vanish. |
| F165 | INDEPENDENT-PASS | Coupled A<B `(r,s)=(2,3)` simple-root theorem: polynomial row 2 forces `p1(alpha)=0`; together with the reviewed Liouville/residue relation this forces `p1'(alpha)=0`. |
| F166 | INVALID | The worker proof's substitution `d1=0` is not forced at `delta=1`: `d1=lambda C^2` is a valid homogeneous row-1 mode. It does not invalidate F165 because it contributes only at order >=2 and leaves the row-2 constant unchanged. |
| F167 | EXACT-COMPUTATION | Current-main low-digit verification artifact is repaired and reports 86/86 PASS. It is finite regression evidence, not the universal proof of F161/F162. |
| F168 | OPEN | Geometric RNS frontier after F157-F160: nonzero roots exist and branchwise Q-limits are finite, but target-value monodromy/simultaneous polynomial descent remains. |
| F169 | OPEN | Algebraic RNS frontier after F161-F166: many scalar Faber modes are removed and one `(2,3)` simple-root sector has double first-row vanishing, but lower layers and arbitrary exponents remain. |

## Scope guards retained

- Rational or formal source changes are not polynomial automorphisms.
- Fixed weights or fixed surfaces are not arbitrary-plane coverage.
- Common powers or approximate roots are not coordinates unless a legal polynomial map is supplied.
- Finite truncations, bounded supports and CAS certificates are not polynomiality theorems.
- Linear bracket equations do not replace decomposability of an actual pair.
- Family exclusions do not imply unrestricted JC2.
- Singular parametrization multiplicity is not normalized finite-end ramification.
- Aggregate residues do not replace componentwise original-source data.
- P2 selected finite-image and `c_E>=2` hypotheses remain mandatory.
- Any terminal inverse consumer must construct A,B and verify all four identities separately.

## Execution scope

Fresh GitHub refs and exact files were read. The zero-root and split-limit proofs, low-digit index/shear statements, associated-graded Faber formula, and coupled row-2 constant were independently reconstructed. The delta=1 omitted homogeneous row-1 mode was tested explicitly and does not affect the double-vanishing conclusion. Targeted algebra checks covered the Kummer controls, g=16 support counts and delta=1,2 row-2 constants. No producer suite, repository-wide gate, Lean build or formal proof was rerun.

OPEN