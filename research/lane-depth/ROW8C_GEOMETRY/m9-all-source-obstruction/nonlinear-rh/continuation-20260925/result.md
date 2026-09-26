# Source-ring restrictions do not select an m=9 incidence profile

25 September 2026. **SOURCE-INCIDENCE REFINEMENT; global profile remains open.**
The reviewed same-source local calculation forces one retained prime branch of
residue index three at each of the seven distinct root values. This is an
actual-source restriction beyond the rootwise Jacobian/divisor and RH equations
alone. The embedded source ring also has a precise two-valuation description,
but its restrictions onto the two marked boundary curves are jointly
surjective, so boundary values alone add no further restriction. The seven
forced branches may share primes in an undetermined partition; an unmarked
prime may still have a degree-two no-crossing profile alongside them. No m=9
exclusion follows.

## Claim, scope, and consumer

Assume the literal distinct-image m=9 carrier, with the seven root values and
multiplicities \((2,1,1)\) on \(Z_0\) and \((1,1,1,1)\) on \(Z_1\). Use only the
two actual source charts
\[
t=xy,\quad D=x^3y^2=1+ts,\quad
w_0=s/t=x-t^{-2},\quad w_1=(s-1)/t=x-t^{-2}-t^{-1},
\]
with \(D_0=1+t^2w_0\), \(D_1=1+t+t^2w_1\), and
\(x=D_i/t^2,\ y=t^3/D_i\). The result concerns this chart pair and its
embedded source ring only; it does not assert that the charts exhaust the
normalizer. Its consumer is the proposed source-ring step in the m=9
all-source obstruction.

## Actual-source incidence theorem

Under the reviewed literal source hypotheses, let \(g_i=0\) define
\(\Gamma_i\), and let \(f_3=0\) define \(\Gamma_3\). At a root
\(\alpha\in Z_i\), write \(m=m_i(\alpha)\in\{1,2\}\). The actual chart
has \(M_i=(t=0)\), source form a unit times \(t^2dt\wedge dw\), and
\(g_i\circ\pi=t^3h\) with \(h\) a unit at the marked point. Since the
selected target branches are smooth, restriction of \(f_3\circ\pi\) to
\(M_i\) has order \(m\). Every local branch of \(f_3\circ\pi=0\) there is
therefore retained and has generic coefficient one. For a branch let
\(I=\operatorname{ord}(t)\) and let \(e\) be its residue-map index. Pulling
back the two target intersection orders gives
\[
me=3I,\qquad \sum_{\text{local branches}} I=m.
\]
For \(m=1\), these force one branch with \((I,e)=(1,3)\). For \(m=2\),
all positive \(I\)'s are even and sum to two, again forcing one branch, now
\((I,e)=(2,3)\). Thus each of seven root values has a forced actual retained
prime \(B_{i,\alpha}\) with
\[
\epsilon_{B_{i,\alpha}}=1,\quad \delta_{B_{i,\alpha}}\ge3,\quad
e_{b_{i,\alpha}}=3,\quad I(B_{i,\alpha},M_i)=m_i(\alpha).
\]
At the double root this is one cusp branch, not two branches. Its local full
contact is \(3m\), carried by coefficient three on the missing \(M_i\); after
resolving the cusp all exceptional total-transform terms must remain in the
exceptional ledger. This theorem fixes the seven local incidence types, not
which marks share an actual prime.

## Exact source-ring calculation

Put \(A=A_0\cap A_1\), where \(A_i=\mathbb C[t,w_i,D_i^{-1}]\), and
\(S=\mathbb C[x,y]\subset\mathbb C(x,y)\). For \(F\in S\), let
\[
\nu_i(F)=\operatorname{ord}_{t=0}F(D_i/t^2,t^3/D_i)
\quad\text{in }\mathbb C(w_i)((t)).
\]
Since \(D_i\equiv1\pmod t\), a chart pullback of a source polynomial is
regular exactly when its \(t\)-order is nonnegative. Hence
\[
\boxed{A\cap S=\{F\in\mathbb C[x,y]:\nu_0(F)\ge0,\ \nu_1(F)\ge0\}.} \tag{1}
\]
This is an exact membership test, including cancellations between source
monomials; it does not replace the source ring by the full common chart ring.

The boundary restriction map from this intersection is nevertheless onto.
The following are original source polynomials, with \(t=xy,D=x^3y^2\):
\[
e_1=\frac{D(D-1)}t=x^5y^3-x^2y,
\]
\[
a=\frac{D(D-1)}{t^2}-\frac{D^2(D-1)^2}{t^3},\qquad
b=-\frac{D^2(D-1)^2}{t^3}+\frac{D^2(D-1)^3}{t^4}.
\]
Each displayed Laurent monomial is polynomial in \(x,y\), since
\(t^mD^k=x^{m+3k}y^{m+2k}\) has nonnegative source exponents in these
expressions. Direct substitution gives the boundary restrictions
\[
e_1=(0,1),\qquad a=(w_0,-1-w_1),\qquad b=(0,w_1)
\]
on \(M_0\sqcup M_1\). Set \(e_0=1-e_1,\ u_0=a+b+e_1,\ u_1=b\); then
\(e_0=(1,0),e_1=(0,1),u_0=(w_0,0),u_1=(0,w_1)\). For arbitrary
\(p_i\in\mathbb C[z]\),
\[
F=p_0(u_0)-p_0(0)e_1+p_1(u_1)-p_1(0)e_0
\]
lies in \(A\cap S\) and restricts to \((p_0(w_0),p_1(w_1))\). Therefore
\[
\boxed{A\cap S\longrightarrow\mathbb C[w_0]\times\mathbb C[w_1]
\text{ is surjective}.} \tag{2}
\]
Applying (2) separately to both output coordinates realizes the two complete
reviewed boundary maps, including all seven root values and their contact
multiplicities, by some \(P,Q\in\mathbb C[x,y]\). It does not make these
polynomials a Keller pair.

Consequently the degree-two map in the parent result, with unramified fibers
over all seven roots, cannot itself serve as the exhaustive marked-prime
inventory of an actual source. It is still possible, at the present level, for
an unmarked actual prime to have that profile while other retained primes carry
the seven forced branches. The actual-source theorem rules out omitting those
other primes; it does not rule out the degree-two profile as one row in the
complete inventory.

## Complete-plane suffix, with all terms retained

For an actual retained prime \(B_A\) carrying a partition block \(A\) of the
seven forced roots, write \(r_A=|A|\),
\(s_{i,A}=\sum_{\alpha\in A\cap Z_i}m_i(\alpha)\), and
\(s_A=s_{0,A}+s_{1,A}\). The reviewed complete-plane/contact ledger remains
\[
d_{B_A}=2s_A+R_{B_A},\quad R_{B_A}\ge0,\qquad
T_{i,B}=T^{\rm ret}_{i,B}+T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B},
\]
\[
4\delta_B=3I_{i,B}+T_{i,B},\qquad
T_{i,B_A}=4\delta_A-3s_{i,A}\ge0.
\]
Here (I_{i,B_A}=s_{i,A}) for a marked retained prime, and (I_{i,B}=0)
for an unmarked or missing prime; every (T_{i,B}) still has its three
retained, missing, and exceptional subsums.
More precisely,
\[
R_{B_A}=\bar C_{B_A}\!\cdot L'+2u_{B_A,0}+2u_{B_A,1}
 +\sum_{E\ne M_0,M_1}\lambda_E(\bar C_{B_A}\!\cdot E)\ge0,
\qquad \sum_{A\in\Pi}d_{B_A}=16+\sum_{A\in\Pi}R_{B_A}\ge16.
\]
Here \(u_{B_A,i}\) keeps every other \(M_i\) intersection, and the sum keeps
every other total-transform component with its actual coefficient. Each \(T\)
retains all retained, missing, and exceptional divisor contacts with full
coefficients. For every actual prime, the complete residue map has
\[
\sum_{b\mapsto\alpha}e_b=\delta_B,\quad
S_{i,B,b}=e_bm_i(\alpha),\quad
\operatorname{div}(\varphi_i\circ\bar q_B)
=\sum_{\alpha\in Z_i}m_i(\alpha)\bar q_B^*[\alpha]-4\bar q_B^*[\infty],
\]
and its RH sum includes every finite fiber and target infinity. In particular,
for \(B_A\),
\[
2r_A+R^{\rm rest}_{B_A}=2g_{B_A}-2+2\delta_A,
\quad R^{\rm rest}_{B_A}\ge0,
\]
where \(R^{\rm rest}\) includes all unlisted finite points and infinity.
The plane-degree and target-degree currencies remain separate:
\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B=d_Pd_Q-\iota_\infty,
\quad \iota_\infty\ge1,\qquad
\sum_B\epsilon_B I_{i,B}=4,\quad
\sum_B\epsilon_B T_{i,B}=4\mu-12,\quad
\sum_B\epsilon_B(3I_{i,B}+T_{i,B})=4\mu.
\]
For \(k=|\Pi|\), the marked primes give
\(\mu\ge\sum_A\delta_A\ge3k\) and \(d_Pd_Q\ge3k+1\); also
\(\deg f_3(P,Q)=\sum_{A\in\Pi}d_{B_A}\ge16\). The source
exponent \(a_B^{\rm src}=v_B(xy)\), \(\epsilon_B\), \(\delta_B\), and
pointwise \(e_b\) remain distinct for every prime. No prime is removed from
the sum; no signed valuation or retained/missing/exceptional term is
reassigned. The reviewed identities do not identify \(d_B\) with \(\delta_B\), \(R_B\) with
target-infinity ramification, or any (T)-category with zero. They yield
necessary source-plane degree and contact bounds but no new partition
restriction.

## First missing implication and decisive next test

The local actual-source theorem supplies one restriction beyond the displayed
equations: every root value has a retained index-three branch. The attempted
stronger bridge fails at the implication from the two boundary maps and their
source-ring membership to the *global grouping and complete inventory* of
actual primes. Equation (2) refutes a boundary-value-only exclusion. The
complete-plane ledger does not determine that grouping: its remaining
quantities depend on the same source pair's exact equation
\(dP\wedge dQ=dx\wedge dy\), global normalizer, and full component divisors,
none of which is imposed by the surjectivity construction. The degree-two
profile remains an equation-level control, not an actual source or exhaustive
inventory.

**Decisive next test:** compute, in the embedded ring
\(\mathbb C[D/t^2,t^3/D]\), the simultaneous principal divisors of one
unchanged polynomial pair satisfying the exact full Jacobian identity, then
push every source-line-at-infinity and exceptional coefficient through the
finite normalizer. The test must recover each actual \(B\)'s type,
\((\epsilon_B,\delta_B,a_B^{\rm src})\), all root contacts, and the separate
\(T^{\rm ret},T^{\rm miss},T^{\rm exc}\) terms. A contradiction for every
admissible retained-prime partition would close this implication; one surviving
complete table would falsify it. This checkpoint proves no such contradiction,
no source realization, no m=9 exclusion, and no JC2 conclusion.
