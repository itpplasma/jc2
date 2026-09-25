# Independent Luna Low review: weighted degree estimate comparison

25 September 2026. Fresh review of the frozen result for `W16/equality-strictness/degree-estimate-comparison`.

## Verdict

**PASS WITH SCOPE.** The weighted specialization and claimed obstruction to deriving the strict successor from these direct estimates are valid under the stated fixed-pair hypotheses. No invalid mathematical bridge was found. The SU reference should say Theorem 3 (the general *-reduced-pair estimate); Theorem 2 in the source has an additional bracket-degree hypothesis not satisfied here. The displayed calculation is exactly the Theorem 3 specialization, including its second inequality after swapping the generators when `k<h`.

## Frozen inputs

- Base commit: `97207f9a8d9fd029b9d1f5f1b70e841fe49a3aba`.
- Result SHA-256: `5212e10920cb212321fe67181d7b0eb95aca7c4a9e3f40b192e49cd76fdc9a9b`.
- Candidate patch SHA-256: `97dbcffaf0bfe79aada0a55f08a6e4647bc8bbdb94a48beb8d749136a6ae28d6`.
- The frozen result and patch hashes were recomputed and match `freeze.json`.
- The controlling W16 all-r equality result is used only for the displayed coefficient identity; its broader conclusion is not re-proved here.

## Independent calculation

For fixed `P,Q`, substitution `t=v^M` is injective and preserves algebraic independence. For all sufficiently large positive integers `M`, the top `t`-terms dominate, so with `D=dM+rho`,

```text
deg(P(s,v^M))=hD,   deg(Q(s,v^M))=kD,
deg(W(s,v^M))=Mw+sigma.
```

The substituted Jacobian is `kappa*M*v^(M-1)`, of polynomial degree `M-1`; equivalently the 2-form has degree `M+1`. In MLY Proposition 1.2 the determinant-degree convention gives

```text
(hkD) * [1 - D*((h+k)D-(M+1))/(hkD^2)]
 = (hk-h-k)D + M+1.
```

Thus the bound is `Mw+sigma >= (dL+1)M+L*rho+1`.

For SU, the top homogeneous forms are scalar multiples of `Z^h,Z^k`, where `Z=s^rho*v^(dM)`. They are dependent, neither is a polynomial in the other because `gcd(h,k)=1` and both exponents exceed one, while `P,Q` are independent. Hence this is a *-reduced pair. SU Theorem 3 applies without the extra degree-of-bracket condition of Theorem 2. If `h<k`, its `deg_Y` clause has `p=h`, `q=1`, remainder zero. If `k<h`, the swapped pair uses the `deg_X` clause with quotient parameter `s=h`; both yield `L D+M+1`.

For Vénéreau, the parachute is `hD+kD-2-(M-1)= (h+k)D-M-1`. The top-form field is `C(Z)`, and the minimal polynomial degree of `Z^h` over `C(Z^k)` is `k` (and symmetrically `h`) by coprimality. The two-generator corollary therefore gives `ka-Delta = hb-Delta = LD+M+1`.

Substitution yields

```text
M*(w-(dL+1)) + sigma >= L*rho+1.
```

As `M` grows this gives `w>=dL+1`; at equality it imposes only `sigma>=L*rho+1`. Under the accepted W16 equality identity, `[t^w]W` is a nonzero constant multiple of `r^L*Delta`, with `Delta` nonconstant, so `sigma=L*rho+deg_s(Delta)>=L*rho+1`. This confirms compatibility and does not infer the strict successor.

## Scope and source check

Scope is exactly the result’s fixed pair in `C[s,t]`, nonzero constant Jacobian, degrees `dh,dk`, coprime `h,k>=2`, and leading coefficients `alpha*r^h,beta*r^k`, plus the already-reviewed equality coefficient identity when discussing its equality branch. It establishes an obstruction only for these direct positive-integral weighted applications and this coefficient-degree consequence. It does not exhaust other uses of these theories or make a chart, integrality, or JC2 claim.

The local literature directory and local registry have no copies/entries for these three cited papers, so I relied on primary text after checking local availability: MLY Proposition 1.2 is at the EMS journal page / paper PDF; SU Theorem 3 is the published-paper text; Vénéreau’s theorem and two-generator corollary are in arXiv:0704.1561v2. The SU theorem-number correction above is the only citation qualification.
