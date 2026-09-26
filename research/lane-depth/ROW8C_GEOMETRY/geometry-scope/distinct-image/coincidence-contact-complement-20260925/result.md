# Finite-contact complement for the coincident image

25 September 2026. **AUTHOR-PROOF; source-conditional contact restriction.**
This classifies the local finite-contact cases for the same hypothetical
Keller source and derives degree/prime lower bounds. It neither excludes the
coincident branch nor constructs a Keller source.

## Frozen source and finite contact types

Fix one unchanged polynomial Keller pair
\[
F=(P,Q):X=\mathbb A^2_{x,y}\longrightarrow\mathbb A^2_{X,Y},
\qquad J(P,Q)=1,
\]
and its full finite normalizer \(\pi:\mathcal Y\to\mathbb A^2_{X,Y}\), with the
same target frame as the reviewed split chart. In the \(d=0\) case, its two
actual missing primes stay distinct, \(M_0\ne M_1\), and their common
reduced image is
\[
\Gamma=(g=0),\qquad
g=(Y-\theta X-\zeta)^2-\lambda^2(X-\beta)(X+\alpha+\beta/2)^2,
\quad \lambda\ne0.
\tag{1}
\]
For both primes, \((\epsilon_{M_i},\delta_{M_i},a_{M_i})=(3,1,1)\) and
\((v_{M_i}(x),v_{M_i}(y))=(-2,3)\). They remain two separate summands
throughout.

Assume an actual active component \(\Gamma_3\ne\Gamma\) of this same \(F\)
has a finite contact point \(q\in\Gamma\cap\Gamma_3\). In Chau's same-frame
normalization write \(\nu_3:\mathbb A^1\to\Gamma_3\), with
\(\deg p=2n,\deg q_3=3n\), \(n\ge1\), and the leading invariant fixed by
\(\lambda^2\). Here \(q_3\) denotes the second coordinate polynomial, to
distinguish it from the contact point \(q\).

Set \(s=X-\beta\), \(V=Y-\theta X-\zeta\), and
\(\rho=\alpha+3\beta/2\). Then \(g=V^2-\lambda^2s(s+\rho)^2\). If
\(\rho\ne0\), \(\Gamma\) has one ordinary node at \((s,V)=(-\rho,0)\)
with two smooth analytic branches. If \(\rho=0\), it has one cusp at
\((0,0)\). All other finite points of \(\Gamma\) are smooth. Thus every
finite contact is in exactly one of these three strata:

1. \(q\) is smooth on \(\Gamma\);
2. \(q\) is its node, with two smooth branches of \(\Gamma\);
3. \(q\) is its cusp, with one singular branch of \(\Gamma\).

Let \(\gamma_r\) range over the analytic branches of \(\Gamma\) at \(q\),
and \(\eta_j\) over all analytic branches of \(\Gamma_3\) at \(q\). Put
\(m_{rj}=I_q(\gamma_r,\eta_j)>0\). This matrix exhausts the finite local
intersection data, including smooth tangency, a singular \(\Gamma_3\),
and multiple contact. In cases 1 and 2 every \(\gamma_r\) is smooth; in
case 3 the unique \(\gamma_1\) is cuspidal. Since the global curves are
distinct, no local branch is common.

## Full-J branch adapter

The reviewed actual charts \(U_i\subset \mathcal Y\) have \(M_i=(t=0)\), are smooth,
and satisfy \(U_i\setminus X=M_i\). Each finite branch point of \(\Gamma\)
has a unique lift \(p_{i,r}\in M_i\) under the degree-one map from \(M_i\to\widetilde\Gamma\).
The lifts for \(M_0,M_1\) are distinct; at a node
the two branch lifts on the same \(M_i\) are also distinct. In these charts
\[
\pi^*(dX\wedge dY)=U_i(t,w)t^2\,dt\wedge dw,
\tag{2}
\]
with \(U_i\) a unit, and \(\operatorname{ord}_{M_i}(g\circ\pi)=3\).

Fix \(i,r,j\). Consider every analytic branch \(b\) on the normalization of
every actual prime \(B\) over \(\Gamma_3\) that passes through \(p_{i,r}\)
and maps to \(\eta_j\). Let
\[
\ell_b=I_b(M_i,B)>0,\qquad e_b=e_b(\widetilde B\to\widetilde\Gamma_3),
\]
and let \(m=m_{rj}\). These are complete local branch sets, not selected
representatives. The restriction of the local \(\eta_j\)-factor to
\(\gamma_r\), and the degree-one map \(M_i\to\widetilde\Gamma\), give
\[
\sum_b\ell_b=m.
\tag{3}
\]
Every such \(B\) is retained: it meets \(U_i\), is not \(M_i\) because its
image is \(\Gamma_3\ne\Gamma\), and the only missing divisor in \(U_i\) is
\(M_i\). Since \(F\) is etale on \(X\), its reduced target equation has
\[
\epsilon_B=\operatorname{ord}_B(f_3\circ\pi)=1.
\tag{4}
\]
This constructs actual retained primes from source points; target coincidence
does not transfer or identify any prime marking.

If \(\gamma_r\) is smooth, choose analytic target coordinates \((u,v)\)
with \(v=0\) defining that branch and \(u\) a parameter on it. The
normalization map is immersive there, so \(u_w(0,0)\ne0\). The full-J order
three gives \(v\circ\pi=t^3H\). Expanding (2) in
\(du\wedge d(v\circ\pi)\), whose leading coefficient is a unit times
\(t^2dt\wedge dw\), gives
\[
-3u_w(0,w)H(0,w)=\text{a unit at }w=0.
\]
Thus \(H\) is a unit at \(p_{i,r}\). Along each \(b\), the target contact
has order \(e_bm\), while \(v\circ\pi=t^3H\) has order \(3\ell_b\). Hence
\[
\boxed{m e_b=3\ell_b\quad\text{for every }b,\qquad \sum_b e_b=3.}
\tag{5}
\]
This applies at smooth points of \(\Gamma\) and separately to each of its
two smooth branches at the node. It does not require \(\Gamma_3\) smooth.

For clarity, (5) gives the full integer partition for a fixed branch pair.
If \(3\nmid m\), there is exactly one \(b\), with
\((e_b,\ell_b)=(3,m)\). If \(m=3k\), the positive \(e_b\)'s partition
3, and \(\ell_b=k e_b\); the possibilities are \(3\), \(2+1\), or
\(1+1+1\). Thus smooth tangency of any order is allowed locally. In
particular, contact order one is the prior transverse adapter.

At the cusp, take affine coordinates \(u=s\), \(v=V/\lambda\), so
\(\Gamma\) is \(v^2-u^3=0\). On each \(M_i\), choose its normalization
parameter \(w\) so \(u|_{M_i}=w^2\), \(v|_{M_i}=w^3\). Write
\(v^2-u^3=t^3H\); the order three again comes from the same full normalizer.
Using
\(du\wedge d(v^2-u^3)=2v\,du\wedge dv\) and (2), the \(t^2\)-coefficient
is
\[
-3(2w)H(0,w)=2w^3U_i(0,w),\qquad
H(0,w)=-\tfrac13w^2U_i(0,w).
\tag{6}
\]
So \(H\) vanishes at the cusp lift to order exactly two along \(M_i\).
For a branch \(b\) over \(\eta_j\), put
\(r_b=\operatorname{ord}_b H\). Since \(B\) maps to \(\Gamma_3\ne\Gamma\),
\(r_b\) is finite; (6) gives \(r_b\ge1\). The corresponding exact
contact relation is
\[
\boxed{m_{1j}e_b=3\ell_b+r_b,\quad r_b\ge1,\quad
       \sum_b\ell_b=m_{1j}.}
\tag{7}
\]
If \(E_{ij}=\sum_b e_b\) and \(R_{ij}=\sum_b r_b\), then
\(m_{1j}(E_{ij}-3)=R_{ij}\). Thus \(E_{ij}\ge4\) for each \(M_i\) and
each cusp-side branch \(\eta_j\). This cusp remainder is the new full-J
restriction; the generic order-three ledger alone does not record it.

## Distinct-fiber degree accounting

Fix one branch \(\eta_j\), equivalently its point on
\(\widetilde\Gamma_3\) over \(q\). If one global \(B\) contains marks from
several \(p_{i,r}\), those are distinct points of \(\widetilde B\) in this
same fiber. Therefore its residue degree \(\delta_B\) is at least the sum
of their marked \(e_b\)'s. Summing over the union of marked primes counts
all those distinct points once. Do not sum the same \(\delta_B\) again for a
different \(\eta_j\): those are different fibers, and a degree-\(\delta_B\)
map has fiber degree \(\delta_B\) at each point.

The two distinct \(M_i\)'s and (5) give at least 6 marked degree units at a
smooth point of \(\Gamma\). At its node, the two branch lifts on each \(M_i\)
give at least 12. At its cusp, (7) gives at least 8. Every marked \(B\) is
retained with \(\epsilon_B=1\); the active \(\Gamma_3\) also has at least
one actual missing prime, distinct from these marked primes, contributing at
least one further unit. Consequently the precise source-conditional bounds
are
\[
\boxed{\begin{array}{c|c}
q\text{ on }\Gamma & \text{consequence}\hline
\Gamma_{\rm reg} & \mu\ge 6+1=7,\\
\text{node of }\Gamma & \mu\ge 12+1=13,\\
\text{cusp of }\Gamma & \mu\ge 8+1=9.
\end{array}}
\tag{8}
\]
These bounds are independent of the number of branches of \(\Gamma_3\) at
\(q\). If \(\mu=6\) is independently imposed, finite contact is impossible;
that conditional statement does not exclude an unrestricted \(d=0\) source.

## Complete actual-prime, norm, intersection, infinity, and RH ledgers

Let \(\mathcal C_\Gamma\) be **all** actual height-one primes over the
generic point of \(\Gamma\), and \(\mathcal B_3\) **all** actual primes over
\(\Gamma_3\). Retain status and, for each, its actual data
\((\epsilon,\delta,a)=(\operatorname{ord}(f\circ\pi),[\kappa(C):\kappa(\Gamma_i)],
\operatorname{ord}_C(xy))\). The two sets are distinct; no target-based
pairing is made. With \(K=\mathbb C(X,Y)\), \(L=\mathbb C(x,y)\),
\(\mu=[L:K]\), the full degree and signed norm identities are
\[
\begin{aligned}
\mu&=\sum_{C\in\mathcal C_\Gamma}\epsilon_C\delta_C
 =6+\sum_{C\ne M_0,M_1}\epsilon_C\delta_C,\\
\operatorname{ord}_\Gamma N_{L/K}(xy)
 &=2+\sum_{C\ne M_0,M_1}\delta_Ca_C,\\
\mu&=\sum_{B\in\mathcal B_3}\epsilon_B\delta_B,\\
\operatorname{ord}_{\Gamma_3}N_{L/K}(xy)
 &=\sum_{B\in\mathcal B_3}\delta_Ba_B.
\end{aligned}
\tag{9}
\]
Every \(a_C,a_B\) term remains signed and is weighted by residue degree only.
The marked \(B\)'s from (4) are retained; the missing prime used in (8)
remains separately in the full sum.

For the Chau map let
\[
D_{\rm fin}=\sum_{q\in\Gamma\cap\Gamma_3}\sum_{r,j}m_{rj},\qquad
I_\infty=I_\infty(\overline\Gamma,\overline\Gamma_3).
\]
Then \(D_{\rm fin}+I_\infty=9n\). For each actual \(B\in\mathcal B_3\),
with normalization map \(q_B:\widetilde B\to\widetilde\Gamma_3\) of degree
\(\delta_B\), the complete finite divisor identity remains
\[
\boxed{\delta_BD_{\rm fin}=3I^{\rm fin}_{M_0B}+3I^{\rm fin}_{M_1B}
 +\sum_{C\in\mathcal C_\Gamma\setminus\{M_0,M_1\}}
       \epsilon_C I^{\rm fin}_{CB}
 +\sum_{E\in\mathcal E_{\rm fin}}c_EI^{\rm fin}_{EB}.}
\tag{10}
\]
The \(I^{\rm fin}\)'s include every finite point and local branch. The
exceptional set \(\mathcal E_{\rm fin}\) and coefficients \(c_E\) are those
of the same resolved full transform. No retained, missing, or exceptional
term is discarded. Equations (5) and (7) refine the two marked terms
locally, including their multiplicities, rather than replacing (10).

At infinity, keep every target infinity point \(\xi\), every preimage
\(b\mapsto\xi\), and its ramification index:
\[
\delta_B I_\infty=\sum_{\xi\in\overline\Gamma_3\setminus\Gamma_3}
 \sum_{b\mapsto\xi} e_b(q_B) I_\xi,
\qquad \sum_{b\mapsto\xi}e_b(q_B)=\delta_B.
\tag{11}
\]
The complete projective section identity is
\[
9n\delta_B=(\text{all finite terms of (10)})
 +(\text{all boundary and exceptional terms over infinity}).
\tag{12}
\]
The last parenthesis retains every actual-prime strict transform with its
coefficient, every exceptional term with its coefficient, and every other
boundary correction in the chosen compactification. For each \(B\), keep
the full Riemann--Hurwitz equality
\[
R_B^{\rm marked}+R_B^{\rm other,fin}+R_B^\infty
 =2g(\widetilde B)-2+2\delta_B,
\tag{13}
\]
where \(R_B^{\rm marked}\) includes \(e_b-1\) for every finite contact
branch derived above. No other finite or infinity ramification term is
bounded here.

## Exact target controls and first remaining source adapter

The curve equations and Chau degree ratio alone allow finite contact with
no finite smooth transverse point. Keep (1) with \(\lambda=1\),
\(\alpha=1\), \(\beta=\theta=\zeta=0\), so
\(\Gamma=(Y^2-X(X+1)^2=0)\).

* **Smooth tangency:** take \(\nu_3(z)=(z^2,z^3-z)\). Its irreducible cubic
  image is \(\Gamma_3=(Y^2-X(X-1)^2=0)\), of degree pair \((2,3)\) and
  leading invariant 1. It is irreducible since \(X(X-1)^2\) is not a square
  in \(\mathbb C(X)\), and \(z=Y/(X-1)\) recovers the generic parameter.
  Direct substitution gives
  \(g\circ\nu_3=-4z^4\). The only finite intersection is \((0,0)\), smooth
  on both curves, with contact order four and common tangent \(X=0\); hence
  there is no finite transverse point. The projective cubics share their
  unique smooth infinity point with multiplicity five.
* **Node contact:** take \(\nu_3(z)=(z^2-1,z^3-z/2)\). Its irreducible cubic
  image is \(\Gamma_3=(Y^2-(X+1)(X+1/2)^2=0)\), again with degree pair \((2,3)\)
  and leading invariant 1. It is irreducible since \(X+1\) is not a square
  in \(\mathbb C(X)\), and \(z=Y/(X+1/2)\) recovers the generic parameter.
  Here \(g\circ\nu_3=z^2/4\); the sole finite
  intersection is \((-1,0)\), the node of \(\Gamma\), and is smooth on
  \(\Gamma_3\). Each nodal branch meets \(\Gamma_3\) transversely, but no
  point is smooth on both curves. The unique infinity contact has
  multiplicity seven.

These are exact target-curve controls only. Neither supplies an original
polynomial Keller pair, its full normalizer, or any actual prime ledger.
They show why the new source adapter is needed and why curve equations alone
do not rule out tangencies or node contact.

**First remaining source adapter:** use original-source information to cap
\(\mu\) or to constrain the complete actual \((\epsilon_B,\delta_B,a_B)\),
finite-contact, infinity, and RH data strongly enough to contradict (8), or
to exclude these target profiles. The present same-source identities do not
bound the residual prime sums, signed norm terms, or complete infinity/RH
terms. If there is no finite point at all, the prior source-conditional
no-finite-contact classification applies; this packet does not improve or
exclude that critical-level profile. No unrestricted \(d=0\), \(\mu=6\),
row-8c, or JC2 conclusion is claimed.
