# Review: nonmonic valuation algebra and heavy missing-prime adapter

20 September 2026. **PASS WITH SCOPE.** This is an independent Luna review
of the source-polynomial valuation calculation and the conditional
source-labelled Euler/heavy-prime refinement. It does not promote PLAN.md,
the proof graph, or the frozen registry.

## Review-input freeze

The packet was initially read at `main@8cd043d16fd36d5f44071b292bcc6deb8c36f0c9`;
the wording repair was replayed against current `main@d0dd6f81c03929b2c981ab91b2f143246f9a3eb0`.
The reviewed files and SHA-256 digests are:

| file | SHA-256 |
| --- | --- |
| `frontier-essential-jets-20260920/nonmonic-survivor-valuation-algebra.md` | `e2f6fe1283ccd063e293c398d35ecf9419ee368eae206b234852d96ddc90554e` |
| `frontier-essential-jets-20260920/check_nonmonic_valuation_algebra.py` | `de737ca4af0b49e62e3f95379eb3929a632db56d418830d6f7e73e63034b6145` |
| `frontier-essential-jets-20260920/heavy-missing-primes-and-classical-euler-adapter.md` | `a594251e03747347e8c7b7c430c992f9e7bcec5f72864cca254ea7f001f158cc` |
| `frontier-essential-jets-20260920/06-global-euler-missing-sheet-identity.md` | `dc971cae9e4cfee3fc0d15f76686f4e37bd516db897b157d739fae88bb3cf048` |
| `134-finite-cycle-stabilizer-review/134-finite-cycle-stabilizer-review.md` | `c460556d4fd39ad8b3d3551becb0c94423c37de1bd72f62428f86fa8496c5c02` |

The original scoped input patch was empty; the only subsequent change in
this review cycle is the wording repair recorded in the heavy note. Unrelated
concurrent worktree edits were not part of this review.

## Exact replay

Command:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-essential-jets-20260920/check_nonmonic_valuation_algebra.py
```

The replay returned `status: PASS` under Python 3.14.6 and SymPy 1.14.0,
with all seven displayed relations, the Jacobian and two curve restrictions,
and parameter checks for `h=1,...,6` (`e=h+3`). The checker itself correctly
declares that its all-degree and all-`h` conclusions come from the written
proof, not from this finite replay.

As a separate bounded arithmetic control, I enumerated the claimed generator
semigroups for `h=1,...,8`, `q<8`, `ell<4`, and `i<15`; 1,275 legal normal
monomials were all generated. This is only a finite consistency check.

The Orevkov PDF was also read at the cited primary URL. Its streamed
SHA-256 in this run was
`f80d4a7d7e04987ce7dece58f33cff20ea9210183ca3ffd4488f39a2147532db`.
The relevant Lemma 5.2 statement is: for a finite-model point `x` on the
image of an irreducible boundary component `l`, equality of the local and
generic multiplicities implies that the image branch is nonsingular and the
restriction of the map to `l` is a local embedding. This is the precise
published interface used below; the comparison with the affine finite
normalizer remains a project hypothesis.

## 1. Nonmonic valuation algebra

### 1.1 Source ring and exact valuation

For

```text
x=z^(-2),  y=z^(-3)+z+z^6 w,
H=y^2-x^3-2x,  K=xH-1,
```

the displayed expansions are correct:

```text
H=z^2+2z^3w+2z^7w+z^12w^2,
K=2zw+2z^5w+z^10w^2.
```

The presentation

```text
C[x,y,H,K]/(y^2-H-x^3-2x, xH-1-K)
```

is isomorphic to `C[x,y]`. With the stated lexicographic order, the leading
monomials are `y^2` and `xH`, which are relatively prime. Hence the standard
monomials

```text
x^i y^j H^ell K^h,  j in {0,1},  i*ell=0
```

are a valid basis. Their leading Laurent terms have value
`-2i-3j+2ell+h` and coefficient `(2w)^h`.

The no-cancellation argument is sound. For a fixed value and fixed `h`, the
parity equation determines `j`, then `ell-i`, and `i*ell=0` determines
`i,ell`. For different `h`, the powers of the independent residue variable
`w` are linearly independent over `C`. Thus the valuation of every nonzero
finite source polynomial is the minimum of its normal-monomial values. The
argument also relies correctly on retaining `w` as a generic residue variable;
specializing it to zero first would change the valuation problem.

### 1.2 The valuation algebra generators

Theorem 2 is correct:

```text
A_v=C[H,K,L,U,V,W],
L=xK^2, U=yK^3, V=yHK, W=yH^2.
```

Every nonnegative normal monomial falls into exactly the factorization classes
listed in the author note:

* `ell=0,j=0`: `L^i K^(h-2i)`;
* `ell=0,j=1`: `L^i U K^(h-2i-3)`;
* `i=0,j=0`: a product of `H,K`;
* `i=0,j=1`: `U`, `V`, or `W` according as `ell=0,1,>=2`.

The seven relations in (6) were replayed exactly. The note is correct not to
call them the full six-variable kernel without an elimination proof.

### 1.3 Residue and associated graded claims

The residue calculation is also correct:

```text
H,K,W -> 0,  V -> 2w,  L -> 4w^2,  U -> 8w^3,
```

so `A_v/I_E=C[w]`. The associated graded statement
`gr_v(A_v)=C[Wbar,Vbar]`, with degrees `1` and `0`, follows from the
injective initial-term map into `C[w,z]` and the initials `z` and `2w`.
No coordinate-pair or quasi-finiteness conclusion follows from this; the
explicit example `(H,K)` still contracts `H=0`, with `J(H,K)=-2yH`.

### 1.4 All-`h` extension

Theorem 3 is valid for the stated two-term family

```text
x=z^(-2),  y=z^(-3)+z+z^(h+5)w,  h=e-3>=1.
```

The values `v(H)=2`, `v(K)=h` and the normal-monomial value formula are
correct. The even/odd semigroup proof for `ell=0,j=0`, the `yK` reduction
for `j=1`, and the `ell=1`/`ell>=2` cases cover the displayed generator
sets. The bounded enumeration above independently checks the pattern beyond
the checker’s `h<=6` range. The result is still only a fixed Laurent-chart
family, not an all-source theorem.

## 2. Global Euler and heavy-prime refinement

### 2.1 Euler identity

Under the explicit actual-source hypotheses—one common finite normalization
`X=A^2 subset Y`, finite flat degree `N`, exhaustive disjoint smooth affine
line boundary `Delta=union E_j`, no isolated boundary pieces, and the
pointwise local-length inequality—the identity

```text
N-1 = sum_j e_j f_j + sum_(j,q) epsilon_(j,q),
epsilon_(j,q)=d_q-e_j ell_(j,q)>=0
```

is correct. The proof via `chi_c(Y)=chi_c(A^2)+r=1+r`, constructible
integration of the finite fiber length, and affine Riemann--Hurwitz for each
`E_j -> D_i^nu` has the signs and constants right. The same-source status is
important: the formula is not valid for a localized or non-Keller control
with a different Euler characteristic or retained ramification.

The decomposition

```text
sum_i M_i + sum epsilon = N-1,  M_i=sum_(j->D_i)e_j f_j
```

is therefore a valid conditional strengthening of the reviewed global budget.

### 2.2 Heavy-prime theorem

Theorem 3 is correct under its recorded inputs. If `e_j>N/2`, then the global
budget gives `e_j f_j<=N-1`, hence `f_j=1`. The finite map from `E_j=A^1`
to `D_i^nu=A^1` is then degree one and injective. If it were the entire
nonproper curve, `D_i` would be topologically `A^1`, contradicting the
reviewed Chau/finite-cycle restriction for a nonempty Keller exceptional
curve. Hence another target component and another missing boundary component
exist.

If every point of `E_j` had `d_q=e_j`, the exact Orevkov Lemma 5.2 interface
(after the finite-normalizer comparison) gives a smooth locally embedded
image branch at every point. Since `f_j=1`, there are no distinct
normalization preimages over one target point; hence `D_i` itself is a smooth
affine line. The reviewed no-`A^1`-component restriction rules this out.
Thus some `d_q>e_j`; because `f_j=1` implies `ell_(j,q)=1`, this is a
strictly positive `epsilon_(j,q)`. The budget then gives

```text
N-1 >= e_j+(r-1)+1,
e_j <= N-r-1,
sum_i M_i <= N-2.
```

Consequently `e_j<=N-3` for `N>=5`, and the `m=2,e=4` chart is not ruled
out by this argument before `N>=7`. These are real conditional restrictions,
not a universal closure.

The source note now contains the advised wording repair: the Euler
decomposition itself gives `e_j f_j<=N-1`; M1 supplies retained-branch
existence and the mixed local record, but is not needed for this particular
one-line bound.

## FIRST BAD BRIDGE / SOURCE-COVERAGE GAP

There is no invalid algebraic step inside the stated nonmonic theorems, and
no invalid implication inside the heavy theorem once its actual-source,
boundary, local-excess, finite-cycle, no-`A^1`, and Orevkov-comparison inputs
are assumed.

The first unsupported implication for global use is:

```text
arbitrary hypothetical Keller source
  => the explicit nonmonic chart (1), with its residue parameter nonconstant,
     transverse index e=h+3, and a Keller pair in A_v;
```

The nonmonic note explicitly does not prove this adapter. In particular,
`A_v` finite generation, `gr_v(A_v)` polynomiality, or the existence of
some pair with Jacobian one does not produce the actual missing prime or the
required quasi-finite/nonconstant residue map. A chart polynomial ring is
not a source-labelled Keller boundary record until that bridge is supplied.

For the heavy-prime theorem, the corresponding first unclosed global input
is the full source-to-normalizer package: derive from an arbitrary
hypothetical Keller map the exhaustive disjoint `A^1` boundary, no isolated
pieces, the exact identification of `d_q` with Orevkov’s finite-model local
multiplicity, and the local inequality `d_q>=e_j ell_(j,q)`. Those inputs are
available as project interfaces in the cited boundary-budget material, but
they were not re-proved by this packet and should not be inferred merely from
the valuation algebra or the reviewed target-cycle note.

## CONDITIONAL SUFFIX THAT SURVIVES

1. The all-degree valuation algebra for the displayed nonmonic Laurent family
   is an exact source-polynomial result.
2. The global Euler/missing-sheet identity and the heavy-prime consequences
   are valid for one actual finite normalization satisfying the written
   boundary and local-rigidity hypotheses.
3. The two pieces can be consumed together only after a source-to-chart
   identification and a common actual-source record are independently supplied.

## NON-CLAIMS

This review does not prove `I_P != (1)`, does not produce a polynomial Keller
nonautomorphism, does not exclude all positive-essential jets, does not show
that every actual source is in the nonmonic family, and does not prove JC2.
The finite checker is not an all-degree or source-coverage verifier. The
heavy-prime corollary does not eliminate the `N>=7` nonmonic chart.

## REOPENING / PROMOTION CONDITION

Promote the heavy restriction only after a fresh review of the full
boundary-to-normalizer adapter and the Orevkov local-multiplicity comparison.
Promote the nonmonic chart as a live actual-source consumer only after an
exact construction of the residue map and the Jacobian-one pair in the same
original finite normalization, including all collision and rank-drop strata.
The next distinct mathematical task is to attack one of these adapters, not
to repeat the finite generator enumeration.
