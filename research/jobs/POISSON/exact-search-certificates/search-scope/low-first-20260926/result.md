# Finite search contract for the asymmetric q³ family

Status: **scoped search contract / narrowing**. This specifies an exact, replayable search for bounded Laurent support in one admitted native ansatz. It establishes no bracket-one candidate and no unrestricted claim.

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The machine-readable contract below uses YAML. All equations are over characteristic-zero exact algebraic coefficients (or an exact symbolic parameter ring); floating-point solving is discovery only. A chosen support bound is part of the input and must be reported in every outcome.

```yaml
contract_version: 1
id: poisson_asymmetric_q3_bounded_mate_search
base_commit: 8d79d4c75b1371c08145689836c485408e20c8ab
source:
  ring: C[q,w,r]/(q^2*r - w*(w-1))
  bracket: "{q,w}=q^2; {q,r}=2*w-1; {w,r}=2*q*r"
  localization_coordinates: [q,w]
  native_laurent_membership: "For coefficient g_j(w) at q^j: T^max(0,ceil(-j/2)) divides g_j, T=w*(w-1)."
family:
  parameters: [lambda,a,b,c,d,u,v]
  profiles:
    T: "w*(w-1)"
    H: "lambda*w^3*(w-1) = lambda*T*w^2"
    K: "a*(w-u)^2+b"
    L: "c*(w-v)^2+d"
  element: "F=q^(-2)*H + q*K + q^3*L = lambda*r*w^2 + q*K + q^3*L"
  parameter_domain:
    field: characteristic_zero
    inequations: ["lambda != 0", "a != 0", "c != 0", "u-v != 0"]
  support: [-2, 1, 3]
unknown_mate:
  form: "G=sum_{j=-M}^{M} q^j*g_j(w)"
  input_bound: "M is a supplied nonnegative integer; report it verbatim. This is a finite support truncation, not a theorem that all mates have this support."
  coefficients: "Each g_j is a polynomial with independently supplied degree bound N_j; report every N_j verbatim."
  native_membership: "Enforce T^max(0,ceil(-j/2)) | g_j for every j, including zero coefficients."
  bracket_constant: "kappa is an exact unknown constrained by kappa != 0. A solution may be rescaled to kappa=1 only after checking the system is homogeneous in G and preserving the nonzero condition."
complete_equations:
  monomial_rule: "{q^i*A(w),q^j*B(w)}=q^(i+j+1)*(i*A*B' - j*A'*B)"
  rows: >-
    For each integer ell, impose sum over i in {-2,1,3} of
    (i*f_i*g'_(ell-i-1) - (ell-i-1)*f'_i*g_(ell-i-1))
    = kappa*[ell=0], where f_-2=H, f_1=K, f_3=L and every absent g_j=0.
  note: "Only ell in [-M-1,M+4] can contain an unknown term. Keep every row in that range, then reduce coefficients in C[w]."
critical_point_gate:
  equations_on_q_nonzero_chart:
    A: "q^3*F_q = -2*H + q^3*K + 3*q^5*L"
    B: "q^2*F_w = H' + q^3*K' + q^5*L'"
  rule: "An exact common zero A=B=0 with q != 0 gives dF=0 in local coordinates (q,w), hence {F,G}=0 there for every regular native G; it excludes every kappa!=0 mate at those parameter values, independent of mate support or degree. Check q!=0 explicitly (e.g. saturation by q plus exact replay); resultant vanishing alone is not a certificate."
  recorded_control:
    parameters: {lambda: 1, a: 1, b: 0, c: 1, d: 0, u: 0, v: 1}
    outcome: excluded_by_exact_critical_point
    resultant: "Res_q(A,B)=w^10*(w-1)^2*P(w), with P the degree-13 polynomial recorded in chart-asymmetric/critical-control.md. P(0)=-59049 and P(1)=4; the exact common-root argument there proves a q!=0 critical point."
    scope: "This excludes this one parameter point only; it does not exclude the full parameter locus."
  parameter_branch_policy: "Before labeling a solver failure as a candidate-family exclusion, split parameter branches by exact critical-locus existence and retain the complementary branch. Never discard a branch merely because its resultant vanishes: verify the q!=0 common-root condition."
decoder:
  map: {D: "1+x^2*y", q: "x*D", w: "D^2", r: "2*y+x^2*y^2"}
  identity: "q^2*r=w*(w-1)"
  polynomial_output: "P=(F o phi_2)/2 = (lambda*(2*y+x^2*y^2)*D^4 + x*D*K(D^2) + x^3*D^3*L(D^2))/2"
  jacobian_transfer: "J(q,w)=2*q^2; J(q,r)=2*(2*w-1); J(w,r)=4*q*r; therefore J(f o phi_2,g o phi_2)=2*{f,g} o phi_2."
  limitation: "The decoder is polynomial on A^2 but is not surjective onto B2; a native mate equation transfers to a plane Jacobian identity, while absence of a bounded native mate says nothing about plane mates that do not descend."
result_semantics:
  ansatz_exclusion: "Valid only with an exact certificate excluding the full specified coefficient ideal after the stated inequations and for the exact supplied M,N_j. Claim: no mate in that bounded Laurent/polynomial coefficient box for those parameter constraints. It does not exclude arbitrary support or degree, nor other families."
  candidate_existence: "Requires exact algebraic coefficients satisfying all native divisibility and every bracket row with kappa!=0, plus exact replay. This proves a native mate for that parameter branch. A plane witness additionally requires polynomial decoding and full-plane Jacobian replay; noninvertibility requires its own exact certificate."
  unrestricted_claim: "No finite bounded absence, numerical nonconvergence, resultant without root/domain checks, or exclusion of this ansatz proves unrestricted JC2 or impossibility of all native mates."
  critical_exclusion: "An exact q!=0 critical point excludes nonzero constant native mates for that parameter point without a support bound; a decoded critical point similarly excludes plane constant-nonzero-Jacobian mates of the decoded polynomial."
certificate_requirements:
  - exact coefficient field and parameter branch
  - all input bounds M and N_j
  - cleared-denominator equations and exact inequation handling / saturation factors
  - independently replayable Groebner, elimination, or explicit solution certificate
  - independent normal-form replay in the native relation
  - decoder polynomial identity and full Jacobian replay for any plane candidate
nonclaims:
  - no universal impossibility from bounded search
  - no inference from numerical convergence or failure
  - no candidate admitted by the present evidence
  - no classification of Aut(B2), no surjectivity of decoder, and no dimension or characteristic transfer
```

The equation row's finite range is obtained mechanically from the three shifts: only `ell` in `[-M-1, M+4]` can receive a term; impose those rows and treat all other rows as identically zero. The complete Laurent system is exact for a chosen finite-support `G`; it is not complete over the union of all possible bounds until a separate theorem supplies a universal support bound.

The critical-control resultant polynomial and exact common-root proof are deliberately referenced rather than copied; that control is a single excluded parameter point. The broader three-way-mixing result concerns a different `q²` profile and must not be transferred to this `q³` family.

## Frozen inputs

```text
research/lane-depth/POISSON/native-candidate-admission/three-way-mixing/result.md
  d64513e2d1924ac4d82db9a113d723f48f37c43f656abc6b6485c2b77fb2ae7e
research/jobs/POISSON/native-candidate-admission/chart-asymmetric/low-first-20260926/result.md
  7f013de1659f61a926e85f29a8a270c019c1305baa1cba5c2a2f01e0f7d81c21
research/jobs/POISSON/native-candidate-admission/chart-asymmetric/low-first-20260926/critical-control.md
  ea1e8e98693181686b39048c001dd53987c5ca9a05bc512d8af7e3e154462adf
research/jobs/POISSON/native-candidate-admission/decoder-precheck/low-first-20260926/result.md
  10485827eeec91791b731f4b91b466d66857352f3235ba03bf6b9a21f10b4230
docs/queue/poisson.yaml
  8f8c4b519cb0b5351f691c7222a7a8fbddfdecaa24981083a7ec9872af543030
```
