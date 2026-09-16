# R9-05: terminal radial contact gives an extremal defect and a weighted-tree dessin

16 September 2026. GPT-5.6 Sol. **AUTHOR PROOF, conditional on the exact H9 radial-contact interface.** This note does not yet exclude the contact.

Branch: `worker/r9-05-h10-universal-20260915`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.

## 1. Exact H9 terminal input

Assume the terminal alternative supplied by the independently reviewed radial H9 routing theorem. Thus the SAME complete marked pair occurs in a chart

    x=A(tau)+v*tau^R,  y=tau^(-H),

with retained inverse source marks, and its highest radial rows are

    F=h(v)*tau^(mD)+lower,
    G=k(v)*tau^(nD)+lower,                                (1)

where

    deg h=mE,  deg k=nE,
    D*(n*h'*k-m*h*k')=-H*kappa=:D*C,                     (2)

so

    n*h'*k-m*h*k'=C != 0.                                (3)

Here `1<m<n`, `gcd(m,n)=1`, `D,E>=1`, and `kappa!=0`.

No auxiliary remainder is used below: `h,k` are the actual terminal top-row coefficients of the continuing pair.

## 2. Squarefreeness and coprimality

**Lemma 1.** `h` and `k` are squarefree and coprime.

Proof. If `beta` is a common root, both terms of (3) vanish there. If `beta` is a multiple root of `h`, then `h(beta)=h'(beta)=0`, again contradicting `C!=0`; similarly for `k`. QED.

In particular `h` has exactly `mE` distinct roots and `k` exactly `nE` distinct roots.

## 3. Exact degree of the scalar-adjusted defect face

Put

    N=mnE,
    L=(m+n)E-1,
    K=mn-m-n,
    a_h=lc(h), a_k=lc(k),
    Lambda=a_h^n/a_k^m.                                  (4)

Define the angular scalar defect

    d(v)=h(v)^n-Lambda*k(v)^m.                            (5)

Both summands have degree `N` and equal leading coefficient.

From (3),

    d/dv log( h^n/(Lambda*k^m) ) = C/(h*k).               (6)

At infinity the right side has exact order `(m+n)E`, with nonzero leading coefficient `C/(a_h*a_k)`. Since `(m+n)E>=2`, integration at infinity shows

    h^n/(Lambda*k^m)-1
       = c_infty*v^(-L)+O(v^(-L-1)),
    c_infty != 0.                                         (7)

Multiplying by `Lambda*k^m`, of degree `N`, gives

    deg d = N-L = K*E+1.                                  (8)

This is exact, not merely the Mason lower bound.

**Lemma 2.** `d` is squarefree and coprime to `h*k`.

Proof. At a root of `h` or `k`, the other summand in (5) is nonzero by Lemma 1, so `d` is coprime to `hk`. If `d(beta)=d'(beta)=0`, then the rational function `h^n/(Lambda*k^m)` has value one and zero derivative at `beta`, contradicting (6), whose right side is finite and nonzero there. QED.

Thus the terminal face of the global scalar defect has the smallest possible degree and no hidden multiplicity.

## 4. Extremal abc equality

The three pairwise coprime polynomials

    h^n,  Lambda*k^m,  d

satisfy

    h^n-Lambda*k^m=d.                                    (9)

Their radical has degree

    deg rad(h^n*k^m*d)
       =mE+nE+(K*E+1)
       =mnE+1=N+1.                                       (10)

Hence polynomial Mason--Stothers is attained with equality:

    max(deg h^n,deg k^m,deg d)
      =N=deg rad(h*k*d)-1.                               (11)

The terminal radial contact is therefore an extremal Davenport--Stothers triple.

## 5. Exact Belyi passport

Let

    R(v)=h(v)^n/(Lambda*k(v)^m).                          (12)

Equation (6) shows its only critical points are roots of `h`, roots of `k`, and infinity. The ramification indices are

- `n` at each of the `mE` roots of `h`, over `0`;
- `m` at each of the `nE` roots of `k`, over `infinity`;
- `L=(m+n)E-1` at `v=infinity`, over `1`.

The remaining roots of `d` are simple points over `1`; by (8) there are `K*E+1` of them.

Riemann--Hurwitz is saturated:

    mE(n-1)+nE(m-1)+(L-1)=2N-2.                          (13)

Hence no critical point is omitted. The exact passport is

    over 0:        [ n^(mE) ],
    over infinity: [ m^(nE) ],
    over 1:        [ L, 1^(K E+1) ].                      (14)

This is the radial specialization of note 16, now directly on the actual H9 terminal pair.

## 6. Weighted-tree model

Take the dessin of (12). It has

    B=mE black vertices,
    W=nE white vertices,
    N=mnE edges,
    F=K E+2 faces.                                        (15)

All but one face correspond to fixed points over `1`, hence are digons; the remaining face has boundary length `2L`.

Collapse one edge from each digon. Because there are `K E+1` digons, the resulting connected bipartite graph has

    N-(K E+1)=(m+n)E-1=B+W-1                              (16)

edges and therefore is a tree `T`.

Each tree edge `e` remembers a positive integer multiplicity `w_e>=1`: the number of parallel dessin edges collapsed onto it. The vertex conditions are exactly

    sum_(e incident to black b) w_e = n,
    sum_(e incident to white w) w_e = m.                  (17)

Conversely, a connected bipartite plane tree with these positive integer edge weights expands by parallel copies to a dessin with passport (14). Thus every terminal contact determines such a weighted tree.

## 7. Cut formula and the no-balanced-cut condition

Orient each tree edge from black to white and regard every black vertex as supply `n`, every white vertex as demand `m`. Since total supply and demand are both `mnE`, the flow on a tree is unique.

**Lemma 3 (cut formula).** If removing an edge `e` leaves a component containing `B_e` black and `W_e` white vertices, then

    w_e = | n*B_e - m*W_e |.                              (18)

Proof. Sum the vertex balance equations (17) over the component. Every internal edge contributes once to a black sum and once to a white sum and cancels; only `e` crosses the cut. QED.

Consequently every proper cut satisfies

    n*B_e != m*W_e.                                       (19)

Since `gcd(m,n)=1`, a zero flow would be equivalent to

    B_e=m*q, W_e=n*q                                      (20)

for some `1<=q<E`. Thus the terminal dessin is an **indecomposable uniform transportation tree**: no edge separates off a smaller balanced `(m q,n q)` block.

Equation (18) also gives the universal bound

    1 <= w_e <= max(m,n)=n,                               (21)

and determines all edge multiplicities from the unweighted tree alone.

## 8. Exact leading face of the global polynomial defect

Let the global scalar passport be

    Delta_global=Q_source^m-Lambda_global*P_source^n,      (22)

with `Lambda_global` transported through the actual H9 chain by the shared-vertex coefficient ratio. At the terminal chart, the highest coefficients of `F,G` are `h,k`; hence

    Lambda_global = a_k^m/a_h^n = Lambda^(-1).            (23)

Therefore the terminal top radial face of `Delta_global` is exactly

    k^m-Lambda_global*h^n
      = -Lambda^(-1)*d(v),                                (24)

up to the common radial monomial `tau^(mnD)`. In particular its angular coefficient is squarefree of degree `K E+1` and nonzero at every root of `h*k`.

This is a property of the SAME global defect used by the finite marked reconstruction theorem of R10-01; no separately normalized local defect is introduced.

## 9. What is now reduced, and the next exact obstruction

The terminal positive-contact problem no longer has arbitrary angular coefficients. Its entire top face is encoded by an indecomposable weighted bipartite tree satisfying (17)--(20), and the global defect begins with the squarefree third-fibre polynomial (24).

A universal H10 exclusion can now be obtained by either of the following exact statements:

1. prove that the transported original source/endpoint marks force a balanced cut (20), contradicting positivity of the tree edge;
2. prove that the finite marked reconstruction of the global defect necessarily decomposes the terminal dessin into two balanced blocks;
3. construct from a leaf/pruning operation a strictly smaller complete marked terminal state, contradicting the H9 termination measure.

The next executable route is (3): use the cut formula to analyze leaf removal. Every leaf is white or black; a black leaf would carry weight `n` and is impossible because its adjacent white total is only `m<n`. Thus **every leaf is white**, has incident edge weight `m`, and its adjacent black vertex has residual weight `n-m`. This is the first Euclidean reduction step and is forced at every terminal contact.

The open point is to realize that forced combinatorial pruning as an exact marked algebraic reduction of the SAME pair/defect. No such lift is asserted here.

## 10. Persistence decision

**FOLLOW THROUGH via fallback D.** The contact is now an indecomposable weighted transportation tree, and its leaves force the Euclidean remainder `n-m`. Next: derive the corresponding algebraic leaf factorization from (3)/(9) and test whether deleting a white leaf produces a lower marked source-contact system with exponent pair `(m,n-m)` or an equivalent strictly decreasing invariant. If the algebraic lift fails, record the precise obstruction and return to the complete marked defect reconstruction of R10-01.