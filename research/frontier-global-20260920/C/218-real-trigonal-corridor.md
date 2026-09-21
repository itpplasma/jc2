# Real trigonal corridor with arbitrary outer nodes

Date: 2026-09-21. Mode: **PROVE**. Author packet requiring fresh review.

## Theorem

Let
\[
 p(t)=\frac{t^3}{3}-\frac{t^2}{2},\qquad q\in\mathbf R[t],
\]
and suppose
\[
 \nu:\mathbf A^1\to C,\qquad t\mapsto(p(t),q(t))
\]
is finite and birational onto an irreducible reduced curve. Assume:

1. the image points at \(t=0,1\) are isolated genuinely unibranch
   singularities, each with no additional normalization preimage;
2. every other finite singularity is an ordinary node;
3. the open normalization interval \(0<t<1\) contains no node preimage.

Then there is one actual based frame in which the endpoint local groups are
\[
 K_0=\langle D,B\rangle,\qquad K_1=\langle B,C\rangle,  \tag{1}
\]
the two groups jointly generate
\[
 G=\pi_1(\mathbf C^2\setminus C),
\]
and the letter \(B\) carries one actual retained test \(R_B\), of cardinality
\(d\), between the two unibranch points.

Consequently, under the imported C31/C126 actual-Keller-source interfaces,
\(C\) cannot be the complete nonproper divisor of a degree-\(\mu>1\) Keller
map.

Unlike the earlier node-free real theorem, nodes may have arbitrary
projection values in \((-1/6,0)\). Hypothesis 3 forces every such node to
involve only the two outer normalization sheets.

## 1. The three real normalization sheets

Clearing the fixed scalar in \(p(t)=u\) gives
\[
 t^3-\frac32t^2-3u=0.                                  \tag{2}
\]
For
\[
 I=(-1/6,0)
\]
its three roots are real and vary analytically away from the endpoints:
\[
 t_-(u)<0<t_m(u)<1<t_+(u).                              \tag{3}
\]
Call their vertical points
\[
 Q_D(u)=q(t_-(u)),\quad Q_B(u)=q(t_m(u)),\quad
 Q_C(u)=q(t_+(u)).
\]
The sheets \(D,B\) coalesce at \(u=0\), while \(B,C\) coalesce at
\(u=-1/6\).

If a node over \(u\in I\) involved the middle sheet, then its normalization
preimage \(t_m(u)\) would lie in \((0,1)\), contrary to hypothesis 3.
Therefore every node in the corridor is an outer collision
\[
 Q_D(u_j)=Q_C(u_j),\qquad Q_B(u_j)\ne Q_D(u_j).          \tag{4}
\]

There are no other equalities among the three \(Q\)'s in the open intervals
between the \(u_j\): any such equality would be a further singular image,
and by hypothesis it would be a node. In particular the signs of
\[
 Q_B-Q_D,\qquad Q_B-Q_C
\]
are constant on \(I\). If there is at least one outer node, then at that node
the two signs agree. It follows that throughout the corridor \(Q_B\) lies on
one fixed extreme side of both outer points:
either
\[
 Q_B>\max(Q_D,Q_C)\quad\hbox{everywhere},
\]
or the reversed inequality holds everywhere. Thus a stem from that extreme
side to the \(B\)-point can be fixed continuously across the entire corridor.
If there is no outer node, extremality is unnecessary: any continuously
varying standard stem system over the node-free interval proves the theorem.

## 2. One outer-node detour

Choose a small disk in the vertical line containing the two outer points
\(D,C\) near a node and disjoint from the extreme \(B\)-point and its access
stem. Detour the node value by a fixed upper semicircle in the \(u\)-plane.
The induced half twist is supported inside this disk and fixes \(B\) and its
stem pointwise.

Use normalization labels, rather than left/right position labels, on the two
moving outer punctures. Under the half twist, the transported positive
meridian of either tracked outer puncture is conjugated by the other outer
meridian; it is not conjugated by \(B\). Depending on the chosen side and
Hurwitz convention, the two tracked words have one of the standard forms
\[
 D\mapsto C^{-1}DC,\quad C\mapsto C,
\qquad\hbox{or}\qquad
 D\mapsto D,\quad C\mapsto DCD^{-1},                   \tag{5}
\]
with the symmetric inverse-conjugation variants.

The actual local node relation is
\[
 DC=CD.                                                  \tag{6}
\]
Therefore every word in (5) equals its original normalization-labelled
meridian in the actual complement group. A node detour fixes
\[
 D,\quad B,\quad C                                      \tag{7}
\]
as elements of \(G\), although their incidental left/right vertical order
may exchange.

This is stronger than saying that a closed node monodromy acts trivially by
its van Kampen relation. It uses a certified real reference frame, a support
disk disjoint from the globally extreme \(B\)-stem, and tracked normalization
labels to identify the open half-detour words.

## 3. Repeating all outer-node detours

The corridor contains finitely many node values. Choose disjoint small
base disks and apply Section 2 successively. The same extreme \(B\)-stem is
fixed throughout. Induction using (6) at each actual node shows that the
normalization-labelled meridians remain the same elements \(D,B,C\) after
every detour.

Near \(u=0\), the actual endpoint disk contains the coalescing \(D,B\)
points, so its local group is
\[
 K_0=\langle D,B\rangle.
\]
Near \(u=-1/6\), the endpoint disk contains \(B,C\), so
\[
 K_1=\langle B,C\rangle.
\]
This proves (1) in one frame even when the outer points cross many times.

The finite projection (2) has no finite-base escape: bounded \(u\) bounds
all roots \(t\), hence all \(q(t)\). Affine Zariski--van Kampen therefore
says the generic vertical-fibre meridians \(D,B,C\) generate \(G\).
Consequently
\[
 \langle K_0,K_1\rangle
 =\langle D,B,C\rangle=G.                               \tag{8}
\]

If there are no outer nodes, the same proof reduces to the previously proved
node-free corridor: no detour step is needed.

## 4. The actual common retained path

The normalization interval
\[
 \gamma:(0,1)\to C,\qquad t\mapsto(p(t),q(t))           \tag{9}
\]
lies in \(C_{\rm reg}\) by hypothesis 3 and the assumption that the endpoint
singularities and listed nodes exhaust the finite singular set. Transport a
small positive normal disk continuously along \(\gamma\). At the two ends it
is precisely the \(B\)-side normal disk of the endpoint local groups in
Section 3; the globally fixed extreme stem makes these identifications
simultaneous with the frame (1).

For an actual finite Keller normalization, (9) transports one and the same
retained test \(R_B\). C31 gives
\[
 |R_B|=d,\qquad
 n_0=|\operatorname{Fix}\rho(K_0)\cap R_B|,\qquad
 n_1=|\operatorname{Fix}\rho(K_1)\cap R_B|.             \tag{10}
\]
This is an actual smooth-branch transport, not equality inferred from a
shared abstract generator.

## 5. Euler contradiction

Let \(N\) be the number of nodes. The normalization has one preimage over
each unibranch endpoint and two over each node, so
\[
 \chi(C_{\rm reg})=-1-2N,\qquad
 \chi(C)=1-N,\qquad
 \chi(\mathbf C^2\setminus C)=N.                        \tag{11}
\]

Suppose \(C\) were the complete nonproper divisor of an actual Keller map,
with transitive complement action on \(\mu>1\) sheets. Equation (8) gives
\[
 \operatorname{Fix}\rho(K_0)\cap\operatorname{Fix}\rho(K_1)
 =\operatorname{Fix}\rho(G)=\varnothing.
\]
Both local fixed sets in (10) lie in the same \(R_B\); hence
\[
 n_0+n_1\le d.                                          \tag{12}
\]

C31's original-source Euler identity and C126's actual-node formula give
\[
\begin{aligned}
 1&=N\mu-(1+2N)d+n_0+n_1+\sum_{j=1}^N n_{{\rm node},j},\\
 n_{{\rm node},j}&=2d-\mu.
\end{aligned}
\]
Thus every node term cancels and
\[
 1=n_0+n_1-d,                                           \tag{13}
\]
contradicting (12).

## 6. Exact boundary

**RESULT:** the real corridor theorem remains valid with arbitrarily many
outer-node values inside \((-1/6,0)\), provided the normalization interval
\((0,1)\) contains no node preimage.

**FIRST OBSTRUCTION TO COMPLEX EXTENSION:** without real vertical order there
need not be a globally extreme common \(B\)-point or a fixed access stem
disjoint from every node support disk. The open half-detour may then be wound
relative to the endpoint disks, which is exactly the simultaneous-frame gap
identified in the failed universal packet.

**REOPENING CONDITION:** a real example satisfying hypotheses 1--3 in which
the middle vertical point ceases to be globally extreme without meeting an
outer point, or in which a supported outer half twist introduces a
\(B\)-conjugator despite fixing the \(B\)-stem, would refute the proof.

**NON-CLAIMS:** no arbitrary-complex-\(q\) theorem, complement-group
classification, finite-action enumeration, or unrestricted JC2 conclusion.
