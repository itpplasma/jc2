# Independent review: all-residue normal form

30 September 2026. Fresh independent proof review, assigned as `gpt-6-luna`
with maximum reasoning. Candidate and scope are frozen in `freeze.json`.

VERDICT: PASS

REVIEWED SCOPE:

For every `q,e >= 1` and finite `beta in w*C[w]`, the candidate's finite
monic-basis construction, Vandermonde-defect termination, nonprimitive
conjugate count, transcendental-`c` perturbation, unique all-degree normal
form and exact minimum-valuation formula are valid. The separate
original-source condition is retained. Corollary 4 is valid under its stated
additional hypotheses `N,B_j in S` and `v_j < 0` for all `j >= 1`.

FIRST BAD BRIDGE: none in this scope.

EVIDENCE:

1. The stabilizer of `phi` under `u -> zeta*u`, `zeta^q=1`, has order
   `g_phi=gcd(q, support(phi))`; the empty support gives `g_phi=q`. Its orbit
   has `D=q/g_phi` distinct elements, so their product `N` is invariant and
   lies in `A0[Y]`, and the orbit size is the degree of the minimal polynomial
   over `C(x)`. This counts distinct conjugates and handles nonprimitive
   support correctly.

2. Each basis update is a unit triangular column operation over
   `A0=C[x,x^(-1)]`, including when `m<0`, so the evaluation determinant
   remains the Vandermonde determinant. Every entry in column `j` has
   valuation `v_j`; hence `sum_j v_j <= Delta` and the integer defect
   `M=Delta-sum_j v_j` is nonnegative. A collision update cancels the
   leading coefficient at valuation `v_j` and strictly raises that value,
   decreasing `M` by a positive integer. Thus the algorithm terminates.
   At termination the residues are distinct. Since all `v_j` are multiples
   of `g_phi`, they occupy all `D` possible classes modulo `q`. Choosing
   coset representatives `zeta_q^a`, `0<=a<D`, and factoring nonzero column
   coefficients leaves the Fourier matrix with exponents `v_j/g_phi mod D`;
   it is invertible, so the determinant has valuation exactly `sum_j v_j`
   and gives the stated equality with `Delta`.

3. In the Lagrange interpolation formula, `L_1(phi+u^n c)=1+O(u)` because
   every contact `t_1a<n`. For `a != 1`, the numerator has valuation
   `n+C0-t_1a` and the denominator has valuation `C0`, so
   `nu(L_a)=n-t_1a>0`. The `a=1` term alone therefore determines the leading
   term of every nonzero polynomial of `Y`-degree `<D`, with unchanged
   coefficient independent of `c`. The same product gives
   `N(x,phi+u^n c)=eta*c*u^(n+C0)+higher`, including `D=1`.

4. Repeated division by monic `N`, followed by the unit-triangular
   `A0`-basis `B_0,...,B_(D-1)`, gives a unique finite expansion. At a fixed
   `k`, two distinct `(a,j)` cannot tie: a tie implies `v_j=v_j' mod q`, and
   then the terminal residue separation forces `j=j'` and `a=a'`. Any
   remaining tie has distinct `k`; its leading coefficient is a nonzero
   finite sum of distinct powers of the transcendental `c`. It cannot
   vanish. This proves the minimum formula at every finite support and
   degree, without a cutoff.

5. For a known `F in S`, nonnegative Gauss valuation is equivalent to its
   Laurent pullback lying in `C[u,c]`, so the inequalities are exactly the
   chart-membership test. For constructing members from the normal form,
   complete reconstruction in `x,y` must additionally cancel every negative
   `x` power. The example `y=N-x^(-2)` shows why this check cannot be imposed
   termwise; `x^(-1)` shows why the valuation inequalities alone do not
   establish original-source polynomiality. This is a separate condition,
   not a consequence of basis termination.

6. Under Corollary 4's extra assumptions, monic division takes place in
   `C[x][Y]` and all normal-form indices have `a>=0`. If `sigma<0`, only
   constants pass; if `sigma=0`, only powers of `N` pass; if `sigma>0`, every
   nonconstant regular term has a factor `N`. In the last case the displayed
   Jacobian identity makes the nonunit `N` divide the Jacobian, contradicting
   a nonzero constant. Thus the conditional exclusion is valid. The packet's
   quotient derivation formulas in (15) also follow by differentiating
   `Z=N(x,Y)` and do not remove either source-end condition.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES:

Corollary 4 supplies an all-degree exclusion only when its polynomial-key
predicate holds. Sections 7-8 provide exact algebraic and derivation
interfaces, but do not solve the complete same-pair Jacobian system.

UNNECESSARY DEPENDENCIES:

No sibling author theorem, finite checker, or external theorem is needed for
the reviewed implication. I read the cited local packets at the pinned base
for context; none is imported as a premise. The argument is checked directly
from the candidate's definitions and identities.

NON-CLAIMS:

The updates with negative powers of `x` are operations in `A0[Y]`; they are
not polynomial source automorphisms and do not yield lawful source descent.
The result is not a finite-generation or bounded-degree theorem, does not
remove complete negative-`x` cancellation, and does not exclude the terminal
nondividing Keller pair. It does not establish U1, W16, or JC2.

REOPENING CONDITION:

Any use that constructs source elements must verify complete reconstructed
negative-`x` cancellation. Any use of Corollary 4 must separately verify
`N,B_j in S` and `v_j<0` for every `j>=1`. A proposed descent requires a
source-polynomial operation preserving the same pair and its constant
Jacobian; valuation-basis termination alone is insufficient.
