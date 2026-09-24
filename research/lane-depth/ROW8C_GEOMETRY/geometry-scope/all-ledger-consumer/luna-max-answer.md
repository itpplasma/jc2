## Verdict / scope

**VERDICT: FAIL WITH SCOPE.** The current terminal argument does not exclude every actual \(m=9\) profile. It excludes only boundary/missing-prime realizations of certain marked rows and rejects particular equation-level controls under those extra premises. The actual marked rows are instead forced onto retained primes.

The freeze inputs confirm the key quantifier: the source-boundary/dual-tree theorem assumes \(B\subset Y\setminus X\). It does not apply to a retained \(B\) whose generic point lies in \(X\).

## Exact \(m=9\) ledger

\[
\varphi _0=\frac7{16}z^2(8z^2+1),\qquad
\varphi _1=\frac{56z^4+7z^2+1}{16}.
\]

Thus

\[
Z_0=\{0^{(2)},a_+,a_-\},\quad a_\pm=\pm\frac{i}{2\sqrt2},
\]
and
\[
Z_1=\left\{\tau\sqrt{\frac{-7+5\sigma i\sqrt7}{112}}:
\sigma,\tau=\pm1\right\}.
\]

The sets are disjoint, \(d_0=d_1=4\), \(n_0=3,n_1=4\), and
\[
(m,k)=(1,0)\ \text{at simple roots},\qquad (m,k)=(2,1)\ \text{at }0\in Z_0.
\]
The node of \(\Gamma _3\) is at \(z=\pm i\), where \(\varphi _0,\varphi _1\neq0\); hence the conductor contributes no correction at any finite root or at infinity.

For every actual prime \(B\mid\Gamma _3\), the complete resolved divisor identity is

\[
S_{i,B,b}:=\sum_D c_{i,D}I_b(C_B,D)
       =e_b(q_B)m_i(\alpha),
\]

where \(D\) ranges over every retained, missing, and exceptional component with its full coefficient. Therefore

\[
\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}
   =\delta_Bd_i=4\delta_B.
\]

The compactified divisor also retains the pole term

\[
\operatorname{div}(\varphi_i\circ\bar q_B)
 =\sum_{\alpha\in Z_i}m_i(\alpha)q_B^*[\alpha]
  -4q_B^*[\infty].
\]

The source-Jacobian identity is

\[
e_b(m_i-k_i)=\rho_b+1-\beta_b,
\]

with \(\rho_b\) containing every other boundary component, including exceptional ones, and \(\beta_b\) the full residual \(f_\alpha\)-intersection. For \(R_{i,B}=\delta_Bn_i-\nu_{i,B}\),

\[
\delta_B(d_i-K_i)=\rho_{i,B}+\nu_{i,B}-\beta_{i,B},
\]
\[
R_{i,B}+R^{\mathrm{out,fin}}_{i,B}+R^\infty_B
   =2g_B-2+2\delta_B.
\]

Only for \(B\subset Y\setminus X\) is \(g_B=0\) supplied by the source-boundary theorem. For retained \(B\), \(g_B\) is unknown.

## Strongest actual-source result

At each marked simple root \(p_i\in M_i\cap\pi^{-1}(\Gamma _3)\), the open normalizer chart gives

\[
(\epsilon_{B_i},I(B_i,M_i),e_{b_i},T,\rho,\beta)
   =(1,1,3,0,2,0),\qquad \delta_{B_i}\ge3.
\]

Here:

- \(\epsilon_{B_i}=1\) is the generic coefficient of the reduced \(\Gamma _3\)-pullback;
- \(M_i\) has coefficient \(3\) in \(g_i\circ\pi\) and \(\operatorname{ord}_{M_i}\Omega=2\);
- \(S=3=3I(B_i,M_i)+T\);
- \(v=f_3\circ\pi\), \(\psi=g_i\circ\pi=t^3h\), and the full-J equation forces \(h\) to be a unit, giving \(e=3\) and \(T=0\).

Effectivity of \(f_3\circ\pi\) restricted to \(M_i\) gives a unique coefficient-one component through \(p_i\). Since the chart has \(U_i\setminus X=M_i\), this \(B_i\) is **retained**, not missing.

For retained \(B\), all affine ramification of \(q_B\) is supported over

\[
\Sigma_B=\widetilde B^{-1}(B\setminus X);
\]

after deleting \(q_B(\Sigma_B)\), the residue map is finite étale, including branchwise at singular points of \(\Gamma _3\). The full RH identity still includes every finite boundary/singular contribution and every point over target infinity.

The data do **not** decide \(B_0=B_1\):

- If \(B_0=B_1\), one retained prime has two distinct index-three points; the unused RH amount is \(2g_B+2\delta_B-6\ge0\).
- If \(B_0\ne B_1\), each has one index-three point; each has unused amount \(2g_{B_i}+2\delta_{B_i}-4\ge2\).

The generic DVR identity remains

\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B.
\]

Thus the marked retained terms give only \(\mu\ge3\) in the same-prime case and \(\mu\ge6\) in the distinct-prime case; all other primes remain in the sum.

## Boundary/missing-prime claims

For \(B\subset Y\setminus X\), the completion gives a rational boundary component and a tree. The component \(E\) cannot be a finite-normalizer prime because its generic \((P,Q)\)-orders are \((-2,-3)\). The dual-tree argument therefore excludes a single **missing/boundary** \(B\) carrying both \(M_0\) and \(M_1\).

The stronger source-admission calculation gives, for a missing \(B\) meeting \(M_i\),

\[
r_{C_B}\ge3,\qquad \epsilon_B=r_{C_B}+1\ge4,
\]
while restriction of \(f_3\circ\pi\) to \(M_i\) gives \(1\ge\epsilon_BI(B,M_i)\), impossible. Hence the marked rows cannot be missing-prime rows at all.

The advertised \(\mu\ge24\) estimate is conditional on **two distinct missing/boundary degree-three primes**:

\[
\mu\ge3\cdot4+3\cdot4=24.
\]

It must not be applied to the retained \(B_i\), for which \(\epsilon_{B_i}=1\). The step \(r_{C_B}\ge3\) is precisely where the boundary hypothesis is used.

## Closest hostile controls

The equation-level same-prime control

\[
q(u)=a+(b-a)\frac{u^3}{u^3+1}
\]

has degree \(3\), index \(3\) over selected \(a\in Z_0\) and \(b\in Z_1\), three unramified points over target infinity, and no other finite ramification. Its complete fibers give \(\nu_0=7,\nu_1=10\), root ramification \(R_0=R_1=2\), and contacts \(12=3d_i\). It satisfies every displayed curve ledger identity.

The split controls

\[
q_0(u)=a+u^3,\qquad q_1(v)=b+v^3
\]

give respectively

\[
(\nu_0,R_0;\nu_1,R_1)=(7,2;12,0),\qquad
(9,0;10,2),
\]

with \(R^\infty=2\) for each map and the other selected finite branch appearing in \(R^{\mathrm{out,fin}}\). At every unmarked simple preimage \(T=1\); at every double-root preimage \(T=2\); marked rows have \(S=3=3I(M_i)+0\). These are complete equation-level assignments, not actual component decompositions.

## First bad bridge

The first unsupported bridge is:

> replacing “\(B\subset Y\setminus X\)” by “any actual prime \(B\mid\Gamma _3\),” then treating its strict transform as a boundary vertex and applying the tree no-pairing or \(r_C\ge3\)/\(\epsilon\ge4\) argument.

The retained adapter proves the opposite local status at the marked points. A retained interior curve can meet both \(M_0\) and \(M_1\); the boundary tree does not decide \(B_0=B_1\).

## Consumer, sharpness, and next test

Consumer: `ROW8C_GEOMETRY/geometry-scope/all-ledger-consumer` / `ROW8C_GEOM_CONSUMPTION`.

Sharpness before: L3 equation-level single-\(B\) paired profile.
Sharpness after: still L3 globally. The source data sharpen the local statement to forced retained rows and eliminate missing-prime marked rows, but do not exclude same-retained or split-retained profiles.

Weakest missing premise: a source-valid global theorem for the retained \(B_i\) determining \(B_0=B_1\) versus \(B_0\ne B_1\), their complete residue maps, genus/degree, all root/nonroot/infinity ramification, and every \((\rho,T,\beta,k)\) incidence. An equivalent source-capacity bound could replace this classification.

Next falsifying computation: in the fixed normalizer \(Y\), enumerate the primes over the generic point of \(\Gamma _3\), classify retained/missing status, compute \(B_0=B_1\), \((\epsilon_B,\delta_B,g_B)\), complete fibers over \(Z_0\cup Z_1\), all residual/exceptional contacts, and finite/infinity ramification. No promotion or JC2 conclusion follows.
