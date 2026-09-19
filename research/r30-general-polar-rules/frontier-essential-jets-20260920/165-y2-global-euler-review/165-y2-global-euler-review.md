# Y2 note 06: independent global Euler/missing-sheet review

20 September 2026. **PASS WITH SCOPE.** This is a fresh Luna Max audit of
`06-global-euler-missing-sheet-identity.md`. It audits the finite-flat local
degree identity, the global Euler calculation, and all quantifiers around the
finite exceptional set. It is not a JC2 proof and does not promote note02,
the graph, or the low-degree consequences.

## Frozen inputs

The observed repository head was

    main@9b3ed3380140fe2a10e8de64225b71eb356ed5ca.

The worktree was clean at review start. No PLAN, proof-graph, route-ledger,
or frozen-registry file was edited. Relevant hashes are:

| input | SHA-256 |
|---|---|
| `06-global-euler-missing-sheet-identity.md` | `9a004f4641145caa8b83b792c365904927c4483a9a124b2fb6b0c130dc9a5142` |
| note02 root-chart/boundary classification | `35a6bedd959df8f87eb7643da05574b7ad1b98b06d3bdcf2264c2f23160908f3` |
| note04 local missing-sheet budget | `bbf7ae3629eea6e5ecf56cb620fde3290e881026ed4b6e690d66cae9475e997c` |
| frontier README | `3ae9ac8169a88b4b1646c89bb32871fa4c577829f656d9db12be7da2321b9d97` |
| graph handoff | `00155481569b8e05a25c582b5fedeb1f3683a14adcde4b48ebd5fa4b25ccf878` |
| note02 review 164 | `846dd86064895f4773262bf40396cab3e68b8ed1afd39ca843ae206e875e3590` |
| note03--04 review 164 | `fc13066647db0c5ab1af02d6f6b7c763dbcaf1349082bf7684a5ced8704f62f1` |

Note 06 supplies no executable checker or replay receipt. The independent
review below is a reconstruction from the displayed algebra and the reviewed
conditional inputs.

## Fixed finite-normalizer hypotheses

The theorem is correctly stated for an actual polynomial Keller pair with

    X=A2 subset Y=Spec(S) --pi--> T=A2,

where `pi` is finite flat of rank `N`, `Delta=Y\\X` is a disjoint finite
union of smooth affine lines `E_j`, and each `E_j` maps finitely to the
normalization `D_i^nu=A1` of one actual nonproper curve component. The
disjoint-line and no-isolated-boundary statements are not proved in note 06;
they are inherited from note02/note04 and remain explicit dependencies.

Finite flatness is the right input for

    sum_(q in pi^(-1)(p)) d_q=N,

where `d_q` is the local fiber length. A normal finite-type surface over
`C` is Cohen--Macaulay, and finite miracle flatness over the regular
two-dimensional target gives finite locally free rank `N`. This should be
cited or restated in a promoted version; merely saying “normal surface” is
not by itself a proof without the equal-dimensional finite-dominant setup.

## Local excess and its quantifiers

For `q in E_j` over `p`, let `ell_q` be the local degree of
`a_j:E_j->D_i^nu` at q and let `e_j` be the generic transverse degree of
`pi` along E_j. The local inequality

    d_q >= e_j ell_q

is correct at the stated scope. Choose the relevant normalization branch
`a` over p and a nearby generic smooth point on that branch. The curve map
has `ell_q` nearby points specializing to q, and each has transverse degree
`e_j`; specialization of finite local fiber length puts their total inside
the length `d_q` at q. Other sheets only add nonnegative length. This remains
valid at a singular target value or a cyclic quotient point because the
calculation is made on nearby generic points and uses finite-flat length
conservation.

Therefore `epsilon_q=d_q-e_j ell_q` is nonnegative.

The theorem also correctly claims finite support, but the proof should make
the exceptional set explicit. Outside the finite set consisting of critical
points of the curve maps, intersections with other boundary/retained curves,
singular points of Y, and the finite-map branch/discriminant points along
the E_j, the transverse model is generic, `ell_q=1`, and `d_q=e_j`. Thus
`epsilon_q=0`. Equivalently, choose the finite target set `S0` below to
contain the images of every point where `d_q != e_j ell_q`; this is not a
circular assumption because the finite-map discriminant and the finitely
many curve intersections give such a finite set. The current phrase “any
other exceptional values needed” should be replaced by this explicit
quantifier before promotion.

## Local-to-global missing weights

At a generic smooth point of D_i, retained points lie in the Keller open and
are etale, while a missing E_j contributes `f_j` points each of transverse
length `e_j`. Consequently the generic deficit in *point count* is

    delta_i = sum_(j:i(j)=i) (e_j-1) f_j.

This is not the missing-sheet weight
`M_i=sum_j e_j f_j`; the note keeps those quantities distinct. At a finite
exceptional p,

    delta_p=N-#pi^(-1)(p)=sum_(q over p)(d_q-1).

Both formulas are correct under finite flatness and the Keller etale
restriction on X.

For a finite set S0 containing all curve intersections, singular points,
critical values, and the finite exceptional support above, the normalization
of D_i gives

    chi_c(D_i\\S0)=1-sum_(p in S0) b_(i,p).

Removing all singular points of D_i makes the normalization an isomorphism
on the remaining stratum, so the branch count `b_(i,p)` is the right number
of points removed. Stratifying T into T\\D, the smooth curve strata, and S0
then gives exactly

    chi_c(Y)=N-sum_i delta_i
                 -sum_(p in S0)[delta_p-sum_i b_(i,p)delta_i].

No etaleness along D is being assumed in this Euler calculation; the generic
fiber cardinalities and the finite local lengths are the only inputs.

## Cancellation of curve ramification

For fixed p and a normalization preimage a of p on D_i^nu, the finite map
`a_j:A1->A1` satisfies

    sum_(q:a_j(q)=a) ell_q=f_j.

Therefore

    sum_i b_(i,p)delta_i
      =sum_(q in Delta over p)(e_j-1)ell_q.

Combining this with `epsilon_q=d_q-e_j ell_q` gives

    delta_p-sum_i b_(i,p)delta_i
      =sum_(q in Delta over p)[epsilon_q+ell_q-1].

Finally, for a polynomial map A1→A1 of degree f_j, the derivative has
degree f_j−1 and

    sum_(q in E_j)(ell_q-1)=f_j-1.

The affine sum correctly omits infinity; the derivative's finite roots carry
exactly this total. Since S0 contains all nonzero terms, substitution into
the Euler formula and `chi_c(Y)=chi_c(X)+sum_j chi_c(E_j)=1+r` yields

    1+r=N-sum_j(e_j-1)f_j-sum_j(f_j-1)-sum_q epsilon_q
        =N-sum_j e_jf_j+r-sum_q epsilon_q,

and hence

    N-1=sum_j e_jf_j+sum_q epsilon_q
        =sum_i M_i+sum_q epsilon_q.

The identity and the inequality `sum_i M_i<=N-1` are therefore valid under
the stated finite-normalizer hypotheses.

## Dependencies and exact limits

The proof uses note02/note04 in a load-bearing way:

* disjointness of the E_j is needed both for
  `chi_c(Y)=1+r` and to prevent a local fiber factor from being counted for
  two missing divisors;
* purity/no isolated boundary is needed to write Delta as only the E_j;
* the A1 normalizations of D_i and E_j are needed for the Euler counts and
  the affine derivative identity;
* the local degree inequality is imported from note04;
* finite flatness and the Keller etale restriction are needed for every
  fiber-length formula.

If missing curves intersected, or if isolated boundary points remained, the
displayed identity would acquire correction terms. The note correctly does
not apply it to localized Jacobian-one controls, non-Keller controls, or
Kulikov surfaces. The automorphism control has `N=1`, empty Delta, and gives
the tautology `0=0`.

The identity is a budget, not an exclusion: it neither bounds pole orders or
Laurent depth nor forces a contradiction with the surviving `M_i=1`,
`g=n=1` classes. It does not establish N=1 or unrestricted JC2.

## First unsupported bridge

The first unsupported implication for any universal use remains upstream:

    every actual polynomial Keller source
      -> note02's algebraic root chart with d=1, actual e,
         disjoint smooth affine missing lines, and no isolated boundary.

Note 06 is sound once that source adapter and note04's local inequality are
granted. It does not repair or independently review those inputs. The only
local repair required in note 06 is to specify the finite exceptional set
supporting `epsilon_q` before invoking the global Euler stratification.

## Verdict

**PASS WITH SCOPE.** The finite-flat identity, local excess inequality,
Euler stratification, cancellation of curve-ramification terms, and exact
global formula are correct under the recorded note02/note04 hypotheses.
The finite-support quantifier for nonzero `epsilon_q` should be made explicit,
and the finite-flat/miracle-flatness input should be cited in a canonical
version. No exact checker was supplied or run, no graph/PLAN promotion was
made, and no unrestricted JC2 conclusion follows.
