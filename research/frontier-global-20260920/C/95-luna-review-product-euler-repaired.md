# Independent Luna proof audit: repaired product-Euler exclusion

VERDICT: PASS (conditional theorem under the literal product and marked-source
hypotheses; C90's two repairs are present and valid)

REVIEWED SCOPE:

- Frozen packet: `/home/ert/proj/jc2/research/frontier-global-20260920/C/87-reducible-product-euler.md`.
- Packet SHA-256: `d25f1de9c39dfa451669711c6a99b32ba4bb01b07b3f72b049cb7541a52527d`.
- Proposed geometry pin: `f09ea628`; packet is uncommitted at the stated
  `d5bfc603` worktree state.
- Audited the arbitrary-subdirect block algebra, inactive factors, all-
  factor C4 descent, actual source-label transport at mutual nodes, support
  bound, intrinsic and union Euler identities, and all active-factor cases.
- P, H*, the intersection lower bound, no-triple condition, C2/C4, C/31,
  and marked local compatibility are treated as hypotheses.  No Euler
  descent to quotient covers and no author-role evidence are consumed.

FIRST BAD BRIDGE: none under the packet's literal hypotheses.  The two gaps
identified in C90 are now explicitly supplied: projection of C4 normal
generators for arbitrary `k`, and the common-frame mutual-node conjugator.
The phrase “peripheral invariance” in the proof must remain part of the
actual-label content of H*; without invariance of `R_i` under `Gamma_i`, the
centralizer and block arguments would not follow.

EVIDENCE:

1. Arbitrary subdirect stabilizers.

For `G=prod_i G_i`, `Omega=G/H`, and
`N_i=prod_(j!=i)G_j`, normality of `N_i` gives

    Omega_i=Omega/N_i ~= G/(HN_i) ~= G_i/pr_i(H).

The canonical map `gH -> (gHN_i)_i` is onto even when H is diagonal or
subdirect: choose representatives independently in each `G_i` and combine
them in the direct product.  Its projection to any pair
`Omega_i x Omega_j` is likewise onto.  The target pair is a transitive
G-set, so every fibre has size `mu/(ell_i ell_j)`; no splitting or normality
of H is used.

The N_i-orbits on Omega all have size `b_i=mu/ell_i`.  Since the actual
peripheral local system preserves `R_i` and `N_i subset Gamma_i`, `R_i` is
the inverse image of a block set `Rbar_i` and
`d_i/mu=|Rbar_i|/ell_i`.  Therefore

    A_ij=|Omega\(R_i union R_j)|=mu alpha_i alpha_j.       (A)

This is an exact fibre-count identity for arbitrary subdirect H, not an
independence assumption about H.

2. Centralizer transport and inactive factors.

If `c in C_Gi(m_i)`, H* supplies `gamma in Gamma_i` with projection c.
Writing `gamma=c n` with `n in N_i`, both gamma and n preserve R_i, so c
preserves R_i.  Thus `R_(i,s)=rho(g_i)R_i` for
`s=g_i m_i g_i^(-1)` is independent of the conjugator.  A global
conjugator has the same effect as its Gi component because N_i preserves
R_i.  This is the factorwise version of the full-centralizer argument, and
it is exactly where actual peripheral invariance is needed.

If `ell_i=1`, N_i is transitive.  C2 makes R_i nonempty, so R_i=Omega and
alpha_i=0.  Hence m_i is the identity permutation.  A half-twist normally
generates `G_i=B_(r+1)` by its Gi-conjugates, so the entire factor is
ineffective.  This rules out hidden correlated action in an inactive block
quotient.

3. Active support fraction.

For `ell_i>1`, the induced Gi action on Omega_i is transitive.  The r
standard-generator supports have common size s_i by braid conjugacy, and
their union is all of Omega_i.  The braid support lemma gives
`|S_j intersect S_(j+1)| >= s_i/2`.  Counting occupied runs along the path
gives

    ell_i <= r s_i -(r-1)s_i/2=(r+1)s_i/2.

Since the retained block set is contained in the fixed set of the chosen
meridian, its missing proportion satisfies

    alpha_i >= s_i/ell_i >= 2/(r+1).                     (B)

No transitivity of a restricted triple or braid-action classification is
used.  The support argument applies to the full transitive block action.

4. All-k C4 descent and intrinsic contribution.

Group `G=G_i x N_i` and let `H_i=pr_i(H)`, the stabilizer of the N_i-block.
Project the C4 normal generators in H.  Retained lifts from components
`j!=i` lie in N_i and project to one.  A retained lift of the i-th meridian
at a retained sheet projects to the corresponding conjugate half-twist at
the retained block.  Every retained block contains a retained sheet because
R_i is an N_i-union.  A surjection carries normal generators to normal
generators, so H_i satisfies C4 for the induced B_(r+1) action.  This is the
needed all-k aggregate-factor proof, not an unproved citation of the
two-factor lemma.

C/22 then makes the pure-braid image transitive on every active Omega_i, and
C/60--61 supplies support weight at least two.  C/64--67's local marked
compatibility, applied to the factorwise transported labels, gives

    E_i=b_i sum_(x in Omega_i) binom(s_i(x)-1,2) >= 2 b_i

for an active factor.  Here `s_i(x)>=1`, since otherwise x would be fixed by
all standard generators in a nontrivial transitive block action.  The
inequality follows because a moving standard generator is a failed retained
test, so its support weight is bounded by this displayed failed-test weight.

For an inactive factor all intrinsic retained sets and local fixed counts
are Omega, hence

    E_i=mu[nu-r(r-2)+(r-1)+nu]=mu,                    (C)

using `2nu+(r-1)=(r-1)^2`.  This includes inactive factors rather than
silently dropping them.

5. Actual mutual-node labels.

At a mutual node, use one actual local sheet frame and write the two
transported branch labels as

    L_i=rho(x_i)R_i,   L_j=rho(x_j)R_j.

Factor `x_i=g_i n_i`, `x_j=g_j n_j`; N_i/N_j invariance gives
`L_i=rho(g_i)R_i`, `L_j=rho(g_j)R_j`.  Since
`g_j in G_j subset N_i` and `g_i in G_i subset N_j`, the single permutation
`rho(g_i^(-1)g_j^(-1))` sends L_i to R_i and L_j to R_j.  Consequently

    |L_i intersect L_j|=|R_i intersect R_j|.             (D)

This does not identify either local label individually with the chosen global
set; it only proves the required common-frame cardinality.  Each L-set is
fixed by its own branch meridian, so C/31's local fixed-set condition adds no
extra restriction to their intersection.  The source-label paths and the
node conjugator are therefore handled without a path-independence shortcut.

6. Union Euler identity.

For each graph-dual component, `chi(D_i)=1-nu`.  Removing all intrinsic
singular points and all mutual intersections gives

    chi(D_i^o)=1-[(r-1)+2nu]-sum_(j!=i) I_ij.

No triples gives

    chi(A2\D)=1-k+k nu+sum_(i<j) I_ij.

Substitute these into the actual C/31 affine-source identity.  The intrinsic
terms are exactly the E_i.  At a pair `(i,j)`, the remaining coefficient is

    I_ij[mu-d_i-d_j+|R_i intersect R_j|]
      = I_ij A_ij

by (A) and (D).  Thus the exact union identity is

    1=sum_i E_i -(k-1)mu + sum_(i<j) I_ij A_ij.         (E)

This is computed on the actual union; no quotient block action is assigned
an Euler identity.

7. Contradiction for all active counts.

Let h be the number of active factors.  For two active factors, (A), (B),
and `I_ij>=r^2-1` give

    I_ij A_ij >= mu*4(r^2-1)/(r+1)^2
              = mu*4(r-1)/(r+1) >= 2mu,                (F)

because `r>=3`.  Pairs involving an inactive factor vanish by alpha_i=0.
Using (C), the active lower bound, and (F) in (E),

    1 >= 2h +(k-h)mu -(k-1)mu + 2mu binom(h,2)
      = 2h + mu(h-1)^2.                               (G)

For h=0 the right side is mu>1; for h=1 it is 2; for h=2 it is four plus
mu; and for h>=3 it is at least 2h.  Every case contradicts (G).

INDEPENDENT ORACLE:

- Direct path-mask enumeration verifies the occupied-run inequality for all
  paths of lengths 3 through 12; the factor `4(r^2-1)/(r+1)^2` is at least 2
  beginning at r=3.
- Direct substitution of `nu=(r-1)(r-2)/2` verifies (C) and the coefficient
  `-r(r-2)` in the component Euler term.  These finite checks are controls,
  not proofs of C/31, H*, or the geometry.

REPLACEMENT ARGUMENT: none.  C90's common-frame conjugator equation and
aggregate `G_i x N_i` C4 projection are explicit in C87 and close their
respective gaps.

CONDITIONAL SUFFIX THAT SURVIVES:

Under (P), H* including actual peripheral invariance and local transport,
the ordinary/no-triple/intersection hypotheses, C2/C4, and C/31, the product
union is excluded for every k>=2, every r>=3, every mu>1, and every
subdirect stabilizer H.  Inactive factors, arbitrary pair intersections,
and all h cases are covered.

UNNECESSARY DEPENDENCIES: no splitting or normality of H, Euler descent,
restricted-triple transitivity, braid-action classification, source-independent
union theorem, or saturation claim is used.  The intersection threshold and
all marked geometric hypotheses remain explicit assumptions.

NON-CLAIMS: this does not prove the product group P, H*, peripheral
saturation, actual factorwise paths, the no-triple/intersection hypotheses,
or applicability to arbitrary graph-dual unions.  It is not an unrestricted
JC2 conclusion.

REOPENING CONDITION: reopen if peripheral invariance is not part of H*, if
the actual mutual-node labels cannot be represented in one common frame as
`rho(x_i)R_i` and `rho(x_j)R_j`, if C4 does not descend through the aggregate
projection, or if C/31's union Euler identity has different singular or
intersection strata.  Under the frozen packet's stated hypotheses, no such
gap remains.
