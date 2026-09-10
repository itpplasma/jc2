# Square-free input audit: automatic extraction does not give inversion

10 September 2026. JC2 paper-research input. Research base: jc2
`be07d3376da5b6a487430eec128b5f303af81244`; HC4 dashboard read at
`a6e5159ca69d3de8ee281bf4c29314b38abfd845`.

**Status:** independent derivations below, self-checked, not independently
reviewed or formalized. No JC2 or HC4 theorem is claimed. PLAN.md remains the
sole live dashboard. This packet serves the existing arbitrary-plane-Keller
mission; it does not reopen unrelated H7/H8 or bounded-degree HC4 sectors.

## 1. What was actually obtained from external sources

The preceding conversation proposed two Matysiak SSRN leads, identifiers
7229458 and 7229398, and described an endomorphic condition denoted `5''_s`.
During this run their landing pages repeatedly failed retrieval (including
HTTP 403); the PDF delivery attempt also failed. Consequently **neither the
precise 2026 condition nor its proposed plane-specific proof has been
verified here**. Those leads are QUARANTINED, not imported theorems. Failure
to retrieve a source is not evidence that its mathematics is false. In
particular, do not identify its unknown condition with any condition below
merely because the words 'square-free' coincide. The earlier conversational
recommendation was a lead based on reported claims, not a completed audit.

Successfully read primary sources:

* P. Jedrzejewicz, M. Marciniak, L. Matysiak, J. Zielinski, *On properties of
  square-free elements in commutative cancellative monoids*,
  arXiv:1812.11882v1, especially Section 2 and Theorem 5.1.
  https://arxiv.org/pdf/1812.11882
* P. Jedrzejewicz, L. Matysiak, J. Zielinski, *On some factorial properties
  of subrings*, arXiv:1606.06592, especially Proposition 4.1 and the
  distinction from factorial closedness in Proposition 4.2.
  https://arxiv.org/pdf/1606.06592
* S. Gao, *Counterexamples to the Jacobian conjecture in dimensions greater
  than two*, arXiv:2608.00222v1, Section 3.4 and Appendix A.1, for attribution
  of the Alpoge map already used in this repository.
  https://arxiv.org/html/2608.00222v1

The first two sources distinguish preservation of square-freeness from
preservation of irreducibility. The former encodes the Keller condition;
the latter is substantially stronger. The proofs below are independently
written valuation arguments, not copied source prose. No external code,
proof text or formalization is imported. No historical novelty is claimed.

## 2. A divisor-block description of every complex Keller map

Let A=C[t_1,...,t_n], B=C[x_1,...,x_n], and let

    phi:A -> B, t_i |-> F_i,
    det DF in C*, R=phi(A).

Choose irreducibles up to multiplication by nonzero constants. For a target
irreducible q define E_q to be the set of source irreducibles dividing
q(F). Then:

**Proposition DB.** Every E_q is finite and nonempty, distinct E_q are
disjoint, and together they partition the source irreducibles. Moreover

    q(F) = c_q product_(p in E_q) p,  c_q in C*.

Thus a nonzero b in B belongs to R exactly when its irreducible-factor
multiplicities are constant within each block E_q.

**Proof.** Nonzero Jacobian implies algebraic independence of F_1,...,F_n:
differentiate a nonzero relation of minimal degree and multiply by the
inverse Jacobian to obtain smaller relations, a contradiction in
characteristic zero. Thus phi is injective. Its presentation

    B = A[x_1,...,x_n]/(F_1(x)-t_1,...,F_n(x)-t_n)

has invertible square Jacobian with respect to x, so A->B is etale. In
particular it is locally quasi-finite and unramified. If (p) is a source
height-one prime, let Q be its contraction in A. The residue-field extension
kappa(Q)->kappa((p)) is finite. Hence both residue fields have transcendence
degree n-1 over C, so Q has height one and Q=(q) for an irreducible q. This
also proves uniqueness of the block containing p.

The unramified local homomorphism A_(q)->B_(p) satisfies

    (q) B_(p) = (p) B_(p).

Both are discrete valuation rings; consequently the exponent of p in q(F)
is exactly one. Distinct target primes cannot share a source factor,
because their contractions would coincide. Finally q(F) is nonconstant by
injectivity, and is therefore a nonunit in B and has at least one factor.
The asserted factorization and partition follow. Unique factorization in
A and B now gives the membership criterion: a finite exponent vector
constant on each E_q is exactly the pullback of the corresponding finite
target exponent vector. All unit factors are absorbed in C*.

This uses etaleness only on the original affine source. It makes no claim
that the finite normalization over A is unramified at its omitted boundary.

## 3. Strong square-free extraction is already automatic

For b nonzero, write v_p(b) for its exponent at the source irreducible p.
The following conclusions hold for EVERY Keller map in EVERY dimension:

* R is root closed in B: b^m in R, m>=1, implies b in R.
* Square-free elements of R stay square-free in B.
* If a^2 b is a nonzero element of R and b is square-free in B, then both
  a and b belong to R.
* More generally, if product_i b_i^i belongs to R, where the b_i are
  pairwise coprime square-free elements of B, then every b_i belongs to R.
* Frac(R) intersect B equals R.

**Proof.** The root claim follows by dividing equal multiplicities within
each block by m. Square-freeness means that target multiplicities are zero
or one, which DB preserves. For a^2 b, within one block the integer

    2 v_p(a) + v_p(b),  v_p(b) in {0,1},

is independent of p. Its parity determines v_p(b), and then its half
remainder determines v_p(a). Apply DB twice. In the pairwise-coprime
factorization, v_p(product_i b_i^i) identifies the unique index i of the
factor containing p, so each factor has block-constant multiplicities.
For the fraction assertion write a rational target function in irreducible
factorization with integer exponents. Each target prime has a nonempty
block, so its pullback is polynomial only if every exponent is nonnegative.

None of these proofs bounds the cardinality of E_q. Square-free extraction
recovers whole blocks; it cannot select one irreducible from a split block.
Nor does the word 'radical' here identify the principal-divisor question
with radical membership in the universal coefficient ideal I_d.

## 4. Exact higher-dimensional countercontrol

In the original three-variable control, set

    h=1+xy,
    k=h^2 z+y^2(4+3xy),
    F=(h k, y+3x k, 2x-3x^2 y-x^3 z).

Direct expansion gives det DF=-2. The target coordinate t_1 is irreducible,
but its pullback h*k splits. Both factors are irreducible in C[x,y,z]: h is
primitive and linear in y; k is primitive and linear in z, since

    gcd(h^2, y^2(4+3xy))=1.

They are distinct and coprime. The three source points

    A=(0,0,-1/4), B=(1,-3/2,13/2), C=(-1,3/2,13/2)

have common image (-1/4,0,0), whereas

    (h(A),h(B),h(C))=(1,-1/2,-1/2),
    (k(A),k(B),k(C))=(-1/4,1/2,1/2).

Every element of R is constant on each actual fiber, so neither h nor k
belongs to R. Yet h*k belongs to R and is square-free. All properties in
Section 3 hold for this same map by the proved general proposition.

Therefore the implication

    Keller + square-free preservation/extraction + root closedness
        => all factors descend / polynomial inverse

is FALSE without a genuinely stronger hypothesis. This is a counterexample
to that displayed implication, NOT to JC2 and NOT an attribution of a
particular error to the inaccessible 2026 manuscript. Algebraicity of the
field extension, dimension-independent monoid manipulation, or relabeling
atoms as square-free elements cannot repair this failure.

A symbolic replay in this run checked det DF, all three fibers, the two
factor-value lists, gcd(h,k)=1, and the square-free gcd test for h*k. The
all-factor assertions above are paper arguments, not deductions from
sampling. A separate committed checker will make these finite identities
replayable; self-replay is not independent mathematical review.

## 5. Consequence for the current first-tail producer

The HC4 paper repository's actual JC2 producer is

    r_d = [y^(d+1)] (F(G_[d])-Y)_2 in radical(I_d),

where I_d retains ALL original coefficients of det DF-1. Its translation
and conjugation reduction is already available. The source B=C[x,y] is a
UFD for every individual complex coefficient specialization, but the
universal coefficient quotient C_d/I_d need not be reduced or factorial.
The cubic exponent-seven control in HC4 makes that distinction concrete.
No theorem about square-free elements of B may be applied to C_d/I_d
without a separate proved hypothesis or adapter.

Do not add the automatic properties of Section 3 as new terminal premises:
they hold even on the control. To activate the 2026 lead, obtain its actual
text, freeze a version, spell out the exact quantifiers and ambient monoid
in 5''_s, and identify the additional plane-specific statement that prevents
split divisor blocks. Then verify that statement directly or extract a
valid replacement. Until that happens this is a source-safety and pruning
result, not an inversion mechanism.
