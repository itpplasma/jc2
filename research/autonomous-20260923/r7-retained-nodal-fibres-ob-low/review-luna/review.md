# Fresh independent review: RNF (arbitrarily many retained nodal vertical fibres)

| Item | Finding |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE.** I found no invalid bridge in RNF1 or the actual-source exclusion. |
| Exact scope | For each finite set $A\subset\mathbb C\setminus\{0,-2/3\}$, the exact support $D\cup\bigcup_{a\in A}\{x=a\}$, where $D=C_1\cup C_2$ is the stated nodal-cuspidal pair, cannot be the complete ramified support of a plane Keller map. Inactive decorations are covered only by the reviewed purity scope. No bound on degree or $|A|$ is used. |
| Frozen input | Base `304052a51d8063b6c28fc9f23179b5c07962497d`; candidate patch SHA256 `5ebd966151f77156db1df72e630dc537c84a9131dad9a85b8643f8234e460904`. All packet-file and pinned-input hashes in `freeze.json` match. |
| Decisive argument | The simultaneous van Kampen presentation retains one free base lasso for each removed vertical fibre. Imposing the actual-OB commutator at every retained ordinary node restores precisely the omitted pair-complement braid relations and makes each retained lasso commute with the fibre group. This gives the marked quotient $G_D\times F(A)$. The two $C_1$ branches at $(-1,0)$ have equal images by the reviewed central $C_1$ meridian in $G_D$, and disjoint supports by OB, so both images are trivial, contradicting activity of $C_1$. |
| Oracle scope | `check.py` is correctly described as a finite local permutation sanity check. Its $S_4$ enumeration independently checks the ordinary triple-link restoration identity and the disjoint-support/equal-image implication; the explicit $S_3$ and two-free-lasso actions check the stated controls. It does not prove the arbitrary-$A$ presentation; the presentation argument does. |

## Reconstruction of the common-basis presentation

For any fixed finite (A), remove (T=B\cup A) from the (x)-line. Away from (B), the projection of the complement is a locally trivial bundle with fibre a four-punctured plane, hence fibre group (F_4). The stated continuous section is valid: for each (x), the chosen positive real (y(x)) lies outside the roots by the Cauchy bound, and it supplies compatible lifts of all base lassos. Thus over \(\mathbb C\setminus T\) the group is (F_4\rtimes F(T)), with one braid action for each lasso and no base relators.

Filling a critical fibre (b\in B\setminus A) kills its section lasso and imposes \(\beta_b(v)=v\) on the fibre group. The section extends over that fibre, so no fibre multiplier is introduced. A lasso about a point of (A\setminus B) survives and has trivial braid action, since it bounds a disc without collisions. Therefore the displayed presentation (2) has exactly the filled-fibre relations and the retained vertical-line lassos, with no relation between distinct retained lassos. Monicity rules out finite escape of roots, and this is an affine complement, so no relation at infinity is imposed.

At every (b\in B_{\rm node}), the local collision is an ordinary node. In a fibre basis transported as a whole along the same lasso tail, its braid is the full twist on the two colliding punctures. The relations from this twist have normal closure exactly \(\langle\!\langle[p_b,q_b]\rangle\!\rangle\): the relation fixing (p_b) already implies (p_bq_b=q_bp_b), and that commutator makes the full twist fix all four generators. This argument is invariant under each change of basis \(\theta_b\), so it does not require the distinct nodes to share a local ordering.

Because (A\) avoids 0 and −2/3, every critical value retained in (A\cap B\) is one of these ordinary nodes. Adding all their branch commutators restores all omitted pair-complement braid relations. Each retained lasso then commutes with (F_4), while no relation is added between retained lassos. The resulting marked group is exactly (G_D\times F(A)). In particular the two-line checkpoint is (G_D\times F_2); the two line meridians need not commute. The explicit (S_3) action in the packet witnesses this noncommutativity with trivial fibre image.

## Actual-source step and quantifiers

At a retained nodal value, the vertical line is transverse to both smooth local branches: the only excluded projection values are the C1 tangency at 0 and C2 cusp at −2/3. The local union is an ordinary triple point. The two D-branch meridians are the transported (p_b,q_b), so the reviewed actual-source OB theorem gives disjoint supports and kills \([p_b,q_b]\) in the permutation representation. This holds separately at every retained node, including −1 and every root of (M) that belongs to (A). Thus the complete monodromy factors through the marked quotient above.

At −1, whether or not its vertical line is retained, the two C1 local branches have distinct local supports by OB. Their fibre-meridian classes lie in (G_D), not in (F(A)), and both equal the central C1 meridian (m) by the reviewed pair-group theorem. Their represented permutations are therefore equal and have disjoint supports, hence are both identity. Since every generic C1 meridian is conjugate to (m), C1 is unramified, contradicting the assumed exact ramified support. The proof is uniform in degree and in finite (A); it does not invoke transitivity of a subgroup, a census, or a support-size bound.

## Controls and limits

The ordinary triple-point local group alone only gives centrality of the product of its three meridians; it does not force the two D meridians to commute. The packet correctly uses OB to impose the specific commutator before splitting the quotient. The three-concurrent-line (\mathbb Z\times F_2) control and the two-line action therefore delimit, rather than contradict, the result. The bounded oracle corroborates the local identities but is not evidence for the all-finite-set topology or Keller source step; those are supplied by the presentation and reviewed OB inputs.

The result does not cover (A\) containing 0 or −2/3, where the local braid is not the ordinary nodal full twist, nor additional arbitrary active components or unrestricted R7. It is a scoped support exclusion, not a proof of JC2.
