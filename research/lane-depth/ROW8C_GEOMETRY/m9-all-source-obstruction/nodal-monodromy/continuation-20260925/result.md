# Marked monodromy of the m=9 cubic pencil with the actual third component

25 September 2026. **TARGET-GROUP COUNTERMODEL; SOURCE ADAPTER OPEN.** Keeping
the actual Γ₃ 4-section adds two non-nodal exceptional values to the
based pencil: one pair of simultaneous puncture half-twists and one nodal
curve full twist. The marked-fiber action has no braid relation between the
two nodal base meridians. An exact transitive finite action realizes the
marked target presentation and compatible index-three residue branch data,
both with \(B_0=B_1\) and with \(B_0\ne B_1\). This is not an action proved to
come from a Keller source.

## Frozen inputs and scope

The mathematical source packets were read at the exact revisions and digests
listed in freeze.json; the candidate worktree base is pinned separately
there. This add-only continuation does not alter those inputs.

Use the common target frame
\[
 H=Y^2-X(X-3/4)^2,\qquad \kappa=1/16,\qquad
 \nu_3(z)=(X,Y)=(z^2,z^3+z).
\]
Set \(h=H(X,Y)\) and
\[
 \varphi(z)=H(\nu_3(z))=\frac7{16}z^2(8z^2+1).
\]
The cubic-pencil nodal values are \(h_0=0\) and \(h_-=-1/16\), with nodes
\((3/4,0)\) and \((1/4,0)\). The based common handle frame from the reviewed
packet has \(h_*=-1/32\), corresponding to \(\tau_*=-2/27\). Its handle
automorphisms are
\[
 \phi_0(a)=a,\quad \phi_0(b)=ba^{-1};\qquad
 \phi_-(a)=ab,\quad \phi_-(b)=b.
\]

## The full exceptional-value set and access paths

The four finite punctures in a smooth affine fiber are the images under
\(\nu_3\) of the roots of \(\varphi(z)=h\). A locally trivial family of
four distinct marked points must exclude
\[
 \mathcal E=\{0,-1/16,-7/512,49/16\}.
\]
The last two values are not cubic-pencil singular fibers:
\[
 \varphi'(z)=\frac78z(16z^2+1),\qquad
 h_c=\varphi(\pm i/4)=-7/512,
\]
and \(\nu_3(i)=\nu_3(-i)=(-1,0)\), with
\(H(-1,0)=h_n=49/16\). At \(h_c\) two pairs of marked points collide;
at \(h_n\) the two distinct normalization points of the node of \(\Gamma_3\)
coincide in the target fiber. Thus the base for the marked bundle is
\(B^\circ=\mathbb C\setminus\mathcal E\), not merely the base with the two
cubic nodal values deleted.

Fix \(r=1/1024\). In units of \(1/1024\), the exceptional centers and
common basepoint are
\[
h_*=-32/1024,\quad h_c=-14/1024,\quad h_-=-64/1024,\quad
h_0=0,\quad h_n=3136/1024.
\]
Based lassos use positive counterclockwise circles of radius \(r\), and these
stems from \(h_*=-1/32\):

- \(\alpha_c\): the real segment to \(h_c-r\).
- \(\alpha_-\): the real segment to \(h_-+r\), then the upper semicircle
  about \(h_-\) from its rightmost to its leftmost point \(h_--r\).
- \(\alpha_0\): the real segment to \(h_c-r\), the upper semicircle about
  \(h_c\) to \(h_c+r\), then the real segment to \(-r\).
- \(\alpha_n\): the same upper detour about \(h_c\), then along the real axis
  to \(-r\), the upper semicircle about \(0\) to \(r\), then along the real
  axis to \(h_n-r\).

For each \(j\in\{c,-,0,n\}\), the based lasso \(\gamma_j\) is the stem
\(\alpha_j\), followed by the positive counterclockwise circle
\(|h-h_j|=r\) based at its leftmost point \(h_j-r\), followed by the
reverse stem. Thus \(\alpha_0\) and \(\alpha_n\) detour above \(h_c\), and
\(\alpha_n\) additionally passes above \(h_0\).

The corrected \(\alpha_-\) does not cross its deleted center. Its final
upper semicircle lies in the annular neighborhood of \(h_-\); the resulting
based loop has winding number \(+1\) there. Since the other exceptional
values lie outside that disk, it is homotopic in \(B^\circ\) to the usual
positive lasso obtained by taking the real connector to \(h_-+r\), then one
positive circle, and returning. Thus the reviewed \(\phi_-\) handle action
and labels at \(q_*\) are unchanged. The direct real stem in candidate v1
was invalid and is retained only in the refuted-patch archive.
Although \(h_-\) is deleted for the pencil, it is a regular value of
\(\varphi\): there \(1+512h_-/7=-25/7\), so its two \(w=z^2\) roots are
distinct and nonzero. Hence the four normalized roots continue across a
small \(h_-\)-disk without permutation; the upper stem detour preserves the
displayed \(p_i\) labels that this regular continuation would give.

The upper detours are parametrized by \(h=h_-+r e^{i\theta}\),
\(h=h_c+r e^{i\theta}\), and \(h=r e^{i\theta}\), respectively, with
\(\theta\) running from \(0\) to \(\pi\) for \(\alpha_-\), and decreasing
from \(\pi\) to \(0\) for \(\alpha_0,\alpha_n\). Thus every stem avoids
each deleted exceptional value. The four lasso basepoints are
\(h_c-r=-15/1024\),
\(h_- -r=-65/1024\), \(h_0-r=-1/1024\), and \(h_n-r=3135/1024\). Every
closed lasso disk and every stem lies in
\(-65/1024\le\operatorname{Re}h\le3137/1024\). The disks are pairwise
disjoint and avoid the other three exceptional values; these bounds include
the circle boundaries.

Use the finite basepoint
\[
 q_*=(X,Y)=\left(2,-\sqrt{99/32}\right)\in F_*,\qquad H(q_*)=h_*.
\]
Use \(q_4=(4,-\sqrt{1351/32})\) as the finite point on the boundary access
ray for the reviewed frame; the based handle generators and lasso lifts are
transported from \(q_4\) to \(q_*\) along the reverse truncated ray. The
full connector to the common point at infinity is the negative real sheet
\[
 \lambda_\infty(X)=\left(X,-\sqrt{X(X-3/4)^2-1/32}\right),\qquad X\in[2,\infty),
\]
continued to the common point at infinity. Its radicand is positive and
increasing for \(X\ge2\); the four marked \(X\)-coordinates at \(h_*\) are
the nonreal values \(w_\pm(h_*)=(-1\pm3i/\sqrt7)/16\), so the connector avoids
all four marks and all branch points. Transport the reviewed
boundary-framed handle basis and nodal lasso lifts together along this ray;
the displayed \(\phi_0,\phi_-\) formulas are in that transported basis.

For every stem and lasso, use the same based section
\[
 s_2(h)=\left(2,-\sqrt{h+25/8}\right),
\]
where the square root is the branch positive at \(h_*\), with the displayed
minus sign. This agrees with \(q_*\). The only points of \(\Gamma_3\) with
\(X=2\) have \(z=\pm\sqrt2\), \(Y=\pm3\sqrt2\), and hence lie over
\(h=H(2,\pm3\sqrt2)=119/8\). Every named stem and lasso disk lies in
\(\operatorname{Re}h\le3137/1024<119/8\); also
\(\operatorname{Re}(h+25/8)\ge3135/1024>0\) throughout, so this branch is
holomorphic on a neighborhood of their union. Thus \(s_2\) avoids
\(\Gamma_3\) on every path and disk boundary. In particular
the \(h_c,h_n\) lassos extend across their disks in \(W\); the \(h_0,h_-\)
lassos extend only in the ambient complement with their respective nodal
fibres filled, as required for their monodromy calculation.

The section is asserted only on this lasso-and-disk neighborhood; it is not
a global section over all of \(B^\circ\) (it meets \(\Gamma_3\) over
\(h=119/8\)). The detours fix the sheet labels and avoid the false straight marked path
from \(h_*\) to \(0\), which crosses \(h_c\). After forgetting \(\Gamma_3\),
the stem \(\alpha_0\) is homotopic to the old real PL stem because \(h_c\)
does not lie on a deleted pencil fiber.

Let \(w=z^2\). The four roots are
\[
 w_\pm(h)=\frac{-1\pm\sqrt{1+512h/7}}{16}.
\]
At \(h_*\), choose the square root \(3i/\sqrt7\) in this formula and use
the principal square roots of \(w_\pm(h_*)\). Label
\[
 p_1=-\sqrt{w_-},\quad p_2=+\sqrt{w_+},\quad
 p_3=-\sqrt{w_+},\quad p_4=+\sqrt{w_-}.
\]
Continuation along the specified stems gives:

| value | marked collision / behavior |
|---|---|
| \(h_c\) | \(p_1,p_2\to z=i/4\); \(p_3,p_4\to z=-i/4\) |
| \(h_0=0\) along \(\alpha_0\) | \(p_2,p_3\to z=0\); \(p_1,p_4\to z=\pm i/(2\sqrt2)\) |
| \(h_-=-1/16\) along \(\alpha_-\) | all four marks remain distinct and avoid the cubic node \((1/4,0)\) |
| \(h_n=49/16\) along \(\alpha_n\) | \(p_1,p_4\to z=\pm i\), identified at \((-1,0)\); the other two remain distinct |

At \(h_0\), the mark collision is at \((0,0)\), separate from the cubic
node \((3/4,0)\). At \(h_-\), the four roots have
\(w=(-7\pm5i\sqrt7)/112\), so none is a preimage of the node
\((1/4,0)\). At \(h_n\), \(\varphi'(\pm i)=\mp105i/8\ne0\): the two
normalization branches move linearly and their separation in a local fiber
coordinate winds once, giving a full twist rather than a half-twist.

## Based marked-fiber action

Let \(F_*\) be the smooth affine cubic fiber at \(h_*\) with its four
\(\Gamma_3\)-points removed. It is a genus-one surface with five punctures
(the four marks and the common point at infinity), so
\(\Pi=\pi_1(F_*)\cong F(a,b,c_1,c_2,c_3,c_4)\). At \(h_c\), the collision centers are
\(\nu_3(i/4)=(-1/16,15i/64)\) and
\(\nu_3(-i/4)=(-1/16,-15i/64)\). At the fiber over \(h_c-r\), fix two
disjoint van-Kampen trees rooted at \(s_2(h_c-r)\), ending in small
coordinate disks around those points; inside each disk use the straight
segment in the local \(Y\)-coordinate. Transport these rooted arcs back to
\(F_*\) along the pinned stem lift \(s_2(\alpha_c)\). Define the positive based
meridians \(c_1,c_2\) from the \(z=i/4\) disk and \(c_3,c_4\) from the
\(z=-i/4\) disk, in the label order above. Keep this tree fixed for all
displayed Artin actions. The point-at-infinity meridian is recovered from the
oriented boundary word. The locally trivial bundle over \(B^\circ\) has base
group free on \(\gamma_0,\gamma_-,\gamma_c,\gamma_n\). Its fundamental-group
extension therefore splits abstractly; the chosen generator lifts are the
section lifts along the pinned stems. This does not assert a global section
over \(B^\circ\).

Use the Artin convention
\[
 \sigma_i(c_i)=c_i c_{i+1}c_i^{-1},\qquad
\sigma_i(c_{i+1})=c_i,
\]
with other \(c_j\) fixed.

The following access arcs pin the local half-twist arcs in the actual fibers.
Write \(R(X)=X(X-3/4)^2\) and \(\delta=1/1024\). At \(h_0-r=-\delta\),
let \(\xi_1,\xi_2,\xi_3\) be the unique roots of \(R(X)=\delta\) in
\((3/4,4/5),(7/10,3/4),(0,1/100)\), respectively. The access arc from
\(s_2(-\delta)\) to the collision-arc midpoint is the lift with \(X\)
decreasing from 2 to \(\xi_3\), using successively
\[
Y=-\sqrt{R(X)-\delta}\quad[\xi_1,2],\qquad
Y=-i\sqrt{\delta-R(X)}\quad[\xi_2,\xi_1],\qquad
Y=-\sqrt{R(X)-\delta}\quad[\xi_3,\xi_2].
\]
The pieces meet at \(Y=0\). All four marks have negative real \(X\) here,
whereas this access arc has \(X\ge\xi_3>0\), so it avoids them. In the
local chart \(R(X)=Y^2+\delta\) around \(X=\xi_3\), let \(x_0(Y)\) be the
unique root with \(|X|<1/20\). For \(|Y|\le1/8\), Rouché applies on
\(|X|=1/20\), since \(|R(X)|\ge49/2000>17/1024\ge|Y^2+\delta|\); thus this
root is unique and simple. The collision arc is
\(Y=it\), \(-a_0\le t\le a_0\), with
\(a_0=(1+w_+^0)\sqrt{-w_+^0}\) and
\(w_+^0=(-1+\sqrt{13/14})/16\); its endpoints are \(p_3,p_2\), in that
order, and \(X=x_0(it)\). Here \(|w_+^0|<1/224\) and \(a_0<1/8\), while
the other pair has \(|X|>1/16\) and \(|Y|>7/32\); this chart contains just
\(p_2,p_3\).
Transport the rooted arc back to \(F_*\) along the pinned stem lift
\(s_2(\alpha_0)\); call it \(\eta_0\). Let \(d_2,d_3\) be the positive
meridians based by this access tree.

At \(h_n-r=49/16-\delta\), set
\(s=\sqrt{3149/14}\), \(w_\pm^n=(-1\pm s)/16\), and let \(\xi_n\) be the
unique root of \(R(X)+h_n-r=0\) in \((-1,-9/10)\). The access path from
\(s_2(h_n-r)\) follows \(Y=-\sqrt{R(X)+h_n-r}\) as \(X\) decreases from 2,
except it detours above the negative-sheet mark at
\(X=w_+^n\): use \(X=w_+^n+(1/100)e^{i\theta}\), \(0\le\theta\le\pi\),
from the right to the left endpoint, continuing that square-root branch.
Along the specified \(\alpha_n\), this negative-sheet mark is \(p_3\); the
other mark over \(w_+^n\) is on the positive sheet. Then continue on the real
\(X\)-axis to \((\xi_n,0)\). This avoids every
mark: the detour avoids the negative-sheet mark over \(w_+^n\); the other
pair has \(X=w_-^n<\xi_n\), outside the remaining real segment, since
\(R(w_-^n)+h_n-r=-a_n^2<0\) and \(R'\) is positive on \((-1,-9/10)\).
The local square-root branch exists across the detour disk because
\(R(w_+^n)+h_n-r>3\) and \(|R'(X)|<6\) there, so the radicand varies by
less than \(6/100<3\). In the local chart
\(R(X)+h_n-r=Y^2\) about \(X=-1\), let \(x_n(Y)\) be the unique root with
\(|X+1|<1/10\). Writing \(X=-1+u\), the equation is
\[
-\delta+\frac{105}{16}u-\frac92u^2+u^3-Y^2=0.
\]
On \(|u|=1/10\), the linear term has modulus \(21/32\), exceeding
\(9/200+1/1000+17/1024\); Rouché gives the unique simple root for
\(|Y|\le1/8\). Since \(14<s<15\), \(-1<w_-^n<-15/16\), so the two
\(w_-^n\) marks lie in this chart, while \(w_+^n>13/16\) places the other
pair outside it. The collision arc is
\(Y=it\), \(-a_n\le t\le a_n\), where
\(a_n=\sqrt{-w_-^n}(1+w_-^n)<1/16\), and \(X=x_n(it)\). Its endpoints
are \(p_1,p_4\), in that order. This pins \(\eta_n\) and its positive
meridians \(u_-,u_+\), without identifying them with raw \(c_1,c_4\).
Transport these choices back along \(\alpha_n\). At \(h_c-r\), the two
collision-pair arcs are straight segments in the local \(Y\)-coordinate,
rooted by disjoint van-Kampen trees at \(s_2(h_c-r)\), then transported
along \(\alpha_c\).

The Artin convention for the based \(h_0\) action is
\[
 \sigma_{\eta_0}(d_2)=d_2d_3d_2^{-1},\qquad
 \sigma_{\eta_0}(d_3)=d_2,
\]
and it fixes meridians whose access paths lie outside its support disk. This
geometric description is the based action; it does not identify \(\eta_0\)
with a standard adjacent arc in the separate \(c_i\) tree.

The four lasso actions are:
\[
\begin{array}{c|c|c}
\text{lasso}&\text{handle action}&\text{marked-point action}\\\hline
\gamma_0&\phi_0&\text{positive half-twist }\sigma_{\eta_0}\text{ on }(p_2,p_3)\\
\gamma_-&\phi_-&\text{identity}\\
\gamma_c&\text{identity}&\sigma_1\sigma_3\text{ (disjoint positive half-twists)}\\
\gamma_n&\text{identity locally}&\text{positive full twist about }\eta_n
\end{array}
\]
The handle column records the action on the common handle frame after
forgetting the four marks. The full punctured-fiber mapping class is the
corresponding PL twist composed with the supported point braid specified by
the based arcs above. At \(h_0\) the two supports are disjoint. No word
identifying \(\eta_0\) or \(\eta_n\) with an adjacent arc in the separate
\(c_i\) tree is assumed.
At \(h_0-r\), the points \(p_2,p_3\) lie in a small disk about
\((0,0)\). Since \(H_X(0,0)=-9/16\), use \(Y\) as its fiber coordinate. The local
equations \(Y=z+z^3\) and \(h=(7/16)z^2(1+8z^2)\) give a positive
half-twist. At \(h_n-r\), use \(Y\) near \((-1,0)\): the two branch
positions satisfy
\[
Y_{+}(h)-Y_{-}(h)=-\frac{32i}{105}(h-h_n)+O((h-h_n)^2),
\]
so a positive base loop gives a positive full twist. These based local arcs
are kept distinct from the handle vanishing cycles and from the \(c_i\) access
tree.

The half-twist at \(h_0\) and the handle PL twist have disjoint local
supports in the limiting singular fiber; its puncture arc is transported by
\(\alpha_0\). At \(h_-\), the four roots of \(\varphi(z)=h\) extend as
distinct local sections across the disk and their image points avoid the
pencil node. Choose the PL support disk about that node disjoint from the
four section neighborhoods; the marked-point factor is then the identity.
At \(h_n\), the fiber itself is smooth; its
monodromy is supported in the transported two-point disk. In the same
Artin convention, the full twist sends both \(u_+,u_-\) to their conjugates
by \(u_+u_-\); hence filling its base lasso imposes exactly
\([u_+,u_-]=1\) on these two local meridians.

## The two target-complement filling relations

Let \(W=\mathbb A^2\setminus(\{H=0\}\cup\{H+1/16=0\}\cup\Gamma_3)\).
The (h_c) and (h_n) base lassos are filled in (W): neither value is a
deleted whole fiber, and in each small base disk one can choose a section
away from \(\Gamma_3\). Van Kampen therefore sets \(\gamma_c=1\) and
\(\gamma_n=1\) in the local bundle presentation.

- At (h_c), the two disjoint half-twists give the exact based relators
  \(c_1=c_2\) and \(c_3=c_4\).
- At (h_n), the full twist is the square of the half-twist about \(\eta_n\).
  In its local node frame it conjugates both branch meridians by their
  product; filling its lasso gives \([u_+,u_-]=1\). Here \(u_\pm\) are the
  transported words defined above. No unproved identification
  \(u_+=c_1,u_-=c_4\) is made.

The two deleted nodal fibers prevent filling \(\gamma_0,\gamma_-\). Their
base lassos remain free; the PL braid identity on the handle subgroup is
not a relation between these base elements. With \(\Gamma_3\) retained,
\(\gamma_0\) has the additional based half-twist \(\sigma_{\eta_0}\); its
word in the separate \(c_i\) access tree is not needed for the target-action
countermodel below.

## Why the finite action satisfies the full marked presentation

Let \(D=\mathbb A^2\setminus(\{H=0\}\cup\{H+1/16=0\})\), the unmarked
open of the reviewed based PL result, and let \(j:W\hookrightarrow D\) be
the inclusion that fills \(\Gamma_3\). It kills each fiber meridian \(c_i\).
The based \(\gamma_c,\gamma_n\) lifts above also die in \(D\), since their
stems and local sections extend across their base disks there. The images of
\(\gamma_0,\gamma_-\) are the old based nodal meridians, and the handle
generators map to the old \(a,b\). Therefore any representation of the
reviewed unmarked presentation, pulled back by \(j_*\), satisfies the full
marked presentation and both filling relators, including any point-pushing
words on the punctured-fiber generators. This is the construction used
below; it does not guess those words.

These are relations in \(\pi_1(W)\), not automatically in the actual target
open \(U=\mathbb A^2\setminus S\subset W\) for the Keller cover. Other
components of \(S\) can obstruct the nullhomotopies used to fill
\(\gamma_c,\gamma_n\), exactly as in the G18 based van Kampen control. To
transfer a filling relation, show that its based section disk and access
paths avoid every other component of \(S\); alternatively derive the
corresponding relator directly in \(\pi_1(U)\). Then identify the seven
local residue cycles on the unchanged normalizer with the permutations of
those based loops. There is no natural homomorphism \(\pi_1(W)\to\pi_1(U)\),
so the target action below is not an actual-source action.

## Exact transitive finite action and residue-cycle check

Let \(N=\mathbb F_3^2\), \(L=\{1,\ldots,24\}\), and
\(\Omega=N\times L\) (216 labels). In the \(L\)-coordinate take
\[
 A=(1\ 2\ 3)(4\ 5\ 6)(7\ 8\ 9)(10\ 11\ 12)
   (13\ 14\ 15)(16\ 17\ 18)(19\ 20\ 21)(22\ 23\ 24),
\]
\[
 B=(1\ 23\ 24)(2\ 3\ 4)(5\ 6\ 7)(8\ 9\ 10)
   (11\ 12\ 13)(14\ 15\ 16)(17\ 18\ 19)(20\ 21\ 22).
\]
Both have type \(3^8\), and \(\langle A,B\rangle\) is transitive. On
column vectors in \(N\), put
\[
 T_0(x,y)=(x-y,y),\qquad T_-(x,y)=(x,x+y).
\]
These matrices satisfy the reviewed handle braid identity. Define an action
\(\rho_D\) of the reviewed unmarked group \(\pi_1(D)\) by
\[
 a(n,s)=(n+(1,0),s),\quad b(n,s)=(n+(0,1),s),
\]
\[
 \gamma_0(n,s)=(T_0n,A(s)),\qquad
 \gamma_-(n,s)=(T_-n,B(s)).
\]
The matrix factors give exactly the four semidirect conjugation rules for
\(a,b\). Set \(\rho_W=\rho_D\circ j_*\). Then \(c_i=1\) and
\(\gamma_c=\gamma_n=1\), so both filling relators hold. The full action is
transitive: translations \(a,b\) move \(N\), and at \(n=0\), fixed by
both \(T_0,T_-\), the permutations \(A,B\) move transitively on \(L\).

Nevertheless the nodal base permutations do not braid. With rightmost maps
applied first, on label \(((0,0),2)\),
\[
 (\gamma_0\gamma_-\gamma_0)(((0,0),2))=((0,0),5),\qquad
 (\gamma_-\gamma_0\gamma_-)(((0,0),2))=((0,0),23).
\]
Thus even order-three nodal permutations, compatible with the marked target
presentation and the two filling relations, need not satisfy the unmarked
handle braid equation.

For a consistency test with the reviewed \(e=3\) root data, use on each
orbit of \(\langle\gamma_0,\gamma_-\rangle\) the seven based branch words
\[
 \gamma_0,\gamma_0,\gamma_0^2,
 \gamma_-,\gamma_-,\gamma_-,\gamma_- .
\]
The corresponding root sets on the normalization are
\[
 Z_0=\{0\text{ (multiplicity 2)},\ i/(2\sqrt2),-i/(2\sqrt2)\},
 \quad
 Z_1=\{\pm\sqrt{(-7+5i\sqrt7)/112},\
             \pm\sqrt{(-7-5i\sqrt7)/112}\}.
\]
For this target-group test, assign each simple root over \(h_0\) (resp.
\(h_-\)) the based word \(\gamma_0\) (resp. \(\gamma_-\)); at the
double root \(z=0\), the local degree of \(\varphi\) is two, so assign
\(\gamma_0^2\). This is an explicit compatible assignment of the local
e=3 cycle conditions, not a claim that the actual source-normalizer inclusion
has these based words.

The subgroup has three transitive orbits
\[
 O_{24}=\operatorname{Orb}(((0,0),1)),\quad
 O_{96}^{(1)}=\operatorname{Orb}(((0,1),1)),\quad
 O_{96}^{(2)}=\operatorname{Orb}(((0,1),2)),
\]
of sizes \(24,96,96\), respectively. These are literal sheet labels in
\(\Omega\), with the last coordinate numbered \(1,\ldots,24\). On a
size-24 orbit, each finite branch word and the inverse product at infinity
have type \(3^8\); Riemann--Hurwitz gives
\[
 R=7(24-8)+(24-8)=128,\qquad 2g-2=-48+128=80,\quad g=41.
\]
On either size-96 orbit, the finite types are \(3^{32}\), the inverse
product at infinity has type \(6^{16}\), and
\[
 R=7(96-32)+(96-16)=528,\qquad 2g-2=-192+528=336,\quad g=169.
\]
The exact orbit and cycle checks are reproduced by `verify_action.py`.
These are legitimate connected branched-cover data by Riemann existence;
their large genus is allowed by the reviewed retained-prime RH ledger.

Both retained-prime groupings survive this same labelled test action. For
\(B_0=B_1\), choose one 3-cycle over each of the seven root values inside
\(O_{24}\). For \(B_0\ne B_1\), choose cycles over the three distinct
\(Z_0\) values inside \(O_{24}\) and over the four \(Z_1\) values
inside \(O_{96}^{(1)}\). A deterministic choice is the cycle containing
the least sheet label in that orbit for each root value. The other cycles are
additional index-three points over those values; the reviewed theorem leaves
these residual fibers open. The selected cycles have ramification index
\(e=3\). The permutation action does not encode the valuation coefficient
\(\epsilon_B\); annotating a selected branch by the reviewed
\(\epsilon_B=1\) would remain external local data, not something verified by
this action. These are compatible abstract retained-prime allocations, not
an identification of actual missing primes.

## First remaining bridge and nonclaims

The marked calculation adds exact target braid data and a finite
countermodel to deriving a permutation braid equation from the handle
braid. The root theorem supplies seven local residue indices but no based
identification of their tangential loops with words in the target marked
group acting on the same actual prime sheets. The model above supplies one
consistent identification for a hostile test; it is not proved for the
Keller source. Nor does it retain or classify every other missing divisor
over \(\Gamma_3\), every source boundary component, or every based
connector in \(U\).

**First source gap:** locate the full section disks and based access paths in
the complete complement \(U\), preserving all other deleted components;
prove their relators there, or give a same-source representation adapter.
Then identify the seven transported residue loops with the actual
\(B_\alpha\) sheets on the unchanged normalizer and test those exact
relators against the finite target action above.

**Established:** full marked exceptional-value set; explicit access stems
and labels; puncture motion at both nodal fibers; the two target-level
filling relations with transported meridians; an exact transitive degree-216
action violating the nodal permutation braid and compatible with either
prime grouping and the index-three RH data.

**Not established:** the source-complement adapter; any actual source-sheet
relator; an m=9 exclusion; a Keller source or counterexample; JC2.
