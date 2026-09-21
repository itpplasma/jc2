# The marked \(H_3\) quintic in its geometric strand frame (v3)

Date: 2026-09-21. Mode: **REPAIR / PROVE**. New immutable packet.
The earlier v1 is not an input: it incorrectly identified the SIROCCO export
basis with an independently chosen geometric basis.

## 1. Curve and exact singularity checks

Let
\[
 p(t)=\frac{t^3}{3}-\frac{t^2}{2},\qquad
 q(t)=t^5-\frac{15}{4}t^4-\frac23t^3+6t^2-2,           \tag{1}
\]
and \(C=\{(p(t),q(t)):t\in\mathbf C\}\).
The alternative polynomial
\[
 q_0=t^5-\frac{15}{4}t^4+\frac{10}{3}t^3
\]
satisfies \(q=q_0-12p-2\).

Since \(p'=t(t-1)\), the two ramification parameters are \(0,1\).
At \(t=0\), the exact tangent subtraction is
\[
 q-q(0)+12p
 =\frac{t^3(12t^2-45t+40)}{12}.                        \tag{2}
\]
Thus the orders are \(2,3\), giving an \(A_2\) cusp at \((0,-2)\).
The sign in (2) corrects v1.

At \(t=1+h\),
\[
 p+\frac16=\frac12h^2+\frac13h^3,\qquad
 q-q(1)+17(p-p(1))=\frac14h^4(5+4h).
\]
Subtracting \(5(p-p(1))^2\) leaves a nonzero order-five term, so this is an
\(A_4\) point at \((-1/6,7/12)\).

No additional normalization branch maps to either point. Besides the double
root at \(0\), \(p(t)=p(0)=0\) has the root \(t=3/2\), but
\[
 q(3/2)=-\frac{137}{64}\ne q(0)=-2.                    \tag{2a}
\]
Besides the double root at \(1\), \(p(t)=p(1)=-1/6\) has the root
\(t=-1/2\), but
\[
 q(-1/2)=-\frac{131}{192}\ne q(1)=\frac7{12}.          \tag{2b}
\]
Thus these are isolated single-branch image singularities.

The unique collision away from \(t=0,1\) is
\[
 \alpha=\frac{5+3\sqrt5}{8},\qquad
 \beta =\frac{5-3\sqrt5}{8},
\]
with
\[
 p(\alpha)=p(\beta)=-\frac5{192},\qquad
 q(\alpha)=q(\beta)=-\frac{5309}{3072}.                 \tag{3}
\]
The tangents are distinct, so this is an ordinary node. The third root over
the node abscissa is \(t=1/4\), and
\[
 q(1/4)=-\frac{2533}{1536}\ne-\frac{5309}{3072}.        \tag{4}
\]
For completeness, after division by \(t-w\), eliminating \(w\) from
\(p(t)-p(w)\) and \(q(t)-q(w)\) gives, up to a nonzero scalar,
\[
 t^2(t-1)^4(16t^2-20t-5).                              \tag{5}
\]
The factors \(t,t-1\) are the two nonimmersive parameters already treated;
the quadratic gives exactly \(\alpha,\beta\). Hence there are no other
affine singularities.

## 2. Actual geometric strand labels

Project by \(u=p(t)\), and choose \(u_*=-1/10\). The three roots are real:
\[
 t_-<0<t_0<1<t_+.
\]
Their vertical coordinates obey
\[
 q(t_-)<q(t_+)<q(t_0).                                  \tag{6}
\]
This is an exact real-algebraic ordering: Sturm isolation places the roots
respectively in
\[
 (-2/5,-39/100),\quad(56/100,58/100),\quad(133/100,134/100),
\]
and interval evaluation of (1), refined once if needed, separates their
\(q\)-values in the order (6).

Let
\[
 D,\ C,\ B                                                \tag{7}
\]
be the standard positive geometric meridians around these three points in
the increasing-\(v\) order (6). The capital letters emphasize that these are
geometric strands, not the export generators.

The critical abscissae have order
\[
 -\frac16<u_*=-\frac1{10}<-\frac5{192}<0.
\]
The marked upper-half-plane vanishing paths give the following exact wiring.

### The \(A_4\) path

Going west from \(u_*\) to \(-1/6\) meets no other critical value. The
colliding normalization strands are \(t_0,t_+\), whose meridians are \(B,C\).
The positive fifth half twist gives
\[
 BCB\,CB=CB\,CBC.                                       \tag{8}
\]

### The node path

Going east from \(u_*\) to \(-5/192\) meets no other critical value.
By (3), the colliding strands are \(t_-,t_+\), which are the adjacent
vertical points \(D,C\). By (4), \(B\) remains the separate highest point.
Thus the actual positive node meridians are \(D,C\), and
\[
 DC=CD.                                                  \tag{9}
\]
There is no conjugation by \(B\) in this node marking.

### The cusp path

To reach \(u=0\), continue east using the fixed upper semicircle around the
node value. The node braid is supported in a small disk containing only the
\(D,C\) points; the \(B\) point and its stem remain outside that disk.
Therefore parallel transport fixes \(B\) exactly. It carries the
\(t_-\)-meridian to
\[
 \delta=C^{-1}DC\quad\hbox{or}\quad CDC^{-1},            \tag{10}
\]
according to the harmless choice of which boundary side of the upper node
disk is used. No \(B\)-conjugator can occur, because the isotopy is the
identity on a neighborhood of the \(B\) point and its stem.

The strands colliding at the cusp are \(t_-\) and \(t_0\). Hence its actual
local subgroup is \(\langle\delta,B\rangle\), and its positive cubic
half-twist relation is
\[
 \delta B\delta=B\delta B.                              \tag{11}
\]
But (9) makes both alternatives in (10) equal to \(D\) in the actual
complement group. Thus the marked cusp relation and subgroup are exactly
\[
 DBD=BDB,\qquad K_{\rm cusp}=\langle D,B\rangle.         \tag{12}
\]

Before applying Zariski--van Kampen, there is no finite-base escape. Clearing
the fixed scalar in \(p(t)=u\) gives
\[
 t^3-\frac32t^2-3u=0,                                  \tag{12a}
\]
a monic cubic in \(t\). Hence the normalization projection to the \(u\)-line
is finite: bounded \(u\) uniformly bounds all roots \(t\), and therefore
also all \(q(t)\). Equivalently, the reduced implicit equation of \(C\),
obtained by the resultant in \(t\), is, after scaling, monic of degree three
in \(v\). No affine vertical puncture can enter from or escape to infinity
over a compact set of finite \(u\)-values.

The collision elimination (5), together with (2a)--(2b) and the unequal
third-node value (4), proves that the only finite braid values are
\[
 0,\qquad-\frac16,\qquad-\frac5{192}.                  \tag{12b}
\]
Away from them the three affine vertical punctures form a locally trivial
configuration. The common projective point at infinity lies outside every
affine vertical fibre, and finiteness (12a) prevents an additional
finite-base escape relation. Ordinary affine Zariski--van Kampen therefore
applies to this complete finite vanishing-path system: generic-fibre
meridians generate the affine complement and there is one local braid
relation for each value in (12b).

Equations (8), (9), and (12) are precisely those three relations. Consequently
\[
 G=\pi_1(\mathbf C^2\setminus C)
 =\langle D,B,C\mid DBD=BDB,\ BCB\,CB=CB\,CBC,\ DC=CD\rangle,             \tag{13}
\]
the Artin group of type \(H_3\), with marked local subgroups
\[
 K_{\rm cusp}=\langle D,B\rangle,\qquad
 K_{A_4}=\langle B,C\rangle,\qquad
 K_{\rm node}=\langle D,C\rangle.                       \tag{14}
\]

## 3. Exported presentation is a separate Tietze frame

Let \(X,Y,Z\) denote \(F_1,F_2,F_3\) in
'G_rigid_3_5_11_12_full.g'. The exact change of generators is
\[
 D=Z^{-1}Y^{-1}XYZ,\qquad C=Y,\qquad B=Z,               \tag{15}
\]
with inverse
\[
 X=CBD B^{-1}C^{-1},\qquad Y=C,\qquad Z=B.              \tag{16}
\]
Direct free-group substitution turns the three exported relators into
(8), (9), and (12), and conversely. Thus (15)--(16) certify an exact Tietze
isomorphism. They do **not** assert that \(X,Y,Z\) are the standard geometric
meridians (7), and the export is not used to prove the path marking.

## 4. One actual retained path for the cusp and \(A_4\)

The middle normalization interval
\[
 \gamma:(0,1)\to C_{\rm reg},\qquad
 \gamma(t)=(p(t),q(t))                                  \tag{17}
\]
connects the \(t_0\)-side of the cusp to the below-one side of the \(A_4\)
point. Its positive normal meridian is \(B\) at both ends under the paths
fixed above. It remains smooth throughout: at the node abscissa its parameter
is \(1/4\), and (4) shows that its image is not the node. The node isotopy was
chosen disjoint from this point and the \(B\)-stem, so it introduces neither
a \(C\)- nor a \(D\)-conjugator into the transported \(B\).

Transport a small positive normal disk continuously along (17). For an actual
finite Keller normalization, this transports one and the same retained test;
call it \(R_B\). C31's constant smooth-stratum interface gives
\[
 |R_B|=d,                                                \tag{18}
\]
where \(d\) is the retained degree on \(C\). Its unibranch fixed-sheet
interface gives the exact local counts
\[
 n_{\rm cusp}
 =|\operatorname{Fix}\rho\langle D,B\rangle\cap R_B|,
\qquad
 n_{A_4}
 =|\operatorname{Fix}\rho\langle B,C\rangle\cap R_B|.   \tag{19}
\]
This equality of retained tests comes from (17), not from a common letter in
an abstract presentation.

## 5. Imported source suffix

Assume \(C\) is the complete nonproper divisor of an actual Keller map and
the complement action is transitive of degree \(\mu>1\). The first two
subgroups in (14) generate \(G\), so
\[
 \operatorname{Fix}\rho(K_{\rm cusp})
 \cap\operatorname{Fix}\rho(K_{A_4})
 =\operatorname{Fix}\rho(G)=\varnothing.
\]
Equation (19) therefore yields
\[
 n_{\rm cusp}+n_{A_4}\le d.                             \tag{20}
\]

The normalization is \(\mathbf A^1\), with one preimage over each unibranch
point and two over the node. Hence
\(\chi(C_{\rm reg})=-3\), \(\chi(C)=0\), and
\(\chi(\mathbf C^2\setminus C)=1\). C31 gives
\[
 1=\mu-3d+n_{\rm cusp}+n_{A_4}+n_{\rm node}.            \tag{21}
\]
C126 gives \(n_{\rm node}=2d-\mu\), so
\[
 1=n_{\rm cusp}+n_{A_4}-d,                              \tag{22}
\]
contradicting (20).

## 6. Scope

**RESULT:** the explicit curve (1), and every explicitly affine/shear
equivalent member, has the marked \(H_3\) geometry (13)--(14) and one actual
common retained path (17). Under the imported C31/C126 interfaces it cannot
be the complete nonproper divisor of a nontrivial Keller map.

**FIRST REMAINING GAP:** fresh independent review of the upper-node-disk
transport (10)--(12). Extending from the explicit affine/shear orbit to every
member of the enumerated rigid stratum additionally requires independent
certification of torsion/37's rigidity/exhaustion computation.

**NON-CLAIMS:** the exported basis is not declared geometric; no finite-group
fingerprint, larger-cover enumeration, or unrestricted JC2 conclusion is
used.
