# Independent proof audit — reducible product Euler packet

VERDICT: REPAIR

REVIEWED SCOPE:

I audited the exact theorem and all of §§1–5 of
`/tmp/sol-reducible-product-euler.md`: the product block map for an arbitrary
(possibly subdirect) stabilizer, inactive factors, the factorwise C4 descent,
the support-fraction bound, the intrinsic and union Euler identities, and the
active-factor contradiction.  I paid particular attention to the mutual-node
labels: they cannot simply be identified with the two chosen global sets.

This is a conditional review under the packet's literal hypotheses (P), (H*),
ordinary mutual nodes/no triples, `I_ij >= r^2-1`, actual source labels, C2/C4,
and the C/31 affine-source identity.  I do not assert (P), (H*), the
intersection bound, or factorwise marked transport for arbitrary unions.

FROZEN INPUTS / OWNERSHIP:

- Candidate packet SHA-256:
  `a330519602bec0b06915e39af0af21340bb4194199febdedb13aef9b1e66b3c6`.
- Proposed geometry pin: `f09ea62834f5086383bcc85a5b315aba7c3e58b6`.
  The direct research worktree had unrelated edits/untracked files; I used
  `git show f09ea628:<path>` and made no repository edits.
- `torsion/16-multicomponent-euler-bound-and-product-actions.md` SHA-256
  `5ff561186664444422b57b0ab1c151153af76fc1eb745cf174ef106876f62f10`.
- `torsion/23-conditional-reduction-of-the-hard-geometry.md` SHA-256
  `448869c74c3a00ddb72551835806838cae361b253fb7299f014415be0556c2ba`.
- C/31 local/source Euler SHA-256
  `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`.
- C/22 strand-image obstruction / C/23 review SHA-256
  `205dffd6f24004504ababc53dc50b38af2548f38db3ba1f05bb0426d674a95b9` /
  `ded6efc1dba1a12a90824d0cbee0466b626390238f7157952f0c385ba4eb35ab`.
- C/60 support theorem / C/61 review SHA-256
  `d9c18845d14f943698fab9d089335178e0e6eb1cd1abfb9b11ad4f10336c92cf` /
  `492d8639096338ffe5fb0dbefa0dc9c715cfae1f8509f4fed036f9903b08cb45`.
- C/64, C/66, C/67 transport/support adapters SHA-256
  `cfc5920fbe9c735817d312cd5f13d028733bb2e5d32018384df8b56fb9ea364f`,
  `2fd4447014d99f49010fd4c3b4fb12bcb310073e31982e9c073a34aacee41a8a`,
  `7dd045048a76b8180ea98131994ff719fc8b2807df9fc636aceeebd34ce27275`.

FIRST BAD BRIDGE:

The first source-label step not actually justified by a displayed argument is
packet §4, lines 177–186: it writes the mutual-node local count as
`|R_i intersect R_j|` and says this is independent of the contact.  The two
local labels may be independently conjugated.  Containment in the respective
fixed sets alone is insufficient, and “actual transport” must be converted
to an explicit common-frame equation.  The packet's mechanism is repairable
under (H*) and its stated actual-component transport premise, but the claimed
global-set identification is too compressed as written.

A second, earlier citation compression is §3, lines 142–149: torsion/16
Lemma 4.1 is stated for two factors, while the packet applies it to arbitrary
`k` by treating `N_i` as one aggregate factor.  This is valid, but the
aggregate projection proof below must be included; the two-factor statement
alone is not a literal all-k citation.

EVIDENCE — PRODUCT BLOCK ALGEBRA:

1. For `Omega=G/H`, `N_i=prod_(j != i)G_j`, the orbit quotient is
   `Omega_i ~= G/(HN_i) ~= G_i/pr_i(H)`.  The map
   `gH |-> (gHN_i)_i` is well-defined and onto: choose arbitrary representatives
   in each `G_i` quotient and combine them in the direct product.  The target,
   and every pair target `Omega_i x Omega_j`, is a transitive G-set, so the
   corresponding fibres have equal size.  This does not require H to split or
   be normal.

2. Since `Gamma_i` contains `N_i` and the actual retained local system is
   peripheral-invariant, `R_i` is a union of `N_i`-orbits.  Hence it is the
   inverse image of a block set `bar R_i`; the pair quotient gives

       |Omega \ (R_i union R_j)|
         = mu (1-|bar R_i|/ell_i)(1-|bar R_j|/ell_j)
         = mu alpha_i alpha_j.

   This is exact for diagonal/subdirect H; no independence of the stabilizer
   is being assumed.

3. If `ell_i=1`, N_i is transitive. C2 makes R_i nonempty, hence R_i=Omega.
   Its meridian acts trivially, and the conjugates of one half twist generate
   the factor B_(r+1), so the whole factor is ineffective. This handles the
   inactive case without hidden correlated action.

4. If `ell_i>1`, the standard-generator supports on Omega_i have equal size,
   their union is all of Omega_i, and C/60 gives adjacent overlap at least
   half that size. Counting occupied runs along the generator path gives

       ell_i <= r s_i -(r-1)s_i/2 = (r+1)s_i/2,
       alpha_i >= s_i/ell_i >= 2/(r+1).

   A direct bounded arithmetic check for `r=3,...,12` also verified the
   threshold and the pointwise binomial identity used below. No classification
   of braid actions is hidden here.

REPLACEMENT ARGUMENT — CENTRALIZER AND INDEPENDENT MUTUAL TRANSPORT:

First make the projection part of (H*) explicit.  If
`c in C_(G_i)(m_i)`, choose `gamma in Gamma_i` with `pr_i(gamma)=c`.  Write
`gamma=c n` with `n in N_i`.  Both gamma and n preserve R_i, so c preserves
R_i.  Thus the factorwise family of transported labels is well-defined:
for `s=x_i m_i x_i^{-1}`,

       R_{i,s} = rho(x_i) R_i,

independently of the conjugator.  This also follows for an arbitrary global
conjugator because `x_i=g_i n_i`, with `g_i in G_i`, `n_i in N_i`, and
`n_i R_i=R_i`.

At a mutual node q, let the two actual labels in one C/31 local sheet frame be

       L_i(q)=rho(x_i)R_i,   L_j(q)=rho(x_j)R_j,

where x_i and x_j are the (independent) component transport paths.  Write
`x_i=g_i n_i`, `x_j=g_j n_j`; then `L_i=rho(g_i)R_i` and
`L_j=rho(g_j)R_j`.  Since `g_j in G_j subset N_i` and
`g_i in G_i subset N_j`, the single permutation
`rho(g_i^{-1}g_j^{-1})` sends their intersection to `R_i intersect R_j`:

       |L_i(q) intersect L_j(q)|
         = |rho(g_j^{-1})R_i intersect rho(g_i^{-1})R_j|
         = |R_i intersect R_j|.

This proves contact-independence without claiming `L_i(q)=R_i` or
`L_j(q)=R_j`. It is exactly the cross-factor invariance supplied by (H*).
C/31 then gives the local fixed-sheet count because each L-set is fixed by
its own branch meridian. If “transported from the two components” is not
intended to mean these actual common-frame path labels, this displayed lemma
must instead be added as an explicit source adapter; group-theoretic fixed-set
containment cannot replace it.

REPLACEMENT ARGUMENT — C4 DESCENT FOR ARBITRARY k:

Fix i and group the product as `G=G_i x N_i`. Let H be the point stabilizer
and `H_i=pr_i(H)`, which is the stabilizer of the N_i-block. Project the C4
normal generators in H. A retained lift of a meridian of D_j, j != i, lies
in N_i and projects to 1. A retained lift of D_i at a retained sheet t omega_0
projects to

       pr_i(t)^(-1) m_i pr_i(t),

the retained half-twist lift at the retained block pr_i(t)[omega_0]. Every
retained block has a retained sheet because R_i is an N_i-union. Since a
surjection carries a normal generating set to a normal generating set, H_i is
normally generated by the retained block lifts. This is the needed all-k
version of torsion/16 Lemma 4.1, and C/22 gives pure-braid transitivity on
every active block action.

INTRINSIC AND UNION EULER CHECK:

For an active factor, C/64–67's actual local-pair adapter applies to the
factorwise equivariant labels. All such labels are N_i-unions, so every local
intersection count is `b_i` times the corresponding block count. Since no
block point is retained for all r standard tests, double counting gives

       E_i = b_i sum_x binom(s_i(x)-1,2) >= 2 b_i,

using C4 descent, C/22, and C/60–61. For an inactive factor all intrinsic
labels and local counts are Omega, and
`E_i=mu[nu-r(r-2)+(r-1)+nu]=mu`, since
`2nu+(r-1)=(r-1)^2`.

The topology/arithmetic is correct: `chi(D_i)=1-nu`,
`chi(D_i^o)=1-[(r-1)+2nu]-sum_{j != i}I_ij`, and no triples give
`chi(A2\D)=1-k+k nu+sum_{i<j}I_ij`. Substitution into C/31, with the
repaired mutual-node count, yields exactly

       1=sum_i E_i -(k-1)mu + sum_{i<j} I_ij A_ij.

For h active factors, each active-active pair is at least
`mu*4(r^2-1)/(r+1)^2 >= 2mu`; inactive-containing pairs vanish. Therefore

       1 >= 2h +(k-h)mu -(k-1)mu + 2mu binom(h,2)
         = 2h + mu(h-1)^2,

which is impossible for h=0, h=1, h=2, or h>=3. The contradiction is valid
after the two displayed transport/descent repairs.

CONDITIONAL SUFFIX THAT SURVIVES:

Under P, H*, actual common-frame component transport, C2/C4, C/31, and the
ordinary/no-triple/intersection hypotheses, the repaired theorem excludes the
source cover. The product-map independence, inactive-factor reduction,
support fraction, exact union Euler identity, and all h cases survive. This
does not descend an Euler identity to a quotient source cover.

UNNECESSARY DEPENDENCIES:

No splitting or normality of H, braid-action classification, Euler descent,
or actual-union geometry theorem is needed. The two-factor form of torsion/16
is not needed once the aggregate projection proof is written. Centralizer
literature is also not reproved here; only the factorwise centralizer
projection stipulated in H* is used.

NON-CLAIMS:

This is not a proof of P, H*, `I_ij>=r^2-1`, no triples, or actual factorwise
marked transport for arbitrary graph-dual unions. It does not claim all actual
unions satisfy the theorem, and it does not prove unrestricted JC2.

REOPENING CONDITION:

Reopen if an actual mutual-node transport produces labels not of the form
`rho(x_i)R_i`, `rho(x_j)R_j` in one common local frame, if peripheral
invariance fails, or if C4 is supplied without the all-k projection property.
Otherwise add the two explicit lemmas above and the conditional product-union
exclusion is ready for a fresh integrated review.
