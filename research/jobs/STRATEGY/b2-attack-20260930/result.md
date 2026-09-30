# B2 attack: matching lemma, parity rigidity, and the exact remaining lemma

30 September 2026. Continuation of `../stafford-transfer-20260930/advisory.md`.
The 1 October independent Luna MAX audit repairs Lemma M(c) and supports
Theorems P, L and Q1 within their stated scopes; see
`review-luna-max-20261001/review.md` and `matching-repair.md`.
The original reviewed input is preserved at main commit `a5adb2f0a`.
**B2, (Res_j) and JC2 remain OPEN.**

**Outcome in one paragraph.** Polynomial matching is exact after the
negative-resonance repair. By itself it
reduces nothing, so I pivoted to a parity mechanism. That mechanism proves,
for every degree, that the homogeneous (mu=0) GGV equation has only the
trivial polynomial solution. A weighted linearization then proves that every
unknown of weight at least d-1 is rigid, including mu2 and mu0. Together these
reduce B2 to one uniform statement, **q-rigidity**: the intermediate
coefficients of q1 vanish. Theorem Q1 below shows that q-rigidity implies B2.
New exact computations support q-rigidity and the stronger statements through
d=7. They also show that the coupling q1(0)=mu3 is necessary. q-rigidity
itself is not proved.

## 0. The equation

Keep the notation of `docs/b16-proof/b16-proof.md` section 3.1. The unknowns
are q1 in C[y], monic of degree d >= 2, A in C[y], and constants mu0..mu3. The
equation is A*M = V, with the GGV initial conditions (IC):

    q1(0)=mu3, q1'(0)=0, A(0)=-mu3^2/4, A'(0)=mu2, mu3 A''(0)=-6mu1.

Put u = -q1/2 and g(Z) = Z^4 + mu3 Z^3 + mu2 y Z^2 + mu1 y^2 Z + mu0 y^3,
where g is a quartic in Z whose coefficients depend on y.

**Lemma N (normal forms; exact identities).**

    A*M - V = A(4yA' - 6A + g''(u)) - 6g(u),
    4yAA' = 6A^2 - g''(u)A + 6g(u) = 6(A - T)^2 - R,
    T = g''(u)/12,   R = (g''(u)^2 - 144 g(u))/24
      = (3mu3^2/2 - 4mu2 y)u^2 + (mu3 mu2 y - 6mu1 y^2)u + mu2^2 y^2/6 - 6mu0 y^3.

R vanishes identically exactly when g is a fourth power, and
deg_y R = 2d+1 exactly when mu2 != 0.

**Lemma I (involution form; exact).** Let iota be the fibre involution
x -> -x - q1(y)/y. It fixes y and Q = x^2 y + x q1 + q0, and in the chart
X = xy + q1/2 it acts as X -> -X. Write P^- = X(X^2+A)/y^2 and
Q = (X^2+D0)/y, and let f^+ be the iota-even part of
f = x^4 y + mu3 x^3 + mu2 x^2 + mu1 x + mu0. Then J(P^-,Q) = f^+ is
equivalent to the two GGV rows X^0 and X^2. Eliminating D0 from these rows
gives exactly the ODE. So B2 is a statement about the iota-odd part of P
on the hyperelliptic Q-pencil.

## 1. Matching lemma at infinity (AUTHOR PROOF)

Let lambda be a root of (8d-6)lambda^2 + 3lambda - 3/8 = 0, the leading
coefficient of A.

**Lemma M.** Fix q1, mu and lambda. Then:

(a) In the formal Laurent solution A = sum_{j <= 2d} a_j y^j with
    a_{2d} = lambda, row 2d+j of A*M - V contains a_j linearly with
    coefficient -(12lambda - 3 - 4lambda(2d+j)) = 3/(8lambda) + lambda(4j-6).
    All other terms are earlier coefficients and data.

(b) This coefficient vanishes with j >= 0 only at (d, lambda, j) = (3, -1/4, 0).
    For lambda irrational this is immediate. For 3d = 9r^2 the resonant index
    is j = 6r - 6r^2 <= 0 or j = -2d - 6r, and j = 0 forces r = 1. The
    exhaustive check covers d <= 2000.

(c) For polynomial A, determine a_j in descending order j=2d-1,...,0
    using (a). In the sole nonnegative resonance (3,-1/4,0), require
    compatibility of row 2d and impose a_0=-mu3^2/4. After these rows,
    A*M-V has degree at most 2d-1. Every remaining polynomial row must
    vanish, and every initial condition must hold. These requirements are
    necessary and sufficient. Formal Laurent uniqueness and a finite
    negative-tail termination test are false; `matching-repair.md` gives
    an exact counterexample at (d,lambda,j)=(3,1/12,-12).

(d) Weights. Give y weight 1, a_j weight 2d-j, and q_i (the coefficient of
    y^i in q1) weight d-i. Give mu3, mu2, mu1, mu0 the weights d, 2d-1, 3d-2,
    4d-3. Every row is weighted homogeneous. The nonnegative coefficients
    forced by nonresonant matching are weighted polynomials of their
    assigned weights. mu2 first enters at a_1, mu1 at a_{2-d} and mu0
    at a_{3-2d}.

(e) At y=0 the coupling q1(0)=mu3 gives g''(u(0),0) = 0 and A(0) = ±mu3^2/4.
    The recursion there has coefficient (4k-12)A(0); its unique resonance
    is k=3 when mu3!=0. When mu3=0 that coefficient vanishes at every k.
    Row y^3 is 2(a2 mu2 - 3mu0) = 0, and **mu0 enters the equation at
    y=0 only in this resonant row.**

The resonance at infinity sits exactly where the one nontrivial family lives:
d=3, lambda=-1/4, q1 = y^3 + mu3, A = -q1^2/4. It is the only solution
with mu3 != 0 for d <= 5 (exact).

## 2. Pivot: the parity mechanism (AUTHOR PROOF, all d)

**Theorem P (mu=0 rigidity).** Let q1 be monic of degree d >= 1 and A != 0,
with A(4yA' - 6A + 3q1^2) = (3/8)q1^4. Then q1 = y^d and A = lambda y^(2d).
No initial conditions are used.

*Proof.* The equation is equivalent to 4yAA' = (3/8)(q1^2 - 4A)^2. If A' were
0, then q1^2 = 4A would be constant, which contradicts d >= 1. Let y0 != 0 be
a root of A of multiplicity k >= 1. Then ord_{y0}(4yAA') = 2k-1 is odd. The
right-hand side is a nonzero constant times a square, so its order is even.
Hence A = c y^m. Then (q1^2 - 4c y^m)^2 = (32/3)m c^2 y^(2m), so
q1^2 = (4c + eps) y^m with eps^2 = (32/3)m c^2. Monicity gives m = 2d,
q1 = y^d and 4c + eps = 1. The last condition is equivalent to the leading
equation for c. ∎

**Corollary.** On the full GGV system with mu3 = 0: if mu2 = 0 then all mu
vanish, since mu1 = 0 by IC and mu0 = a2 mu2/3 = 0 by row y^3. The solution
is then the trivial one q1 = y^d, A = lambda y^(2d).

**Theorem L (first-order rigidity; AUTHOR PROOF, all d).** Linearize at the
trivial solution (q1 = y^d, A = lambda y^(2d), mu = 0). Let alpha_j be the
variation of a_j and beta_i the variation of q_i. Row n of the linearized
system is

    [2d<=n<4d] (3/(8lambda) + lambda(4(n-2d)-6)) alpha_(n-2d)
    + [3d<=n<4d] (6lambda - 3/2) beta_(n-3d)
    + [n=3d](-3lambda+3/4) dmu3 + [n=2d+1](2lambda-3/2) dmu2
    + [n=d+2] 3 dmu1 + [n=3] (-6) dmu0.

With the IC alpha_1 = dmu2, the coefficient of dmu2 is
(3 - 12lambda)/(8lambda) != 0. Consider the weight-w block of the linear
system. It is injective for every weight w >= d-1, with one exception: at
w = d, mu3 pairs with alpha_d. For 1 <= w <= d-2 the kernel is exactly one
line, which pairs the q1-coefficient of weight w with its A-partner.

The equations are weighted homogeneous. So at the smallest weight carrying a
nonzero unknown, only the linear part matters, and products of lower
unknowns vanish. This proves:

**Theorem Q1 (AUTHOR PROOF, all d).** If q1 = y^d + mu3 (no intermediate
coefficients), every solution of the full GGV system has mu2 = mu0 = 0.

*Proof.* Every unknown of weight < d vanishes: q-intermediates by hypothesis,
their A-partners by injectivity. At weights d+1..2d-1 the smallest possible
product weight is 2d, so the equations there are linear. Hence the
A-coefficients in weights d+1..2d-1 vanish and
mu2 = 0. Then mu0 = a2 mu2/3 = 0 by row y^3. ∎

## 3. The remaining uniform lemma

**q-rigidity (OPEN).** Every polynomial solution of the full GGV system has
q1 = y^d + mu3.

By Theorem Q1, q-rigidity implies B2. That gives B != 16 and then B > 20, all
conditional on the quoted GGV reduction B1.

After Theorem L the only genuine constraints are the 2d-2 purely nonlinear
tail rows, with weights 2d+1..4d except 3d-2 and 4d-3. They act on d-1
moduli: the q1-intermediates, of weights 1..d-2, and mu3. Theorem P shows
these rows have only the trivial common zero on the mu=0 slice. Two facts
make any proof delicate:

- **The coupling is essential.** If q1(0) and mu3 are decoupled, there are
  solutions with mu2 != 0 at d=2 and d=3. These are exact msolve
  non-emptiness results.
- **Without the IC, the pure ODE has nontrivial solutions for every d.** An
  exact family is A = kappa u^2 with u = c y^d + mu3/(kappa-1) and
  3(kappa-1)^2 = 4d kappa^2. It has mu2 = mu1 = mu0 = 0. The IC select only
  kappa = -1, which forces d = 3. Any proof of q-rigidity must therefore use
  the IC at y=0 together with the resonance in Lemma M(e).

## 4. Exact computations (msolve 0.6.5 and Singular 4.3.2; char 0)

"Empty" means msolve returned the unit ideal after a Rabinowitsch variable
for the tested coordinate was added.

| System | d | Result |
|---|---|---|
| Full GGV, mu3=0 and mu3=1 | 3..6 | no solution with mu2 != 0, none with mu1 != 0 |
| Full GGV, mu3=0 | 7 | no solution with mu2 != 0 or mu1 != 0 |
| Full GGV, mu3=1 | 4, 5 | no solution at all |
| Full GGV, mu3=1 | 3 | exactly one: q1 = y^3+1, A = -(1+y^3)^2/4 |
| Full GGV, radical of the eliminated mu-ideal (Singular) | 2, 3 (both branches), 4 (mu3=0) | (mu0, mu1, mu2) |
| ODE with only q1 monic, q1(0)=mu3 (no A-IC, no q1'(0)=0) | 3, 4, 5 | mu2 = 0 forced |
| same | 2 | mu2 != 0 occurs (so the IC are needed at d=2) |
| same | 3 | mu0 != 0 occurs (so row y^3 with the IC is needed) |
| q1(0) and mu3 decoupled | 2, 3 | mu2 != 0 occurs |

At d=3, mu3=1, the full GGV system with the IC has no solution with mu0 != 0.
Together with the rest of the table, this is consistent with the stronger
classification: every solution is either trivial or the d=3 family. The generators
are in `compute/`, and the raw msolve verdicts are in `compute/*.log`. `verify_b2.py` checks Lemmas N and I, the Lemma M coefficient and
resonance set, Theorem L's linearization rows for d=3..7, the mu=0 identity
behind Theorem P, and the kappa-family.

## 5. Next steps, in order

1. **q-rigidity in the mu3=0 branch.** Assume mu2 != 0 and let the smallest
   nonzero q-intermediate have weight w0 <= d-2. Follow its quadratic
   interaction up to the first tail row, and try to extend Theorem P's
   parity argument to the double cover s^2 = R/6. That cover is branched at
   infinity exactly when mu2 != 0 (Lemma N), so a counting argument on it is
   the natural generalization.
2. **Branch mu3 != 0.** Classify the factored case, where 6A^2 - g''A + 6g
   splits as 6(A - u^2)(A - u(u+mu3)). The IC should force d = 3.
3. **Review and formalization.** Send Theorems P, Q1 and L to independent
   review. Theorem P is short enough to formalize in `jc2-formal`.
