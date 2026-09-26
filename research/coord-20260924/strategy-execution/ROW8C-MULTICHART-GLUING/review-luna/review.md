# Independent review: row 8c simultaneous multichart gluing

VERDICT: PASS — INDEPENDENT-PASS-WITH-SCOPE.

REVIEWED SCOPE: The necessary coefficient and contact restrictions for one original polynomial Keller pair satisfying the literal common-chart, pole-order, leading-coefficient, actual-prime, and same-output active-projection hypotheses in the frozen result.

FIRST BAD BRIDGE: None within that conditional statement. The result does not establish that an arbitrary row-8c source satisfies its chart and projection hypotheses.

## Freeze and provenance

The assigned base `a3adc1d6e4ff0e5a2d5bbbeded169a9adf2bbe37` and author-observed HEAD `6a6b9e60597db4ed483fd3bdad896c348d8eb0f6` exist. I independently checked the prescribed SHA-256 values:

- `result.md`: `5ca58161e61e19c202aecbb45cd9cec80c3d35fe31474d79a9e53c8d9d2387a2`
- `candidate.patch`: `0ebea6883104246d71b71eaadf98417c363716c26a504a16f871928473ef8e96`
- `freeze.json`: `328bd683c114291a359172b216f6dd183911688bba47d3128fefe11c868a55b8`

Every listed input hash in the freeze matches the current packet inputs. Several G17 inputs were untracked at the assigned base and are pinned by hashes; they are not used to prove the coefficient or contact theorem. No frozen input was edited.

## Actual-prime regularity and polynomial coefficients

For (x=(1+ts)t^{-2}), (y=t^3(1+ts)^{-1}), direct differentiation gives
\[
dx\wedge dy=-\frac{t}{1+ts}\,dt\wedge ds.
\]
A monomial (x^iy^j) becomes (t^{-2i+3j}(1+ts)^{i-j}). Every coefficient at a fixed (t)-order is a polynomial in (s), including negative integer powers of (1+ts) expanded formally. Since (P,Q) are finite polynomials and have the stated exact pole orders, the displayed coefficient functions (C,F,T,D,E,G\) are indeed in \(\mathbb C[s]\); higher omitted terms cannot affect the three Jacobian orders used below.

At each actual first-exceptional prime (M_r), use (s=r+tw), (r\in\{0,1\}), and (h(r+tw)=\sigma_rtw+t^2w^2), where \(\sigma_r=2r-1\). The leading (P)-term is regular there. The coefficient of (t^{-1}) from (t^{-1}C(s)) is (C(r)), so regularity of (P) forces (C(r)=0). For (Q), regularity first forces (D(r)=0). At the next negative order its coefficient is (D'(r)w+E(r)); because (w) is transcendental in the generic residue field of this exceptional divisor, both coefficients vanish. Thus (D(r)=D'(r)=E(r)=0) at both distinct roots. Since (h=s(s-1)) has simple roots, these are exactly the polynomial divisibilities (C=hR), (D=h^2S), (E=hU). This step uses actual primes supplied by the cited split-face producer, not formal centers alone.

## Full-J coefficient reconstruction

I independently expanded (P_tQ_s-P_sQ_t) with the displayed Laurent layers. Its coefficients at (t^{-5},t^{-4},t^{-3}), after the just-derived divisibilities, are respectively
\[
h^4(-2S'+3\lambda R'),
\]
\[
h^3(-2U'+2R'S-RS'+3\lambda F'),
\]
\[
h^2(-2G'+R'U-RU'+2F'S+3\lambda(hT)').
\]
The exact Jacobian equation has right side (-t/(1+ts)), so all three coefficients vanish. Dividing by the nonzero polynomial powers of (h) is valid in the domain \(\mathbb C[s]\).

Integrating the first identity gives (S=3\lambda R/2+\theta). Substitution into the second gives (U'=3\lambda RR'/4+\theta R'+3\lambda F'/2), hence (U=3\lambda R^2/8+\theta R+3\lambda F/2+\eta). With these formulas,
\[
R'U-RU'+2F'S=\left(-\frac{\lambda}{8}R^3+\frac{3\lambda}{2}RF+\eta R+2\theta F\right)'.
\]
The third identity then integrates to the stated formula for (G), including the (3\lambda hT/2) term and one integration constant. I found no sign or coefficient error. The full Jacobian identity, rather than the leading term alone, is used here.

## Restriction to the two actual cubic images

Substituting (s=r+tw) into the same expansions yields
\[
P|_{M_r}=w^2+\sigma_rR(r)w+F(r),
\quad
Q|_{M_r}=\lambda\sigma_rw^3+S(r)w^2+\sigma_rU(r)w+G(r).
\]
After (v=w+\sigma_rR(r)/2), the first coordinate is (X=v^2+\beta_r), with \(\beta_r=F(r)-R(r)^2/4\). Substitution of the integrated identities gives the second coordinate and implicit cubic (8) exactly as stated. In particular both images are in the unchanged ((P,Q)) target frame; the shared coefficients in (9) are not obtained by independent coordinate changes on the two curves.

For (d=\beta_1-\beta_0\), direct expansion gives
\[
g_1-g_0=\lambda^2d\left[
\left(\alpha+\frac34(\beta_0+\beta_1)\right)X+
\alpha^2+\alpha(\beta_0+\beta_1)+\frac14(\beta_0^2+\beta_0\beta_1+\beta_1^2)
\right].
\]
If (d=0), the implicit equations coincide. If (d\ne0), they are distinct. Both projective cubics have only the point ([0:1:0]) at infinity, and it is smooth on each: the homogeneous cubic has nonzero (Z)-derivative there. When (A=\alpha+3(\beta_0+\beta_1)/4\ne0), the difference cuts out one affine (X)-value; substituting that value leaves a monic quadratic in (Y), so the affine intersection scheme has length two even if the quadratic has a double root. Bézout therefore gives infinity intersection multiplicity (9-2=7). When (A=0), the bracket's constant term is (d^2/16\ne0); there is no affine intersection, so the full Bézout number nine occurs at infinity. The common infinity branch is smooth, making these intersection multiplicities the branch contact orders. Thus for distinct image cubics the exact split is (m=7) if (A\ne0), and (m=9) if (A=0).

The branch expansion (11) is consistent: its first parameter-dependent difference is (-\lambda dA,u/2). In ((\xi=X/Y,\upsilon=1/Y)), this gives contact (1+6=7) when (A\ne0); the (A=0) case is settled by the exact no-affine-intersection calculation and has contact nine. The packet does not rely on the series to infer the latter endpoint.

## Source admission and surviving limits

The producer dependency is used at its literal scope: the split face and exact poles provide two roots with multiplicity vector ((2,3)); the reviewed root-to-prime result supplies distinct actual missing primes at the two centers, and under the explicit same-output condition (n_P(W)\ge2) for every active image it supplies the first-exceptional primes used in the restrictions above. The result does not derive the split face, exact pole menu, or complete active-projection condition from arbitrary row-8c data. These remain admission hypotheses.

The contact theorem is an algebraic restriction on two actual image cubics. It does not give a source-side upper bound on intersections with a third component. The required correspondence from actual source divisors to the finite intersection divisor on \(\Gamma_3\) remains open. The G17 joint source-link inputs also remain open: these chart/valuation statements provide neither the complete nonproper-image list nor a common marked compactification/resolution of the original (P=0\) and (Q=0\) source curves. Neither the reviewed third-component result nor the G17 route audit supplies that missing bridge. The endpoint (m=9) is explicitly compatible with the displayed curve data and is not excluded here.

CONDITIONAL SUFFIX THAT SURVIVES: all divisibility, coefficient, and (m\in\{7,9\}) conclusions under the exact hypotheses in the frozen result.

UNNECESSARY DEPENDENCIES: the downstream \(\Gamma_3\) contact consumer and G17 are not premises of this derivation. They are possible consumers only. The root-to-prime result is needed for actual-prime regularity; its global universal-admission gap is not repaired here.

NON-CLAIMS: no arbitrary row-8c admission or exclusion, no exhaustion of missing primes, no \(\Gamma_3\) divisor bridge, no G17 input, no Keller-source construction, and no JC2 proof or counterexample.

REOPENING CONDITION: a claim of arbitrary-source coverage or row-8c exclusion requires an independently proved adapter deriving the exact common chart, poles, actual-root configuration, and same-output active projection condition for every source in the claimed class; a third-component consumer additionally requires the missing divisor correspondence or the exact G17 inputs from that same source.
