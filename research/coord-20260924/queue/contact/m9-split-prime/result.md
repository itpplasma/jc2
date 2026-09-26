# Split-prime m=9 ledger: explicit equation-level model

24 September 2026. **AUTHOR RESULT; independent review pending.** This gives
two complete degree-three curve profiles whose marked incidences are on
different boundary-curve slots. It satisfies the reviewed pointwise
full-J, complete contact, per-prime RH, and source-tree non-pairing
constraints at the equation-ledger level. It does not construct actual
normalizer primes or a Keller source.

## Scope and root data

Use the reviewed m=9 target frame
\[
H=y^2-x(x-3/4)^2,\quad \kappa=1/16,\quad
\nu_3(z)=(z^2,z^3+z).
\]
Then
\[
\varphi_0=H\circ\nu_3=\tfrac7{16}z^2(8z^2+1),\qquad
\varphi_1=\varphi_0+\tfrac1{16}.
\]
Thus \(Z_0\) has one double root and two simple roots, with
\((d_0,n_0)=(4,3)\); \(Z_1\) has four simple roots, with
\((d_1,n_1)=(4,4)\). The sets are disjoint. Every selected branch is smooth:
\(\nu_3'(z)=(2z,3z^2+1)\) never vanishes. Hence at every root
\(k_i(\alpha)=m_i(\alpha)-1\): simple roots have \((m,k)=(1,0)\), and the
double root has \((m,k)=(2,1)\).

Choose a simple root \(a\in Z_0\) and a root \(b\in Z_1\). Give two separate
curve slots, each with its own projective source:
\[
\bar q_0:\mathbb P^1_u\to\mathbb P^1_z,\quad z=a+u^3,
\qquad
\bar q_1:\mathbb P^1_v\to\mathbb P^1_z,\quad z=b+v^3.
\]
Both have degree \(\delta_{B_j}=3\), and their affine restrictions
\(\mathbb A^1\to\mathbb A^1\) are finite. This is not a partition of the
points of the original single map. Each slot is dominant and therefore
contains the full fiber over every root in both \(Z_0\) and \(Z_1\).

On \(B_0\), mark only the simple \(a\)-point by \(M_0\); on \(B_1\), mark
only the simple \(b\)-point by \(M_1\). At those points set
\((\rho,\beta)=(2,0)\) and \(I(C_{B_j},M_j)=1\). At every other finite root
preimage set \((\rho,\beta)=(0,0)\), with no \(M_0\) or \(M_1\) incidence.
These are assigned curve-ledger values, not claimed source intersections.
For every point define \(T\) as the complete sum over all other pullback
components, with their full coefficients. The full local ledger is:

| Slot and root fiber | Points; \(e_b\) at each | \((m,k)\) | \((\rho,\beta)\) | \(S=e_bm\) and complete contact split |
|---|---:|---:|---:|---|
| \(B_0,\ a\in Z_0\), on \(M_0\) | \(1;\ 3\) | \((1,0)\) | \((2,0)\) | \(3=3I(M_0)+T=3+0\) |
| \(B_0,\) other simple root of \(Z_0\) | \(3;\ 1\) | \((1,0)\) | \((0,0)\) | \(1=T\) at each point |
| \(B_0,\) double root of \(Z_0\) | \(3;\ 1\) | \((2,1)\) | \((0,0)\) | \(2=T\) at each point |
| \(B_0,\) each of the four roots of \(Z_1\) | \(3;\ 1\) | \((1,0)\) | \((0,0)\) | \(1=T\) at each point |
| \(B_1,\) each of the two simple roots of \(Z_0\) | \(3;\ 1\) | \((1,0)\) | \((0,0)\) | \(1=T\) at each point |
| \(B_1,\) double root of \(Z_0\) | \(3;\ 1\) | \((2,1)\) | \((0,0)\) | \(2=T\) at each point |
| \(B_1,\ b\in Z_1\), on \(M_1\) | \(1;\ 3\) | \((1,0)\) | \((2,0)\) | \(3=3I(M_1)+T=3+0\) |
| \(B_1,\) each other root of \(Z_1\) | \(3;\ 1\) | \((1,0)\) | \((0,0)\) | \(1=T\) at each point |

Here \(S_{i,B,b}=\sum_D c_{i,D}I_b(C_B,D)\) is the full contact, not a
coefficient-one truncation. At every displayed point the pointwise identity
\(e_b(m-k)=\rho+1-\beta\) holds: it is \(3=2+1\) on the marked rows,
\(1=0+1\) on unmarked simple rows, and \(1(2-1)=0+1\) on the double-root
rows. Every residual \(T\) is retained separately at each root point and
each \(B\); none is transferred between primes.

The complete divisor sums for each slot are
\[
\begin{array}{c|cc}
&\sum_{b\mapsto Z_0}S_{0,B,b}&\sum_{b\mapsto Z_1}S_{1,B,b}\\\hline
B_0&3+3+6=12=\delta_{B_0}d_0&4\cdot3=12=\delta_{B_0}d_1\\
B_1&3+3+6=12=\delta_{B_1}d_0&3+3\cdot3=12=\delta_{B_1}d_1 .
\end{array}
\]
The \(3\) in a marked row is entirely \(3I(M_i)\); the other contacts are
entirely the explicitly listed full residual \(T\). Thus all complete
contact equations retain the double-root multiplicity and every component
sum.

## Per-slot ramification and all-root equations

For \(z=c+u^3\), the only ramification is index three at \(u=0\) over \(c\)
and index three at \(u=\infty\) over target infinity. All other finite
fibers are three unramified points. Each slot therefore has total
ramification \(2+2=4=2\delta-2\), with no finite ramification outside its
single marked finite branch value.

The root sums and the exact all-root RH partitions are:

| Slot; index \(i\) | \(K_i,\nu_i,\rho_i,\beta_i,R_i\) | \(R_i^{\mathrm{out,fin}},R^\infty\) | Eq. (2) | Eq. (4) |
|---|---|---|---|---|
| \(B_0;\ 0\) | \(1,7,2,0,2\) | \(0,2\) | \(3(4-1)=2+7=9\) | \(3(3-4+1)+2+0+2=4\) |
| \(B_0;\ 1\) | \(0,12,0,0,0\) | \(2,2\) | \(3(4-0)=0+12=12\) | \(3(4-4)+0+2+2=4\) |
| \(B_1;\ 0\) | \(1,9,0,0,0\) | \(2,2\) | \(3(4-1)=0+9=9\) | \(3(3-4+1)+0+2+2=4\) |
| \(B_1;\ 1\) | \(0,10,2,0,2\) | \(0,2\) | \(3(4-0)=2+10=12\) | \(3(4-4)+2+0+2=4\) |

Here \(R_i=\delta n_i-\nu_i\). Equation (3) also holds row by row:
\(R_i=3(n_i-d_i+K_i)+\rho_i-\beta_i\). For the union \(Z_0\sqcup Z_1\),
each slot has
\[
3(7-8+1)+2-0+R_Z^{\mathrm{out,fin}}(=0)+R^\infty(=2)=4.
\]
The one finite branch value is in the union, so its ramification is counted
once there; it lies in the other index's finite-out term in Eq. (4).

## Source-tree constraint and exact limit

The reviewed source-tree no-go forbids one strict transform \(C_B\) from
meeting both \(M_0\) and \(M_1\), because the only possible common neighbor
is \(E\), whose target-coordinate orders \((-2,-3)\) exclude it from the
finite normalizer. This ledger uses two distinct slots: \(C_{B_0}\) has only
the marked \(M_0\) incidence, and \(C_{B_1}\) has only the marked \(M_1\)
incidence. A tree can carry these incidences on separate arms; no vertex is
assigned both marks. The reviewed graph result states no across-prime
prohibition.

If both slots were actual distinct primes of one finite normalizer, each
would have residue degree \(\delta_{B_j}=3\). Writing \(\epsilon_{B_j}\ge1\)
for its generic divisorial ramification index and \(\mu\) for the normalizer
field degree, the generic-DVR degree formula would require
\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B\ \ge\
\epsilon_{B_0}3+\epsilon_{B_1}3\ \ge 6.
\]
The frozen actual-source controls give no bound \(\mu<6\), nor do they
produce two such primes. The original one-prime control's \(\delta=3\) is
not a global identity \(\sum_B\delta_B=3\).

**First gap:** replacing these two curve slots by distinct actual
finite-normalizer primes with degree-three residue maps and the assigned
\(M_i\) incidences. Actual source data must also produce every listed
\(\rho_b,T_b,\beta_b,k_i\) at every root on both primes. The tree result
only forbids the two marks on the same prime.

**Scope:** this is a complete equation-level split ledger and a rational-map
control. It is not an actual Keller source, an actual normalizer-divisor
realization, or an \(m=9\) exclusion. The actual-source split question stays
open.

**Next decisive test:** determine the primes over the generic point of
\(\Gamma_3\), their \((\epsilon_B,\delta_B)\), and \(\mu\). If \(\mu<6\),
this two-prime profile is impossible. Otherwise compute, separately for
every \(B\), its actual root fibers and the full component-resolved
\((\rho,T,\beta,k)\) incidence table; apply the tree and RH constraints
without combining terms across primes.

## Sharpness and wall

- sharpness_before: L3, the exact single-\(B\) paired-incidence profile.
- sharpness_after: L3, with the surviving split profile explicit.
- information_removed: the single-\(B\) no-go cannot be used as an
  across-prime exclusion; this split assignment requires at least
  \(\mu=6\) if realized by two actual degree-three primes.
- wall: unknown; no actual-source degree or incidence classification was
  obtained.
