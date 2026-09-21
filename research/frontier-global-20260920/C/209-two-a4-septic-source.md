# Two-\(A_4\) septic: marked source/Euler exclusion

Date: 2026-09-21. Mode: **PROVE / source-geometry adapter**.
Author packet requiring fresh independent review.

## Theorem and scope

Let \(C\subset\mathbf C^2_{u,v}\) be parametrized by
\[
 p(t)=\frac{t^3}{3}-\frac{t^2}{2},\qquad
 q_0(t)=t^7-\frac{49}{18}t^6+\frac{28}{15}t^5.         \tag{1}
\]
Then \(C\) is irreducible with normalization \(\mathbf A^1\), has exactly two
unibranch \(A_4\) points and two ordinary nodes, and has no other affine
singularity. For the monic projection \(u=p(t)\), choose any real
\[
 -\frac16<u_*<0.
\]
Its three real normalization roots \(t_-<t_m<t_+\) have vertical order
\[
 q_0(t_-)<q_0(t_m)<q_0(t_+).                            \tag{2}
\]
Write \(D,B,C\) for their standard positive geometric meridians.
Straight real vanishing paths give the actual marked local subgroups
\[
 K_0=\langle D,B\rangle,\qquad K_1=\langle B,C\rangle,  \tag{3}
\]
at \(u=0,-1/6\), respectively. They jointly generate the global complement
group. Moreover the letter \(B\) is transported between them by the actual
smooth normalization interval \(0<t<1\), so both local source counts use one
and the same retained test \(R_B\).

Consequently, subject only to the imported C31/C126 actual-source interfaces,
\(C\) cannot be the complete nonproper divisor of a nontrivial Keller map.
No finite-group classification or abstract complement-group identification
is used.

The polynomial printed in the enumeration is
\[
 q=q_0+\frac{57}{2}p^2-2p-2.                            \tag{4}
\]
Thus it differs from (1) by the polynomial target automorphism
\((u,v)\mapsto(u,v+\frac{57}{2}u^2-2u-2)\). All markings and the conclusion
transport exactly to that model.

## 1. The two \(A_4\) points

Since \(p'=t(t-1)\), finite ramification occurs only at \(t=0,1\), with
critical values \(0,-1/6\). At \(t=0\),
\[
 p=-\frac12t^2+\frac13t^3,\qquad
 q_0=\frac{28}{15}t^5-\frac{49}{18}t^6+t^7.
\]
The orders \(2,5\) give an \(A_4\) germ.

At \(t=1+h\),
\[
 p+\frac16=\frac12h^2+\frac13h^3,
\]
and, after subtracting the tangent of slope \(-7/3\),
\[
 q_0-q_0(1)+\frac73(p-p(1))
 =\frac72h^4+\frac{98}{15}h^5+\frac{77}{18}h^6+h^7.
\]
Subtracting \(14(p-p(1))^2\) cancels the order-four term and leaves a
nonzero order-five coefficient \(28/15\). Hence this germ also is \(A_4\).

## 2. Exact collision calculation and ordinary nodes

For distinct parameters \(t,w\), set \(S=t+w\), \(P=tw\). The equation
\(p(t)=p(w)\) is equivalent to
\[
 P=S^2-\frac32S.                                        \tag{5}
\]
After imposing (5), the remaining collision equation factors as
\[
 \frac{S^2(S-2)^2(20S^2-40S+21)}{20}=0.                \tag{6}
\]
The factors \(S=0,2\) recover the diagonal critical parameters already
responsible for the two \(A_4\) germs. The two genuine collision sums are
\[
 S_\pm=1\pm\frac{i\sqrt5}{10}.                          \tag{7}
\]
For each \(S_\pm\), the quadratic
\(z^2-S_\pm z+(S_\pm^2-\frac32S_\pm)\) has two distinct roots because its
discriminant is
\[
 -3S_\pm(S_\pm-2)\ne0.
\]
They give two conjugate double points.

The tangent slope at an immersed parameter is
\[
 \frac{q_0'}{p'}=\frac73t^3(3t-4).                     \tag{8}
\]
For a colliding pair its slope difference, divided by \(t-w\), reduces via
(5) to
\[
 -7S(S-1)(S-2),
\]
which is nonzero at (7). Both double points are therefore ordinary nodes.

The same elimination proves completeness of the list: after removing the
diagonal factor \(t-w\), its only solutions are the two critical diagonal
limits and the two pairs (7). Hence there are no other collisions, while
\(p'=q_0'=0\) occurs only at \(0,1\).

The normalization is \(\mathbf A^1\). Indeed \(t\mapsto(p(t),q_0(t))\) is
finite because \(t\) is integral over \(\mathbf C[p]\), generically
one-to-one by the collision calculation, and \(\mathbf C[t]\) is normal.

## 3. No real node obstruction and the marked paths

The node projection values are exactly the roots of
\[
 6000u^2+1000u+63.                                      \tag{9}
\]
Its discriminant is \(-512000<0\). More explicitly they are
\[
 u_\pm=-\frac1{12}\pm\frac{2i\sqrt5}{75}.               \tag{10}
\]
Thus the open real interval \((-1/6,0)\) contains no node value.

For every \(u\) in that interval, \(p(t)=u\) has three distinct real roots
\[
 t_-<0<t_m<1<t_+.
\]
Near \(u=0\), the \(D,B\) points coalesce at the first \(A_4\), while \(C\)
stays separate. Near \(u=-1/6\), the \(B,C\) points coalesce at the second
\(A_4\), while \(D\) stays separate. The exact collision calculation shows
that no two \(q_0\)-values cross in the open real interval. Directly from the
leading Puiseux terms at either endpoint their order is (2), hence that order
holds throughout.

Choose a real base value \(u_*\in(-1/6,0)\), a high real basepoint in its
vertical \(v\)-line, and the standard noncrossing stems to the ordered points
\(D,B,C\). The straight real path east to \(0\) and west to \(-1/6\) crosses
no other discriminant value by (9). It transports the stems without a braid
or conjugator. Therefore the actual positive local meridians are precisely
\((D,B)\) and \((B,C)\), proving (3). Each local \(A_4\) braid gives the
five-term Artin relation, but no relation is needed below.

The vertical projection has no affine escape over a bounded \(u\)-set:
\(3p=t^3-\frac32t^2\) is monic, so
\(p:\mathbf A^1_t\to\mathbf A^1_u\) is a proper cubic polynomial and bounded
\(u\) forces bounded \(t\), hence bounded \(q_0(t)\). The exact vertical
discriminant is, up to the displayed nonzero scalar,
\[
 u^5(6u+1)^5(6000u^2+1000u+63)^2.                      \tag{11}
\]
Thus the two \(A_4\) values and two node values exhaust the finite
vanishing-path system. Zariski--van Kampen consequently presents the global
group as a quotient of the free generic-fibre group
\(F(D,B,C)\). In particular the two subgroups in (3) jointly generate the
global group:
\[
 \langle K_0,K_1\rangle=\langle D,B,C\rangle=G.         \tag{12}
\]
This is a geometric generation statement, not a group fingerprint.

## 4. The common actual retained test

The normalization path
\[
 \gamma:(0,1)\to C_{\rm reg},\qquad
 t\mapsto(p(t),q_0(t))                                  \tag{13}
\]
joins the \(B\)-side of the first \(A_4\) point to the \(B\)-side of the
second. Both node parameter pairs are nonreal by (7), so (13) meets no node;
the collision calculation shows it meets no other singularity. A continuous
small positive normal disk along (13) transports exactly the same geometric
meridian \(B\) and, for an actual finite Keller normalization, exactly the
same retained test \(R_B\).

C31's constant smooth-stratum interface gives
\[
 |R_B|=d,                                                \tag{14}
\]
where \(d\) is the retained degree on \(C\). Its unibranch local formula gives
\[
 n_0=|\operatorname{Fix}\rho(K_0)\cap R_B|,\qquad
 n_1=|\operatorname{Fix}\rho(K_1)\cap R_B|.             \tag{15}
\]
The equality of tests in (15) is supplied by the actual path (13), not by
reuse of a letter in an abstract presentation.

## 5. Imported Euler suffix

Assume \(C\) is the complete nonproper divisor of an actual Keller map and
the complement action is transitive of degree \(\mu>1\). From (12),
\[
 \operatorname{Fix}\rho(K_0)\cap\operatorname{Fix}\rho(K_1)
 =\operatorname{Fix}\rho(G)=\varnothing.
\]
Thus (14)--(15) imply
\[
 n_0+n_1\le d.                                          \tag{16}
\]

The normalization has one preimage over each unibranch point and two over
each node. Hence
\[
 \chi(C_{\rm reg})=1-2-4=-5,\qquad
 \chi(C)=1-2=-1,\qquad
 \chi(\mathbf C^2\setminus C)=2.
\]
C31's original-source Euler identity is
\[
 1=2\mu-5d+n_0+n_1+n_{\rm node,+}+n_{\rm node,-}.       \tag{17}
\]
C126 supplies \(n_{\rm node,\pm}=2d-\mu\), so (17) becomes
\[
 1=n_0+n_1-d,                                           \tag{18}
\]
contradicting (16).

## 6. Frozen conclusion

**RESULT:** the explicit curve (1), and the target-automorphic model (4), have
the exact marked local groups (3), common actual retained path (13), and
conditional C31/C126 source-Euler contradiction (18).

**FIRST GAP:** none in the explicit target/source-path adapter. Extending this
to the entire degree-\((3,7)\) two-\(A_4\) stratum depends on the separately
assigned normal-form theorem. The C31/C126 interfaces remain imported rather
than reproved.

**NON-CLAIMS:** no finite quotient classification, named global Artin group,
larger-cover enumeration, or unrestricted JC2 conclusion is asserted.
