# Singleton boundary as a finite-free matrix factorization

26 September 2026. **AUTHOR NARROWING; fresh independent mathematical review
required.** Consumer: `W16_SCOPE_ASSEMBLY`, existing
`W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage`.
No source-wide selector, W16 promotion, or JC2 conclusion is claimed.

## 1. Actual carrier

Keep one unchanged polynomial Keller source

```text
R=C[P,Q] subset S=C[x,y],        J(P,Q)=kappa in C*,
K=Frac(R),                       L=Frac(S),
mu=[L:K],
A=integral closure of R in L,    Y=Spec(A),
X=Spec(S) subset Y.
```

Assume the actual boundary is nonempty and reduced,

```text
D=Y\X=M_1 union ... union M_r,
b=I_Y(D)=intersection_i p_i.
```

The reviewed source-open theorem proves `bS=S` and that `b` is
nonprincipal. The assertions below stay in the literal finite normalization
`A`; no Kummer cover is substituted.

## 2. Finite flatness of the normalization

**Theorem 2.1.** Both `A` and the divisorial boundary ideal `b` are finite
free `R`-modules of rank `mu`.

Proof. `A` is a finite normal domain of dimension two. Hence it is
Cohen--Macaulay. For every maximal ideal `m=(P-p,Q-q)` of `R` and every
maximal ideal `n` of `A` above it, the two elements `P-p,Q-q` form a
system of parameters in `A_n`, because `A` is finite over `R`; they are
therefore an `A_n`-regular sequence. Thus the finite `R_m`-module `A_m`
has depth two. Auslander--Buchsbaum over the regular local ring `R_m`
gives projective dimension zero. Hence `A` is finite projective over
`R`, and Quillen--Suslin makes it free. Its generic rank is `mu`.

The ideal `b=O_Y(-D)` is a rank-one reflexive `A`-module: in the Krull
domain `A` it is the divisorial ideal with valuation one at every actual
boundary prime and valuation zero at every other height-one prime. On the
normal Cohen--Macaulay surface `A`, every reflexive module is maximal
Cohen--Macaulay. The same parameter argument therefore gives depth two for
`b_m` over every `R_m`; Auslander--Buchsbaum and Quillen--Suslin again
give a free `R`-module. Since `b` has rank one over `A`, its generic
`R`-rank is also `mu`. QED.

Thus the finite map `Y->A2_(P,Q)` is finite flat of constant scheme length
`mu`. This is stronger than using the DVR rank identity separately at
individual target curves.

## 3. One canonical square matrix for the complete boundary

Choose `R`-bases of `b` and `A`. Inclusion gives a square matrix

```text
               M_b : R^mu -> R^mu.                       (3.1)
```

Its determinant is well defined up to a nonzero constant. Let
`Gamma` run over irreducible target curves and write

```text
I_Gamma={ i : pi(M_i)=Gamma },
f_i=[C(M_i):C(Gamma)].
```

**Theorem 3.1.**

```text
div_R(det M_b)
   = sum_Gamma ( sum_(i in I_Gamma) f_i ) [Gamma].       (3.2)
```

In particular `det M_b` is a single literal-target polynomial that records
the complete reduced boundary, with residue degrees but without normal
ramification multiplicities.

Proof. Localize at the DVR `R_(Gamma)`. The determinant valuation of the
inclusion equals the `R_(Gamma)`-length of its cokernel. At a height-one
prime of `A` above `Gamma`, the localized ideal `b` is the maximal
ideal exactly for a missing prime and is the unit ideal for a retained
prime. A missing branch contributes

```text
length_(R_Gamma)( A_(M_i) / p_i A_(M_i) ) = f_i,
```

because the quotient is its residue field over `C(Gamma)` and the target
uniformizer acts by zero. Summing the semilocal factors gives (3.2). QED.

The adjugate identity immediately gives the **global conductor-like
containment**

```text
              (det M_b) A subset b.                      (3.3)
```

Unlike the previous common denominator `D_b`, this element lies in the
literal target ring `R` and is canonically attached to the whole reduced
boundary, up to `C*`.

## 4. Singleton boundary: exact matrix factorization

Now assume `r=1`. Write `M=M_1`, `p=p_1=b`, let
`Gamma=pi(M)` have irreducible equation `h(P,Q)=0`, and put
`f=[C(M):C(Gamma)]`. BGV gives `M~=A1`, so

```text
A/p ~= C[t]
```

with its actual finite `R/(h)`-module structure.

Equation (3.2) becomes

```text
             det M = c h^f,       c in C*.               (4.1)
```

Since `h` vanishes on `M`, multiplication by `h` maps `A` into
`p`. In the chosen free bases let

```text
              N : A ~= R^mu -> p ~= R^mu
```

be this multiplication map. Then, with `M` the inclusion `p->A`,

```text
              M N = h I_mu,       N M = h I_mu.          (4.2)
```

Thus the actual singleton boundary produces a **literal
`mu x mu` matrix factorization of its target image equation**. Moreover

```text
det M = c h^f,
det N = c^(-1) h^(mu-f).                                 (4.3)
```

No selected chart, coefficient truncation, compactification, or formal
degree ledger occurs in (4.2).

## 5. Source base change and the exact surviving obstruction

The Keller map `R->S` is etale, hence flat. Tensor (4.2) with `S`.
There are natural surjective multiplication maps

```text
epsilon_A: A tensor_R S -> S,
epsilon_p: p tensor_R S -> S.
```

The first is surjective because `1 in A`; the second is surjective because
the reviewed source-open identity is exactly `pS=S`. They satisfy

```text
epsilon_A o M_S = epsilon_p.
```

Choose `S`-bases making both epsilon maps the row `(1,0,...,0)`.
Then the first row of `M_S` is `(1,0,...,0)`. Elementary row operations
clear the remaining entries of its first column, so over the **actual source**

```text
M_S ~ diag(1,M'),
N_S ~ diag(h(P,Q),N'),
M'N'=N'M'=h(P,Q) I_(mu-1),                               (5.1)
```

with

```text
det M' = unit * h(P,Q)^f,
det N' = unit * h(P,Q)^(mu-f-1).                         (5.2)
```

This algebraic split is the source-diagonal sheet. It recovers only the weak
inequality `f<=mu-1`; the separately reviewed retained-sheet theorem gives
the stronger `e f<=mu-1` when the singleton has normal ramification
`e>=2`. Therefore (5.1) is not being advertised as a numerical exclusion.

Its value is structural: the entire singleton problem is now a square
matrix factorization over the literal target, with one source-diagonal
trivial factor split off after the exact etale base change. Any proposed
singleton proof can attack this object with the two Keller derivations
instead of rebuilding chart-by-chart scalar balances.

## 6. Exact next discriminator

Differentiate (4.2) with the two target derivations
`partial_P,partial_Q`:

```text
(delta M)N + M(delta N) = delta(h) I_mu.                 (6.1)
```

After source base change these are the same derivations
`delta_P=kappa^(-1)J(-,Q)`,
`delta_Q=kappa^(-1)J(P,-)` on the diagonal source factor.

The high-value unresolved implication is now precise:

> show that the two differential identities (6.1), the source-diagonal
> split (5.1), and the local Smith data at the unique ramified prime force
> a **second** trivial source factor, a forbidden pole/zero in the residual
> factorization, or a literal-`R` integral reciprocal.

Any of those would improve the retained-sheet deficit and directly attack
the singleton branch. Merely taking traces of (6.1) reproduces
`delta log(det M)=f delta h/h` and is retired as scalar bookkeeping.

A reviewer should first audit finite freeness, the divisor of `det M_b`,
and the source-diagonal block split. Only after those pass should a worker
try the differential residual block. This is the intended replacement for
another norm/different rewrite.

## 7. Hostile controls and limits

* The family
  `Y_d=Spec C[a,t]`, `pi=(a,t^d+a t)`, with boundary
  `M=(a+d t^(d-1)=0)`, satisfies the finite-free and matrix-factorization
  conclusions. Its boundary ideal is principal and its open complement has
  nonconstant units, so it is not the actual polynomial source
  `X=A2`. This confirms that (4.2) alone is not an exclusion.
* The reviewed Danielewski open control has a genuine nonprincipal boundary
  ideal and source open `A2`, but `R=C[x,y]` is not contained in that
  normal surface. It does not satisfy the literal-normalization hypotheses
  used in Theorem 2.1.
* An automorphism has empty boundary and therefore no matrix `M_b) of this
  scope.

No claim is made that the residual matrix factorization has already been
contradicted. The point of this result is to replace the diffuse singleton
global data by one finite-free object carrying **both** the boundary and the
exact-J differential action.
