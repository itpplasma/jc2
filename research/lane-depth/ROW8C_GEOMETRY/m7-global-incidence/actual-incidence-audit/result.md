# M7 actual incidence table: exact relation and first source gap

**Disposition: NARROWED.** The reviewed actual-source results define the branch-labelled relation and prove its complete pointwise correction formula for every already actual \(B\to\Gamma_3\). They do not evaluate its labels, contacts, vertical terms, or exceptional terms. Thus they do not force an evaluated table for all actual \(B\), nor the complete \(T_{iB}\). This is a limit of the reviewed information, not a theorem that the full Keller source cannot impose more.

## Exact identities and what remains free

Fix the reviewed m=7 carrier and every actual prime \(B\to\Gamma_3\). Write
\[
\Delta_B=P_B-x_*,\quad h_i=g_i(P_B,Q_B),\quad
R(Y)=g_0(x_*,Y)=g_1(x_*,Y),\quad g_1-g_0=c(P-x_*),\ c\ne0.
\]
At a zero \(b\) of \(\Delta_B\), write \(s_b=\operatorname{ord}_b\Delta_B\), \(r_b=\operatorname{ord}_bR(Q_B)\), and \(\alpha_{i,b}=\operatorname{ord}_bh_i\). If \(\omega=Q_B(b)\) is a root of \(R\), let \(\mu_\omega\in\{1,2\}\) be its multiplicity, retaining the double-root case.

For each \(b\), the reviewed relation \(\mathcal C_B(b)\) contains exactly those completed affine-fibre branches whose strict transforms meet the lift of \(b\) at the same normalizer point. It may be empty or contain multiple labels. Equality of target \(Q\)-values alone gives no label. The exact line formula is
\[
s_b=\sum_{(j,\gamma)\in\mathcal C_B(b)}
I_b(\widehat B,\widehat C_{j,\gamma})+\kappa_{B,b},
\quad
\kappa_{B,b}=\sum_V\nu_VI_b(\widehat B,\widehat V)+
\sum_E\epsilon_EI_b(\widehat B,E)\ge0.
\]
Every vertical-missing and exceptional component is included with its actual coefficient and contact. Summing gives
\[
2n\delta_B=\sum_j(\widehat B\cdot\widehat C_j)+K_B,
\]
where \(K_B\) is the full vertical/exceptional excess.

The actual-prime scheme identity and the two-output trichotomy are
\[
(h_i,\Delta_B)=(R(Q_B),\Delta_B),\qquad
\operatorname{mult}_b(D_{*,B}\wedge D_{i,B})=\min(s_b,r_b),
\]
\[
r_b<s_b:\quad \alpha_{0,b}=\alpha_{1,b}=r_b;\qquad
r_b\ge s_b:\quad \alpha_{0,b},\alpha_{1,b}\ge s_b,\quad
\min(\alpha_{0,b},\alpha_{1,b})=s_b.
\]
At line points where \(R(Q_B)\ne0\), both cubics are units. At a shared root,
\(r_b=\mu_\omega\operatorname{ord}_b(Q_B-\omega)\). For a branch label the fibre-side cubic order is \(\mu_\omega e_{j,\gamma}\), where \(e_{j,\gamma}=\operatorname{ord}_\gamma(\bar Q_j-\omega)\). These are distinct from the B/fibre contact and the B-side order \(r_b\).

The complete cubic ledger, for each \(i=0,1\), remains
\[
\operatorname{ord}_bh_i=3I_b(\widehat B,\widehat M_i)+\tau_{i,B,b},
\quad
\delta_Bd_i=3I_{iB}+T_{iB},\quad T_{iB}=\sum_b\tau_{i,B,b}\ge0,
\]
\[
T_{iB}\le(6n-1)\delta_B-3I_{iB}.
\]
Each \(\tau\) keeps every other retained-source, missing, and exceptional term, including exceptional terms created at \(M_i\). CAP gives only
\[
C(P)\ge4+2n\sum_{B\to\Gamma_3,\ a_B>0}a_B\delta_B.
\]
Every \(a_B\le0\) prime remains in the incidence and \(T\) ledgers and is not bounded by this positive-sign sum.

Thus the still-free line entries are the actual same-point labels; each branch contact; every vertical coefficient/contact and exceptional coefficient/contact; and the lifted normalizer point over each target value. At a shared root the actual \(Q_B\)-order must also be supplied. The split of each \(\alpha_{i,b}\) into \(3I_b(\widehat B,\widehat M_i)\) and \(\tau_{i,B,b}\) is not fixed. Off the line, resultant/common-zero saturation says only that both cubics cannot vanish together; individual cubic zeros and their source-component allocation remain free. Even a complete line table therefore does not compute \(T_{iB}\) without a separate off-line census.

## Formal finite-cover control, not a Keller source

This control realizes the target equations, line/vertical incidence, ideal identity, coefficient-three marked cubic divisors, full per-prime degree ledger, and CAP inequality. It does **not** realize a Keller map from the original affine plane.

Use
\[
(\lambda,\theta,\zeta,\alpha,\beta_0,\beta_1)=(1,0,0,0,0,1),\quad
x_*=-1/3,\quad c=3/4,\quad R(Y)=Y^2+1/27,
\]
\[
g_0(P,Q)=Q^2-P^3,\quad
g_1(P,Q)=Q^2-(P-1)(P+1/2)^2.
\]
Then \(g_1-g_0=(3/4)(P-x_*)\). Put
\[
p(t)=x_*+t(t-1)=t^2-t-1/3,\qquad q(t)=t^3+t.
\]
Here \(\deg p=2,\deg q=3\), the leading-coefficient ratio is one, and \((p,q)\) is birational onto its image \(\Gamma_3\). Begin with the normal finite double cover
\[
Y_0=\mathbb A^2_{w,z}\longrightarrow\mathbb A^2_{P,Q},\qquad
P=x_*+w(w-1),\quad Q=z.
\]
The line \(P=x_*\) has components \(V=(w=0)\) and \(C=(w=1)\), each with coefficient one. The implicit equation
\[
27P^3+81P^2+81PQ+99P-27Q^2+81Q+25=0
\]
for \(\Gamma_3\) pulls back, up to a nonzero scalar, to
\[
(z-(w^3+w))\bigl(z-((1-w)^3+(1-w))\bigr)=0.
\]
Thus its inverse image has exactly the two primes
\[
B_+(t)=(w=t,z=q(t)),\qquad B_-(t)=(w=1-t,z=q(t)),
\]
both mapping birationally to \(\Gamma_3\), with \(P_B=p,Q_B=q\).

To realize the marked multiplicity-three divisors, set
\[
G_i(w,z)=g_i(x_*+w(w-1),z)
\]
and let \(Z\) be the normalization of \(Y_0\) in
\[
\mathbb C(w,z)(u,v),\qquad u^3=G_0(w,z),\quad v^3=G_1(w,z).
\]
The distinct reduced irreducible divisors \(G_0=0\) and \(G_1=0\) give independent Kummer classes by their valuation vectors, so \(Z\to Y_0\) has degree nine. Along each cubic divisor the other cubic restricts to a noncube in its function field (on \(G_0=0\), \(G_1=(3/4)w(w-1)\); on \(G_1=0\), \(G_0=-(3/4)w(w-1)\)). At the generic point of \(G_i\), adjoining the corresponding root gives ramification index three and the other root gives residue degree three. Since their product is the full degree nine, there is one prime \(M_i\) over each \(G_i=0\), and
\[
\operatorname{div}_Z(g_i\circ\pi)=3M_i.
\]
Write \(\pi:Z\to\mathbb A^2_{P,Q}\) for the composite; it is a normal finite cover of degree eighteen.

On each \(B_\pm\), the restricted equations for the Kummer cover are
\[
u^3=h_0(t),\qquad v^3=h_1(t),
\]
where
\[
h_0(t)=3t^5-t^3+\frac53t^2+\frac13t+\frac1{27},\quad
h_1(t)=3t^5-t^3+\frac{29}{12}t^2-\frac5{12}t+\frac1{27}.
\]
Each has degree five; their resultant is \(981/1024\ne0\), so their zero divisors are disjoint. Their classes in \(\mathbb C(t)^*/(\mathbb C(t)^*)^3\) are independent: each degree-five zero divisor has a valuation not divisible by three, and the two supports are disjoint. Thus the inverse image of each \(B_\pm\) is one prime \(B'_\pm\) of degree \(\delta_{B'_\pm}=9\) over \(\Gamma_3\). At \(t=0,1\), both \(h_i\) are units, so \(B'_\pm\to B_\pm\) is etale there and has nine distinct points over each such \(t\). Both discriminants are nonzero, with \(h_0(1/2)=509/864\) and \(h_1(1/2)=347/864\). The curve \(\Gamma_3\) avoids the singular points of both cubics: \(q(t)=0\) only at \(t=0,\pm i\), with \(p(t)=-1/3,-4/3\mp i\), so \(\gcd(p,q)=\gcd(p+1/2,q)=1\); the singular points are \((0,0)\) for \(g_0=0\) and \((-1/2,0)\) for \(g_1=0\). At each \(B'_\pm\)-\(M_i\) intersection the other \(h_j\) is a unit by the nonzero resultant. The corresponding point is over a smooth point of \(G_i\), and is away from the double-cover branch \(w=1/2\) because \(h_i(1/2)\ne0\). The Kummer local model is smooth there and the intersections are transverse, so no exceptional contribution is hidden in the ledger below.

Over each of \(V\) and \(C\), the normalized cover has three components, indexed by \(v/u\in\mu_3\); each has coefficient one in \(P-x_*\). Call them \(V_\lambda\) and \(C_\lambda\), respectively. Retain the \(C_\lambda\) and treat the \(V_\lambda\) as missing. On each \(C_\lambda\), \(Q\) has degree three and is etale away from its ramification points over \(R=0\). Take a retained open containing the generic points of \(M_i\) and \(C_\lambda\), and omit the \(V_\lambda\), \(B'_\pm\), and the finite ramification points of \(Q\) on \(C_\lambda\). The composite map remains ramified along \(M_i\), and this open is not \(\mathbb A^2\).

The incidence table below is aggregated over nine distinct points in each row; **each of the nine points has the displayed local data and multiplicity one**. In every row, the component label is the unique one with \(v/u=\lambda\) at that lift, and the branch label is the unique completed branch through that same point.

| prime and base parameter | points over parameter | \(s_b\) at each point | same-point retained branch | vertical correction at each point |
|---|---:|---:|---|---|
| \(B'_+\), \(t=0\) | 9 | 1 | none | the matching \(V_\lambda\), coefficient 1, contact 1 |
| \(B'_+\), \(t=1\) | 9 | 1 | the matching \(C_\lambda\) branch, contact 1 | 0 |
| \(B'_-\), \(t=0\) | 9 | 1 | the matching \(C_\lambda\) branch, contact 1 | 0 |
| \(B'_-\), \(t=1\) | 9 | 1 | none | the matching \(V_\lambda\), coefficient 1, contact 1 |

For each \(B'_\pm\), the total line degree is
\[
2n\delta=18=9\text{ retained contacts}+9\text{ vertical contacts}.
\]
At \(B'_+,t=0\), each of the nine points over \((w,z)=(0,0)\) has a distinct point with the same \(u,v,P,Q\) over \((w,z)=(1,0)\); the latter is a completed retained-fibre point, not the same normalizer point. The \(B'_-\) row at \(t=1\) gives the same situation over target value \((x_*,2)\). Thus the model preserves the branch-label distinction even after the Kummer cover.

At all line points, \(Q_B\) is 0 or 2, while \(R(0)=1/27\) and \(R(2)=109/27\). Hence \(r_b=0<s_b=1\) and both cubics are units there, as required by the trichotomy. All cubic zeros on \(B'_\pm\) lie off the line. Since \(g_i\circ\pi=u^3\) or \(v^3\), every such zero lies on the corresponding marked prime \(M_i\). Therefore the complete per-prime ledgers are
\[
\delta_{B'_\pm}d_i=9\cdot5=45,\qquad
I_{iB'_\pm}=15,\qquad T_{iB'_\pm}=0,\qquad
45=3\cdot15+0.
\]
This meets the cap \(T_{iB}\le5\delta_B-3I_{iB}=0\), with the marked coefficient three retained. Taking formal source functions \(x=u,y=v\) gives \(a_{B'_\pm}=\operatorname{ord}_{B'_\pm}(xy)=0\); choosing \(C(P)=4\) satisfies the positive-sector CAP inequality at equality. The composite cover has Jacobian vanishing and its retained open is not the original affine plane, so this is a formal finite-cover model, not a Keller source or an actual-source counterexample.

## First missing source invariant and next test

The first missing line-table invariant is the source-global common-resolution incidence vector, for every actual \(B\) and every \(b\in D_{*,B}\):
\[
\mathsf I_{B,b}=\left(
\{(j,\gamma,I_b(\widehat B,\widehat C_{j,\gamma}))\},
\{(V,\nu_V,I_b(\widehat B,\widehat V))\},
\{(E,\epsilon_E,I_b(\widehat B,E))\},\hat b\right).
\]
The lifted point \(\hat b\) is essential: without it, distinct branches with equal target values are identified. The row-sum formula above is the exact control and the reviewed identities do not select the vector. For both full \(T_{iB}\), add a separate source-incidence vector for every zero of each \(h_i\), on and off \(P=x_*\), listing every retained, missing, marked, and exceptional component with its coefficient and local contact. The resultant, ideal equality, fibre Riemann--Hurwitz, retained-contribution, exceptional-contribution, and degree-cancellation controls do not supply this allocation.

**Next test:** on one already admitted original polynomial Keller pair, use its actual finite normalizer and resolve simultaneously every actual \(B\to\Gamma_3\), \(P-x_*=0\), \(g_0=0\), and \(g_1=0\). For every actual \(B\), list all line points, same-point fibre labels, vertical coefficients/contacts, and exceptional coefficients/contacts; then compute both full \(T_{iB}\) divisors, including off-line roots. Carry all actual primes and all signs of \(a_B\). One actual row with empty fibre label and positive correction falsifies an automatic fibre adapter. The test must use the original source and its normalizer, not another target-curve or one-variable control.

## Scope and frozen inputs

The exact relation and intersection-excess formula apply to every already actual \(B\); this formal cover neither proves nor disproves a stronger theorem using the Keller source. The independent Luna audit agreed that the relation/formula are valid and that evaluating the actual relation is the first unsupported bridge. No m=9, unrestricted row-8c, or JC2 conclusion follows.

Exact input hashes, assigned base 6394badb430c8f11807453686d1e1b80dbb5bf05, checkout head, and the packet patch digest are in freeze.json. No PLAN, graph, queue, source, existing packet, commit, or push is changed.

