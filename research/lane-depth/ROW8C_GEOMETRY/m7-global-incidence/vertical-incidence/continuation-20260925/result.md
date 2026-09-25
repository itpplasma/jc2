# Same-source vertical incidence and the two cubic ledgers

**Disposition: exact indexed incidence and ledger formula; actual entries and the
remaining residual are source-dependent.** On the reviewed m=7 carrier, one
common resolution gives an exact vector at every (B)-point over (P=x_*),
and an exact formula for its contribution to both cubic ledgers. The frozen
inputs do not specify an original Keller pair or its normalizer charts, so no
numerical source vector can be evaluated. The line vector also leaves both a
saturated point residual and every off-line residual unresolved. The abstract
DVR control below shows the first freedom with fixed vertical incidence; the
reviewed degree-(4k) family shows the second at equation level only.

## Same-source data and the incidence vector

Fix one already admitted original m=7 Keller pair, its full finite normalizer
\(\pi:Y\to\mathbb A^2_{P,Q}\), retained source \(X=\mathbb A^2_{x,y}\),
actual third component \(\Gamma_3\), and every actual missing prime
\(B\to\Gamma_3\) carrying the reviewed cubic ledger \(T_{iB}\). Take one common smooth resolution \(\rho:\mathcal X\to Y\)
for \(P-x_*\), both cubics, the \(B\)'s, the completed fibre components,
and all boundary divisors. Keep the projective completion \(\bar B\) of
each \(\widetilde B\). Write
\[
 \Delta=P-x_*,\quad \Delta_B=\Delta|_{\widetilde B},\quad
 h_i=g_i(P_B,Q_B),\quad R(Z)=g_0(x_*,Z)=g_1(x_*,Z),\quad
 g_1-g_0=c(P-x_*),\ c\ne0.
\]
For each \(B\), retain its curve degree/residue degree
\(\delta_B=[\mathbb C(B):\mathbb C(\Gamma_3)]\), normal ramification
index \(\rho_B\), and signed source coefficient \(a_B=v_B(xy)\).
These are separate entries; in particular, none is a vertical map degree,
a branch order, or an intersection contact.

For a zero \(b\) of \(\Delta_B\), let \(\hat b\) be the point of
\(\widehat B\) on the chosen resolution. The full incidence row is
\[
\mathsf I_{B,b}=\left(
\begin{array}{l}
 b,\hat b,\ p_b\in\widetilde\Gamma_3,\ m_{p_b},\ Q_B(b)=\omega_b,\ \mu_{\omega_b},\quad
 e_{B,b}, f_{B,b};\\
 \{(j,\gamma,\ c_{b,j\gamma})\}_{(j,\gamma)\in\mathcal C_B(b)};\\
 \{(V,\nu_V,\ v_{b,V},\ d_V,\ e_{V,\xi},f_{V,\xi})\}_{V,\xi};\\
 \{(E,\epsilon_E,\ x_{b,E})\}_{E};\\
 \{(M_i,3,m_{i,b}),\ (D,m_{i,D},I_b(\widehat B,D))_{D\ne M_i}\}_{i=0,1}
 \end{array}\right),
\tag{1}
\]
where \(c_{b,j\gamma}=I_b(\widehat B,\widehat C_{j,\gamma})\),
\(v_{b,V}=I_b(\widehat B,\widehat V)\), and
\(x_{b,E}=I_b(\widehat B,E)\); for each \(V\), \(\xi\) runs over the
normalization branches whose point maps to \(\hat b\). The final line lists every component of each complete cubic transform,
including exceptional components created while resolving contact with
\(M_i\). Here \(m_{i,D}\) is the coefficient
of \(D\) in the complete transform of \(g_i\circ\pi\), and \(m_{i,b}=
I_b(\widehat B,\widehat M_i)\); the named \(M_i\) coefficient is three. All entries are measured at the same
\(\hat b\); repeated target values do not merge branch labels. Set
\(\mu_{\omega_b}=0\) when \(R(\omega_b)\ne0\), and otherwise retain its
root multiplicity one or two.

The symbols in (1) have distinct meanings. Here \(\nu_V=\operatorname{ord}_V
(\Delta\circ\rho)\), \(\epsilon_E=\operatorname{ord}_E(\Delta\circ\rho)\),
\(d_V=\deg(\widetilde V\to L_*\simeq\mathbb A^1_Q)\), and
\(e_{V,\xi}=\operatorname{ord}_\xi(Q|_{\widetilde V}-\omega_b)\).
Also \(e_{B,b}\) and \(f_{B,b}\) are the ramification and residue degrees
for \(\widetilde B\to\widetilde\Gamma_3\) at the point below \(b\);
\(e_{V,\xi}\) and \(f_{V,\xi}\) are the corresponding local data for
\(\widetilde V\to L_*\). Over \(\mathbb C\), these closed-point residue
degrees are one, but they are retained in the formulas. The degrees
\(\delta_B,d_V\), coefficients \(\nu_V,\epsilon_E\), branch orders,
and contacts are not identified.

## Exact line and cubic contributions

Put \(s_b=\operatorname{ord}_b\Delta_B\),
\(r_b=\operatorname{ord}_bR(Q_B)\), and
\(\alpha_{i,b}=\operatorname{ord}_b h_i\). Restricting the total transform of
\(\Delta\) to this same resolved \(B\) gives, with every component retained.
Set \(c_b=\sum_{(j,\gamma)\in\mathcal C_B(b)}c_{b,j\gamma}\),
\(v_b=\sum_V\nu_Vv_{b,V}\), and \(\kappa^E_b=\sum_E\epsilon_Ex_{b,E}\).
Then
\[
 s_b=\sum_{(j,\gamma)\in\mathcal C_B(b)}c_{b,j\gamma}
      +\sum_V\nu_Vv_{b,V}+\sum_E\epsilon_Ex_{b,E}
      =:c_b+v_b+\kappa^E_b.
\tag{2}
\]
Thus \((c_b,v_b,\kappa^E_b)\) is the evaluated line-incidence contribution when
the entries in (1) are supplied. In particular, at a vertical-only point
\(c_b=0\), the full vertical/exceptional correction is
\(s_b=v_b+\kappa^E_b\); no one coefficient or contact is substituted for that sum.

The complete cubic rows at the same point are, separately for \(i=0,1\),
\[
 \alpha_{i,b}=3m_{i,b}+\tau_{i,b},\qquad
 \tau_{i,b}=\sum_{D\ne M_i}m_{i,D}I_b(\widehat B,D)\ge0.
\tag{3}
\]
The scheme identity and the two-output equation give
\[
 \min(\alpha_{i,b},s_b)=\min(r_b,s_b),\qquad
 h_1-h_0=c\Delta_B.
\tag{4}
\]
Consequently the exact contribution to **both** line parts of the ledgers is
\[
\begin{array}{ll}
 r_b<s_b:& \alpha_{0,b}=\alpha_{1,b}=r_b,\quad
   \tau_{i,b}=r_b-3m_{i,b}\quad(i=0,1);\\[2pt]
 r_b\ge s_b:& \alpha_{0,b},\alpha_{1,b}\ge s_b,\quad
   \min(3m_{0,b}+\tau_{0,b},3m_{1,b}+\tau_{1,b})=s_b.
\end{array}
\tag{5}
\]
In the saturated case (5) supplies lower bounds
\(\tau_{i,b}\ge\max(0,s_b-3m_{i,b})\) and says one output has total
order exactly \(s_b\); it supplies no upper bound for the other output. The
fibre-side cubic order is separately
\(\operatorname{ord}_\gamma(R(\bar Q_j))=\mu_{\omega_b}e_{j,\gamma}\).
Neither this order, \(e_{B,b}\), \(e_{V,\xi}\), \(s_b\), nor
\(I_b(\widehat B,\widehat V)\) is identified with another.

For a nonexceptional vertical prime, the same-source restriction gives the
additional exact divisor
\[
 \operatorname{div}_0((g_i\circ\pi)|_{\widetilde V})
 =\sum_\omega\mu_\omega
   \sum_{\xi\in q_V^{-1}(\omega)}e_{V,\xi}[\xi],\qquad
 \sum_{\omega,\xi}\mu_\omega e_{V,\xi}f_{V,\xi}=2d_V,
 \quad i=0,1.
\tag{6}
\]
The projective completion of \(q_V\) has pole divisor of degree \(d_V\),
so \(R(q_V)\) has pole degree \(2d_V\). Formula (6) is the full cubic
restriction on \(V\), common to both outputs. At a shared \(B,V\) point,
it supplies the root-value test and the order on the normalized \(V\)-branch;
it does not determine the order along \(B\) or its split in (3). Exceptional
\(E\)'s have only their explicit terms in (2)--(3); no finite-map degree
claim is made for them.

Summing over all finite points of \(\widetilde B\), and retaining its
infinity poles, gives the full pair of ledgers
\[
 \begin{aligned}
 \operatorname{div}_{\bar B}(\Delta_B)
   &=\sum_{b:s_b>0}s_b[b]-\sum_{\zeta\in B_\infty}
          \lambda_{\Delta,B,\zeta}[\zeta],&
   &\sum_b s_b=\sum_\zeta\lambda_{\Delta,B,\zeta}=2n\delta_B,\\
 \operatorname{div}_{\bar B}(h_i)
   &=\sum_{b:\alpha_{i,b}>0}\alpha_{i,b}[b]-\sum_{\zeta\in B_\infty}
          \lambda_{i,B,\zeta}[\zeta],&
   &\sum_b\alpha_{i,b}=\sum_\zeta\lambda_{i,B,\zeta}=\delta_Bd_i,\\
 T_{iB}&=T^{\rm line}_{iB}+T^{\rm off}_{iB},&
 T^{\rm line}_{iB}&=\sum_{b:s_b>0}\tau_{i,b},\quad
 T^{\rm off}_{iB}=\sum_{b:s_b=0}\tau_{i,b},\\
 \delta_Bd_i&=3I_{iB}+T_{iB},&
 I_{iB}&=\sum_bm_{i,b},\quad
 T_{iB}=\sum_b\tau_{i,b}.
 \end{aligned}
\tag{7}
\]
Every \(\lambda\) is the actual pole order at the named infinity point;
none is assumed zero or moved into a finite contact. For each line point \(p_b\) below \(b\), put
\(m_{p_b}=\operatorname{ord}_{p_b}(P|_{\widetilde\Gamma_3}-x_*)\); then
\(s_b=e_{B,b}m_{p_b}\). For each
target point \(p\in\widetilde\Gamma_3\), the separate fibre-degree identity is
\(\sum_{b\mapsto p}e_{B,b}f_{B,b}=\delta_B\). For each \(\omega\), the
vertical identity is \(\sum_{\xi\mapsto\omega}e_{V,\xi}f_{V,\xi}=d_V\).
These identities do not equate either degree with a local order or contact.

All actual primes and signs remain in the source-wide bookkeeping:
\[
 \mu=\sum_{Z\mid\Gamma_3}\rho_Z\delta_Z,\qquad
 C(P)\ge4+2n\sum_{B\to\Gamma_3,\ a_B>0}a_B\delta_B.
\tag{8}
\]
The \(a_B\)'s remain signed; every \(a_B\le0\) prime is still in the
per-prime incidence and cubic ledgers, although it contributes no term to the
stated positive-sector CAP sum. No absolute value or positive-only shortcut
is used in (1)--(7).

## Exact obstruction and missing source input

The local identities do not turn (2) into an upper bound for (3). The
previously frozen hostile control has \(B=(u=0)\), \(V=(t=0)\),
\(\Delta=t\), so the same vertical row is fixed at
\((\nu_V,I_b(B,V),s_b)=(1,1,1)\), with no fibre or exceptional term. It
fixes \(r_b=2\) and satisfies the full local difference and common-ideal
identities. Yet, for arbitrary \(m\ge1,\tau\ge0\), its exact marked and
residual contacts are
\[
 (m_{0,b},\tau_{0,b})=(m,\tau),\qquad
 (m_{1,b},\tau_{1,b})=(0,1),\qquad \alpha_{0,b}=3m+\tau.
\tag{9}
\]
Thus the same displayed vertical incidence and root orders are compatible in
the abstract local divisor model with arbitrarily large line residual (or
marked contact). It is not a Keller source, global cubic construction, or
counterexample to a source theorem. It shows exactly why (2), (4), and the
vertical restriction (6), without actual local cubic component equations,
do not bound the saturated row of (3).

Independently, at any point with \(s_b=0\), the ideal identity in (4) is
vacuous because \(\Delta_B\) is a unit. The difference equation only
prevents simultaneous zeros of \(h_0,h_1\) there. The reviewed degree-\(4k\)
equation-level family has all roots of each \(h_i\) off the line and
\(4k\) such zeros, with pole order \(4k\) at infinity. This is not an
actual Keller source; it demonstrates that the line vector does not count
the off-line summands in (7).

**Source-valid retained slice.** For a retained prime \(Z\) and a point in
the original source over a smooth point \(p\in\Gamma_3\cap L_*\), the
Keller map is an étale local isomorphism. There is exactly one original
affine-fibre germ, the nonexceptional missing-vertical sum is zero, and
\[
 I_p(\Gamma_3,L_*)=s_z
 =\sum_{(j,\gamma)}I_z(\widehat Z,\widehat C_{j,\gamma})
  +\sum_E\epsilon_E I_z(\widehat Z,E).
\]
The resolution may place some contact on exceptionals. This evaluates the
retained-source rows only; it does not evaluate the missing-prime \(B\) rows
whose residual is under study.

**Missing source input for numerical incidence:** one explicit original
Keller pair \(F=(P(x,y),Q(x,y))\) with \(J(F)=1\), its integral closure
\(Y\) finite over \(\mathbb A^2_{P,Q}\), the retained-open embedding
\(X\hookrightarrow Y\), and one common resolution \(\rho:\mathcal X\to Y\)
with local charts at every \(B\)-point of \(P=x_*\). Those charts must
evaluate the branch labels, every \(\nu_V,\epsilon_E\), every contact in
(1), both cubic component divisors and their contacts, and the local
residue/ramification data. The frozen carrier states the source hypotheses
but gives no such pair or charts.

**Additional source input for a bound on the remaining \(T_{iB}\):** a
componentwise census or inequality on each actual \(\bar B\) for all zeros
of both \(h_i\), including the marked terms, every retained/missing/
exceptional component on and off \(P=x_*\), all actual \(B\)'s and signed
\(a_B\), and the pole orders at every point of \(B_\infty\). A line
incidence vector alone cannot supply the off-line part of (7). This
continuation therefore proves no source-uniform bound, excludes no m=7
carrier, and promotes no parent claim.
