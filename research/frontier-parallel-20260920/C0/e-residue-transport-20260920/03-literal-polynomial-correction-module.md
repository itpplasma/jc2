# E continuation: a finite correction module in the original polynomial source

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
No CAS, repository gate, Lean run or independent review is asserted.

Dependencies: packet 01 at `58b6e608d153eb26ce40e97f09b818d7546c7a9a`,
blob `384133314175f8365b0b9bccdf6a3165881f4837`; packet 02 at
`e32819ac3f1c0e83fe98661de566f1b48e74c886`, blob
`ccce3a47dbe40945e94d7290dd1f489a4d587e4b` only for Section 6.
Checkpoint main: `6dc1768b3c82dfe867629cdd474149c468f621a0`.
Pre-write main: `5155446c36db146749d78f0799d5e78ea391e542`.
The latest strategy review was read. Its central warning is respected:
computing or proving nonvanishing of a defect is not forcing its vanishing.
The last comparison added A0/B0/E-GENERIC packets, not changes to these inputs.

## 1. Exact new source statement

Fix ONE original polynomial Keller pair P,Q with J(P,Q)=1, and the actual
complete smooth projective generic P-fiber of genus g>=2. Write

    A0=C[t], t=P, k=C(t), S=C[x,y], B=k tensor_(A0) S,
    q=Q, E=sum m_a a, Z=sum e_b b,
    K_q=div(dq)=Z-E-Sigma.

Sigma is the FULL original affine boundary; every finite omitted point,
every conjugate, every e_b=1 point and every q-pole is included. Divisor
degrees before splitting are weighted by residue degrees. Use the spaces
of packet 01 and one larger complete space:

    Fcal=L(K_q+Z-E),
    Acal=L(K_q+Z),
    Bcal=L(K_q+2Z-E).                                  (1.1)

These are finite-dimensional k-subspaces of the ACTUAL B, not merely
spaces on an abstract isomorphic curve. Their functions are regular at
every original affine point. Define the exact polynomial lattices

    M_F=S intersect Fcal, M_A=S intersect Acal,
    M_B=S intersect Bcal.                              (1.2)

**Theorem PL.** These are finite free A0-modules spanning their respective
k-spaces. They can be constructed from any certified complete k-bases of
(1.1) by polynomial division in the ORIGINAL source followed by finite
linear algebra over C[t], without a guessed source-degree cutoff.

The original Keller derivations satisfy

    D0(M_F) subset M_B, Dq(M_A) subset M_B.

Define the finitely generated A0-module

    C_pol=M_B/(M_F+Dq M_A)                             (1.3)

and the map

    Theta:M_F->C_pol, f |-> class(D0 f).                (1.4)

**Theorem PC.** Theta is A0-linear, although D0 itself is not. The module
C_pol has free rank EXACTLY ONE. A strict bounded correction with ORIGINAL
POLYNOMIAL coefficients,

    D0 f=g+Dq a, g in M_F, a in M_A,                  (1.5)

exists exactly when Theta(f)=0. Its free generic condition is the residue
condition Lambda(f)=0 of packet 01; any additional conditions are finite
parameter torsion, retained by the exact polynomial presentation.

Let h(t) be the monic annihilator of the torsion submodule of C_pol, with
h=1 when that submodule is zero. Then the following UNIFORM source adapter
holds for EVERY f in M_F:

    Lambda(f)=0 => h(P) f admits a correction (1.5),   (1.6)
    Lambda(f)!=0 => no nonzero A0 multiple of f
                    admits a correction (1.5).        (1.7)

The same h works for all generically solvable polynomial f in this fixed
source, not one separately chosen denominator per f. This does not claim
h=1 and does not force Lambda=0. Multiplying by h changes the initial
section, not the derivation D0. It does not provide one multiplier for an
infinite correction chain.

## 2. The original plane is free over C[P], with an explicit basis

Choose a graded monomial order on C[x,y] and normalize the leading
coefficient of P to one for this module calculation. Let m=LM(P), and let
W be the set of monomials NOT divisible by m.

Then W is an A0-basis of S. To prove spanning, divide an arbitrary source
polynomial by P. Its remainder is a C-linear combination of W; the quotient
has ordinary degree at most deg(f)-deg(P). Repeat on the quotient. Degree
strictly falls, yielding a FINITE sum

    f=sum_n P^n r_n, r_n in span_C W.                  (2.1)

For independence, LM(P^n w)=m^n w. The pairs (n,w) give distinct leading
monomials because n is exactly the largest power of m dividing m^n w.
In any finite relation, the largest such leading monomial consequently
cannot cancel. This proves freeness, not merely torsion-freeness.

For a finite-dimensional k-subspace V0 of B, expand a k-basis in W. Only
finitely many elements W0 of W occur. Thus

    S intersect V0 subset direct_sum_(w in W0) A0 w.

It is the kernel, inside this finite free module, of a finite matrix of
k-linear equations. Clearing the denominators of the equations preserves
their kernel and gives a matrix over A0. Its kernel is finite free because
A0 is a PID. It spans V0: multiplying each k-basis vector by an appropriate
nonzero polynomial in t puts it in S without leaving V0. Applying this to
all three spaces proves PL.

This gives a COMPLETE finite coefficient window derived from the supplied
complete function-field basis. It is not an a priori degree cap and does
not make an incomplete Riemann--Roch basis complete. A finite matrix with
a dropped valuation, missing conjugate or omitted infinity point still
computes the wrong space.

## 3. Bounds for both derivatives, and the rank-one generic quotient

At a finite omitted point with q=alpha+unit*z^e, D0(z) has order at least
1-e. A function f in Fcal has order at least 1-2e, so D0 f has order at
least 1-3e. The same bound holds for Dq a when a is in Acal, since Dq
has coefficient of order 1-e. At a q-pole of order m, D0(z) has order
at least one. Both D0 f and Dq a then have order at least 2m+1. These
are exactly the bounds of Bcal. At all other points regularity follows
from the affine coframe. On the ORIGINAL S both derivations preserve
polynomials because J(P,Q)=1. This proves the inclusions in Section 1.

Write z=deg Z, e=deg E=deg(q), s=deg Sigma. The complete differential
identity gives z=e+2g-2+s. All relevant large divisors have vanishing H1,
by curve duality and negative degree of the dual divisor. Riemann--Roch gives

    dim Fcal=g-1+z-e,
    dim Acal=g-1+z,
    dim Bcal=g-1+2z-e.                                (3.1)

Dq is injective on Acal: its kernel in k(C) is k, and every member of
Acal vanishes to order at least m+1 at every q-pole, so it contains no
nonzero scalar.

Moreover

    {a in Acal : Dq a in Fcal}=L(K_q).                 (3.2)

At a finite omitted b, any negative Laurent term of a below order 1-e
would differentiate to a term of Dq a below 1-2e, with nonzero coefficient
in characteristic zero. Thus precisely the bound v_b(a)>=1-e remains.
At infinity the original Acal bound m+1 remains. These are exactly the
bounds for a dq to be holomorphic. This proves (3.2), including e=1.
Consequently the intersection Dq Acal intersect Fcal has dimension g.
Using (3.1),

    dim_k Bcal/(Fcal+Dq Acal)=1.                      (3.3)

This is an equality for the complete spaces, not a dimension argument
claiming that the distinguished D0 f class vanishes. Packet 01's full
principal-part proof identifies its vanishing for D0 f with Lambda(f)=0.
The free generic class of Theta therefore has precisely that kernel.

The inclusion M_F in M_B is saturated: if a nonzero polynomial p(t)
times b in M_B belongs to M_F, then b lies in Fcal because Fcal is a
k-space; since b is polynomial, it belongs to M_F. In particular M_B/M_F
is finite free, not a source of hidden base torsion. Torsion in (1.3) is
produced by the derivative image modulo this saturated submodule.

Localizing (1.3) to k gives exactly (3.3), since the lattices span and
Dq is k-linear. This proves the rank-one assertion in PC.

## 4. The exact finite polynomial matrix and the uniform denominator

Let f_1,...,f_m, a_1,...,a_n and b_1,...,b_l be A0-bases of M_F,M_A,M_B,
constructed as in Section 2. Express their literal source polynomials and
Keller derivatives in the b-basis. Let I_F be the inclusion matrix, I_D
the matrix of Dq a_j, and I_0 the matrix of D0 f_i. Then

    C_pol=coker [ I_F | I_D ],
    Theta(v)=class(I_0 v).                             (4.1)

All entries lie in C[t]. This is a FINITE presentation on the original
source, retaining every exceptional zero of its polynomial minors.

For p in A0,

    D0(p f)=p D0 f+p' f.

The second term belongs to M_F and disappears in C_pol. Hence Theta is
A0-linear. Equation (4.1) therefore really represents (1.4), not an
illegitimate k-linear treatment of D0.

Smith normal form over C[t] gives

    C_pol ~= A0 plus direct_sum_j A0/(s_j(t)),          (4.2)

where the nonunit invariant factors may be absent. It records the FREE
condition and every finite-parameter torsion condition separately. A
generic-rank computation after inverting the s_j would erase precisely
the latter conditions and is insufficient for (1.5).

Set h to the largest nonunit invariant factor, or one if none. If
Lambda(f)=0, the class Theta(f) vanishes after tensoring with k and is
therefore torsion. Thus h Theta(f)=Theta(h f)=0, proving (1.6). If
Lambda(f)!=0, that class has nonzero free image and no nonzero p(t) can
annihilate it, proving (1.7). For an individual f, its least necessary
multiplier is the annihilator of Theta(f) when that class is torsion;
it can be smaller than h. No uncomputed invariant factor is declared a unit.

The free row of I_0 after Smith reduction gives an explicit polynomial
functional on M_F; over k it is a nonzero scalar multiple of Lambda when
Lambda is nonzero. The polynomial matrix is a source-adapted object for
independent computation, not proof that this row is zero. Generic fold
witnesses from the earlier packet explicitly have nonzero Lambda.

## 5. Exact reason a uniform FINITE-step adapter is not an infinite one

For every odd n>=5 use the localized NONPLANE source

    X'=Spec C[q,y,y^(-1)], t=y^2-q^n,
    f0=1/(2y^2), Delta=T^n+t.

Its full generic boundary has the n finite points y=0 with e=2 and the
single infinity point, with q-pole order two. The complete Fcal contains
f0, and its trace is 1/Delta. At a root alpha of Delta its residue is

    r_alpha=1/(n alpha^(n-1)),
    delta(r_alpha)=lambda*r_alpha/t,
    lambda=-(n-1)/n.                                  (5.1)

The value connection has c=T/(nt), so the balanced residue space is stable.
By packet 01, strict generic chains of every finite length exist.
An explicit one, with beta_j=(-1)^j ((n-1)/n)_j, is

    f_j=beta_j/(2t^j y^2),
    a_j=-beta_j q/(2n t^(j+1)y^2),
    D0 f_j=f_(j+1)+Dq a_j.                            (5.2)

The symbol (a)_j is the rising factorial, with (a)_0=1. Directly,
Dq(q/y^2)=-(n-1)/y^2+n t/y^4, which proves (5.2) for every j. The finite
bounds are -2>=-3. At infinity f_j has order 2n>=5 and a_j order 2n-2>=3.
All pole and q-degree checks are complete, not finite j samples.

Nevertheless NO nonzero polynomial s(t) can make an infinite strict chain
starting at s(t)f0 consist of functions regular on this whole X'. This
statement is about ANY choice of corrections, not only the displayed chain.
For a chain starting there, packet 01 fixes its residues to be

    rho(f_j)=(partial_t+lambda/t)^j(s) rho(f0).

The unique trace with these residues and the infinity bound is

    Tr_src(f_j)=(partial_t+lambda/t)^j(s)/Delta.        (5.3)

If s has zero order M at t=0, the leading term after j operations has
order M-j and nonzero coefficient

    (M+lambda)(M+lambda-1)...(M+lambda-j+1).

No factor is zero because lambda is nonintegral. For j>M, (5.3) has a
vertical t=0 pole. But at a generic point of that target line with q!=0,
Delta is a unit and the actual map from X' is finite etale. The trace of
a function regular on X' is regular there. This is a contradiction.

Thus no fixed scalar clears all stages, although the finite-chain adapter
works for every chosen length. This control has a special nonuniform
projection (the value normalization t=-q^n has cyclic monodromy) and a
nonconstant source unit. It does not contradict packet 02's cofinite
projection theorem, and it is not a polynomial Keller counterexample.
It refutes an infinite-polynomialization inference, not the finite theorem.

## 6. A further necessary whole-source restriction on persistent traces

There is an exact finite lattice refinement in the cofinite projection of
packet 02. Let h0=dim K_flat and choose a constant basis beta^(1),...,beta^(h0)
of U_D. For each basis vector form the polynomial

    N_j(t,q)=sum_i beta_i^(j) Delta_(i,q) product_(l!=i) Delta_l.

The centroid equations make deg_q N_j<=d-3. Let M(t) be their coefficient
matrix in 1,q,...,q^(d-3). Its columns are k-independent by partial fractions,
so it has rank h0. The case h0=0 is vacuous.

For an indefinitely generic strict chain write its initial aggregate
residue as sum_j v_j(t) beta^(j). Its j-th source trace numerator is then

    Delta Tr_src(f_j)=M(t) v^(j)(t),                   (6.1)

where v^(j) denotes entrywise j-th derivative.

If ALL f_j are original source polynomials, (6.1) is polynomial in t,q.
Indeed Tr_src(f_j) is regular away from the COMPLETE D by finite etaleness
there; its possible poles along D are at most simple by the Fcal bound.
Multiplication by Delta removes them. Normality of C[t,q] then gives a
polynomial, with no lost vertical divisor or codimension-two exception.

Let nu_c be the largest local Smith exponent of M(t) at t=c. It is finite
and zero at all but finitely many c. Polynomiality in (6.1) forces

    ord_c(v^(j))>=-nu_c.

If v has a pole of order m>0 at c, characteristic zero gives
ord_c(v^(j))=-m-j. Hence an all-polynomial chain can have length at most
nu_c-m. In particular an infinite such chain forces v in C[t]^(h0).
Its scalar source traces are then ZERO after j exceeds deg v, by (6.1).
The f_j themselves need not vanish: the trace-zero source sector is not
annihilated by this conclusion.

Equivalently the largest derivative-stable C[t]-submodule of the finite
fractional lattice {v in k^(h0):M(t)v polynomial} is exactly C[t]^(h0).
For a finite chain already known to have its residue in K_flat, length at
least max_c nu_c suffices to exclude poles in v. These are explicit Smith
invariants, not claimed numerical values or an arbitrary degree cap.

This is a necessary actual-source condition, NOT the equality of that
fractional lattice with the actual trace image. Intersections of different
D_i can impose further source trace conditions. In particular it does
not silently use the conditional C0 intersection-homology adapter.

## 7. Exact boundary of the advance and finite Luna obligations

The new concrete source object is (4.1), a finite polynomial presentation
of the FULL bounded correction problem, with free rank one and its complete
finite-value torsion. It does not require an unspecified infinite source
space or the wrong operator. The uniform one-step multiplier (1.6) and the
finite-chain binomial adapter of packet 01 are positive polynomial-source
descent statements at their stated scopes.

What remains unproved is still the whole-plane forcing of the required
FREE vanishing for the distinguished section, or a different contradiction
in its source realization. Ordinary source exactness, finite freeness,
Smith normal form and the persistent-residue classification do not force
that row to vanish. We have not converted a nonzero obstruction into a
proof that the source supplies its forbidden primitive.

Primary background is the smooth-curve Riemann--Roch/duality and divisor
order formulas already checked in Stacks tags 0B5B and 0C1B. Freeness over
C[P], finite source-window extraction, derivative bounds, all ranks and the
Leibniz correction are proved explicitly above. No new deep theorem or
historical novelty claim is imported.

Fresh Luna should verify: the graded polynomial-division basis; finite
support of EVERY complete curve-space basis; saturation of M_F; all finite
and infinite bounds for Bcal; injectivity of Dq on Acal and (3.2); the
rank-one dimension computation; A0-linearity of Theta and all torsion
conditions in (4.1); the distinction between h and a minimal individual
multiplier; the all-n, all-j identity and vertical-trace obstruction in
Section 5; and the local Smith/derivative bound in Section 6. No checker
or independent certification has been run. Shared dashboards remain unchanged.
