# Independent review: weighted root obstruction

**VERDICT: PASS WITH SCOPE.** The weighted-kernel, invariant-subtraction, and primitive-obstruction arguments prove the stated necessary condition for every root with `2 ord(a)<ord(alpha)`, uniformly over polynomial `B` of arbitrary degree and every integer `m>=1`. No source selector, finiteness theorem, or JC2 closure follows.

## Reviewed scope and frozen inputs

Reviewed `weighted-root-obstruction.md` at base `a5adb2f0a4734b463e9224e7070f88ebe5ed6ab9`, SHA256 `63b1103f394f856371d61c8085b99db389adcd06b6fca1dd4d72ea6bcaa6e8ba`. The exact uncommitted addition patch is `/tmp/jc2-weighted-root-candidate.patch`, SHA256 `6b21c226bb90736c5321d675bb784b295d66a198fc27e833ac6f13ff08b99e6d`. The unrelated untracked B2 `matching-repair.md` was excluded. I applied the proof-audit workflow and the source/contract safeguards; no computation is used as proof.

## Reconstruction

Translate the chosen root to `c=0`, and replace `A` by `A-b(0)`, which leaves the Jacobian unchanged. Write `alpha=alpha0*c^d+...` and `a=a_s*c^s+...`, with both leading coefficients nonzero, and put `q=d-2s>0`. With weights `wt(c)=1`, `wt(u)=s-d`, the two lowest terms of `A` have weight `-q`:

\[
 A_0=\alpha_0c^du^2+a_sc^su.
\]
Every other term has strictly greater weight. This includes `b(c)-b(0)`, whose terms have positive weight. Thus the initial derivation of `delta=J(A,-)=A_u partial_c-A_c partial_u` is `delta_0=J(A_0,-)`, of weight shift `s-1`; all remaining derivation pieces have strictly larger integer shifts.

For a monomial, direct differentiation gives

\[
 \delta_0(c^ju^k)=a_s(j-sk)c^{j+s-1}u^k
 +\alpha_0(2j-dk)c^{j+d-1}u^{k+1}.
\]
When `s=0,j=0`, the nominal `c^-1` term has zero coefficient and is absent. The sign agrees with `J(A,B)=A_uB_c-A_cB_u`.

The polynomial homogeneous kernel calculation is valid even though the `u`-weight is negative: each homogeneous component of the particular polynomial under examination has finite support. If its least and greatest `u` exponents are `K,N`, the uncancellable endpoint coefficients give `j_K=sK` and `2j_N=dN`. Since homogeneity gives `j_k=W+(d-s)k`, these imply `W=-(d-2s)K` and `N=2K`. At an intermediate output exponent `k`, `K<k<=2K`, the first coefficient is

\[
 a_s(j_k-sk)=a_s(d-2s)(k-K)\ne0.
\]
Thus the recurrence determines every coefficient from the lowest one. `A_0^K` is a nonzero kernel polynomial with exactly those endpoints and nonzero intervening binomial terms, so the homogeneous polynomial kernel is precisely the scalar multiples of `A_0^K`; for `K=0`, this is the constants.

Set `W*=m(s-d)-s+1`, so a component of weight `W*` maps under `delta_0` to the target weight of `kappa*u^m`. If the least component `B_W` has `W<W*`, its `delta_0` image is the unique possible term at weight `W+s-1`, below the right-side weight, hence it must vanish. The kernel result gives `B_W=gamma*A_0^K`. Subtract `gamma*A^K`, not just its initial form: `delta(A^K)=0` exactly, and the leading component cancels while all newly introduced components have greater weight. This operation preserves polynomiality and the exact Jacobian equation. Each step raises the least weight by at least one. For the individual polynomial `B`, only finitely many integer weights lie between its initial least weight and `W*`, so the process terminates; it does not require a uniform bound on `deg_u B` across different pairs.

After all components below `W*` have been removed, the weight-`W*` part `H` must satisfy `delta_0H=kappa*u^m`. Higher derivation terms and higher components of `B` have strictly larger weight. A kernel part at `W*`, if present, can also be removed by subtracting the matching power of the full `A`. A least component above `W*` could not produce the target. This proves the claimed necessary reduction without assuming that a leading component is automatically exact or that the original `B` has bounded normal degree.

## Primitive obstruction and edge arithmetic

For `s>=2`, every term of `delta_0H` has positive `c`-exponent: the first has exponent at least `s-1`, and the second at least `d-1`. It cannot equal the nonzero `c`-free target.

For `s=0`, homogeneity requires `j=d(k-m)+1`. If `d>=2`, no monomial with `k<m` is polynomial, the target coefficient forces the `k=m,j=1` coefficient of `H` to be nonzero, and the top `u^{N+1}` term must cancel. Its coefficient is proportional to `dN-2dm+2`, so `N=2m-2/d`. For `d>=3`, this is not an integer; for `d=2`, it is `2m-1`, so no obstruction occurs. In particular, `s=0,d=2,m=1` has the core primitive `H=(kappa/a_s)cu`, as a positive control.

For `s=0,d=1,m=1`, the homogeneous weight is zero and `j=k`. The highest-term condition forces the greatest exponent `N=0`; then `H` is constant and has zero derivation, so the target is impossible. This is the excluded edge case. For `s=0,d=1,m>=2`, the stated core primitive checks directly:

\[
 H=-\frac{\kappa}{\alpha_0(m-1)}u^{m-1},\qquad
 \delta_0H=\kappa u^m.
\]

For `s=1`, `d>=3` and homogeneity gives `j=(d-1)(k-m)`, hence `k>=m`. The first target coefficient forces the `k=m` coefficient nonzero. If `N` is the largest `u` exponent, cancellation at the top requires

\[
 N=2n,\qquad n=\frac{m(d-1)}{d-2}.
\]
If `n` is not an integer or strict half-integer, `N` is not an integer. If `n` is an integer, the first coefficient in the recurrence vanishes at `k=n`, while the preceding second coefficient is `-\alpha_0(m(d-1)+d-2)\ne0`. The preceding coefficient of `H` is nonzero: from `m` to `n-1` the recurrence has nonzero first coefficients and nonzero preceding second coefficients. The row at `u^n` is therefore inconsistent. Thus `n` must be a strict half-integer, equivalently `2m/(d-2)` is a positive odd integer. It implies `d` is even. The positive control `s=1,d=4,m=1` has `n=3/2`; explicitly, for `A_0=\alpha_0c^4u^2+a_sc u`,

\[
 H=-\frac{\kappa}{a_s}u-\frac{4\alpha_0\kappa}{a_s^2}c^3u^2
   -\frac{8\alpha_0^2\kappa}{3a_s^3}c^6u^3
\]
solves the core equation. This is only a core primitive, not a solution for the higher terms of `A`.

The arithmetic corollaries follow: `s=0,d>=3` is impossible, so multiplicity at least three cannot occur with `a(c0) != 0`; every `s>=2` case with `2s<d` is impossible; and if `s=1,m` is odd, an odd integer `2m/(d-2)` forces `v_2(d-2)=1`, hence `d` is divisible by four, while its being at least one gives `d<=2m+2`.

## Scope, suffix, and non-claims

The theorem is a necessary condition on an arbitrary polynomial pair in `C[u,c]` with quadratic `A` in `u` and exact Jacobian `kappa*u^m`; it uses no discriminant-degree bound and imposes no degree bound on `B`, `alpha`, `a`, or `b`. It does not say a core primitive lifts through higher-weight terms, and the admitted cases therefore remain open. Combined with the previously reviewed odd-exponent trace lemma, it narrows the one-root, `2 ord(a)<deg(alpha)` sector; the sector `2 ord(a)>=deg(alpha)`, the listed low-order cases, higher primitive normal degrees, and chart/source selection remain outside this theorem. It neither proves JC2 nor closes a W16 producer.

No replacement is needed for the reviewed implication. Reopening the residual sector requires an independent producer or a lawful reduction that covers the listed allowed arithmetic cases and the complementary `2s>=d` regime under its actual hypotheses.
