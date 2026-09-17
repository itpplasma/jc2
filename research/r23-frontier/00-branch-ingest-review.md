# R23 complete live-branch reconciliation

17 September 2026. Terminal verdict: **OPEN**. Independent ingestion review; finite checkers do not prove unrestricted JC2.

## Authoritative pins and disposition

The complete live collection was read repeatedly, including the referee advance during the audit. It contains main and exactly five worker refs. Last pre-integration main: `e8aee4507fb35c8caf69ec57bce2eba7931e06cd`. Its mathematical tree is that of `af423b89bed4648d9c7346c8a9d6282e2b66943c`; the two intervening commits add/remove a failed temporary snapshot workflow. A fresh comparison with `3e2a06ade316ac6f1a13b8165308f948cbf15d3f` confirms that only PLAN differs.

| Worker | Audited head | Merge base against af423b89 | Disposition |
|---|---|---|---|
| r22-split-cluster-sol | c209b79407654e58c3c1cdae44de76f63ab55626 | head | Already integrated; finite-limit proof sustained; both exact suites replayed. |
| r22-zero-root-sol | e40decb0f37822121254073da448972c53ad28c6 | head | Already integrated; nonzero-root existence sustained. |
| r22-coupled-repair-luna | 4b3911bfa8bd16f6e5f7a8c55aafc692609d5d6b | 5f4100abc9e4369e63fd9f366b06a6d782342e85 | One unique commit. Repaired checker and scoped theorem integrated, subject to the two repairs below. |
| r22-low-digits-luna | 961d55701526920d4316a4fbd4688de90e4dd375 | 3e2a06ade316ac6f1a13b8165308f948cbf15d3f | One unique commit. Symbolic top theorem, finite census, oracle and provenance integrated. |
| r16-c0-terminal-referee | cd6c98db69fcdcb1e460f78c2109544686dfd12a | 122cffd3b4d6e1a4fdcd0682ddb644d207e5ca23 | Checkpoints 18 and 19 read; historical review retained, with the scope corrections below. |

Unique mathematical diffs, proof statements, controls, checker sources and verification claims were inspected. Generated proof-map changes are not mathematical evidence. Obsolete PLAN status is not imported. No worker branch is written. Merge ancestry preserves provenance, not automatic evidence promotion.

## Zero-root and split limits: INDEPENDENT-PASS at the recorded scope

The minimizing support point is distinct from the northeast point and lies on the same signed face. Hence the face and its polynomial common root H_E are nonmonomial. On Aa-Bb=Au-Bv projection to a is injective because B>0, so C(X)=H_E(X,1) is nonmonomial. Factoring its least X-power leaves a nonconstant polynomial with nonzero constant term; it has a root in C*. The source-line input ensuring a minimizing support point is material. This does not assert C(0)!=0 or squarefreeness. The zero-root gap is closed.

For the split theorem write d=Bv-Au>0 and delta=r*d, avoiding the two packets' different delta conventions. The full fibre equation is Phi=F-p*tau^(r*d), F(X,0)=C(X)^r. For tau=sigma^e put q=ord_tau(partial_p X). Direct differentiation gives

    Phi_X * partial_p X = tau^(r*d),
    ord_sigma(dQ/dsigma) = e(q+A-B)-1.

For a multiplicity-mu root the cluster has k=r*mu roots. Compare independent parameters p,p'. The local product of k contacts has order r*d. Every contact is at most q: a nonconstant p-coefficient cannot equal a coefficient algebraic in an independent p'. Thus q>=d/mu. Because mu<=u and v>u,

    d/mu >= B*v/u-A > B-A.

The order e(q+A-B) is a positive integer; therefore Q has a finite limit. Its pullback is a Laurent series with finite principal part, not necessarily a Laurent polynomial. Separability is over C(p)((tau)); the full polar is independent of p. Hierarchical splittings are covered. No total-ramification assumption is used.

## Chau adapter and target degree

The frame caveat in referee checkpoint 19 is discharged explicitly. The source automorphism S(X,Y)=(X+Y,Y) has determinant one. Literal RNS support and the nonzero corner imply deg(P o S)=deg_Y(P o S)=r(u+v), with Y-leading coefficient 1, and deg(Q o S)=deg_Y(Q o S)=s(u+v), with coefficient beta. These are Chau 2004 Theorem 1's hypotheses. Precomposition by the proper automorphism S leaves A_f and the coprime pair (r,s) unchanged.

Chau's parameterization degrees are (m*r,m*s). If it has generic degree a onto the normalization, both degrees are a times the normalization degrees. Coprimality implies a|m. Thus the proper coordinate degrees remain (m'*r,m'*s); properness is not silently assumed.

The finite limit field has degree ell=[C(p,q_i):C(p)]<=r*mu. Its nonconstant image is a component of A_f, hence ell=m'*r. For mu=1, ell=r: all r target values are distinct in one orbit. A tau-ramified source branch would give repeated target values on its tau-conjugates, so the surviving source branches all have index one. This is an INDEPENDENT-PASS adapter to an imported theorem, not an exclusion.

Primary source checked: Nguyen Van Chau, Ann. Polon. Math. 84 (2004), Theorem 1 and source-frame discussion, arXiv:math/0305088. The rational Kummer controls, including polynomial-Q/rational-P, realize q^r=p^s. Simultaneous original-plane polynomiality remains the missing constraint.

## Coupled (2,3): two proof repairs

Scope: a simple nonzero root alpha, original oblique chart B-A=1 (in particular A=1,B=2), positive integer d=Bv-Au, r=2,s=3, homogeneous rows 1 and 2, and a polynomial Keller mate. No arbitrary-rank or repeated-root conclusion is claimed.

The raw rows are

    E_k=sum_(i+j=k) ((r*d-i)*p_i*q_j'-(s*d-j)*p_i'*q_j).

D1=2*q1-3*beta*C*p1 satisfies C*(d*C*D1'-(3*d-1)*C'*D1)=0. Its homogeneous solution is lambda*C^(3-1/d). At a simple root a nonzero rational solution is impossible for integer d>1. At d=1 the allowed solution lambda*C^2 must be retained; it contributes nothing to q1'(alpha) or the row-2 constant. With this term retained the raw row-2 constant is

    (3*beta/2)*(2*d-1)*C'(alpha)*p1(alpha)^2.

Regular q2 therefore forces p1(alpha)=0. The Laurent diagnostic would require pole coefficient 3*beta*p1(alpha)^2/(8*C'(alpha)), which is not a polynomial solution.

The second repair is essential: the earlier R20 Delta=0 formula was derived under p1(alpha)!=0. The worker and referee cannot apply that antecedent after forcing p1(alpha)=0. The following cluster-trace proof supplies the missing degenerate case.

Let S(tau)=sum_i X_i(tau) over all local fibre roots, including all tau-conjugates. The local logarithmic-derivative residue identity gives, since r*d>=2,

    [tau]S = Res_(X=alpha) X*(p1/C^2)' dX
           = -Res_(X=alpha) p1/C^2 dX.

The Weierstrass unit has no local residue. There is no transversality assumption. On every normalized fibre branch, exactness of the polynomial primitive dR=Q dP+kappa*x dy gives

    Res_gamma(x dy) = -B*e*[sigma^e]X = 0.

Summing these individual zero residues gives -B*[tau]S=0. This is the valid individual-to-trace implication, not the forbidden reverse implication. At a simple root,

    Res p1/C^2 dX = (p1'(alpha)*C'(alpha)-p1(alpha)*C''(alpha))/C'(alpha)^3.

Thus Delta=p1*C''-p1'*C'=0 also on the degenerate stratum. Combined with row 2 it proves p1'(alpha)=0. The stated double-vanishing theorem is INDEPENDENT-PASS with these repairs, at the narrow scope above. The new independent checker includes the omitted homogeneous mode and a direct degenerate split model. No higher-row or repeated-root propagation follows from this review.

## Faber: universal top theorem, associated-graded scope

For g=u+v, N=r*g, Phi_m=[(P o S)^(m/N)]_(Y>=0), the degree-m part is

    L_m=sum_(j=0)^m binom(u*m/g,j) X^j Y^(m-j).

In native coordinates its x^a*y^(m-a) coefficient is

    (-1)^(m-a) binom(u*m/g,a) binom(u*m/g-a-1,m-a).

All coefficients are nonzero for nonintegral u*m/g. For integral u*m/g the form is the single monomial x^(u*m/g)*y^(v*m/g). Set h=g/gcd(u,v), c=s*min(u,v). For 0<=m<=s*g the top form fits the Q rectangle exactly when m<=c or h|m. This is a symbolic proof for arbitrary positive u,v; the g=16 enumeration is only regression.

Precisely, the leading index of every nonzero member of the scalar Faber span intersected with the native rectangular space must be allowed. Each associated-graded piece has dimension at most one. Therefore

    dim(V_Faber intersect R_native) <= c+1+s*g/h-floor(c/h).

This leading-index theorem and dimension bound are INDEPENDENT-PASS. They do not by themselves force c_m=0 at every forbidden index in a full unfiltered sum: higher Faber modes contribute to lower homogeneous layers. A separate triangular argument is required before any coefficientwise elimination or branch-distinguishing-mode conclusion is consumed. Interpret the worker and referee's forced-zero language only in their associated-graded scope.

The low-digit quarantine and resonant/nonresonant F(P)-shear rules follow by exact index counting from the independently reviewed all-index identity. The broader claim that no sharper native support consequence exists is rejected: its proof falsifies only one candidate bound. Faber scalarity was already independently reviewed at checkpoint 17; the stale alleged high-channel contradiction is not a live gap.

## Exact replay and boundary

The following producer scripts were copied byte-for-byte, verified by Git blob hash, and actually rerun:

    python3 research/r21-coupled-ab/check_coupled.py             # 22/22 PASS
    python3 research/r22-low-faber-support/check_scalar_faber_support.py
      # 26 direct equalities, 28 parameter rows PASS
    python3 research/r22-low-faber-support/oracle_scalar_faber_support.py
      # 28 independent Fraction rows PASS
    python3 research/r22-split-cluster/check_split_cluster.py    # 4741/4741 PASS
    python3 research/r22-split-cluster/oracle_split_cluster.py   # 79/79 PASS
    python3 research/r23-frontier/check_ingest.py               # 474/474 PASS

The coupled JSON reproduces SHA256 1196144d42cc5186eb79de390b7b9ef4f9af4189937188be7242be641fc0a58a. The separate low-digit 86-check and zero-root finite suites were not rerun here. The zero-root proof itself was reconstructed.

Full repository fast gate and formal build: NOT RUN. Shell Git cannot resolve GitHub; the private snapshot workflow failed before any steps and was removed. No full-gate frozen PASS is fabricated. These limits do not alter the exact scoped replays above.

Literature corpus: repository literature database and relevant R20-R22/referee packets, plus primary Chau arXiv:math/0305088 and GGV arXiv:1605.09430. The slope-one theorem is prior art; no worldwide novelty claim is made for these adapters.

The exact terminal survivor is still a simultaneous polynomial RNS realization of a degree-r target orbit at a simple nonzero face root. No inverse or polynomial counterexample follows from this integration.
