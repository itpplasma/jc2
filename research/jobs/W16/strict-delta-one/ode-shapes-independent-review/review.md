# Independent audit: delta-one rational ODE classifications

25 September 2026. Fresh audit of two frozen ODE-only artifacts. The two
verdicts below are separate. No candidate, proof graph, or queue files were
edited.

## Frozen inputs and independence

- Candidate 1: `research/lane-depth/W16/strict-delta-one/inhomogeneous-z/rational-shape-classification.md`
  SHA-256 `169155d82882f7b069f45585166cc37ba524f7493d90d5c3cc1cdb6a0e3436dc`;
  base `a3342a3e4f415bdecdd76a2ff0a1a4e62521eaea`; candidate-patch SHA-256
  `6b40f31e75dbc327ab9af9c172f3394b815a67416913609b84161bc7b0639113`.
- Candidate 2: `research/lane-depth/W16/strict-delta-one/strict-root-orders/result.md`
  SHA-256 `03f2302e9c34bb72e16333a95247fafc91a6e9eed8ef9860d978a1ca052a46f9`;
  same base; candidate-patch SHA-256
  `38a17b10e885a985ae6fa12e6f3734263a99c0e71a15f977b8040aad4c73b906`.

Candidate 1 derives the classification directly for `2*S*Z'+S'*Z=eta`,
`deg(S)<=6`. Candidate 2 independently reduces the selected-chart equation
to `Z'+(1/epsilon)(R'/R)Z=eta*R^(-2/epsilon)` and classifies it by parity of
`d`. It does not import or cite candidate 1; its freeze records the strict
residual and terminal-keyform derivations as inputs. Conversely, candidate 1
does not use candidate 2. The common ODE and root patterns are mathematically
the same classification after candidate 2's normalization (`S=R` for
`epsilon=2`; for odd `d`, the related equation is `(RZ)'=eta/R`).

## Candidate 1 verdict

**VERDICT: PASS WITH SCOPE.**

**REVIEWED SCOPE:** Complete rational-solvability classification of
`2*S*Z'+S'*Z=eta != 0` for nonzero complex polynomials of degree at most six,
including finite poles, infinity, residue conditions, allowed root
multiplicities and displayed particular solutions.

**FIRST BAD BRIDGE:** None in the claimed ODE scope.

**EVIDENCE:** At a finite pole not supported on `S`, the derivative term
cannot cancel, so there are no such poles. At a root of multiplicity `nu`,
a pole of order `e` has leading coefficient proportional to `nu-2e` at
order `nu-e-1`; `e>=nu` is impossible, giving denominator
`D=prod(s-a_i)^(nu_i-1)`. For `deg(S)>=2`, a polynomial part has an
uncancellable leading degree `m+n-1>0`, so `Z` is proper. If its leading
term at infinity is `b*s^(-m_inf)`, the nonresonant coefficient is
`lc(S)*b*(n-2*m_inf)`. The argument correctly treats the resonant case
`n=2*m_inf` separately; there properness and `deg(D)=n-rho` give
`rho<=n/2`. The nonresonant constant requirement gives `m_inf=n-1` and
`rho<=1`.

The identity `d(YZ)=(eta/2)ds/Y`, for `Y^2=S`, makes zero residues
necessary. At an even root `2k`, the two residues are exactly
`+/-[x^(k-1)]U(x)^(-1/2)`. In particular multiplicity two always fails
because this coefficient is `U(0)^(-1/2) != 0`; odd roots are branched and
have zero residue. At infinity only degree two has a nonzero residue. The
remaining listed shapes have at most two branch points after square factors
are removed, hence genus zero; on the compact genus-zero normalization,
zero residues imply a meromorphic primitive. Taking its anti-invariant part
gives `YZ` with `Z` rational. The supplied formulas all substitute to
`eta`, including the symmetric-root condition for `x^4(x^2-a^2)`.

**REPLACEMENT ARGUMENT:** None needed.

**CONDITIONAL SUFFIX THAT SURVIVES:** The table is exactly an ODE-level
classification. The degree-zero and degree-one cases, uniqueness statement
when `S` is not a square, and homogeneous `C/sqrt(S)` freedom when it is a
square are consistent with the homogeneous equation.

**UNNECESSARY DEPENDENCIES:** No W16 coefficient identity or membership
claim is needed for this ODE theorem.

**NON-CLAIMS:** No listed shape is shown to extend to a full coefficient
pair, satisfy the complete Jacobian equation, or lie in all required
membership rows. No delta-one exclusion, W16 conclusion, or JC2 conclusion.

**REOPENING CONDITION:** A counterexample to the pole bound, infinity
analysis, residue criterion, genus-zero sufficiency, or direct substitution
under the stated hypotheses.

## Candidate 2 verdict

**VERDICT: PASS WITH SCOPE.**

**REVIEWED SCOPE:** Root-power reduction and rational solvability of the
selected-chart delta-one ODE, including the odd/even `d` cases, root
multiplicities through `deg(R)<=6`, and simultaneous root-position
constraints. This does not audit the upstream chart admission or establish a
full source pair.

**FIRST BAD BRIDGE:** None in the stated ODE derivation and classification.

**EVIDENCE:** From `d|2e` and `d|g e`, with `g=gcd(p,w)`, and the parity
facts for odd `L`, it follows in particular that `d/epsilon|e`,
`epsilon=gcd(d,2)`. The resulting `R` has degree at most three for odd `d`
and at most six for even `d`. The common-power equation makes the support
and multiplicities those of this one polynomial, not independent local
choices. At a root of multiplicity `n`, the ODE leading term has coefficient
`1-rho`, `rho=n/epsilon`, so `rho=1` is impossible.

For odd `d`, `(RZ)'=eta/R`; a simple root gives a nonzero residue, and the
degree bound leaves precisely `[2]` or `[3]` for nonconstant `R`. For even
`d`, setting `Y=RZ` gives exactly
`R*Y'-(1/2)R'*Y=eta*R`. The pole bound makes `Y` polynomial. Degree
comparison gives the nonresonant `deg(Y)=1` case or the resonant
`deg(R)=2*deg(Y)` case; degree two is impossible. At each root shared by
`R` and `Y`, comparison of the first nonzero coefficients forces the root
of `Y` to be simple and its slope to be `2*eta/(2-n)`. Thus multiplicity
two is forbidden, all roots of `R` belong to this single squarefree `Y`,
and the table follows. The listed examples satisfy the slope conditions,
including the symmetric positions encoded by `[4,1,1]`.

**REPLACEMENT ARGUMENT:** None needed.

**CONDITIONAL SUFFIX THAT SURVIVES:** These are necessary and sufficient
ODE-level possibilities in the stated degree range. They do not claim that
any normalized `R`, `Y`, or `Z` is realized by source polynomials `P,Q`.

**UNNECESSARY DEPENDENCIES:** Candidate 1 is not used as a premise; candidate
2 reconstructs its own polynomial ODE and root test. The two classifications
serve as independent derivations of the shared ODE obstruction.

**NON-CLAIMS:** No strict-degree exclusion, chart admission, `q_chart>1`
transfer, literal integrality, W16 promotion, or unrestricted JC2 result.

**REOPENING CONDITION:** A counterexample to the root-power divisibilities,
the pole-to-polynomial step for `Y`, degree comparison, or the shared-root
slope/multiplicity classification.

## Coupling gap common to both

Neither ODE classification imposes, for one and the same `P,Q`, the full
`B^h-lambda*A^k` coefficient identity, the complete Jacobian coefficient
system, and every exact `I`-membership row. In particular, the first two
membership residuals constrain one rational correction globally but do not
by themselves force an ODE contradiction. The remaining task is to couple
the listed ODE shapes and their shared root-position parameters to all those
source equations simultaneously.

Accordingly these reviews do **not** conclude full delta-one exclusion,
W16 closure, source admission, or JC2. The exact rational ODE coefficient
classification is the entire reviewed scope.
