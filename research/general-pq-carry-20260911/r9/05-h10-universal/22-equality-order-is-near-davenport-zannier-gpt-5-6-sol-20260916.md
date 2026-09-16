# R9-05: equality-order long gaps are near Davenport--Zannier systems

16 September 2026. GPT-5.6 Sol. **AUTHOR PROOF.** This is a structural reduction of the H10 equality branch, not an emptiness theorem.

Branch: `worker/r9-05-h10-universal-20260915`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.

## 1. Fractional-power tail setup

Let

    1<m<n, gcd(m,n)=1,
    Q(X)=1+q_2 X^2+...+q_m X^m,                           (1)

and expand

    Y(X)=Q(X)^(n/m)=sum_(j>=0) y_j X^j.                  (2)

Let

    P(X)=sum_(j=0)^n y_j X^j                              (3)

be the polynomial truncation. Assume the first nonzero tail is

    y_(n+1)=...=y_(n+ell-1)=0,
    y_(n+ell)!=0,                                         (4)

with `1<=ell<=m-1`. The upper bound is the truncation lemma of note 15: if all first `m-1` tails vanished, Q would be an mth power, impossible for a nontrivial depressed principal polynomial.

Return to the polynomial variable

    z=X^(-1),
    f(z)=z^m Q(1/z),
    g(z)=z^n P(1/z).                                      (5)

Then `f,g` are monic-degree-normalized principal polynomials of degrees `m,n`, and `g=[f^(n/m)]_+` at infinity.

## 2. Exact Wronskian degree from the first tail

Direct differentiation gives

    m*f*g'-n*f'*g
       =X^(2-m-n)*( n Q' P-m Q P' ).                      (6)

Since `Y=Q^(n/m)`,

    n Q' Y-m Q Y'=0.                                      (7)

Write

    Y-P=c X^(n+ell)+O(X^(n+ell+1)), c!=0.                 (8)

Substitution in (7) gives

    n Q'P-m QP'
      =m(n+ell)c X^(n+ell-1)+O(X^(n+ell)),                (9)

because `Q(0)=1` and `Q'(0)=0`. Therefore (6) has exact leading X exponent

    ell+1-m.                                               (10)

Equivalently

**Theorem 1 (gap/source dictionary).** The polynomial Wronskian

    W(z)=m*f*g'-n*f'*g                                    (11)

has exact degree

    deg W=m-ell-1.                                        (12)

In particular the longest possible gap `ell=m-1` is exactly the constant-Wronskian Davenport--Zannier case.

This is the intrinsic reason the H3 homogeneous moments see only the early tails: if the first `m-b` tails vanish, then `ell>=m-b+1` and

    deg W<=b-2,                                            (13)

so the first nonzero Wronskian fits exactly inside the H3 source polynomial of s-degree `b-2` rather than appearing in a homogeneous row.

## 3. Exact scalar-defect degree

Let

    lambda=lc(g)^m/lc(f)^n                               (14)

(the displayed normalization has lambda=1, but keep it for invariant wording) and set

    Delta(z)=g(z)^m-lambda*f(z)^n.                        (15)

Both terms have degree `mn`. From (8),

    P^m-Q^n=-m*c X^(n+ell)+O(X^(n+ell+1)).                (16)

Multiplying by `z^(mn)=X^(-mn)` gives

    deg Delta=mn-(n+ell)
             =mn-n-ell.                                  (17)

With

    K=mn-m-n,
    d=deg W=m-ell-1,                                     (18)

this becomes

    deg Delta=K+d+1.                                      (19)

Thus every equality-order survivor is a near-extremal polynomial abc pair whose excess above the Davenport--Zannier minimum `K+1` is exactly the source degree `d`.

## 4. Differential formulation

Dividing (11) by `f*g` gives

    d/dz log(g^m/f^n)=W/(f*g).                            (20)

Conversely, any degree-m/degree-n polynomial pair satisfying (11) with `deg W=d<m` has ratio decay at infinity of exact order

    m+n-d-1,                                              (21)

and hence scalar-defect degree `K+d+1`, provided the leading coefficient of W is nonzero. So (12) and (19) are two faces of the same equality-order datum.

At `d=0`, notes 17 and 20 give the weighted-tree/Davenport--Zannier classification. For `d>0`, the zeros of W are the additional critical points of the ratio map; the equality branch is a near-Belyi deformation with at most d finite critical-source zeros.

## 5. Relation to the general-b H3 moment rows

In the collapsed alpha=1 H3 system, the shifted source has s-degree `b-2`. The homogeneous moment rows are precisely

    j=b,...,m-1                                            (22)

when `b<=m`, pairing triangularly with

    t_1,...,t_(m-b).                                      (23)

Survival of every homogeneous row means the first tail index satisfies

    ell>=m-b+1,                                           (24)

and Theorem 1 then gives `deg W<=b-2`. The sourced moment rows `j<=b-1` are therefore not a technical nuisance: they are exactly the coefficients of the low-degree source polynomial W.

This explains why note 15 closes the translation-dominated case (there ell=1), but a lower-coefficient Newton face can survive by moving the first tail into the source window.

## 6. Why a local gap theorem cannot finish H10

The constant-source case `d=0` already has nonempty Davenport--Zannier families for every order, by the literature audit in note 20. Therefore no universal statement of the form

    "a gap of length close to m is impossible"

can be true without additional global marks.

For `d>0` the situation is less rigid, not more: the source polynomial W carries d+1 coefficients/critical data. Thus the missing H10 information is necessarily the two-ended/global marked coupling, not another one-variable tail nonvanishing lemma.

This is a rigorous route falsifier for trying to extend note 15 by proving that one of the homogeneous rows must always catch a tail.

## 7. Exact remaining equality-order target

Under H9 collapse, the universal H10 equality branch may be restated as follows:

> Exclude every global marked Laurent completion whose finite-place principal pair `(f,g)` is a near-DZ pair (11) with `deg W<=b-2`, while simultaneously satisfying the same pair's opposite endpoint, complete U1 rows, and original polynomial descent.

The old `(Piv_j)/(Res_j)` conditions are finite-coordinate presentations of this global gluing problem in the d=4 equality families; they are not mysterious extra local identities.

The complete raw coefficient system and the finite marked defect consumer of notes 02/05 and R10-01 are therefore the correct universal container.

## 8. Persistence decision

**PIVOT TO TWO-ENDED GLUING.** The first-tail/truncation route is finished at its maximal valid scope: it identifies the local equality geometry but cannot exclude it. Next use the opposite endpoint on the same near-DZ defect, preferably through a global residue/adjoint whose finite-place residues are exactly the W zeros and whose bottom value is the source-normalized affine moment.