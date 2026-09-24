# All-root source-Jacobian and boundary-RH ledger for (m=9)

24 September 2026. **NARROWED; author derivation, fresh audit requested.**
The summed identities retain every local polar, boundary, and total-transform
term. The reviewed degree-three curve control satisfies them, so these sums
give no (m=9) contradiction without an actual component-incidence theorem.

## Claim and source hypotheses

Assume the scoped actual-source hypotheses of the reviewed pointwise result
and source-boundary-RH result: a polynomial Keller map
\(F=(P,Q):\mathbb A^2\to\mathbb A^2\), its actual finite normalizer, the
same-source smooth completion \(S\) with full reduced SNC boundary, and the
actual boundary prime \(B\) dominating \(\Gamma_3\). The unchanged full
Jacobian form is \(\Omega=F^*(dP\wedge dQ)=dx\wedge dy\). The normalized
boundary map extends to
\[
 \bar q_B:\mathbb P^1=\widetilde B\longrightarrow
 \mathbb P^1=\widetilde\Gamma_3,
 \qquad \delta=\deg\bar q_B\ge1.
\]
Here the two projective-line identifications and extension are exactly the
reviewed source-boundary-RH scope; this result makes no abstract replacement
for the actual \(B\) or \(q_B\).

Put \(\varphi_i=g_i\circ\nu_3\), \(g_0=H\), \(g_1=H+\kappa\), with
\(\kappa\ne0\), \(Z_i=\{\alpha\in\mathbb A^1:\varphi_i(\alpha)=0\}\),
\(d_i=\deg\varphi_i>0\), and
\(m_i(\alpha)=\operatorname{ord}_\alpha\varphi_i\). The root sets are
disjoint. Write \(e_b=e_b(\bar q_B)\) for \(b\mapsto\alpha\in Z_i\), and
retain the selected-branch polar order
\[
 k_i(\alpha)=\operatorname{ord}_\alpha
       (\{f_\alpha,g_i\}\circ\nu_3).
\]
For the local equation \(f_\alpha\) of the selected analytic branch of
\(\Gamma_3\), use the reviewed pointwise definitions
\(\rho_b=\operatorname{ord}_{b}(\Omega/\text{its generic }B\text{-factor})\)
in the tangential coordinate, and \(\beta_b\) equal to the full residual
intersection of \(B\) with \(\operatorname{div}(f_\alpha\circ\bar F)\)
after removing its full \(B\)-coefficient. Thus \(\beta_b\) retains every
other retained-source, missing, and exceptional component with its full
total-transform coefficient. Similarly, if \(r_C=\operatorname{ord}_C\Omega\),
then \(\rho_b=\sum_{C\ne C_B,\ b\in C}r_C I_b(C_B,C)\), over every actual
boundary component (and every new boundary component on a common refinement).

Let \(\mathcal D_i\) be **all** components of the local zero divisor of
\(g_i\circ\bar F\), with coefficient
\(c_{i,D}=\operatorname{ord}_D(g_i\circ\bar F)\). At a selected point put
\[
 S_{i,B,b}=\sum_{D\in\mathcal D_i,\ b\in D}
                   c_{i,D}I_b(C_B,D).
\]
This sum includes every retained-source, missing, and exceptional pullback
component; none is subsumed into a coefficient-one assumption.

## Local source identity and all-root sums

The unchanged Jacobian gives
\[
 d(f_\alpha\circ\bar F)\wedge d(g_i\circ\bar F)
   =(\{f_\alpha,g_i\}\circ\bar F)\,\Omega.
\]
At \(b\), in local coordinates \((t,v)\) with \(C_B=(t=0)\), write
\(f_\alpha\circ\bar F=t^aU\) and
\(\Omega=t^{r_B}A\,dt\wedge dv\). The bracket has generic order zero
along \(B\): at the smooth generic point of the reduced branch it is a
unit times the derivative of \(g_i\) along that branch, which is nonzero
generically because \(\varphi_i\) is nonconstant in characteristic zero.
Thus comparing generic \(t\)-orders gives \(a=r_B+1\).
After division by \(t^{r_B}\) and restriction to \(B\), the two coefficient
orders are respectively
\(\beta_b+e_bm_i(\alpha)-1\) and
\(\rho_b+e_bk_i(\alpha)\). Therefore, at every selected branch,
\[
 \boxed{e_b(m_i(\alpha)-k_i(\alpha))=\rho_b+1-\beta_b.}\tag{1}
\]
This argument uses the actual restriction
\((g_i\circ\bar F)|_B=\varphi_i\circ q_B\) and the unchanged full
Jacobian. For a smooth selected branch \(k_i=m_i-1\); for a singular
branch (1) is the proved statement and keeps its actual polar order. No
branch-conductor correction or formula for \(k_i-(m_i-1)\) is asserted.

For each \(i\), define the finite sums
\[
 n_i=|Z_i|,\quad K_i=\sum_{\alpha\in Z_i}k_i(\alpha),\quad
 \nu_i=|\bar q_B^{-1}(Z_i)|,\quad
 \rho_i=\sum_{b\mapsto Z_i}\rho_b,\quad
 \beta_i=\sum_{b\mapsto Z_i}\beta_b,\quad
 R_i=\sum_{b\mapsto Z_i}(e_b-1).
\]
Since \(\sum_{b\mapsto\alpha}e_b=\delta\) and
\(\sum_{\alpha\in Z_i}m_i(\alpha)=d_i\), summing (1) gives
\[
 \boxed{\delta(d_i-K_i)=\rho_i+\nu_i-\beta_i.}\tag{2}
\]
Also \(R_i=\delta n_i-\nu_i\), hence
\[
 \boxed{R_i=\delta(n_i-d_i+K_i)+\rho_i-\beta_i.}\tag{3}
\]
Let \(R_i^{\mathrm{out,fin}}\) be the ramification sum over finite target
values outside \(Z_i\), and \(R^\infty\) the sum over points above target
infinity. Full Riemann--Hurwitz, with every source point assigned exactly
once, is
\[
 \boxed{\delta(n_i-d_i+K_i)+\rho_i-\beta_i
        +R_i^{\mathrm{out,fin}}+R^\infty=2\delta-2.}\tag{4}
\]

For the disjoint union \(Z=Z_0\sqcup Z_1\), put
\(n=n_0+n_1\), \(K=K_0+K_1\), and let \(\rho,\beta\) be the sums over
\(\bar q_B^{-1}(Z)\). Ramification over \(Z\) is counted once, not once
per index. The corresponding exact identity is
\[
 \boxed{\delta(n-d_0-d_1+K)+\rho-\beta
        +R_Z^{\mathrm{out,fin}}+R^\infty=2\delta-2.}\tag{5}
\]
Equations (1)--(5) retain \(k,\rho,\beta\), finite nonroot ramification,
and infinity ramification. In the smooth-root case \(K_i=d_i-n_i\), so
the root ramification in (3) is exactly \(\rho_i-\beta_i\); the degree
terms cancel rather than produce root triplicity.

The separate full pullback-divisor ledger is
\[
 \boxed{\delta d_i
   =\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}
      \sum_{D\in\mathcal D_i,\ b\in D}c_{i,D}I_b(C_B,D).}\tag{6}
\]
Indeed, at each \(b\) the complete divisor restriction is
\(S_{i,B,b}=e_bm_i(\alpha)\), and summing its left side gives
\(\delta\sum_{\alpha}m_i(\alpha)=\delta d_i\). If \(M_i\) is present,
split (6) only as
\[
 \delta d_i=3I_{i,B}(Z_i)+T_{i,B}(Z_i),\quad
 I_{i,B}(Z_i)=\sum_{\alpha,b}I_b(C_B,M_i),\quad
 T_{i,B}(Z_i)=\sum_{\alpha,b}\sum_{D\ne M_i}c_{i,D}I_b(C_B,D).
 \tag{7}
\]
Thus \(T\) still names the full sum over every other actual pullback
component. If \(M_i\) is absent, its intersection sum is zero. Equations
(1) and (6) agree locally through
\(S_{i,B,b}=e_bk_i(\alpha)+\rho_b+1-\beta_b\).

At a simple root on the coefficient-three prime \(M_i\), the reviewed SNC
source chart gives \(\rho_b=2\), \(I_b(C_B,M_i)=1\), and
\(S_{i,B,b}=e_b=3+T_b\). Equation (1) gives \(e_b=3-\beta_b\), so
\[
 e_b=3,\qquad \beta_b=0,\qquad T_b=0.\tag{8}
\]
Every such incidence spends exactly two units of RH ramification. If there
are \(c\) distinct simple-root incidences with either named \(M_i\), their
root values are disjoint, so \(2c\le2\delta-2\), i.e. \(c\le\delta-1\).
At a multiple root, (8) is not inferred: (6) has \(e_bm_i(\alpha)\) on
the left, and all terms must be retained.

## Cheapest falsifier and the (m=9) profile test

The cheapest falsifier for an impossible aggregate congruence is the
reviewed target-only degree-three curve control. In the reviewed (m=9)
root data, \(d_0=d_1=4\), the root multiplicities are
\(Z_0:(2,1,1)\) and \(Z_1:(1,1,1,1)\), hence \(n_0=3,n_1=4,n=7\).
Choose one simple root in each set as the branch value of index three for
the control map \(q(u)=a+(b-a)u^3/(u^3+1)\), of degree \(\delta=3\).
The other selected finite roots are unramified, and the three points above
target infinity are unramified. The source point \(u=\infty\) has index
three over the chosen finite \(Z_1\)-root and is already counted there.

The selected branches in the reviewed parameter frame are smooth: its
parameter derivative is \((2z,3z^2+1)\), which never vanishes, so the
normalization is immersive at every selected finite root. Hence the table's
\(k_i=m_i-1\) values, including \((m_i,k_i)=(2,1)\), use the smooth-branch
identity rather than an unproved singular-branch substitution.

The following is an integer profile satisfying the pointwise equations,
the full contact sums, and RH. Each displayed \(T_b\) is the aggregate
\(\sum_{D\ne M_i}c_{i,D}I_b(C_B,D)\) over **all** remaining components;
the profile does not assert that an actual source realizes those component
lists.

| Root fiber | \((m_i,k_i)\) | \(#b; e_b\) | Per-point \((\rho,\beta)\) | Per-point full contact \(S=e m_i\) |
|---|---:|---:|---:|---:|
| chosen simple \(Z_0\), on \(M_0\) | \((1,0)\) | \(1,3\) | \((2,0)\) | \(3=3I(M_0)+T_b,\ I=1,T_b=0\) |
| other simple \(Z_0\) | \((1,0)\) | \(3,1\) | \((0,0)\) | \(1=T_b\) at each point |
| double \(Z_0\) root | \((2,1)\) | \(3,1\) | \((0,0)\) | \(2=T_b\) at each point |
| chosen simple \(Z_1\), on \(M_1\) | \((1,0)\) | \(1,3\) | \((2,0)\) | \(3=3I(M_1)+T_b,\ I=1,T_b=0\) |
| other three simple \(Z_1\) roots | \((1,0)\) | \(3,1\) each | \((0,0)\) | \(1=T_b\) at each point |

The chosen \(M_i\) rows satisfy (8) exactly. The double-root row keeps
\(m_i=2\) and \(k_i=1\), so no target triplicity is inserted. For each
index separately, (6) gives \(\delta d_i=12\): for \(i=0\), contacts
total \(3+3+6=12\); for \(i=1\), \(3+9=12\). The aggregate equations
are also exact:
\[
\begin{array}{c|ccccc|c}
 i&K_i&\nu_i&\rho_i&\beta_i&R_i&\text{(2)}\\\hline
0&1&7&2&0&2&9=2+7\\
1&0&10&2&0&2&12=2+10
\end{array}
\]
For the union, \(R_Z=4\), \(R_Z^{\mathrm{out,fin}}=0\), and
\(R^\infty=0\), giving \(4=2\delta-2\). Thus divisibility of the
total contact \(\delta d_i=12\) does not make individual contacts
\(e_bm_i(\alpha)\) divisible by three: the other simple roots have 1 and
the double root has 2. The profile accounts for the two forced triply
ramified simple-root incidences and exhausts, but does not exceed, RH.
For either index separately, its own selected-root ramification is 2 and
the other index's selected fiber contributes 2 to
\(R_i^{\mathrm{out,fin}}\); \(R^\infty=0\), so (4) reads \(2+2=4\).

This is an equation-compatible **curve profile only**, not an actual-source
counterexample or a source realization. It carries no polynomial \(F\),
no unchanged \(\Omega\), no actual finite-normalizer prime, and no
component-resolved pullback incidence. The exact source datum needed to
refute or force this profile is the actual all-root incidence table for
each \(B\): the actual \(B\cap M_i\) incidences; every boundary coefficient
\(r_C\) contributing to \(\rho_b\); every coefficient and intersection
\(c_{i,D}I_b(C_B,D)\) in (6)--(7); and every full residual branch term
in \(\beta_b\), together with the actual \(k_i(\alpha)\). The reviewed
source results do not supply that table.

## Information gain, sharpness, and limits

The all-root source-Jacobian/contact package adds actual-source restrictions
to RH-P: in particular (8), and the exact coupling of each \(e_b\) to the
full \((\rho_b,\beta_b,k_i)\) ledger. But after summing, the smooth-branch
degree terms cancel, and the displayed degree-three profile passes every
equation. Hence it adds **no numerical (m=9) bound or all-root
triplicity** beyond RH-P until actual source incidence values are known.
The sharpness improvement is from the per-prime RH cap alone to the exact
rootwise source-Jacobian and divisor ledgers (1), (6), (7); the endpoint
obstruction itself is unchanged.

The first gap is the source-controlled component-incidence table above.
No branch-conductor correction for singular \(\Gamma_3\) germs is proved;
all such germs retain \(k_i(\alpha)\) explicitly. This is only the
reviewed (m=9) frame. Keep (m=7) separate, and do not infer all-root
triplicity from degree divisibility, from the two \(M_i\) terms, or from
this profile. No (m=9) exclusion, actual Keller realization, or JC2
conclusion follows.
