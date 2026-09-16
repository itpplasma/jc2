# Local Kummer Hamiltonian connection and the different

2026-09-16. Status: **AUTHOR PROOF / NEGATIVE CONTROL**, independent review pending. No H9, H10, stable-lattice producer, or JC2 promotion is claimed.

Decision: **FOLLOW THROUGH** on the multi-chart Hamiltonian connection, but **PIVOT** away from the naive assertion that regularity of the lifted Euler field alone excludes finite ramification.

Current main re-read before this chunk: `4e547206fa4cb54efb3dbe521851959da1bd8575`.

## 1. Exact local model at a finite branch divisor

Work in characteristic zero. Let `p` be a local parameter along a branch divisor dominating the `P`-line, and let the finite branch value be `q=phi(p)`. At the generic point of a tame ramification component of index `e>=2`, after the standard unramified/etale completion needed to extract the unit `e`-th root, the local normalization has coordinates `(p,t)` with

    q = phi(p) + t^e.                                      (1)

This is only a codimension-one completed local normal form. It is not asserted to be a global polynomial chart.

Define the target-coordinate derivations by

    D_p(p)=1, D_p(q)=0,
    D_q(p)=0, D_q(q)=1.                                    (2)

In `(p,t)` coordinates they are forced to be

    D_q = (1/e) t^(1-e) d/dt,                              (3)

    D_p = d/dp - (phi'(p)/e) t^(1-e) d/dt.                 (4)

Direct substitution proves (2), and because `D_q(phi')=0`,

    [D_p,D_q]=0.                                           (5)

Thus (3)--(5) are the exact local form of the commuting Keller frame at a finite ramification place.

## 2. Weighted Euler lift and the exact tangency obstruction

For positive weights `m,n` put

    V = m p D_p + n q D_q.                                (6)

Using (1),(3),(4),

    V = m p d/dp
        + ((n phi - m p phi')/e) t^(1-e) d/dt
        + (n/e) t d/dt.                                   (7)

The semidirect relation is visible directly:

    [V,D_q] = -n D_q.                                     (8)

For `e>1`, the only possibly nonregular coefficient in (7) is the `t^(1-e)` term. Hence

    V preserves the completed normalization ring k[[p,t]]
    along this divisor

if and only if

    n phi(p) - m p phi'(p) = 0.                           (9)

Equation (9) says precisely that the target weighted Euler field `m p d/dp+n q d/dq` is tangent to the local branch curve `q=phi(p)`.

This gives an important negative control. Ramification is NOT excluded by regularity of `V`: for `phi=0` and arbitrary `e>=2`,

    q=t^e,
    V=m p d/dp+(n/e)t d/dt                               (10)

is regular while `D_q=(1/e)t^(1-e)d/dt` is ramified/singular. Therefore the route

    Euler field regular/complete-looking at a chart
        => no finite ramification

is false without an additional theorem controlling the ordinary Hamiltonian connection/lattice.

The example (10) is a local tame-cover control, not a polynomial Keller counterexample.

## 3. The canonical logarithmic lattice always survives

Set

    h=q-phi(p)=t^e.                                       (11)

Although `D_q` does not preserve the integral local ring for `e>1`, the logarithmic derivation does:

    h D_q = (1/e) t d/dt.                                 (12)

Let

    B=k[[h]],   N=k[[t]],   h=t^e.

As a free `B`-module,

    N = direct_sum_(r=0)^(e-1) B t^r.                    (13)

On the special fibre `N/hN`, the logarithmic connection induced by (12) is diagonal:

    h D_q(t^r) = (r/e) t^r,

so its residue spectrum is

    0, 1/e, 2/e, ..., (e-1)/e.                           (14)

In particular

    Tr Res(h D_q) = (1/e) sum_(r=0)^(e-1) r
                  = (e-1)/2.                             (15)

This trace is independent of any root separation or sheet selector. It is the canonical local trace on the integral Kummer lattice.

## 4. Exact equality with half the different length

The relative differential module has the elementary presentation

    Omega_(N/B) = N/(e t^(e-1)) dt.                       (16)

Because `e` is a unit in characteristic zero,

    length_N Omega_(N/B) = e-1.                           (17)

Combining (15),(17),

    2 Tr Res(h D_q) = length_N Omega_(N/B).               (18)

The same equality is visible on the determinant line. The discriminant of `T^e-h` is a nonzero scalar times `h^(e-1)`, hence

    (1/2) h d/dh log Disc(T^e-h) = (e-1)/2.               (19)

Thus the R10-05 logarithmic discriminant/different invariant has an exact ODE interpretation: finite ramification is the nontrivial fractional residue spectrum of the logarithmic Hamiltonian connection.

## 5. Multi-chart consequence

The stable-lattice problem should therefore be stated more sharply.

At every finite-`Q` branch chart there is automatically a logarithmic integral lattice with residue (14). The missing JC2 theorem is NOT existence of that logarithmic lattice. It is the disappearance of its nonzero fractional residue/different, equivalently promotion from logarithmic regularity of `(q-q0)D_q` to ordinary regularity of `D_q` on some finite full-rank `C(P)[Q]` lattice.

This also explains why a positive-contact infinity chart alone cannot finish the stable-lattice route: at the finite branch chart the invariant to kill is the positive integer

    e-1 = 2 Tr Res(hD_q).                                 (20)

No signed cancellation between different places is needed or allowed at the level of different lengths.

## 6. Relation to H9/H10 and the Astra place correction

R11's earlier place bridge tried to infer finite-versus-pole behaviour from the root defect alone. The controller audit and Astra-B control show that the correct source index contains

    D_s=bW-aE,
    epsilon_s=ord_s(F_delta)-[a(mE-1)-bmW],

    j_s=-bZ/E+(m-1/E)D_s-epsilon_s.                       (21)

The local Kummer residue theorem above does not use the unguarded defect formula. It starts from an ACTUAL finite branch divisor and its ramification index `e`, so cancellation terms such as (21) are already absorbed in the true local parameterization.

For a future H9/H10 bridge the target is therefore:

1. follow each actual finite-`Q` place without a root switch;
2. identify its canonical logarithmic residue (14) inside the exact U1/H10 marked connection;
3. prove the complete source/mark incidence forces that residue to vanish;
4. conclude `e=1` placewise, hence `Diff(P,Q)=0` and invoke the existing global criterion.

The remaining hard step is item 2/3. This note does not identify the final H10 `I_1` moment with (15); that identification must be proved rather than guessed.

## 7. Predictions before the checker

Before any execution, the exact checker to be added next is predicted to verify symbolically for independent integers `e=2,...,6` and symbolic `phi(p)`:

P1. (3),(4) satisfy all four coordinate identities (2).

P2. `[D_p,D_q]=0` and `[V,D_q]=-n D_q` on a polynomial test family.

P3. Formula (7) follows from (6).

P4. For `phi=0`, `V` is regular for every tested `e>=2` while `D_q(t)` has valuation `1-e<0`; this is the ramified-Euler-regularity falsifier.

P5. On the basis `1,t,...,t^(e-1)`, the logarithmic residue is diagonal with entries `r/e` and trace `(e-1)/2`.

P6. The discriminant of `T^e-h` has `h`-valuation `e-1`, so half its logarithmic derivative equals the residue trace.

P7. The different presentation has length `e-1`.

A PASS is regression evidence for the written identities only. A FAIL forces repair before this note is used downstream.

## First gap

Prove or falsify an exact identification between the canonical finite-place logarithmic residue/different contribution above and the final marked H10 equality-order source after the one-root reduction. If it is only a change-of-lattice shadow, determine the integral gauge term explicitly. The branch cannot be closed by Euler regularity alone.
