# Independent proof audit: Route-A shear, arbitrary-prime, and first-trace packets

Date: 21 September 2026. Reviewer: independent Route-A audit.

## Frozen candidate and dependencies

The audit is against `main@3fae325856125f7a4f68cde9744ca911bd53f8fe`.
The worktree had unrelated pre-existing edits in `PLAN.md`,
`scripts/README.md`, `scripts/gate.py`, and untracked packets from other
workers. None of those files was edited by this audit. The candidate files
were unchanged in the worktree and were frozen by the following SHA-256
digests (Git blob IDs are included to make the review reproducible):

| artifact | Git blob | SHA-256 |
|---|---|---|
| AP/01-resonant-trace-packets.md | `a9a433e9eb97250096bfc07ff148096584b82da3` | `1277f46843ffbc552f99b61e8ad2c45a12131dba3c94313b24e0889deecf1ec1` |
| AP/02-simple-pole-coordinate-reduction.md | `63b07a522caf59e6aba3f217734ab0e8c97a7146` | `c8a70a54458c95f5d6d4f57e31919f0d52d0e499044536d15325dd816a539ec1` |
| AP/03-connected-controls-and-forcing-boundary.md | `1f733d18407c85bb84a5e08b77b2df5111cb03ec` | `5b0554663357df17453db8df60e5258eda15d97be59761464a83ea959f0612f1` |
| AP/check_ap.py | `8713bdf82acbe8c1392d8f8ec7f40707a234a40c` | `c81af35cf487fcabe9b66a0fa7cab1b773c6e450a235115b4ef3647a592ba49f` |
| AG/01-fixed-grid-and-generic-coordinate.md | `852f69e83a11f735f9581ca2ee050761f4e6659c` | `608af7fb0d15ae55d770b3fbe59f85aecd4625b3ad1545a2668083ee0ffeb8c9` |
| AG/02-synchronized-first-trace-coordinate.md | `c52a265338400024e7c2a93e83729103b65c4c7e` | `469cca1eaa414915c585d53280a7ce22b7602b4ab7f18eb7a8ca1f1fac9afc42` |
| AG/check_coordinate_trace.py | `3306bb8077f3254f2c609c4e309fdc321bf67b8f` | `92ace58e4e072e6fe14a0dc558ded048e0379a5b497f618fc32b85f35b5bcdd3` |
| AG/check_sparse_trace.py | `c97f19257cab580fe3e7628628ce591c625bf732` | `c8a15a3975cb91018dd4cde0d61f72e5c5524e7995b5c9caf5ad49d5c902842d` |

The directly consumed reviewed inputs were read at their literal current
files: CA's two-trace endpoint (`63f1ce95...`, SHA-256
`63f1ce95ac5dd8d88628f379b50a23cc56ad0efdbac5f68eb70222d5cbbb7629`), its
review (`6eead85d...`), the BP22 slack/equality proof (`eb13f877...`) and
review (`cc9d517a...`), the source-index proof (`14e7c4bd...`) and review
(`0418272b...`), and the reviewed whole-plane trace countercontrol
(`54a511cf...`). Their scopes are retained below; no author-level input is
silently promoted.

## Verdict summary

| claim | verdict | exact scope |
|---|---|---|
| AP Theorem RP (arbitrary residue degree and tied dominant factors) | **PASS** | complete finite DVR algebra in characteristic zero; gives a pole detector, not regularity |
| AP Theorem SP (polynomial simple-pole shear) | **PASS** | an actual missing prime with a source coordinate x satisfying v_M(x)=-1, plus the stated rational coefficient-field hypothesis |
| AP Theorem Z1 (the c_1=0 primitive constraint) | **PASS** | the same whole-plane polynomial Keller source and the generic smooth point of M |
| AP (4.1)--(4.2) two-trace endpoint | **PASS** | one globally missing residue-one prime; the endpoint is conditional on the displayed trace regularity |
| AP Theorem GSP | **PASS** | one missing prime, no isolated omissions, simple-pole coordinate, and the cited cylinder/fibration hypotheses |
| AP connected controls and forcing boundary | **PASS** | exact controls; neither is an actual Keller counterexample or a source-forcing theorem |
| AG Theorem FG (fixed passport grid) | **PASS** | complete actual normalization at a generic target divisor, with the listed missing factors and total trace |
| AG Lemma GL (one generic linear coordinate) | **PASS** | finitely many missing height-one primes in the actual open immersion X subset Y |
| AG Corollary FC | **PASS** | conditional inversion test; it assumes regularity of all displayed sparse traces |
| AG Lemma SM and Theorem FE | **PASS** | actual finite list of components and a source-dependent legal triangular coordinate change |
| AG Corollary FT | **PASS** | equivalence of *universal* first-coordinate trace regularity and JC2; not a fixed-frame assertion |

There is no first bad bridge inside the stated mathematical claims. The
overall result is therefore **PASS, scoped**. The packets do not prove the
source-forcing implication needed to use the detectors against a genuine
nonproper Keller map.

## 1. AP arbitrary-prime detector (RP)

Let s=p/q be the reduced maximal pole slope. Since the normalized pole
order is integral, q divides a_j for every dominant factor. Hence

\[
 b=u^p z^q
\]

is integral in every completed factor and is a unit exactly on the dominant
factors. The reduction of the finite-algebra trace is

\[
 [u^{pr}\operatorname{Tr}(z^{qr})]
 =\sum_{j\in D_0}a_j\operatorname{Tr}_{l_j/k}(\beta_j^r).
\]

The filtration argument gives the factor a_j, including ramified and
nontrivial residue extensions; retained and nondominant factors reduce to
zero after this scaling. The least common multiple h of the nonzero
residue minimal polynomials has a nonzero constant term, and

\[
 M_0=\sum a_j f_j\ne0
\]

in characteristic zero. Applying the recurrence h(beta_j)=0 shows that
some M_r, with 1 <= r <= deg h, is nonzero. The order statement and

\[
 qr\le q\sum f_j\le\sum a_jf_j
\]

follow. This is a total field trace calculation, not a branchwise trace
substitution. The repaired residue-extension control (k=\mathbb C(s)),
(l=k(\alpha)), (alpha^f=s), is genuine; adjoining \(\sqrt 2\) to a
complex constant field would not have been.

The tied-factor and earlier-subleading-pole warnings are mathematically
correct. In particular, RP detects one maximal-slope moment and does not
claim that it is the first pole among all powers.

## 2. AP simple-pole reduction and the whole-plane primitive

At a generic smooth point of (M), use (t=x^{-1}) and a rational lift
(s) of a parameter on (M). With

\[
 y=\sum_jc_j(s)t^j,
 \qquad dx\wedge dy=-\sum_jc'_j(s)t^{j-2}\,dt\wedge ds,
\]

the actual Keller volume has order (a-1) along (M). Therefore all
(c_j) with (j<a+1) are constants and (c_{a+1}) is nonconstant. Removing
the finite nonpositive part uses a genuine polynomial (H(x)); no (x^{-m})
term is smuggled into a source shear.

The (c_1=0) step is also valid. On the original whole plane,

\[
 (P/\kappa)dQ-(-y\,dx)
\]

is an exact polynomial one-form (dG). The first term extends regularly to
the finite normalization, and an exact rational differential has zero
coefficient of (t^{-1}dt). The coefficient of that term in (-y,dx) is
(c_1), so (c_1=0). This uses whole-plane polynomiality and the constant
Jacobian; it is not a consequence of bare divisor volume order.

With one missing prime and no isolated omissions, normality then gives the
sheared companion y' in S. If the missing residue degree is one, CA's
reviewed trace theorem leaves exactly the one possible pole-bearing trace
Tr(x^a); the two-trace endpoint is correctly conditional.
For arbitrary residue degree, AP's RP supplies the finite list of powers but
does not make them regular.

The use of the classical cylinder result in GSP is correctly scoped. The
cited Jelonek--Tibăr source states that a cylinder-like open set extends to a
the C-fibration and that a multiplicity-one fibre component contains
no singular point; its Corollary 2.3 makes the complement components copies of
the affine line. Applied to X=A1_x x A1_y contained in Y, the
one-missing/simple-pole hypotheses put M over infinity with
multiplicity one. Since X is smooth, this makes Y smooth in the only
possible boundary locus. The lifted coordinate on M=A1, the
formal (t,s) collar, and the closedness argument for source coordinate
lines then justify 2 <= m <= a. This is not a statement that every
missing prime has a simple-pole coordinate.

The external theorem was checked at the publisher's page:
[Jelonek--Tibăr, Definition 2.1, Theorem 2.2 and Corollary 2.3](https://link.springer.com/article/10.1007/s00208-014-1100-0).

## 3. AP controls

The rational exact-Jacobian family is correctly identified as living on a
localized source, with a second missing divisor. It is therefore a connected
field control, not a whole-plane Keller example. The complementary polynomial
family has an interior critical curve and is not a Keller map. These controls
show exactly why exact volume, scalar Euler data, or a connected finite field
alone cannot force trace regularity. The packet does not use either control as
a counterexample to JC2.

## 4. AG fixed-grid and generic-coordinate results

For a component C_i, let A_i be the lcm of the actual normal indices
and c_i=sum f_j over missing factors. Every dominant slope denominator
divides A_i. After scaling, the leading trace is a weighted sum of at
most c_i nonzero residue conjugates with positive integer weights a_j.
The Vandermonde determinant with exponents (1,\ldots,d) is nonzero, even
when the first moments cancel. This proves FG and the conditional FC endpoint,
including missing unramified factors and total trace.

At a missing prime, x and y cannot both be regular: otherwise the
valuation's center would lie in the original open X, contradicting that
the prime is in Y minus X. If their pole orders differ, a constant
linear combination has the dominant pole; if they tie, at most one constant
\(\lambda\in\mathbb C\) cancels the leading residue. Thus the finite union of
exceptional constants is valid even when the residue field is nontrivial.

## 5. AG synchronized first trace and universal endpoint

The simultaneous-moment lemma is valid. Embed the finitely many residue
coefficient fields in a common algebraically closed field only to test
nonvanishing. The product of the component sequences has at most
\(\prod_i c_i\) bases, and after grouping coincident bases its coefficients
are sums of positive integers, hence nonzero in characteristic zero. A
Vandermonde argument gives one common \(\ell\), not a separate
component-dependent exponent.

The choice of T makes the y-term strictly higher valuation than the
dominant z^(A*T*ell)-term at every missing factor. Retained factors are
integral. Consequently the same total trace has a pole at every complete
nonproper component. The pair (W,-z) is a determinant-one polynomial
coordinate change with the displayed inverse, so this is an actual source
coordinate, not a formal local substitution.

The quantifiers are important:

* A,T,ell, and the coordinate W, depend on the actual finite
  normalization and its valuation passport;
* the common ell is selected simultaneously for all target components;
* the trace is the total field trace, including retained factors and all
  residue-degree copies;
* no fixed exponent or one coordinate is asserted uniformly for all Keller
  maps.

The universal equivalence in FT is nevertheless logically correct. If every
polynomial Keller pair has regular first trace in its displayed source
coordinate, apply that universal assertion after the legal source coordinate
change whose first coordinate is (W). FE then contradicts any nonproper
divisor. This is not the invalid fixed-frame inference that regularity of
one chosen Tr(x) for one map implies finiteness.

## 6. Independent execution

The submitted checkers were replayed with outputs outside the repository:

```text
AP/check_ap.py                 PASS_FINITE_AUTHOR_REGRESSIONS_ONLY  1126 assertions
AG/check_coordinate_trace.py   PASS_FINITE_CONTROLS_ONLY              824 assertions
AG/check_sparse_trace.py       PASS_FINITE_CONTROLS_ONLY             1111 assertions
```

Python 3.14.6 and SymPy 1.14.0 were used. I also ran the separately written
`independent_oracle.py` in this review directory. It uses Newton power sums,
direct Laurent coefficient extraction, explicit determinant/inverse checks,
weighted synchronization, and the all-index residue formula rather than the
submitted companion-matrix/checker implementation:

```text
PASS_INDEPENDENT_ROUTE_A_SHEAR_ORACLE
counts: synchronization 240, residue 64, tied 6, newton 88,
        coordinate 14, primitive 42, residue_formula 1175
```

These are finite behavioral checks. They do not certify the all-degree
valuation proofs, the source applicability of the cylinder theorem, trace
regularity, or JC2.

## First remaining source-forcing arrow

The packets establish the following useful implication:

\[
 D\ne\varnothing
 \Longrightarrow
 \text{there is one actual polynomial source coordinate }W
 \text{ whose total trace has a pole at every }C_i.
\]

What is still missing is a Keller-specific implication in the opposite
direction, for example

\[
\text{whole-plane polynomial Keller data}
 +\text{ absence of interior critical divisors}
 \Longrightarrow
 \operatorname{Tr}(W)\text{ is regular},
\]

for the source-dependent coordinate W, or a different source-global
identity that contradicts the nonzero leading residue. BP22's equality
classifier only supplies a conditional one-prime handoff in irreducible
support. CA's saturated all-(k) containments do not supply trace
regularity. The connected exact-Jacobian and whole-plane non-Keller controls
show why dropping either whole-plane polynomiality or constant Jacobian is
unsafe.

Accordingly, no new complete source sector is excluded and no graph status
should be promoted on the basis of these packets alone. The exact residual is
Route-A trace regularity (and, beyond the one-prime equality sector, coverage
of arbitrary missing-prime configurations).

## Non-claims and reopening conditions

This review does not prove trace regularity, a universal source-global
adapter, unrestricted JC2, or any polynomial Keller counterexample. Reopen if
a later consumer treats the common algebraic closure in SM as a deformation
of the source, replaces total trace by a branch trace, fixes lambda,T,ell
independently per component, applies GSP without a simple-pole coordinate or
without the one-missing/no-isolated-omission hypotheses, or uses FT as a
fixed-frame statement.
