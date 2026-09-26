# Independent proof audit: W16 delayed prefix and Kummer exactness

**VERDICT: PASS (scoped result).** I found no unsupported load-bearing inference in the frozen narrowed theorem or the stated complete-profile exclusion. This review does not exclude every nonpower profile and does not close W16 or JC2.

## Freeze and reviewed scope

The candidate `result.md` SHA-256 is `6edf559cb90f5309afea59bab7735e34ac75d7139300f25627b356175eb418a1`; the candidate patch SHA-256 is `e5ba8d55acbc4b5656ec79c40a5bee97a3adb8e8119eb2d157dce50289a3ee55`. Both match the supplied freeze. The checkout is at base commit `a3342a3e4f415bdecdd76a2ff0a1a4e62521eaea`. The requested `docs/agent/review-and-evidence.md` is absent from this checkout; I followed the available `docs/agent/rules.md`, `docs/agent/repo-safety.md`, and proof-audit instructions.

Scope: the fixed selected carrier `q_chart=1,n=3,beta=s`, under the exact strict coefficient hypotheses and identities stated in the packet. No chart admission, transfer to `q>1`, full `C[P,Q]` integrality, universal nonpower-profile exclusion, or JC2 conclusion is reviewed or claimed.

## Reconstruction

Dividing (2) by `AG` gives `V(ell)=-h*kappa*z^delta*B^(h-1)/(AG)` for the displayed vector field. For `xi=z*A^(-1/p)`, direct differentiation gives `V(xi)=0`; in `(s,xi)` coordinates, `V=(p-z A_z/A) partial_s|xi`, whose coefficient has constant term `p`. Thus below order `delta`, coefficient comparison is triangular: once earlier `C_i` are constants, their derivative contributions vanish and the next coefficient is constant. In the fixed-`z` recurrence this is precisely the convolution on the right of (5); it is not legitimate to discard that convolution after a nonzero lower coefficient appears. The candidate retains it.

For the first nonzero homogeneous coefficient, `ell_r=C A_0^(-r/p)`. Since `A_0=alpha R^h` and `p=dh`, rationality is equivalent to `d | r m_j` for each root multiplicity `m_j` of `R`; hence the least resonant index is `r_*=d/gcd(d,m_1,...,m_v)`. Rationality of `G_0/A_0^k` similarly forces `r_* | D`. Together with `D+delta=d(h+k)-1` and `r_*|d`, this yields `delta=-1 mod r_*`; the claimed zero-prefix conclusion for `delta<=r_*` follows. For `delta>r_*`, the packet correctly leaves the resonant constants unresolved.

At order `delta`, lower moving-coordinate coefficients are constants and contribute no derivative. The right side's leading `xi^delta` coefficient is `-h*kappa*A_0^(delta/p-1)*B_0^(h-1)/G_0`, giving (8). Using `G_0^p/A_0^w` constant, its `R` exponent is `h(delta/p-1)+k(h-1)-w/d=-1/d`; all scalar factors are nonzero. Formal inversion of `xi=z A^(-1/p)` uses only rational coefficient data and `A_0^(1/p)` up to a constant, so `C_delta` lies in `C(s,R^(1/d))`. The necessary exactness claim therefore follows without setting lower coefficients to zero.

For the cyclic criterion, put `g0=gcd(d,m_j)`, `e=d/g0`, and `T^e=S=R^(1/g0)` up to scalar. Projecting an antiderivative of `ds/T` to the character of `T^{-1}` yields a term `g(s)T^(e-1)`. Its derivative is `T^{-1}(Sg'+((e-1)/e)S'g)ds`, proving necessity of (9); conversely any rational solution `g` gives that primitive. The eigenspace argument applies also when `e=1` (trivial extension).

For `d=2,R=s(s-1)`, the displayed parameterization satisfies `T=(v-v^{-1})/4`, `s=(v+v^{-1}+2)/4`, and gives `ds/T=dv/v`. Its nonzero residue at `v=0` rules out a rational primitive, since exact rational differentials have zero residues. This excludes the entire specified leading profile for every choice of lower coefficients under the nonzero-Jacobian premise.

The example control's displayed membership formulas cover every row: the top terms yield `u^(4+j)(1-u)^2` for `0<=j<=4` and `u^(6+j)(1-u)^3` for `0<=j<=6`; the `t^2` term contributes only `j<=2` and is polynomial, and the constants contribute only `j=0`. Direct determinant expansion cancels the `t^9` and `eta*t^5` terms, so `J(P,Q)=0`. It is correctly identified as a membership/prefix control, not a Keller pair or source counterexample.

## Verdict details

**FIRST BAD BRIDGE: none found.** The exact recurrence, moving-coordinate coefficient, field-membership claim, cyclic exactness equivalence, residue obstruction, and control example are supported as stated.

**CONDITIONAL SUFFIX THAT SURVIVES:** The general narrowed theorem is a necessary Kummer exactness condition on any full pair, plus the resonance classification of its delayed homogeneous prefix. Independently, the single profile `d=2,R=s(s-1)` is fully excluded under the strict carrier hypotheses.

**NON-CLAIMS:** No assertion that all nonpower profiles fail (9), that passing (9) yields a pair, or that the remaining power identity, exact Jacobian, and all membership equations are compatible. No construction with nonzero constant Jacobian; no chart entrance, `q>1` transfer, literal `C[P,Q]` integrality, or W16/JC2 closure.

**REOPENING CONDITION:** To advance the remaining profiles, identify exact cases of (9) and prove their incompatibility with (1), (3), and every row of (4) for one same pair, or provide a full pair meeting those conditions. Any broader exclusion needs a separate argument covering all possible `R` and resonant lower coefficients.
