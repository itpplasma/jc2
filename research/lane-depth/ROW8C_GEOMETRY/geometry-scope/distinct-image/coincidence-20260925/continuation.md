# Coincident-image continuation for the split chart

25 September 2026. **NARROWED; source-level ledger and simple-crossing adapter.**
This continues the frozen scope audit in ../result.md. It uses one unchanged
hypothetical Keller pair and its full finite normalizer. It neither constructs
such a pair nor excludes the whole \(d=0\) branch.

## Claim and retained source data

Fix the same
\[
F=(P,Q):X=\mathbb A^2_{x,y}\longrightarrow\mathbb A^2_{P,Q},
\qquad J(P,Q)=1,
\]
target frame, and finite normalizer \(\pi:Y\to\mathbb A^2_{P,Q}\) as in the
frozen multichart packet. In the coincident branch \(d=\beta_1-\beta_0=0\),
its exact common-frame identities give
\[
g_0=g_1=:g,\qquad \Gamma=(g=0),
\]
while \(M_0\ne M_1\) remain two actual missing primes. For each \(i\),
\[
(e_{M_i},f_{M_i})=(3,1),\qquad
(v_{M_i}(x),v_{M_i}(y))=(-2,3),\qquad a_{M_i}=v_{M_i}(xy)=1.
\]
The full-J order calculation applies separately at both primes and gives
\(\epsilon_{M_i}=\operatorname{ord}_{M_i}(g\circ\pi)=3\). Equality of the
reduced images does not identify these valuations.

## Exact coincident-fibre degree and signed ledgers

Let \(\mathcal B_\Gamma\) be **all** actual height-one primes of \(Y\) over
the generic point of \(\Gamma\). For every \(C\in\mathcal B_\Gamma\), retain
its status (retained or missing) and
\[
\epsilon_C=\operatorname{ord}_C(g\circ\pi),\quad
\delta_C=[\kappa(C):\kappa(\Gamma)],\quad a_C=\operatorname{ord}_C(xy).
\]
The finite-normalizer DVR identity and the valuation-of-a-norm identity are
\[
\boxed{\mu=\sum_{C\in\mathcal B_\Gamma}\epsilon_C\delta_C
      =6+\sum_{C\in\mathcal B_\Gamma\setminus\{M_0,M_1\}}
             \epsilon_C\delta_C,}
\tag{1}
\]
\[
\boxed{\operatorname{ord}_\Gamma N_{L/K}(xy)
      =2+\sum_{C\in\mathcal B_\Gamma\setminus\{M_0,M_1\}}
             \delta_C a_C.}
\tag{2}
\]
Here \(K=\mathbb C(P,Q)\), \(L=\mathbb C(x,y)\), and
\(\mu=[L:K]\). For the DVR \(A=\mathcal O_{K,\Gamma}\) with maximal
ideal \(\mathfrak m\), its integral closure is semilocal Dedekind and
\(\mathfrak m\mathcal O_L=\prod_C\mathfrak p_C^{\epsilon_C}\), giving
\(\mu=\sum_C\epsilon_C\delta_C\). For \(z=xy\), ideal factorization
gives \((z)\mathcal O_L=\prod_C\mathfrak p_C^{a_C}\), so taking ideal
norms yields \(\operatorname{ord}_\Gamma N_{L/K}(z)=\sum_C\delta_Ca_C\).
The residue degree \(\delta_C\), not the ramification index \(\epsilon_C\),
weights this signed sum. Thus the two known terms are
\(+1+1=+2\); the remaining \(a_C\) can have either sign, so they give no
lower bound for the left side. No unlisted prime over \(\Gamma\) is set to
zero. For an independent check, in \(L=\mathbb C(s)(u)\), \(u^2=s\), the
prime over \(s=0\) has \((\epsilon,\delta,a)=(2,1,1)\) for \(z=u\), but
\(N(z)=-s\) has valuation one. This confirms that inserting \(\epsilon\)
in (2) would be false.

For any other actual image component \(\Gamma_3\ne\Gamma\), choose a reduced
equation \(f_3=0\), and let \(\mathcal B_3\) be all actual primes over it.
For each \(B\in\mathcal B_3\), retain the status and set
\(\epsilon_B=\operatorname{ord}_B(f_3\circ\pi)\),
\(\delta_B=[\kappa(B):\kappa(\Gamma_3)]\), and
\(a_B=\operatorname{ord}_B(xy)\). Then, on the same extension,
\[
\mu=\sum_{B\in\mathcal B_3}\epsilon_B\delta_B,
\qquad
\operatorname{ord}_{\Gamma_3}N_{L/K}(xy)
   =\sum_{B\in\mathcal B_3}\delta_Ba_B.
\tag{3}
\]
The sets \(\mathcal B_\Gamma\) and
\(\mathcal B_3\) are independent actual prime sets. Coincident target images
do not pair, identify, or supply maps between their members. In both (2) and
(3), every signed norm term is weighted by residue degree only; (1) and the
first identity in (3) are the separate generic-degree sums weighted by
ramification index times residue degree.

## A source-valid adapter at a simple finite crossing

Suppose an actual active component \(\Gamma_3\ne\Gamma\) exists, and let
\(q\in\Gamma\cap\Gamma_3\) be a finite point where both curves are smooth
and transverse. Exclude the finitely many points where either actual
normalization is not immersive. Then each actual restriction
\(M_i\to\Gamma\) has a unique point \(p_i(q)\) over \(q\), and the two
points are distinct.

The last assertion uses the reviewed source chart, not image coincidence:
for each \(i\), the actual chart \(U_i\subset Y\) contains all finite points
of \(M_i\), with \(U_i\setminus X=M_i\). A distinct missing prime cannot
meet \(U_i\), so \(M_0\cap M_1\) has no such finite point.

Let \(f_3=0\) define \(\Gamma_3\). Transversality and the degree-one
restriction \(M_i\to\Gamma\) give
\(\operatorname{ord}_{p_i}(f_3\circ\pi|_{M_i})=1\). In the smooth chart
\(U_i\), the effective divisor of \(f_3\circ\pi\), restricted to \(M_i\),
therefore has exactly one local component \(B_{i,q}\), with
\[
\epsilon_{B_{i,q}}=1,\qquad I_{p_i}(B_{i,q},M_i)=1.
\]
It maps onto \(\Gamma_3\), and its generic point lies in \(X\), so it is
retained. This is an actual-prime construction at this point; no global
identification of \(B_{0,q}\) and \(B_{1,q}\) is made.

The same source chart has
\(\operatorname{ord}_{M_i}(g\circ\pi)=3\) and
\(dx\wedge dy=u(t,w)t^2dt\wedge dw\), with \(u\) a unit. Use local target
coordinates \((f_3,g)\) and source coordinates \((t,v)\) with
\(v=f_3\circ\pi\), so \(B_{i,q}=(v=0)\). Writing
\(g\circ\pi=t^3h(t,v)\), the full Jacobian identity has a unit
coefficient at \(t^2dt\wedge dv\); direct expansion gives
\[
dv\wedge d(t^3h)=-3h(0,v)t^2dt\wedge dv+O(t^3).
\]
Thus \(h(0,0)\ne0\), and the induced residue map
\(q_{B_{i,q}}:\widetilde B_{i,q}\to\widetilde\Gamma_3\) has
\[
e_{b_i}(q_{B_{i,q}})=3,\qquad \delta_{B_{i,q}}\ge3.
\tag{4}
\]
This map and index follow from the actual finite normalizer and the local
full-J calculation, not from \(\Gamma_0=\Gamma_1\).

If \(B_{0,q}\ne B_{1,q}\), their terms in the generic-degree sum
\(\mu=\sum_B\epsilon_B\delta_B\) contribute at least \(3+3=6\).
If \(B_{0,q}=B_{1,q}=B\), its term in that sum is at least six: the two
distinct points \(p_0(q),p_1(q)\) on \(\widetilde B\) lie over the same
smooth target point and each has ramification index three, so \(\delta_B\ge6\).
In both cases the marked retained-prime terms contribute at least six. Since
\(\Gamma_3\) is active, it has a missing prime \(B'\), distinct from the
marked retained primes. That prime contributes at least
\(\epsilon_{B'}\delta_{B'}\ge1\) to the same generic-degree sum.
Therefore
\[
\boxed{\text{an actual active }\Gamma_3\ne\Gamma\text{ with a finite
smooth transverse crossing forces }\mu\ge7.}
\tag{5}
\]
In particular the \(\mu=6\) class is removed whenever such a crossing is
present. Ledgers that put a simple-crossing mark on a missing prime, omit one
of the two source lifts, or assign \(\delta<3\) to a marked retained prime
are also excluded.

## Complete \(\Gamma_3\) contact, infinity, and RH control

Keep every actual \(B\in\mathcal B_3\), not only the primes in (4). Write
\(\nu_3=(p,q):\mathbb A^1\to\Gamma_3\) in Chau's same-frame
normalization, with \(\deg p=2n,\deg q=3n\). Set
\[
d_3=\deg\Gamma_3=3n,\qquad
D_{\rm fin}=\deg\operatorname{div}_0(g\circ\nu_3),\qquad
I_\infty=I_\infty(\overline\Gamma,\overline\Gamma_3).
\]
The full target intersection is
\[
D_{\rm fin}+I_\infty=3d_3=9n.
\tag{6}
\]
For each actual \(B\to\Gamma_3\), let \(q_B\) be its induced finite map
of normalizations, of degree \(\delta_B\). On a common source resolution,
restrict the complete total transform of \(g\circ\pi\) to
\(\widetilde B\). Its finite-zero ledger is
\[
\boxed{\delta_B D_{\rm fin}
 =3I^{\rm fin}_{0B}+3I^{\rm fin}_{1B}
 +\sum_{C\in\mathcal B_\Gamma\setminus\{M_0,M_1\}}
       \epsilon_C I^{\rm fin}_{CB}
 +\sum_{E\in\mathcal E_{\rm fin}}c_E I^{\rm fin}_{EB}.}
\tag{7}
\]
Every \(I^{\rm fin}\) sums local intersection multiplicities at all finite
points. \(\mathcal E_{\rm fin}\) contains every exceptional divisor in
the resolved total transform, with its actual coefficient \(c_E\). The
other \(C\)'s include all retained and missing primes over \(\Gamma\).
All terms are nonnegative. At the simple marked points in (4), the local
full-J unit calculation gives the exact local suffix
\(3=3\cdot1+0\); it makes no statement about unmarked points.

The infinity part is also retained. Pullback by \(q_B\) gives
\[
\delta_B I_\infty
 =\sum_{b\mapsto\infty}e_b(q_B)I_\infty,
\qquad \sum_{b\mapsto\infty}e_b(q_B)=\delta_B,
\tag{8}
\]
and the projective section ledger is
\[
9n\delta_B=(\text{all finite terms in (7)})
             +(\text{all boundary/exceptional terms over infinity}).
\tag{9}
\]
The decomposition of the last term depends on the chosen compactification;
its total is the invariant \(\delta_BI_\infty\). For every prime, keep
the complete Riemann--Hurwitz equation
\[
R_B^{\rm marked}+R_B^{\rm other,fin}+R_B^\infty
   =2g(\widetilde B)-2+2\delta_B.
\tag{10}
\]
Each simple marked index-three point contributes two to
\(R_B^{\rm marked}\); every unmarked finite and infinity term remains.
Equations (3), (7)--(10) impose actual-source restrictions but do not bound
the other \((\epsilon_B,\delta_B,a_B)\), the residual \(T_B\), the genera,
or the infinity terms. In particular no \(B_0=B_1\) choice is inferred.

## Surviving equation-level control and first gap

The coefficient identities themselves allow \(d=0\). For example choose
\[
\lambda=1,\quad \alpha=1,\quad \theta=\zeta=0,\quad
\beta_0=\beta_1=0.
\]
Then \(\Gamma_0=\Gamma_1=\Gamma\) has equation
\[
g(X,Y)=Y^2-X(X+1)^2=0.
\]
The distinct rational target cubic \(\Gamma_3=(g=4/27)\) has
\[
\nu_3(z)=(z^2-4/3,\ z^3-z),\qquad
g(\nu_3(z))=4/27.
\]
It has the required degree pair \((2,3)\) and leading ratio one. The two
affine curves are disjoint; their projective closures meet only at the
common infinity point with multiplicity nine. Thus in (6),
\(D_{\rm fin}=0\) and \(I_\infty=9\). The simple-finite-crossing adapter (4) has no marked point
to act on; in (7) all finite contacts vanish and the full projective
intersection is at infinity. This is an equation-level control only. It is
not an actual source, normalizer, or prime ledger.

**First missing source implication:** the cited results do not prove that a
hypothetical \(d=0\) source has another actual active component meeting
\(\Gamma\) at a finite smooth transverse point, and do not exclude an
active component with all contact at infinity as in the control. They also
give no bound for the residual primes and signed \(a_B\)'s in (1)--(3), or
for the complete terms in (7)--(10). A no-go therefore needs a source
theorem forcing finite simple crossings, a source bound on these complete
ledgers, or a direct contradiction for the surviving affine-disjoint
profile. No current identity forces \(d\ne0\), and no actual \(d=0\) Keller
source has been constructed.

## Frozen evidence and non-claims

The exact base and every input hash are in freeze.json. The source-chart
open-immersion proof and the order-three calculation were checked at their
stated same-source scope; the new adapter is a deduction from those inputs
under the explicit finite smooth transverse-point condition.

This continuation does not edit the graph, queue, plan, or other authority.
It does not promote the distinct-image sector, transfer a \(B\)-mark by
target coincidence, collapse any actual prime, drop a signed \(a_B\), or
claim the full literal-sector proof.
