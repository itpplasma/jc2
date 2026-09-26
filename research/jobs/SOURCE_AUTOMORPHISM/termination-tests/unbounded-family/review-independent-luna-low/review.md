VERDICT: PASS
REVIEWED SCOPE:
The frozen candidate `research/jobs/SOURCE_AUTOMORPHISM/termination-tests/unbounded-family/result.md`, at base `1c36e604b4814b49c79f66441e3394ea443f70bf`, for its conditional source-shear, finite-jet, width/capacity, termination, and one-sided-normalizer claims. This review makes no source-existence or JC2 claim.

FIRST BAD BRIDGE: none

EVIDENCE:
The candidate SHA-256 and all nine listed input SHA-256 values match `freeze.json`. The checkout HEAD equals the frozen base.

For `phi_N(x,y)=(x+y^N,y)`, the inverse is `phi_{-N}` and `det Dphi_N=1`; hence `F_N=F composed with phi_N` is polynomial and has the same constant Jacobian whenever `F` is an existing polynomial Keller pair. The source isomorphism is over the unchanged target, so source-isomorphism invariants are constant on this orbit.

In the stated chart, `epsilon=y^N/x=t^L/B^(N+1)`, `L=(m+1)N+m`. Direct substitution gives `t'=t(1+epsilon)` and `B'=B(1+epsilon)^(m+1)`. Since `B=c+O(t)` is a unit, `epsilon=O(t^L)`, whence `t'/t-1, B'-B=O(t^L)`, `s'-s=O(t^(L-1))`, and `w'-w=O(t^(L-2))`. Thus a prescribed `w`-jet through order `K` agrees if `L-2>=K+1`; for `m=2`, this is `3N>=K+1`. For `h=y^N` in the `m=2` chart, the leading `w` defect is `3c^(-N)t^(L-2)`, nonzero, so the whole formal chart is not fixed. This is correctly distinguished from finite-jet preservation.

For `F=(x,y+x^2)`, composition gives `P_N=x+y^N` and `Q_N=x^2+2xy^N+y^(2N)+y`, with Jacobian one. For `N>=2`, both x-degrees are positive and the two subleading-coefficient quotients are `q_P=q_Q=y^N`. Their widths are `N+1` and `2N+2`; their respective axis-degree sums equal those widths, so both capacities are zero. These are exact support computations on a genuine polynomial automorphism.

For general `T=sum_{i=0}^d p_i(y)x^i`, with `d>0` and `r=deg p_d`, a monomial maps to terms with diagonal exponent `(i-j)-(N+1)(i-k)`. Unshifted terms retain the old maximum `n_plus(T)`, and shifted terms have smaller exponent than their originating term. For sufficiently large `N`, the unique highest pure-y degree is `Nd+r`; it yields the minimum diagonal exponent. Therefore `W(T composed with phi_N)=n_plus(T)+Nd+r`, as claimed. The width is unbounded while the reviewed finite jets and Jacobian remain fixed; this remains conditional on an initial pair when applied to a source class.

For `N>=M`, both `phi_N` and its inverse are in the high-tail subgroup and preserve the same fixed finite jets once the cutoff is large enough. The two-step cycle precludes strict descent on every legal transition, while any source-isomorphism invariant stays constant. It does not preclude a directed, one-sided choice rule. The cited joint-remainders lemma supplies a common high quotient tail in its stated degree cases; subtracting that tail changes each quotient by exactly the same shear and sets `delta_M` to zero in one step. The cutoff-one exception for `(1,1)` is correctly excluded by requiring `M>=2`. The candidate explicitly limits this to the coefficient-tail normalizer and disclaims all-word termination and unspecified global marks.

CONDITIONAL SUFFIX THAT SURVIVES:
All stated algebraic and conditional orbit conclusions survive. The full-chart distinction and the two-sided cycle do not establish a classification of the full polynomial stabilizer or a no-go for other move sets. Raw width is not an invariant of the source-coordinate orbit, and the example shows unbounded width with stable capacity; no noninvertible Keller source is constructed.

UNNECESSARY DEPENDENCIES:
The detailed row-8c split-source control is not needed for the explicit automorphism example or the general conditional shear calculation. It is used only as adjacent scope context and is represented with its conditional boundary.

NON-CLAIMS:
No existence of a split Keller source, preservation of an unspecified global mark set, full marked-stabilizer theorem, universal termination result beyond the stated two-sided shear transitions, reduced-coordinate width bound, or JC2 conclusion.

REOPENING CONDITION:
Specify the exact global mark set and legal move/selection rule. For a broader termination claim, audit that rule and verify preservation of every mark and the asserted decrease; for a source-class width claim, establish source existence or state the result conditionally, and justify any reduced-coordinate normalization separately.
