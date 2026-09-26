# Double-root cusp: corrected adjunction/RH coupling

25 September 2026. **CONDITIONAL SOURCE-FACTOR COUPLING; no partition
exclusion.** The local cusp has multiplicity sequence \((2,1,1)\), delta
invariant one, and adjunction loss two. If the cusp and \(r-1\) selected
simple-root marks lie on one actual retained source factor \(C_B\), then
adjunction and the complete residue-map RH formula give the exact coupling
below. It retains all other singularities and all remaining ramification,
including infinity. With the currently unbounded correction terms it does
not strengthen the degree floor into a block or partition exclusion.

## Frozen scope and source incidence

Base: `52d985dbccd3bfedf415b08da0ffc47306dfb8f0`. The inspected `m9_source`
result and its independent review are pinned in `freeze.json`. The review
supports one actual retained branch at each root: at the double root
\((I,e)=(2,3)\), with branch orders \((2,3)\) in actual chart coordinates;
at each simple root \((I,e)=(1,3)\). It explicitly leaves open which marks
share a global retained prime. Thus the calculation below is conditional on
one block \(A\), containing the cusp and \(r-1\) specified simple marks,
being represented by the same irreducible source factor \(C_B\). It does
not infer that grouping from the local adapter.

For the cusp branch, choose a uniformizer \(s\) on its normalization. Units
and analytic coordinate changes put its local parametrization in the form
\(t=s^2,\ u-u_0=s^3\). This is the ordinary \(A_2\) cusp (semigroup
\(\langle2,3\rangle\)); its multiplicity is two and its delta invariant is
\(\delta^{\rm sing}=1\).

The embedded resolution has three successive centers. At the original point
the strict branch has multiplicity 2. After the first blowup it is smooth,
with multiplicity 1, and tangent to the first exceptional. After the second
blowup it is smooth of multiplicity 1 at the intersection of the two
exceptionals; the third blowup separates that triple point. Hence the strict
branch multiplicity sequence is exactly \((2,1,1)\). For the total transform
of the branch equation, the new exceptional coefficients are \(2,3,6\):
at each center add the strict multiplicity to the coefficients of all
exceptionals through that center. The relative canonical coefficients are
\(1,2,4\), by the surface blowup formula \(K_{S'}=\pi^*K_S+E\). In the
adjunction genus formula a center of strict multiplicity \(m\) lowers
arithmetic genus by \(m(m-1)/2\); equivalently it lowers the adjunction
degree by \(m(m-1)\). The three centers therefore contribute genus loss
\(1+0+0=1\), or canonical-degree loss \(2+0+0=2\). This is the same
correction as the cusp conductor exponent \(2\delta^{\rm sing}=2\); it is
not an extra loss at each later multiplicity-one blowup.

## Complete factor genus and residue-map ledger

Let \(d_B\) be the degree of the projective closure \(\bar C_B\), let
\(g_B\) be its normalization genus, and let \(\delta_B\) denote the degree
of its finite normalization map to \(\widetilde\Gamma_3\) (the target-map
degree, not a singularity delta). Write
\[
 \Delta_B^{\rm other}=\sum_{p\in\bar C_B,\ p\ne p_{\rm cusp}}
             \delta_p(\bar C_B)\;\ge0,
\]
where the sum includes every other affine singularity and every singularity
at infinity, with all branches at each point. Projective adjunction and
normalization give
\[
 g_B=\frac{(d_B-1)(d_B-2)}2-1-\Delta_B^{\rm other}.
\]
In particular the cusp's one unit is subtracted; arithmetic genus is not
identified with normalization genus.

The block has \(r\) distinct forced residue points, each with index 3, so
their RH contribution is \(2r\). Let \(R_B^{\rm rest}\ge0\) be the full
remaining ramification sum of the normalization map: all other finite
fibers, all unmarked points, and every point above target infinity are
included. Then
\[
 2r+R_B^{\rm rest}=2g_B-2+2\delta_B,
\]
and substitution yields the exact corrected source-factor coupling
\[
 \boxed{R_B^{\rm rest}+2\Delta_B^{\rm other}
   =(d_B-1)(d_B-2)+2\delta_B-2r-4.} \tag{1}
\]
Equivalently, nonnegativity gives the necessary inequality
\[
 (d_B-1)(d_B-2)+2\delta_B\ \ge\ 2r+4,
\]
with the slack exactly split between all residual ramification and twice
all other conductor/singularity corrections as in (1). The constant 4
contains the cusp correction: compared with a smooth source factor with the
same \(r,d_B,\delta_B\), the cusp lowers available RH slack by 2.

For the block at hand the marked source multiplicity sum is
\(s_A=2+(r-1)=r+1\). The already reviewed plane-degree ledger gives
\(d_B=2s_A+R_B^{\rm plane}\), \(R_B^{\rm plane}\ge0\), hence
\(d_B\ge2r+2\); the retained local adapter gives \(\delta_B\ge3\).
These bounds make the coarse consequence of (1) automatic:
\((d_B-1)(d_B-2)+2\delta_B\ge(2r+1)(2r)+6\ge2r+4\).
Thus the cusp does not improve the already known degree floor
\(\sum_B d_B\ge16\) or by itself eliminate a partition. Equation (1) is a
genuine corrected genus/residue-degree coupling for an identified block,
but extracting a further restriction requires a bound on its complete
remainder \(R_B^{\rm rest}\), on \(\Delta_B^{\rm other}\), or on the
same-factor grouping. No such bound follows from the inspected incidence
adapter; setting any of these terms to zero would be invalid.

## Scope and first missing bridge

The local multiplicity sequence and its canonical/conductor contribution
are proved by the explicit cusp parametrization and three blowups. Equation
(1) is a conditional source-plane identity, not an observed source
realization. `m9_source` and its review prove the seven local incidences but
do not determine which marks share a retained prime. The remaining bridge is
to identify the chosen block with one unchanged irreducible factor of
\(f_3(P,Q)\), and then obtain its complete projective singularity and
normalization-ramification data from the actual source. Until then this is
not an unconditional strengthening of the blockwise partition ledger, and
it makes no promotion or m=9 exclusion.
