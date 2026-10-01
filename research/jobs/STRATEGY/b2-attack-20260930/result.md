# B2 attack: matching lemma, parity rigidity, and the exact remaining lemma

30 September 2026. Continuation of `../stafford-transfer-20260930/advisory.md`.
<<<<<<< HEAD
The 1 October independent Luna MAX audit repairs Lemma M(c) and supports
Theorems P, L and Q1 within their stated scopes; see
`review-luna-max-20261001/review.md` and `matching-repair.md`.
The original reviewed input is preserved at main commit `a5adb2f0a`.
**B2, (Res_j) and JC2 remain OPEN.**
=======
AUTHOR PROOFS below are pending independent review. No proof-graph or
queue change. **B2, (Res_j) and JC2 remain OPEN.** An independent adversarial review
(fresh context, own sympy/msolve checks; summarized in section 6) passed
Lemmas N, I and S and Theorems P, L, Q1 and the reduction; Lemma M was
repaired as marked. Theorem C was added after that review.
>>>>>>> 42ee99f3d (Classify GGV solutions modulo q-rigidity and record independent review)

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

<<<<<<< HEAD
(c) For polynomial A, determine a_j in descending order j=2d-1,...,0
    using (a). In the sole nonnegative resonance (3,-1/4,0), require
    compatibility of row 2d and impose a_0=-mu3^2/4. After these rows,
    A*M-V has degree at most 2d-1. Every remaining polynomial row must
    vanish, and every initial condition must hold. These requirements are
    necessary and sufficient. Formal Laurent uniqueness and a finite
    negative-tail termination test are false; `matching-repair.md` gives
    an exact counterexample at (d,lambda,j)=(3,1/12,-12).
=======
(c) Hence rows 4d-1 down to 2d determine a_{2d-1}, ..., a_0 uniquely from
    (q1, mu, lambda). At (3, -1/4), a_0 is instead fixed by the IC
    a_0 = -mu3^2/4. A polynomial solution with leading coefficient lambda
    exists iff the remaining rows 2d-1, ..., 0 vanish for this A. Degree
    < 2d is impossible, because the term (3/8)y^(4d) of V must be matched. [Repaired
    after independent review: an earlier version phrased (c) through a
    formal Laurent tail. That tail has resonances at negative indices, for
    example d=12, lambda=-1/12, j=-12, so its uniqueness and termination
    claim was false. Nothing below uses the tail.]
>>>>>>> 42ee99f3d (Classify GGV solutions modulo q-rigidity and record independent review)

(d) Weights. Give y weight 1, a_j weight 2d-j, and q_i (the coefficient of
    y^i in q1) weight d-i. Give mu3, mu2, mu1, mu0 the weights d, 2d-1, 3d-2,
    4d-3. Every row is weighted homogeneous. The nonnegative coefficients
    forced by nonresonant matching are weighted polynomials of their
    assigned weights. mu2 first enters at a_1, mu1 at a_{2-d} and mu0
    at a_{3-2d}.

<<<<<<< HEAD
(e) At y=0 the coupling q1(0)=mu3 gives g''(u(0),0) = 0 and A(0) = ±mu3^2/4.
    The recursion there has coefficient (4k-12)A(0); its unique resonance
    is k=3 when mu3!=0. When mu3=0 that coefficient vanishes at every k.
    Row y^3 is 2(a2 mu2 - 3mu0) = 0, and **mu0 enters the equation at
    y=0 only in this resonant row.**
=======
(e) Assume mu3 != 0. At y=0 the coupling q1(0)=mu3 gives g''(u(0),0) = 0 and A(0) = ±mu3^2/4.
    The recursion there has coefficient (4k-12)A(0), so its unique resonance
    is k=3. Under the IC q1'(0)=0, A(0)=-mu3^2/4 and A'(0)=mu2, row y^3 is
    2(a2 mu2 - 3mu0) = 0; this identity also holds when mu3=0. **mu0 enters
    the equation at y=0 only in this resonant row.** When mu3 = 0 the
    recursion at y=0 degenerates instead.
>>>>>>> 42ee99f3d (Classify GGV solutions modulo q-rigidity and record independent review)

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

*Proof.* The only IC used are a_1 = mu2 and q1'(0) = 0. Every unknown of weight < d vanishes: q-intermediates by hypothesis,
their A-partners by injectivity. At weights d+1..2d-1 the smallest possible
product weight is 2d, so the equations there are linear. Hence the
A-coefficients in weights d+1..2d-1 vanish and
mu2 = 0. Then mu0 = a2 mu2/3 = 0 by row y^3. ∎

## 2b. Classification modulo q-rigidity, and equivalent forms (AUTHOR PROOFS)

**Lemma S (perfect-square form; exact).** With N = u^2 + mu3 u/2 - A,

    A*M - V = -6 (N^2 - M_S),
    M_S = (y/3) A (2A' + mu2) + (mu3^2/4 - mu2 y) u^2 - mu1 y^2 u - mu0 y^3.

So every solution makes M_S a perfect square. At mu=0 this is Theorem P's
identity. When mu3 = mu1 = 0 the quartic in u behind this identity is even,
and the condition splits into two nested square conditions.

**Theorem C (classification modulo q-rigidity).** Let d >= 3 and suppose
q1 = y^d + mu3. (For d = 2, q1'(0)=0 already forces q1 = y^2 + mu3, and the
exact computation of section 4 shows only the trivial solution.)
Then every solution of the full GGV system is either the trivial solution
(mu=0, q1=y^d, A=lambda y^(2d)) or the d=3 family
(q1 = y^3+mu3, A = -q1^2/4, mu2=mu1=mu0=0).

*Proof.* Theorem Q1 gives mu2 = mu0 = 0. For mu1 (weight 3d-2), row d+2 is
3mu1 plus products of total weight 3d-2. Theorem Q1's proof shows every
unknown of weight in (0,2d) other than mu3 and alpha_d vanishes. The only
products of weight 3d-2 built from mu3, alpha_d and unknowns of weight >= 2d
would need a factor of weight d-2 or 2d-2, and both lie in the vanishing
ranges when d >= 3. So mu1 = 0.

If mu3 = 0, then mu = 0 and Theorem P gives the trivial solution.

If mu3 != 0, normalize mu3 = 1. For zeta^d = 1, A(zeta y) solves the same
equation with the same u, mu and leading coefficient lambda. By Lemma M(c) it
equals A(y). At (d, lambda) = (3, -1/4) the free coefficient a_0 is fixed by
the IC, so uniqueness still holds. Hence A = alpha s^2 + beta s - 1/4 with
s = y^d. The ODE becomes the identity

    4 d s A A_s = 6 (A - u^2)(A - u(u+1)),   u = -(1+s)/2.

Its s^0 coefficient gives beta(d-3) = 0. If d != 3, then beta = 0, the s^2
coefficient forces alpha = 1/4, and the s^3 coefficient becomes d/2 = 0, a
contradiction. If d = 3, the coefficient equations have the unique solution
alpha = -1/4, beta = -1/2 (the root alpha = 1/12 fails the s^1 equation). ∎

**Proposition R (equivalent forms of q-rigidity).**

(i) *Isolated point, branch mu3 = 0.* Every coordinate has positive weight,
so the weight torus contracts every solution to the trivial solution x*.
Hence q-rigidity, and with it B2, in this branch is equivalent to x* being
an isolated point of the solution set. That is a formal-deformation
question at x*. Its tangent space is spanned by the q1-intermediate
directions (Theorem L).

(ii) *Finite symmetry.* Normalize mu3 = 1. The residual group mu_d acts by
q_i -> z^(-i) q_i, mu2 -> z^(-1) mu2, mu1 -> z^(-2) mu1 and
mu0 -> z^(-3) mu0, and it fixes lambda. A fixed solution is q-rigid.
In branch mu3 = 0, normalize mu2 = 1: mu_{2d-1} acts and fixed solutions are
trivial. Hence q-rigidity is equivalent to every solution being fixed by
this residual finite group. It would follow, for instance, from uniqueness of
the solution for each lambda.

## 2c. Branch mu3 = 0 reduces to one polynomial (Lemma S); its spectral structure

The reduction was found by a dedicated prover pass and re-verified here
(`verify_b2.py`, section 9).

**Lemma R (exact).** Take branch mu3 = 0. The IC give mu1 = 0. Normalize
mu2 = 1 by the torus, and put s = u^2 and N = s - A. Then

    A*M - V = 6 E,   E := (2/3) y A (A' - 1) - N(N + y) - mu0 y^3,
    3y^2 + 8y A (A' - 1) - 12 mu0 y^3 - 3 Omega^2 = 12 E,   Omega := 2A - y - 2s.

Row y^3 gives 3mu0 = a2 = A''(0)/2.

**Lemma S (OPEN; single polynomial).** Let B in C[y] with B(0) = 1 and
b1 = B'(0). If

    W(B) := 1/4 + (2/3) B (B - 1 + yB') - (1/3) b1 y

is the square of a polynomial, then B = 1. Equivalently, with A = yB: if
3y^2 + 8yA(A'-1) - 4a2 y^3 is 3 times a square, then A = y.

**Proposition (Lemma S implies B2 in branch mu3=0).** Suppose a solution
has mu3 = 0 and mu2 != 0. Normalize mu2 = 1. Then A(0) = 0, A'(0) = 1 and
4a2 = 12mu0, and Lemma R exhibits the required square, with Omega = yω.
Lemma S then forces A = y, which contradicts deg A = 2d >= 4. So mu2 = 0.
Row y^3 then gives mu0 = 0, and Theorem P gives the trivial solution. ∎

Lemma S involves no u, no q1 and no mu. Its only remaining content is
whether one explicit expression in a single polynomial B can be a perfect
square.

**The p-family and a no-go.** Replace 2/3 by a parameter p. The y^2-row
condition s = O(y^3) then fixes the linear term:

    W_p(B) := 1/4 + p B (B - 1 + yB') - (2p - 1) b1 y.

Call p *exceptional* if W_p(B) is a square for some B != 1. Two facts:

- The lemma is false for exceptional p. For example, at p = 12/25 there is
  the family A = y - 25t y^2 + (625/6) t^2 y^3, verified exactly. A proof
  must therefore use the value 2/3, not only parity-type structure, since
  Theorem P's mechanism does not depend on p.
- Exact exceptional sets (Singular elimination; deg B = n-1, scaling
  normalized):

| n | b1 = 1 | b1 = 0 |
|---|---|---|
| 2 | 1/2 | - |
| 3 | 1/2, 12/25 | 1/3 |
| 4 | 1/2, 12/25, roots of 512656p^3 - 659620p^2 + 279356p - 38809 (0.3328; 0.4769 ± 0.0022i) | 1/3, 1/4 |
| 5 | the above plus 8 octic roots, all with \|p\| < 0.48 | 1/3, 1/4, 1/5, 16/45 |

- *Monomial family (exact).* B = 1 + b y^j is a solution iff p = 1/(j+1).
  For j = 1 this is p = 1/2 with A = y + y^2.

**Spectral conjecture (OPEN).** Every exceptional p satisfies 0 < |p| <= 1/2.
Equality holds only for the degree-2 solution A = y + y^2.

The conjecture implies Lemma S, since 2/3 > 1/2, and with it B2 and
q-rigidity in branch mu3 = 0. It holds for every computed degree (n <= 5).
The threshold 1/2 is where the linear term (2p-1)b1 y vanishes. In generating
form, with B = 1 + beta and omega = 1/2 + psi, the equation is

    psi + psi^2 = p(theta+1)beta + (p/2)(theta+2)beta^2 - (2p-1) b1 y,   theta = y d/dy.

**The true branch appears p-independent** (reported by the prover pass; not
re-run in this note). Keeping s = u^2 with u = O(y^2), the
full mu3 = 0 system has no solution for any p != 0 at d = 2, 3, by symbolic
elimination of everything except p. At d = 4 and d = 5 it has none at the
sampled values, including the exceptional 12/25 and 16/45. So a second,
p-uniform proof route is to use the square s = u^2 directly.

## 3. The remaining uniform lemma

**q-rigidity (OPEN).** Every polynomial solution of the full GGV system has
q1 = y^d + mu3. In branch mu3 = 0 it follows from Lemma S (section 2c). In
branch mu3 != 0 no reduction of comparable sharpness is known; there B2 is
equivalent to mu1 mu2 = 0, because mu0 = -mu1 mu2/mu3.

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
| same | 3 | mu0 != 0 occurs (so row y^3 with the IC is needed); the solution is q1=y^3+1, A=-u^2+1/2 |
| same, testing q-rigidity (each intermediate q_i != 0 separately) | 3, 4 (both branches); 5 (mu3=0 all i; mu3=1, i=1,2,3) | empty: the bare coupled ODE is q-rigid |
| q1(0) and mu3 decoupled | 2, 3 | mu2 != 0 occurs |

At d=3, mu3=1, the full GGV system with the IC has no solution with mu0 != 0.
Together with the rest of the table, this is consistent with the stronger
classification: every solution is either trivial or the d=3 family. The generators
are in `compute/`, and the raw msolve verdicts are in `compute/*.log`. `verify_b2.py` checks Lemmas N and I, the Lemma M coefficient and
resonance set, Theorem L's linearization rows for d=3..7, the mu=0 identity
behind Theorem P, and the kappa-family.

## 5. Next steps, in order

1. **Prove the spectral conjecture of section 2c** (all exceptional p have
   |p| <= 1/2), or Lemma S directly. Either proves B2 in branch mu3 = 0 for
   all d. The data suggest the extremal case is the degree-2 solution
   A = y + y^2 at p = 1/2, so look for an estimate that is sharp there. A
   Hermitian Rayleigh quotient cannot work, because some exceptional p are
   non-real.
2. **Branch mu3 != 0.** Find a reduction analogous to Lemma R. Here u enters
   linearly (u/2 in N and mu1 y^2 u in M), so the s = u^2 relaxation is not
   available. Then apply Theorem C.
3. **Review and formalization.** Run an independent review of Theorem C,
   Proposition R and Lemma R/S, which were added after the first review.
   Theorem P is a natural first Lean target.

## 6. Independent review record

Scope: a fresh-context adversarial referee, which re-derived the proofs and
ran its own sympy and msolve checks.

- Lemma N, the square identity: PASS.
- Lemma M: PASS-WITH-REPAIR. Part (c) is repaired in place; parts (a), (b)
  and (d) were re-derived by hand. Resonance requires 8lambda^2(6-4j) = 3,
  so j <= 1, and j >= 0 leaves only (3, -1/4, 0).
- Lemma M(e): PASS-WITH-REPAIR. The hypotheses are now stated.
- Theorem P: PASS.
- Theorem L: PASS. At (3, -1/4) the weight-2d block is injective only
  after adding the linearized IC alpha_0 = 0.
- Theorem Q1: PASS. The referee's independent msolve test with
  q1 = y^d + mu3 found no solution with mu2 != 0 or mu0 != 0 for
  d = 2..6 and mu3 in {0,1}; the positive control recovered the d=3 family.
- The reduction q-rigidity implies B2: PASS.

Theorem C and Proposition R were written after this review and still need
one.
