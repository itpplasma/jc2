# A0-03 — Full normalization quotient and all-order source-monomial poles

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**

Dependencies: A0-01 and A0-02 in this directory. The corrected A0-02 blob is
`0a7fb1a475e4f9bb5b1be543574dcef7c5423855` at author commit
`7b0ad2a0e3afb820ac23a9756c48674bd8ed4d9c`.
Pre-write main: `3b4a526240e57ff1d476112feed070b115109ccf`.
The intervening main changes concerned other lanes and the dicritical
terminality countercontrol. No terminality, compactification, or C0/E input
is used here.

## 1. Three different invariants; do not identify them

Use the actual source and normalization from A0-01:

    B=C[x,y], A=C[P,Q], Cbar=integral closure of A in L=C(x,y),
    R=A_(h), S=Cbar tensor_A R, T=B tensor_A R=R[x,y].

The notation Cbar avoids confusing the normalization with the complex field.
Let v_i,e_i,f_i,a_i be as in A0-01 and let

    J_h={i:a_i>0},
    charge_h=sum_i f_i*a_i,
    missing_rank_h=sum_(i in J_h) e_i*f_i,
    sigma_h=max_i a_i/e_i.

For a quasi-finite polynomial source, J_h is precisely its missing-prime set.
The three quantities have different meanings: charge_h is the source-degree
lattice slope; missing_rank_h counts completed missing field dimensions; and
sigma_h is the largest trace-pole slope. None is silently replaced by another.

## 2. The entire localized source is a proved localization

**Theorem 5.** With ell and a=1/ell chosen in A0-01,

    T = O_h[1/a] = S[1/a].                                       (5.1)

Consequently the intrinsic R-module

    N_h=T/S

is h-primary torsion, and has a noncanonical R-module isomorphism

    N_h ~= (K/R)^(missing_rank_h).                                (5.2)

For every integer k>=1,

    N_h[h^k] ~= (R/(h^k))^(missing_rank_h),
    length_R N_h[h^k] = k*missing_rank_h,                          (5.3)
    h N_h=N_h,  N_h/h^k N_h=0.                                  (5.4)

In particular, if a missing prime exists, N_h is nonzero and is not a finitely
generated R-module. Its reduction modulo h is nevertheless zero.

This is the normalization quotient, NOT the relative de Rham quotient in the
reviewed dilation note. No isomorphism to that other quotient is asserted.

### Proof of the source-to-module adapter

A0-01 proves S subset T and a,ax,ay in S. The element 1/a=ell belongs to T
because it is a source polynomial. Therefore S[1/a] subset T. Conversely
x=(ax)/a and y=(ay)/a belong to S[1/a], so T subset S[1/a]. The same argument
with O_h=R[a,ax,ay] gives the other equality in (5.1). This proves the full
source adapter, not just an inclusion of selected monomials.

Every element of T lies in L=S tensor_R K. A suitable power of h therefore
puts it in S, proving that N_h is h-primary torsion. Complete R at h. Since
S is finite, its completion decomposes as

    S tensor_R Rhat = product_i Shat_i,

where Shat_i is a complete DVR, free over Rhat of rank e_i*f_i. Its fraction
field is Lhat_i. On a factor with a_i=0, a is a unit, whereas on a factor with
a_i>0, inverting a inverts its uniformizer. Exactness of flat base change
and (5.1) consequently give

    N_h tensor_R Rhat ~= direct_sum_(i in J_h) Lhat_i/Shat_i.      (5.5)

There is no completion of an unproved finite source module in this argument.
For any h-primary torsion R-module M, the natural map

    M -> M tensor_R Rhat

is an isomorphism: express M as the directed union of its submodules killed
by h^k and use R/(h^k)=Rhat/(h^k) on each one. Thus (5.5) computes N_h itself.
Choose an Rhat-basis of each Shat_i. It identifies Lhat_i/Shat_i with
(Khat/Rhat)^(e_i*f_i). Finally K/R -> Khat/Rhat is an isomorphism by the same
finite-truncation argument. This proves (5.2) and then (5.3)–(5.4).

The h-adic completion lim_k N_h/h^k N_h is zero, while extension of scalars
N_h tensor_R Rhat is N_h and need not be zero. These are different operations
on this non-finitely-generated module. Applying Nakayama or interchanging
them would be an invalid finiteness assumption.

## 3. The M1 witness gives an actual nonzero class

Suppose mu>=2 and take a literal M1 witness b=x^j or y^j, 1<=j<mu, whose field
trace has a pole at h. It lies in B subset T. Since Tr(S) subset R,

    [b] in N_h is nonzero.                                       (5.6)

More precisely, the exact h-power annihilating this class is

    min{n>=0:h^n[b]=0}
       = max(0, max_i ceil(-v_i(b)/e_i)).                         (5.7)

Indeed h^n b belongs to S exactly when all v_i(h^n b) are nonnegative.
Equation (5.7) also applies to any other b in T. The pole order of Tr(b) is
at most this annihilator exponent; cancellation can lower the trace pole
without making the source class zero.

Trace induces a well-defined R-linear map

    trbar:N_h -> K/R.

When J_h is nonempty, its restriction N_h[h^k] -> h^(-k)R/R is surjective for
every k>=1. To see this in (5.5), choose one missing factor. The field trace
of 1 in that factor is e_i*f_i, a nonzero complex scalar. Multiplication by
its inverse and by an arbitrary element of h^(-k)Rhat/Rhat gives a preimage.
The finite-truncation identifications descend this statement to the actual
R-module. Equivalently one can lift the corresponding idempotent modulo
h^k S by the Chinese remainder theorem and divide by h^k; its retained
components are integral, hence the result lies in T=S[1/a].

No connection on N_h is claimed: although Keller derivations preserve T,
they need not preserve S. The existence and nonvanishing of this intrinsic
class therefore do not supply the differential-module structure or an
annihilation theorem required by a contradiction.

## 4. Quantitative pole production by actual polynomial monomials

The finite R-coefficients in F_d could obscure whether a polar witness is an
actual source polynomial of bounded ordinary degree. The next theorem removes
that ambiguity without identifying R-degree with substituted polynomial degree.

Assume J_h is nonempty, so sigma_h>0. For k>=1 define

    d_h(k) = min{i+j : ord_h Tr(x^i y^j) <= -k}.                   (6.1)

The minimum is finite by the theorem. It also equals the minimum ordinary
source degree of any polynomial b in B whose trace pole order is at least k.

**Theorem 6.** With the SAME global constant c from A0-01, for every h with a
missing prime and every integer k>=1,

    ceil(k/sigma_h) <= d_h(k) <= c+ceil(k/sigma_h).                (6.2)

Thus arbitrary pole order is realized by actual source monomials, at an
asymptotically exact ordinary-degree cost, with a uniformly bounded additive
loss. This is not just the statement that regular traces exclude missing
branches, and is not restricted to the first coordinate-power pole detected
by M1.

### Proof

For every n>=0 the fractional ideal I^n satisfies

    Tr(I^n)=h^(-max_i floor(n*a_i/e_i)) R

by A0-02. In particular the smallest n for which h^(-k) belongs to Tr(I^n) is

    min_(a_i>0) ceil(k*e_i/a_i)=ceil(k/sigma_h).                   (6.3)

The inclusion F_d subset I^d holds for all d>=0, so no trace of an element
of F_d has pole order >=k when d is smaller than (6.3). This proves the
lower bound.

Set n=ceil(k/sigma_h). The upper inclusion needed in the opposite direction
is I^n=S F_n subset F_(n+c), which A0-01 proves for every n>=0. Hence
h^(-k) belongs to Tr(F_(n+c)). This trace image is the R-span of the finitely
many traces Tr(x^i y^j), i+j<=n+c. Every R-coefficient has nonnegative
h-valuation. A sum with such coefficients cannot have a pole deeper than all
of its summands. At least one of those literal monomial traces must therefore
have pole order >=k. This proves the upper bound using an element of B itself,
not just a rational function in T.

For the same reason a complex-linear combination of source monomials cannot
have a deeper trace pole than every monomial in it. The minimum over all
polynomials of a given ordinary degree is consequently the same minimum as
(6.1). This proves the assertion concerning polynomial degree.

A caution: this theorem produces a monomial with pole order AT LEAST k. It
does not assert that Tr(b)=h^(-k) exactly for a polynomial b, or that its pole
order must equal k. The exact trace value is achieved in the R-span; these
are deliberately different claims.

## 5. Actual controls for the two filtrations

For F_m=(x,xy^m+y), m>=2, at h=u the missing branch has e=m-1,f=1,a_i=1.
Therefore

    charge_u=1,  missing_rank_u=m-1,  sigma_u=1/(m-1),
    length_R N_u[u^k]=(m-1)k,
    N_u/uN_u=0,
    (m-1)k <= d_u(k) <= c+(m-1)k.

These distinct numbers prevent replacing the source-degree length slope by
the intrinsic h-torsion rank. The pair is non-Keller; see A0-02 for the exact
Jacobian and Newton trace formulas. For m=2 the explicit order O_u=S and
F_d=y^d S give d_u(k)=k and length(F_d/S)=d for d>=1.

For a polynomial automorphism all a_i=0, N_h=0 and all pole thresholds d_h(k)
are absent (one may write infinity); Theorem 6 is explicitly conditional on
sigma_h>0. This is not the excluded mu=1 application of M1.

For the localized Jacobian-one control in A0-02, all source generators must
be used before applying a finite-generating-set version of this construction.
The inverse of x-2 detects a missing divisor invisible to x,y alone. The
P-only example P=x+x^2y concerns a different relative de Rham quotient, not
N_h for an unspecified second coordinate. Its torsion is not imported into
this theorem.

## 6. Explicit cohomology class for the exponential control

To complete the complex-level check in A0-02 Section 7, let P=x,Q=y be the
identity Keller map, R=C[x,y]_(x), lambda in C*, and use the twisted differential

    d_lambda = d + lambda*dx wedge.

The regular one-form on Spec(R)

    omega=dx/(1-x)

is d_lambda-closed. If it were exact, omega=d_lambda f with f in R would
force (partial_x+lambda)f=1/(1-x) and partial_y f=0. The rational pole argument
in A0-02 excludes even the first equation for f in C(x,y). Hence omega defines
a nonzero twisted H^1 class after target localization, whereas the twisted
polynomial complex before localization is contractible.

This is an H^1 argument using a specified closed form. Failure of surjectivity
of one operator alone would not justify a claim about the entire Koszul
complex. Nor is omega a nonzero pure-pole top-form class: the local smooth-
divisor top-form failure boundary of review 139 remains intact. The example
shows why the original-source contraction cannot be transferred by a formal
localization argument, not how to produce a missing branch for a Keller map.

## 7. What this removes, and what it does not

A0-01/A0-02 now have two strengthened universal consumers:

- the FULL actual source/normalizer quotient, with an explicit nonzero M1
  class, exact annihilator exponent, and all intrinsic torsion levels;
- an all-order pole producer whose witnesses are original polynomial
  monomials of quantified ordinary degree, rather than arbitrary local data.

Both are AUTHOR-PROOF pending review. Neither is an independent annihilation
mechanism. N_h is expected to have unbounded divisible torsion if a missing
prime exists; its construction does not contradict the Keller condition.
Keller derivations do not automatically descend to N_h, and N_h has not been
identified with the dilation relative-de-Rham module. A0 remains OPEN.

No invocation of C0, E, terminal dicriticals, a minimal compactification,
finite generation of N_h, or normalizer stability has been hidden in the
proof. An alleged boundedness theorem for N_h would need a new original-plane
Keller input; merely renaming that assertion would not be progress.

## 8. Finite Luna obligations and execution limits

1. Verify T=S[1/a]=O_h[1/a] using both inclusions and the literal source
   generators; distinguish global Cbar from its target localization S.
2. Check the completed branch decomposition, ranks e_i*f_i, the torsion
   base-change identification and the difference from h-adic completion.
3. Check the M1-class injection, exact formula (5.7), and the trace map on
   every finite h-torsion level, including an unramified missing branch.
4. Reconstruct Theorem 6 from the trace-ideal formula. Check the passage from
   an R-span to ONE original source monomial; do not replace 'at least k'
   by an exact trace identity or an exact pole order.
5. On F_m for m=2,...,8 and k=1,...,4, check the displayed e,f,a data and
   expected torsion lengths (m-1)k. For m=2 verify d_u(k)=k by the quadratic
   recurrence. These finite replays check controls, not universality.
6. Check the closed/nonexact twisted one-form in Section 6. Reject a top-form
   reinterpretation, an identification with N_h, or an A0 completion claim.

The branch-completion statements are proved above by finite DVR algebra and
finite-truncation arguments; no unverified external JC theorem is imported.
The standard normalization/trace prerequisites and their primary references
are recorded in A0-01/A0-02. Historical novelty of this combined formulation
is unresolved. No CAS, Lean, repository gate or independent reviewer was run.
