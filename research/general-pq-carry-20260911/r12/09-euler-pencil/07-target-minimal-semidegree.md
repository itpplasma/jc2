# R12-09 continuation: target-minimal degree pair and peak-reduced nonproperness

Date: 2026-09-16
Branch: `worker/r12-09-euler-pencil-20260916`
Evidence: AUTHOR PROOF for the deductions below; the Chau parametrization theorem and Shpilrain--Yu peak-reduction proposition are quoted at their exact published scopes. Independent review pending. JC2 remains open.

## 1. Put the Keller pair in target-degree-minimal form

Target polynomial automorphisms preserve the Keller property and preserve whether the map is an automorphism. Starting from any non-linear Keller pair, repeatedly apply a target automorphism that strictly decreases

    max(deg P,deg Q),

and, at fixed maximum, the other degree. This process terminates in the positive integers. Call the resulting pair target-degree-minimal.

After a target linear change, assume

    deg P = K*d < deg Q = K*e,    gcd(d,e)=1.                    (1)

The equal-degree case cannot be minimal unless both degrees are one. Indeed the top homogeneous terms satisfy `J(P_+,Q_+)=0`; two algebraically dependent homogeneous forms of the same degree are proportional, so a target linear combination cancels the common top degree.

### Theorem 1.1

For a target-degree-minimal nonlinear Keller pair,

    1 < d < e,  gcd(d,e)=1.                                      (2)

Proof. Suppose d=1. Algebraic dependence of the top homogeneous forms gives a common homogeneous form H and nonzero constants a,b with

    P_+ = a H,
    Q_+ = b H^e.

Hence

    Q_+ = (b/a^e) P_+^e.

The elementary target automorphism

    (r,s) -> (r, s-(b/a^e)r^e)                                  (3)

replaces Q by `Q-(b/a^e)P^e` and strictly lowers its degree, contradicting minimality. Thus d>1. Since d<e and gcd(d,e)=1, e>1 automatically. QED.

This is the ordinary target degree reduction; no nonproperness theorem is needed for (2).

## 2. Chau makes the same pair control every nonproperness component

Assume now the nonproperness set is nonempty. Chau's theorem gives, for every irreducible component Gamma_i, a polynomial normalization

    nu_i(t)=(p_i(t),q_i(t))

with

    deg p_i = m_i*d,
    deg q_i = m_i*e,       m_i>=1,                               (4)

and with leading coefficients of the form

    lc(p_i)=A*C_i^d,
    lc(q_i)=B*C_i^e                                         (5)

for constants A,B determined by the original pair and a component-dependent C_i. Thus all components have the same primitive degree ratio d:e and the same common point/tangent structure at infinity.

If d=1, (5) independently shows that the SINGLE shear

    s -> s-(B/A^e) r^e                                         (6)

cancels the top normalization degree on every component simultaneously. This matches Theorem 1.1 and shows that the reducible endpoint is not a componentwise artefact.

## 3. Peak reduction: the maximal pole degree is globally minimal

Fix one component i. Put

    a=m_i*d,  b=m_i*e.

By (2), `a<b` and `a` does not divide `b`.

Shpilrain--Yu Proposition 2.2 says that for any pair `(u(t),v(t))` a decrease of the maximum degree by a sequence of elementary transformations is possible iff it is possible after peak reduction, in particular a reducible maximum admits a single elementary transformation that decreases it.

For `(p_i,q_i)` no elementary transformation decreases b:

- `p_i -> p_i + c q_i^k`, k>=2, increases the maximum;
- `q_i -> q_i + c p_i^k` can cancel the degree-b term only if `k*a=b`, impossible because a does not divide b;
- an invertible linear transformation leaves at least one coordinate with nonzero q_i coefficient and therefore leaves maximum degree b.

Consequently no sequence of elementary transformations can reduce the maximum degree. By Jung--van der Kulk every target automorphism is a product of these elementary and linear transformations. Evaluating that factorization on `(p_i,q_i)` gives exactly the corresponding sequence in C[t]^2. Therefore:

### Theorem 3.1 (peak-reduced semidegree)

For every target polynomial automorphism alpha=(u,v),

    max(deg(u o nu_i), deg(v o nu_i)) >= m_i*e.                  (7)

The original pair `(r,s)` attains equality. Hence `m_i e` is the minimal possible maximal pole degree of Gamma_i under all target coordinates.

This theorem is componentwise and unconditional once (2),(4) hold. It does NOT say that each individual coordinate has degree at least `m_i d`; cancellations can affect the smaller degree, and no such stronger assertion is used.

## 4. Weighted consequence for the Euler-coordinate obstruction

Let w_i be the generic sheet loss and put

    A0 = sum_i w_i m_i.

For a target automorphism alpha=(u,v), define as in note 05

    Sigma_u=sum_i w_i deg(u o nu_i),
    Sigma_v=sum_i w_i deg(v o nu_i).

From (7),

    Sigma_u + Sigma_v
      >= sum_i w_i max(deg(u o nu_i),deg(v o nu_i))
      >= e*A0.                                                   (8)

For a hypothetical Keller nonautomorphism, note 05 already gives separately

    Sigma_u>=mu+1,  Sigma_v>=mu+1.                               (9)

Thus every target coordinate system satisfies both (8) and (9).

The peak theorem therefore blocks a tempting escape from the Euler deficit: one cannot use a wild target automorphism to make BOTH coordinate pencils simultaneously low-complexity. At least one retains the full common-infinity scale. However (8)-(9) remain compatible with mu>1; no upper bound `e A0 <= 2 mu` is available.

## 5. Independent exclusion of geometric degree two

The finite-normalization theorem of note 06 supplies another exact consequence. Suppose the geometric degree is mu=2. Then the finite flat normalization algebra A over R=C[P,Q] has rank two. Because 2 is invertible, the trace splits

    A = R direct_sum M,

where `M=ker Tr` is projective of rank one. Since Pic(R)=0, `M=R*z` for a global element z. Thus

    A=R[z].                                                       (10)

Indeed multiplication gives `z^2=a+bz`; trace(z)=0 forces b=0 after the trace-zero choice, so z satisfies a monic quadratic equation over R. Hence X=Spec A is a hypersurface and has trivial canonical module.

By note 06, a Keller nonautomorphism requires a nonzero effective canonical boundary class. Therefore:

### Corollary 5.1

A plane Keller map of geometric degree two is a polynomial automorphism. A hypothetical counterexample has

    mu>=3.                                                        (11)

This rederives the R12-08 lower bound by a different mechanism: rank-two finite-flat normalization is automatically monogenic, whereas a bad Keller normalization cannot be monogenic.

## 6. Exact status of the coordinate-drop route

After this reduction, a hypothetical counterexample may be assumed to satisfy simultaneously

    1<d<e, gcd(d,e)=1,
    deg nu_i=(m_i d,m_i e) for every nonproperness component,
    max(deg(u o nu_i),deg(v o nu_i))>=m_i e for every target automorphism,
    Sigma_u>=mu+1 for every target coordinate u,
    mu>=3.                                                        (12)

Thus the remaining coordinate-pencils producer cannot be a further elementary/Jung degree reduction: that orbit is already at its peak-reduced minimum. A successful continuation must either

1. extract an upper bound on one Sigma_u from the Keller/source marks;
2. use the full ramification character/canonical vector rather than pole degrees; or
3. leave the target-automorphism orbit and use a different family (for example a source-side or compactified pencil).

This is a genuine stopping theorem for one mechanism, not a stopping point for the mission.

## Quoted literature

- Nguyen Van Chau, *Non-proper value set and the Jacobian condition*, Ann. Polon. Math. 84 (2004), 203--210: common primitive degree ratio and leading coefficients of polynomial parametrizations of nonproperness components.
- V. Shpilrain and J.-T. Yu, *Peak reduction technique in commutative algebra*, arXiv:math/9912156, Proposition 2.2: a reducible maximum degree in C[t]^2 admits a peak-reduced elementary descent; together with Jung--van der Kulk this controls target automorphisms.
