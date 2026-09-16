# R9-05: raw bifiltered/Rees presentation and the required nonlinear defect graph

15 September 2026. GPT-5.6 Sol. **AUTHOR CONSTRUCTION; corrected scope; OPEN for source survival.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## Scope correction

The first version correctly built a bifiltered Rees matrix for the **linear** marked Keller system `G -> J(F,G)`, but then incorrectly placed the source-lag coordinates

    L_*=K W+a,  k_*=K mu+1

inside that linear cokernel. Those coordinates belong to the nonlinear binomial defect

    Dcal=G^m-Lambda F^n,

not directly to `G`. This version keeps the valid linear construction and adds the required finite algebraic graph of `Dcal`. No source-lag conclusion is drawn from the linear matrix alone.

## 1. Raw linear Keller system

Fix one marked corner and one H9 branch. Let `A` be the coefficient ring of note 02, retaining every `F` coefficient, root parameter, source mark, nonzero scalar and H9 equation. Let

    V_G=A^(S_G)                                            (1)

be the finite free module on the actual allowed `G` monomials. The complete marked Keller system is

    T(g)=b,
    T=[B_marks ; L_F],                                    (2)

with

    L_F[(p+q-1,i+j-1),(q,j)]
      +=(p*j-i*q)f_(p,i).                                 (3)

This linear system is exact and retains every row, rank drop, collision and zero stratum.

## 2. Two basis-compatible filtrations

Select an H9 nonzero root `beta` and put `x=u-beta`. For every fixed `t` row,

    u^r=sum_(k=0)^r binom(r,k) beta^(r-k)x^k              (4)

is a triangular basis change with diagonal one. Its inverse is

    x^k=sum_(r=0)^k binom(k,r)(-beta)^(k-r)u^r.           (5)

Thus finite-root Taylor coordinates are coordinates on the SAME raw polynomial coefficient module.

For the selected Newton pair `(pN,qN)` define

    nu(x^k t^j)=qN*k-pN*j.                                (6)

For the opposite supporting pair `(Ainf,Binf)` define on global monomials

    omega(u^r t^j)=Ainf*r-Binf*j.                         (7)

Because `x^k` has global degree exactly `k`, a nonzero `k`-jet has opposite degree at least `Ainf*k` before fixed row/deck shifts. No fractional remainder is used.

## 3. Rees matrix for the linear system

Rewrite every entry of (3), and every mark row, in the Taylor basis without discarding terms. Since all supports are finite, the two filtrations give a finite Rees homogenization

    T_Rees(X,Y),  b_Rees(X,Y).                            (8)

One can construct it entrywise by multiplying each monomial term by nonnegative powers of `X,Y` after row/column shifts, or intrinsically as the Rees module of the two finite filtrations.

The only facts needed here are:

- `X=Y=1` recovers the exact raw system (2);
- `X=0` records finite-root leading equations;
- `Y=0` records opposite highest-degree equations;
- every cancellation in a specialization comes from an **actual raw G column**.

For the universal nonpositive-lag H10 problem, this linear Rees matrix is a legitimate refinement of the complete stacked system of notes 02/05.

## 4. Source lag requires the nonlinear defect graph

Put

    K=mn-m-n

and choose the top scalar `Lambda` defining

    Dcal=G^m-Lambda F^n.                                  (9)

Because `F,G` have finite marked supports, `Dcal` has a finite explicitly bounded support. Introduce one variable `d_alpha` for every possible coefficient of `Dcal` and impose the finite graph equations

    d_alpha-[monomial_alpha](G^m-Lambda F^n)=0.           (10)

Let `V_D` denote this finite defect-coordinate space. The enlarged coordinate ring is the raw marked coefficient ring together with the `d_alpha`, modulo (10). It is nonlinear in `g` but finite and polynomial.

The identity

    J(F,Dcal)=m G^(m-1)J(F,G)                             (11)

is now an algebraic consequence of (2),(10), not an extra gauge choice.

Apply the same finite-root and opposite filtrations to the defect monomials `x^k t^j` and bifilter the graph equations (10). This gives a finite **Rees graph scheme**

    R_defect(X,Y)                                         (12)

coupled to the linear Rees system (8).

At `X=Y=1`, equations (8),(10) are exactly the actual marked pair and its actual polynomial defect. No formal root subtraction has been performed, so the opposite endpoint of every defect coefficient is genuine.

## 5. Correct location of the source-lag arithmetic

The source-lag formulas of note 04 concern the associated graded of the nonlinear defect graph (12). At a selected finite root, after the higher homogeneous defect equations are taken in the finite-root associated graded, the first possible sourced defect row has

    L_*=K W+a,                                            (13)

and its local source order is

    k_*=K mu+1.                                           (14)

These statements are **not** statements about `coker T_Rees`.

A same-gauge positive-lag proof must instead establish the following survival statement inside the coupled Rees graph:

> the finite-root defect source class at `(L_*,k_*)` cannot be killed by any actual higher defect coefficient compatible with graph equations (10) and the actual raw Keller columns (8) before opposite source order `I`.

If this is proved, positive `Lag=I-R_opp` is contradictory. If it fails, the killing term is an explicit actual coefficient/graph relation and must be retained in the full H10 stack.

This survival theorem remains OPEN.

## 6. Why this fixes the inherited-endpoint problem

Formal/effective-root normalization can remove higher defect rows locally while creating a remainder whose global polynomial membership is unknown. In (10)--(12) no such remainder exists. Every `d_alpha` is, by definition, an actual coefficient of the actual polynomial `G^m-Lambda F^n`. Hence its Taylor jet and opposite degree are two filtrations of the same polynomial object.

The cost is that the source-lag problem is nonlinear. That is unavoidable: the binomial defect itself is nonlinear in `G`.

## 7. Nonpositive lag

For `Lag<=0`, retain the full `S+d` residual rows of note 05 in the linear system (8). The defect graph (12) may be adjoined as additional consequences, but it cannot replace the complete linear source-membership problem.

All spaces are finite. Therefore any bifiltered cancellation sequence terminates after finitely many actual monomial levels. On surviving rank strata one returns to the augmented-minor/saturation criterion of note 02; no generic fraction-field argument is introduced.

## 8. Next executable calculation

On the narrow positive-lag conditions

    d0=0,
    mu=L,
    Ainf>K Binf Sslack,                                  (15)

construct the first two finite-root graded pieces of the **defect graph** (10), not merely of `T`. Classify the actual `d_alpha` with finite weight at or before the source level and compute their opposite weights. The first potential killer of `(L_*,k_*)` then has a concrete graph equation in the literal `F,G` coefficients.

If no killer exists before `I`, the positive-lag subroute closes without PN. If one exists, its vanishing/nonvanishing defines the next exact H9 stratum. For `Lag<=0`, do not truncate: return to the full stack.

## PERSISTENCE DECISION

**FOLLOW THROUGH on the coupled linear-Rees + nonlinear-defect-graph path.** The same-gauge ambiguity is removed, but the source-survival theorem is still open. The correction is substantive: `L_*,k_*` are henceforth used only in the defect graph, never in the linear Keller cokernel by itself.
