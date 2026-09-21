# Real trigonal corridor through middle-sheet nodes

Date: 2026-09-21. Mode: **REPAIR / PROVE**. Author packet requiring fresh
review.

## Claim and scope

Let
\[
 p(t)=t^3/3-t^2/2,\qquad q\in\mathbf R[t],
\]
and suppose \(t\mapsto(p(t),q(t))\) is finite and birational onto an
irreducible reduced affine curve \(C\). Assume that the images of \(t=0,1\)
are isolated, genuinely unibranch singularities with no other normalization
preimages, and every other finite singularity is an ordinary node.

Then the marked conclusion of C/218 does not require its hypothesis that
\((0,1)\) contain no node preimage. In one actual based complement frame the
endpoint groups are
\[
 K_0=\langle D,B\rangle,\qquad K_1=\langle B,C\rangle,                 \tag{1}
\]
they jointly generate \(G=\pi_1(\mathbf C^2\setminus C)\), and, for an
actual Keller source satisfying the imported C3P peripheral invariance, the
two occurrences of \(B\) carry one common retained test \(R_B\).

Thus the Euler contradiction in C/218 applies unchanged to every such real
trigonal curve (for \(\mu>1\)). This packet proves only the newly needed
marked transport. It imports C/31, C/126, C/201 and C3P at their reviewed
actual-source scope.

## 1. Real normalization labels and supported detours

For \(u\in I=(-1/6,0)\), the three roots of \(p(t)=u\) are
\[
 t_-(u)<0<t_m(u)<1<t_+(u).
\]
Track their normalization labels as \(D,B,C\), respectively. Their vertical
coordinates \(q(t_i(u))\) are real. At an ordinary collision exactly two
are equal and the third is distinct. Consequently the colliding vertical
points are adjacent at the collision, regardless of which pair collides.

Choose mutually disjoint small disks about the finitely many real collision
values in the \(u\)-line, and detour each by the same lower-half-plane
convention. In a nearby vertical fiber choose a disk containing precisely
the colliding pair. The associated open half twist is supported in that disk
and fixes the third puncture and a stem chosen outside the disk. With tracked
normalization labels, it replaces one of the two colliding meridians by a
conjugate by the other (with the inverse variant determined by orientation).
The actual local node relation says that the two positive branch meridians
commute. Hence, in the actual complement group, the open-detour conjugation
is equal to the original tracked meridian.

Induction over the collision values therefore keeps the three tracked
normalization meridians equal to the same elements \(D,B,C\) of \(G\). This
argument does not need a globally extreme \(B\)-stem: at a middle-sheet
collision the \(B\)-stem may undergo the supported pair conjugation, which
the relation at that very node kills in \(G\). Near the right endpoint the
coalescing labels are \(D,B\), and near the left endpoint they are \(B,C\),
which proves (1).

Bounded \(u\) bounds all roots of the monic cubic equation for \(t\), and
hence bounds \(q(t)\). Thus there is no finite-base escape. Affine
Zariski--van Kampen gives
\[
 G=\langle D,B,C\rangle=\langle K_0,K_1\rangle.                         \tag{2}
\]

The remaining issue is not (1): it is whether the two endpoint occurrences
of \(B\) define the same retained test when the normalization arc crosses a
node. Equality of the group element \(B\) alone would not prove this.

## 2. Local retained transport lemma

**Lemma.** Let a path on one normalization branch of an ordinary node pass
from one side of the node to the other, avoiding the node by a small
semicircle in the punctured normalization disk. Let \(R\) be the retained
test attached to a positive normal meridian of that branch. If \(R\) is
invariant under the actual peripheral group of the branch, its transport is
independent of the side of the semicircle and agrees with the continued
branch test on the far side.

**Proof.** Use oriented analytic coordinates in a Milnor bidisk in which
\[
 C=\{xy=0\}.
\]
Take the tracked branch to be \(y=0\). At a smooth point \((x,0)\), its
positive normal meridian is the \(y\)-circle. The boundary of a small normal
tube of the punctured branch is a torus. Its two standard loops are
\[
 m_B:\text{ the }y\text{-circle},\qquad
 \lambda_B:\text{ the }x\text{-circle}.                \tag{3}
\]
The second loop links the other branch \(x=0\) once, so in the local
complement it is precisely its positive meridian \(m_A\), up to the fixed
orientation convention. Thus
\[
 \pi_1(T_B)=\langle m_B,m_A\mid[m_B,m_A]=1\rangle       \tag{4}
\]
maps into the actual peripheral subgroup \(\Gamma_B\).

Transporting the normal disk along either semicircle gives a framing at the
far endpoint. Gluing one transport to the reverse of the other traverses the
full \(x\)-circle, so the two resulting whiskers differ by
\(\lambda_B=m_A^{\pm1}\). More generally, changing endpoint whiskers within
the normal tube changes the comparison by an element of (4), and introduces
no loop outside \(\Gamma_B\). C3P says that the actual retained set is
\(\rho(\Gamma_B)\)-invariant (while \(m_B\) fixes it by its definition).
Therefore both semicircle transports and all allowed peripheral whisker
adjustments yield the same subset \(R\). This proves the lemma. \(\square\)

Notice the distinction: the node commutator identifies the tracked
*meridian elements* in Section 1; peripheral invariance identifies the
transported *retained subsets* here. Neither conclusion is inferred from the
other.

## 3. One common endpoint test

Start on the middle normalization interval near \(t=0\) with its positive
normal disk and retained set \(R_B\). Remove small disjoint parameter disks
around every node preimage in \((0,1)\), and replace each deleted real segment
by a consistently chosen semicircle in the complex \(t\)-plane. The resulting
path lies in the smooth normalization locus and maps into \(C_{\rm reg}\).

Between node disks, ordinary smooth-branch continuation transports the
retained local system. At each node disk, the local lemma shows that the
transport crosses the node without changing the retained test, even though
comparison with the real vertical standard frame may conjugate its whisker
by the other branch meridian. Iterating gives at the \(t=1\) end the same
actual set \(R_B\), simultaneously with the tracked complement frame of
Section 1. Hence
\[
 |R_B|=d,
\quad n_0=|\operatorname{Fix}\rho(K_0)\cap R_B|,
\quad n_1=|\operatorname{Fix}\rho(K_1)\cap R_B|.       \tag{5}
\]

This construction also covers a node between \(B\) and either outer branch;
the longitude in (3) is then that particular outer branch meridian. Nodes
whose two preimages are both outside \((0,1)\) require no retained-path
detour, though their relations remain part of \(G\).

## 4. Imported Euler suffix

Let \(N\) be the number of nodes. The C/218 computation, using C/31 and the
C/126 node count, is unchanged:
\[
 1=N\mu-(1+2N)d+n_0+n_1+N(2d-\mu)
   =n_0+n_1-d.                                         \tag{6}
\]
By (2), transitivity for \(\mu>1\) gives
\[
 \operatorname{Fix}\rho(K_0)\cap\operatorname{Fix}\rho(K_1)
 =\operatorname{Fix}\rho(G)=\varnothing.
\]
Both fixed subsets in (5) lie in the same \(R_B\), so
\(n_0+n_1\le d\), contradicting (6).

## 5. Boundary of the result

**RESULT.** For real \(q\), ordinary middle-sheet nodes do not obstruct the
simultaneous endpoint frame or the common retained test. The latter fact uses
the local normal-crossing torus and actual C3P peripheral invariance, not mere
equality of meridian words.

**WHY REALITY REMAINS.** Reality supplies one ordered three-point vertical
configuration and supported adjacent-pair detours along a single corridor.
This packet does not assert that arbitrary complex wiring admits the same
simultaneous endpoint frame.

**NON-CLAIMS.** No arbitrary-complex theorem, nonordinary singularity case,
group classification, Keller realization, or unrestricted JC2 conclusion is
asserted. The degree-one case is not reproved here.
