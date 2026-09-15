# R8-4: origin-row trace restrictions on many-point divisors

**Hypotheses and scope.** Over C, let q be monic of degree d>=4, q(0)=m,
q'(0)=0, deg A=2d, A(0)=-m^2/4, A'(0)=b, and c=[y^2]A, with bc!=0.
The target is the FULL corrected normalized equation E=0 below, at BOTH
roots of F_d(a) and BOTH m strata. Every new numbered result is **AUTHOR
PROOF, not independently reviewed**. The uniform bc!=0 exclusion remains
OPEN. The geometric exclusion in Section 2 has the explicitly narrower
hypothesis m=0; it includes arbitrarily many simple roots and requires
neither reality nor a leading-root choice.

Base: main 5d318ba7f4a2e9122596464bc1573449ae78a9a3.
Branch: worker/r8-bc-many-point-gpt-6-astra-pro-20260916.

## 1. Contract, provenance, and an important notation collision

All references below are relative to this directory. Read AGENTS.md,
PLAN.md, packets/preamble.md, the worker-branch list and the handoffs
available on main before committing. The handoffs directory at this base
contained only r7-global-connection-square-class-astra-20260915.md. That
handoff concerns m=c=0; no result of its active lane is duplicated here.

Sources used at their stated scopes:

- [R3] r3-resj-uniform-astra-20260914.md, Lemmas 1-2.
- [D5] r5-artin-different-astra-20260914.md and its Opus review.
- [B6] r6-bc-nonzero-gpt-6-astra-pro-20260915.md and its Opus review.
- [A3] r3-resj-uniform-gpt-6-astra-pro-A-20260914.md, Theorems 2 and 4.
- [M5] r5-resj-miner-astra-20260914.md, Sections 1-3.
- [R7A] r7-bc-squarefree-gpt-6-astra-pro-20260915.md.
- [R7S] r7-bc-squarefree-gpt-5-6-sol-20260915.md.
- [T9] t9-route-b-sector-cas-20260914.md, fixed-degree computations only.

The two R7 notes are marked AUTHOR PROOF in their files. No r7-bc or
squarefree review was present in the reviews directory listing at this
base; no independent review of them is asserted here. Their negative
trace/Mason controls are not being relabelled as new results.

Use the original square, not a surrogate residual:

    B=mq/4-by/6,
    E=6(A-q^2/4+B)^2-4yAA'-6B^2+byq^2+mc y^2q+2bc y^3,
    F_d(a)=(6-8d)a^2-3a+3/8, a=lc(A).

Equivalently, with L=3q^2-3mq+2by,

    V=3q^4/8-3mq^3/4+3byq^2/2+mc y^2q+2bc y^3,
    M=4yA'-6A+L, E=V-AM.

**Do not identify two different variables named c.** In [M5], the free
variable c in K[q1,...,q_(d-2),c] is q(0)=m, of weight d. In this note
and the geometric Route B notes, c=[y^2]A has weight 2d-2. In [M5]'s
notation it is the derived coefficient a_(2d-2). Thus the geometric
sector is b*a_(2d-2)!=0, NOT b*c_res!=0. Its m=0 part is on c_res=0.
Any saturation by c_res alone would omit a requested stratum.

In the exact presentation, R_e=[y^(4d-e)]E after the descending solver.
The origin row used below is R_(4d-4), not the smallest-weight row R_(2d).

## 2. A trace-quadratic half-plane exclusion that sees simple roots

### Lemma 2.1: a homogeneous quadratic cannot vanish in a half-plane

For N>=1 and real beta>1 put

    Q_beta(z)=beta*(sum_i z_i)^2-sum_i z_i^2.

If nonzero complex numbers z_i lie in a common CLOSED half-plane through
zero, with at least one point off its boundary line, then Q_beta(z)!=0.
Consequently Q_beta(z)=0 implies that zero belongs to the RELATIVE
INTERIOR of the convex hull of the z_i.

Proof. Rotate the half-plane to Im z>=0; homogeneity preserves vanishing.
Write z=x+i v, v_i>=0, v!=0. The real symmetric matrix of Q_beta is
H=beta*11^T-I, with eigenvalues beta*N-1>0 and -1 (N-1 times).
Moreover Q_beta(v)>= (beta-1)*(sum v_i)^2>0. If Q_beta(z)=0, its
imaginary part says x^T H v=0. The H-orthogonal complement of a vector
of positive H-square is negative definite, so Q_beta(x)<=0, whereas
its real part requires Q_beta(x)=Q_beta(v)>0, a contradiction.

For completeness, the negative-definiteness assertion follows without
an imported theorem. In the decomposition along 1/sqrt(N), write
H=diag(h,-I), h=beta*N-1, v=(v0,v_perp). The positive square gives
||v_perp||<sqrt(h)*|v0|. Orthogonality gives
h*x0*v0=x_perp dot v_perp. Cauchy-Schwarz then gives
sqrt(h)*|x0|<||x_perp|| for nonzero x, hence x^T H x<0.
A separating line proves the convex-hull consequence, including its
relative-interior boundary qualification. QED.

This is an elementary quadratic stability argument. The general theory
of Lorentzian polynomials is background only (Branden-Huh, Annals of
Mathematics 192 (2020), 821-891, arXiv:1902.03719); nothing from that
paper is needed in the proof above.

### Theorem 2.2: the first residual origin row forces angular spread

Assume m=0, b*c!=0, q(0)=q'(0)=0, A(0)=0, A'(0)=b,
[y^2]A=c, and [y^4]E=0. Write D=A/y, and list its nonzero roots
alpha_1,...,alpha_N WITH MULTIPLICITY. There is no assumption that D is
squarefree, nor that E's other rows vanish. Then

    0 is in relint(conv{alpha_1,...,alpha_N}).                 (2.1)

In particular there is NO full solution whose nonzero A roots lie in a
closed half-plane through zero with at least one root off the boundary
line. Arbitrarily many distinct simple roots are covered. For a
noncollinear root set, zero must be in its two-dimensional interior.
Both leading roots are retained because no leading coefficient is used.

Proof. Put A=by+cy^2+a3*y^3+O(y^4). Expanding the ORIGINAL square gives

    [y^4]E=-6*b*a3-2*c^2,
    a3=-c^2/(3b).                                          (2.2)

Let z_i=-1/alpha_i. Since

    D(y)/b=prod_i(1+z_i*y)=1+(c/b)y+(a3/b)y^2+...,

Newton's identities give

    s1=sum z_i=c/b,
    s2=sum z_i^2=(5/3)*(c/b)^2,
    Q_(5/3)(z)=0.                                          (2.3)

Lemma 2.1 forces zero into the relative interior of their convex hull.
Inversion alpha -> -1/alpha is conjugation followed by a fixed rotation
and a positive scaling separately at each nonzero point. It preserves
existence of a separating half-plane through zero (and whether a point
lies strictly inside it). This proves (2.1). QED.

For the finite algebra R=C[y]/(D), including the nonreduced case, put
T= multiplication by -y^(-1). The same identity is

    3 Tr_R(T^2)=5 (Tr_R T)^2.                              (2.4)

Tr counts each eigenvalue with its algebraic multiplicity. On [R3]'s
primitive algebra C[t]/(a_*), T=-f(t)^(-1), where

    G=2m-4bt-(8mc/3)t^2-(16bc/3)t^3, f=tG.

The denominators are units by gcd(a_*,tG)=1. No derivative of an equality
in a quotient, no division by f', and no positivity of a complex trace
has been used. The nonzero-trace conclusion is geometric and conditional,
not a claim that a nondegenerate trace form has a positive scalar trace.

### What this does and does not close

This closes an all-degree, many-simple-root sector that the multiplicity
budgets do not see: every divisor supported in such a half-plane is
excluded already by a SINGLE residual origin row. It does not say that
an arbitrary complex divisor lies in a half-plane. Divisors surrounding
zero are not excluded. The m!=0 stratum is retained in the terminal
contract but is not covered by Theorem 2.2.

## 5. Combined theorem, review update, and reproducible checkpoint

Read this note with the two continuation files:

- `r8-bc-many-point-higher-traces-gpt-6-astra-pro-20260916.md`:
  Lemma 3.1 (reality descent and uniqueness for BOTH m strata),
  Theorem 3.2 (the full m=0 collinear-divisor exclusion), Theorem 3.3
  (squared-root angular obstruction when ord_0 q>=3), and the explicit
  m!=0 partial-row control.
- `r8-bc-many-point-projective-control-gpt-6-astra-pro-20260916.md`:
  Theorem 4.1 (the marked projective inverse-root translation cannot
  preserve even E_4=E_5=0 for any nonzero translation parameter).

**Corollary 5.1 (AUTHOR PROOF).** For a FULL normalized m=0, bc!=0
solution, every d>=4 and BOTH leading roots, zero must lie in the
TWO-DIMENSIONAL INTERIOR of the convex hull of the roots of D=A/y.
There is no squarefreeness assumption. If ord_0 q>=3, zero also lies
in the relative interior of the convex hull of the squared roots.

Proof. Theorem 2.2 places zero in the relative interior of the first
convex hull. A hull of dimension zero or one would put all roots on a
line through zero; continuation Theorem 3.2 excludes exactly that case.
The hull therefore has dimension two. The squared-root assertion is
continuation Theorem 3.3. QED.

This is an EXCLUSION of all non-surrounding-origin m=0 divisors, not a
proof that the surrounding-origin sector is empty. Arbitrarily many
simple roots are allowed on either side of that distinction. No
reduction of complex configurations to real ones is claimed.

### Review and base reconciliation

During this run main advanced to
`4a98d94ac3fbdbed7f4b4995c687e3870386e9bc`. Its newly available review
`controller-uniform/reviews/r7-route-b-lanes-opus.md` was read at that
exact commit. It independently CONDITIONAL-PASSes [R7A, Theorem 3]
(real m=0, c>0, A|V) at the precise scope used in continuation Theorem
3.2, and the R7 trace/Mason controls at their stated scopes. This
updates the initial-read provenance in Section 1; it does NOT review
or promote any new R8 result.

The eight intervening main commits had no changes in the four new
worker paths. Main was reconciled by their exact disjoint tree union,
with both parents retained, in worker merge commit
`edb71beaa10759f3cd557deaa18961f8b2f8eedb`. No main/max ref was changed.

### Checker and hostile controls

Run from the repository root:

    python3 research/general-pq-carry-20260911/check_r8_bc_many_point.py

Actual local replay: **203 PASS, 0 FAIL, 0.658 seconds** (55-second hard
cap). The checker has no repository imports or external CAS dependency.
It computes all load-bearing row identities from the ORIGINAL square,
then computes traces independently with quotient multiplication matrices.
It checks both leading roots (including the rational splitting at d=12),
nonreduced trace multiplicities, the ambient primitive parametrization,
the depressed-quartic and projective-action identities, and exact
squarefree controls with E_4=E_5=E_6=0 but E_7=368/63!=0. Those controls
explicitly FAIL a high row, and are not asserted to solve the descending
presentation. The all-degree claims use the written proofs, not a scan.

The automorphism bracket, Jacobian-zero composition and Abhyankar
bracket are computed directly. The completion f+alpha*w, Max finite-row,
(32,48) near-Keller and extreme-row examples are SCOPE-ONLY controls:
no verified map from them into the normalized (q,A) problem is asserted,
and none is fed into a divisor theorem. They are NOT counted among the
203 executed checks. No perfect-power, polynomial-descent, root-cover,
or finite-prefix-to-full-system implication is used.

The repository-wide gate and an independent R8 referee have NOT been
run. The new results remain AUTHOR PROOF. No fixed-degree CAS result
has been recomputed or promoted here.

### Exact remaining FIRST GAP

The unrestricted R8-4 target is NOT proved. What remains is a consequence
of the complete residual system incompatible with (i) general complex
surrounding-origin configurations when m=0, and (ii) the general complex
many-point/squarefree sector when m!=0. The origin moments here do not
supply that contradiction. In particular, c!=0 alone does not make an
arbitrary scalar trace nonzero, and no row has been proved to contradict
squarefreeness on the entire high-row locus. The previously reviewed
R7 direct-trace and Mason controls remain valid and are cited rather
than repeated. The handoff records these scope boundaries explicitly.
