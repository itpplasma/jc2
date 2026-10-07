# Independent reconstruction of the five mathematical interfaces

VERDICT: PASS

REVIEWED SCOPE: The five ingredient interfaces in the revised frozen
`docs/openai-math-ingredients-20261007.md`: the regular rational-system jet
bound, weighted transverse multiplicity comparison, determinant-valuation
core, formal-section count and local rational reconstruction, and arbitrary
confluent row interpolation. The proposed JC2 uses are prospective adapters,
not proved consequences of the Keller hypothesis.

FIRST BAD BRIDGE: none in this revised scope.

## Exact review inputs

The reviewed base is `c2ef1f7b250b85e00a15eba040525307cf1eda06`. The final
frozen candidate SHA-256 is
`936f993e45f2b9a76878796b32ba5177e648588bba69041191594aaa2424384e`;
the prescribed no-index patch SHA-256 is
`043a8126f3319eb6a94037df3c3cc540c63ebe64fb9e69dc5505e6e187518083`.
Both were recomputed and matched before this final reconstruction verdict.
This verdict applies to that revision, including its explicit characteristic
zero hypothesis in section 5 and its choice of `S_0|Delta` nonzero in section 4.

The upstream checkout is pinned to
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`. The five cited source files were
compared byte-for-byte with their commit blobs and match. Read depth was:
the whole rational-system multiplicity proof; the pi interpolation section's
normal-basis definition and weighted transverse lemma with its proof;
the determinant row-sharing identity and collision lemma with its proof;
the formal rational-reconstruction lemma through the section count, denominator
argument, and normal-power cancellation; and the Nagata horizontal-row lemma
with its proof. No headline theorem, unrelated formalization, corpus-miner
output, or JC2 source adapter is accepted by this review.

## Reconstructed arguments

1. **Regular rational differential system.** Work over a characteristic-zero
   field F with `n,m>=1`, `deg q=n`, `q(0)!=0`, `deg P_ab<=n-1`, and
   `G in GL_m(F[[z]])` solving `G'=(P/q)G`. The row recurrence
   `R_(j+1)=R_j'+R_j P/q`, `R_0=u`, gives

       R_j=Z_j/q^j,
       Z_(j+1)=qZ_j'-jq'Z_j+Z_jP,
       deg Z_j<=j(n-1).

   If the constant span of the components of `uG` has dimension k, its first
   k derivative rows have a nonzero k-minor by the characteristic-zero
   Wronskian criterion. A minor of the corresponding R-row matrix has
   denominator `q^binom(k,2)` and numerator degree at most
   `(n-1)binom(k,2)`. Its minimum nonzero order delta is therefore at most
   that number. Multiplication on the right by G preserves the ideal of
   maximal minors by Cauchy--Binet in both directions, using `G^-1` in the
   same power-series ring.

   Choose a constant basis of the component span with distinct orders
   `a_1<...<a_k`. The falling-factorial Vandermonde determinant gives
   `ord W=sum a_i-binom(k,2)=delta`. Since `a_i>=i-1`,
   `a_k<=delta+k-1`. Any nonzero constant combination has order at most a_k.
   This proves the stated bound, including n=1 and k=1, with the sharper k
   version available. As a sharp small control, `q=1+z`, `P=diag(0,1)`,
   `G=diag(1,1+z)` gives `y=z` when m=2,n=1. The singular example
   `y=z^N`, `y'=(N/z)y` violates the regular-denominator hypothesis and
   cannot be placed under this bound.

2. **Weighted transverse multiplicity.** At a common smooth point satisfying
   the two normal-basis conditions and avoiding other zero-set components,
   commuting transverse flows give parameters b with `D_b=partial_b`.
   Persistent derivative vanishing on Z kills every coefficient function
   whose b-cost is below `T=epsilon N`. On the coordinate slice, the remaining
   coefficient functions acquire nonnegative power-series exponents, so
   substitution cannot lower this cost. The restricted ideal is therefore
   contained in the ideal of monomials of cost at least T. Its colength is at
   least the number of lattice points of cost below T.

   The positive simplex of volume `T^k/(k! product kappa_b)` is covered by
   the half-open unit cubes indexed by those lattice points. This proves even
   the stronger count without the source's factor 1/2, for every T>0.
   Generic constant linear combinations give k equations with an isolated
   zero; their ideal is contained in the original ideal, hence their colength
   is an upper bound for the original one. For positive rational coordinate
   weights, clear denominators and substitute
   `x_a=lambda_a+z_a^(M_0 rho_a)`, choosing lambda to avoid ramification over
   the selected point. The `product(M_0 rho_a)` preimages have equal local
   lengths, while the substituted degrees are at most `M_0 N`. Ordinary
   isolated-zero Bezout bounds their sum by `(M_0 N)^k`. Thus the upper bound
   is `N^k/product rho_a`, giving the displayed comparison.

   The pinned lemma states rational positive weights and costs. If the note's
   word "positive" includes real weights, the same bound follows by rational
   approximation: approximate rho from below and kappa from above. Polynomial
   degrees remain at most N, and the rational-cost vanishing requirements are
   a subset of the assumed requirements. Taking limits gives the claimed
   inequality. Commuting frame regularity, a codimension-k component meeting
   its domain, and normal-basis rank conditions remain indispensable. No
   analytic radius bound or very-general placement is used.

3. **Determinant valuation from shared packets.** The expansion in section 3
   is t-adically meaningful: a term indexed by d has order at least d, so
   only finitely many terms contribute to any specified coefficient. In the
   multilinear determinant expansion, a repeated d within one group yields
   two rows that are scalar multiples of the same row-vector series
   `c_(a,d)(t)`. That term is exactly zero, regardless of t-dependence of
   the scalar or vector. Otherwise the group's distinct nonnegative indices
   have sum at least `binom(n_a,2)`. All other factors have nonnegative
   order. This proves the bound coefficient by coefficient, including an
   identically zero determinant. No analytic estimates or characteristic-zero
   hypothesis are required for this algebraic assertion over a field.

   The mechanism matches the pinned collision proof's repeated `(a,d)`
   coefficient vectors; its analytic constants and pi parameters are absent
   from this abstract derivation. The bound is sharp: choose separate standard
   basis packets and rows `t^j e_(a,j)`, `j=0,...,n_a-1`, for each group.
   Removing actual sharing invalidates the assertion: arbitrary standard-basis
   rows can have determinant one even if assigned one common group label.
   Equal weights or branch labels cannot substitute for the displayed vector
   identity.

4. **Formal section count and rational ratios.** On the whole diagonal in
   `P1 x P1`, the conormal is `O_P1(-2)`. For a formal line bundle L with
   restriction `O_P1(d)`, the normal-order quotient of its `(m,m)` twist
   has leading sheaf `O_P1(d+2m-2k)`. Global sections inject into this
   leading-coefficient space with kernel the next normal-order space.
   The filtration is separated because a formal section with every normal
   coefficient zero vanishes. The leading spaces are zero for sufficiently
   large k; hence the filtration actually terminates. Summing dimensions
   gives the stated finite upper bound and `m^2+O(m)` for fixed d.

   The coordinate sections of a formal map have reductions with no common
   zero. Choose `S_0|Delta` not identically zero, as the revised note now
   explicitly requires. The map `(A,B)->AS_0+BS_nu` has a nonzero kernel
   for large m because its source dimension is `2(m+1)^2`. Necessarily
   B is nonzero: on a diagonal patch where S_0 is a formal frame, `AS_0=0`
   would make the ordinary section A vanish to every normal order, hence
   vanish on an ordinary neighborhood and then globally. Thus `-A/B` is an
   actual rational function.

   On that patch, let r be the generic normal order of B. The formal relation
   forces A to vanish to at least the same order. The ordinary convergent
   Taylor expansions allow cancellation of the common normal power. Avoiding
   zeros of the finitely many leading denominator coefficients gives one point
   and an ordinary neighborhood where all resulting ratios are holomorphic
   and have the prescribed formal expansions. This proves the local rational
   reconstruction claimed here, without the source's separate global
   indeterminacy argument. It does not apply to unrelated formal sections
   with an arbitrary denominator vanishing more than the numerator on Delta.

5. **Arbitrary confluent Hermite rows.** Work over the revised
   characteristic-zero field, with finitely many distinct heights, positive
   depths, distinct horizontal centers within each row, and the stated tail
   bounds. Order heights by decreasing N_i. Let `H_i(J)` be the product of
   horizontal powers in that row. The quotient by H_i has dimension N_i;
   horizontal Chinese remainders identify it with the specified horizontal
   Hermite jets. Together with the vertical quotient, the row packet has
   dimension `r_i N_i`.

   At row i and layer ell, the correcting factor A(K) has lower Taylor
   coefficients zero at that height and its ell-th coefficient is
   `product_(h before i)(K_i-K_h)^r_h`, nonzero. Its ell-th ordinary
   derivative is ell! times this coefficient, also nonzero in characteristic
   zero. A polynomial p of degree less than N_i represents any residual
   horizontal layer after division by that scalar. The correction preserves
   every earlier row and every lower layer of the current row.

   For `s=sum_(h before i)r_h+ell`, one has
   `s+1<=sum_(h before i)r_h+r_i<=sum_(h:N_h>=N_i)r_h`
   `<=q(m-N_i+1)`. All expanded correction monomials satisfy
   `b<=N_i-1`, `deg_K<=s<q(m-N_i+1)<=q(m-b)`. Thus each correction lies
   in the specified space; induction proves surjectivity for all the stated
   parameters. No generic-center or ordinary-point interpolation assumption
   replaces Hermite jets here.

   As an independent finite control, over Q I formed the rectangular-jet
   evaluation matrix for `m=3,q=2`, heights 0,1,2, each of depth 2, with
   horizontal packets respectively `(0,2),(1,1)`; `(0,2)`; `(0,1)`.
   Its tail counts are 6,4,2, and the 12-by-12 matrix has rank 12. This is
   a check of the construction, not its universal proof. The upstream Nagata
   lemma is only the depth-one, simple-horizontal-point mechanism; the
   confluent extension is correctly labeled as a project derivation.

REPLACEMENT ARGUMENT: none needed for the revised frozen scope.

CONDITIONAL SUFFIX THAT SURVIVES: Each abstract ingredient is usable after
its actual JC2 carrier and input data are constructed. This review supplies
no rational regular connection at a missing prime, persistent source ideal,
shared branch coefficient packets, globally glued formal support, or
Keller-forced Hermite degree budget.

UNNECESSARY DEPENDENCIES: The determinant core needs no analytic convergence
beyond t-adic convergence. The Hermite construction also works in arbitrary
characteristic if Taylor/Hasse coefficients replace ordinary derivatives;
the revised characteristic-zero restriction makes its present proof literal.
The weighted comparison admits factor 1 instead of 2 in the simplex count.
None of the five statements needs acceptance of its source's headline theorem.

NON-CLAIMS: No Keller counterexample class is excluded, no original inverse
is constructed, and no headline pi, Nagata, split-tangent or noncommutative
hitting theorem is accepted. Formal rational reconstruction is neither global
regularity nor polynomial descent. Correct library mathematics does not prove
the proposed applications or authorize new active routes.

REOPENING CONDITION: For each application, provide the actual same-source
module, ideal, coefficient identity, global formal support, or compatible jet
packet and prove the missing hypothesis identified in the frozen note. An
abstract theorem or verified finite matrix alone cannot supply that producer.
