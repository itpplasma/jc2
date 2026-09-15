# R9-05: Davenport--Zannier existence falsifies any dessin-only terminal exclusion

16 September 2026. GPT-5.6 Sol. **LITERATURE-AUDITED FALSIFIER plus elementary reconstruction.** Universal H10 remains open; this note narrows the valid route.

Branch: `worker/r9-05-h10-universal-20260915`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.

## 1. The proposed pruning shortcut is not an exclusion theorem

Note 17 identifies every terminal radial angular pair with an extremal polynomial identity

    h^n-Lambda*k^m=d,
    deg h=mE,
    deg k=nE,
    deg d=(mn-m-n)E+1,                                    (1)

with `h,k,d` squarefree/coprime at the terminal contact and

    n*h'*k-m*h*k'=constant !=0.                           (2)

The weighted-tree model suggested trying to prune a forced white leaf and derive a contradiction or a smaller forbidden contact.

That cannot be a **local** universal exclusion: the classical Davenport--Zannier existence theorem produces extremal pairs with precisely these uniform multiplicity partitions for every admissible order.

## 2. Primary literature audit

The checked source is:

F. Pakovich and A. Zvonkin, *Minimum Degree of the Difference of Two Polynomials over Q, and Weighted Plane Trees*, arXiv:1306.4141.

Its introduction recalls Zannier's theorem in the following general form. For two degree-`N` polynomials with prescribed root multiplicity partitions `alpha,beta`, let `p,q` be the numbers of distinct roots and let `d0=gcd(alpha,beta)`. If

    p+q <= N/d0+1,                                        (3)

then

    deg(P-Q) >= N+1-(p+q),                                (4)

and the bound is always attained. The paper further proves that an extremal pair exists exactly when there is a weighted bicolored plane tree of total weight `N` with the prescribed black and white weighted degrees.

For our contact passport take

    P=h^n,       alpha=[n,...,n]  (mE entries),
    Q=Lambda*k^m,beta =[m,...,m]  (nE entries),
    N=mnE.                                                 (5)

Because `gcd(m,n)=1`,

    d0=1,
    p+q=(m+n)E.                                            (6)

Condition (3) is

    (m+n)E <= mnE+1,

which is exactly

    (mn-m-n)E+1 >=0.                                      (7)

For `1<m<n` coprime, `mn-m-n>=1`, so (7) always holds. Therefore the sharp bound is attained for **every** `E>=1`:

    deg(P-Q)=mnE+1-(m+n)E=(mn-m-n)E+1.                   (8)

This matches note 17 exactly.

## 3. Extremality already forces the constant Wronskian

The literature theorem is about the degree of the difference. To check that it genuinely reaches our terminal contact equation rather than merely its degree count, let an extremal pair (5) satisfy (8), and write

    d=P-Q.                                                 (9)

Then

    P'Q-PQ'=d'Q-dQ'.                                      (10)

The right side has degree at most

    ((mn-m-n)E)*mnE?                                      

More precisely,

    deg(d'Q-dQ') <= deg d + N-1
       = [(mn-m-n)E+1]+mnE-1
       =2mnE-(m+n)E.                                      (11)

On the other hand

    P'Q-PQ'
      =Lambda*h^(n-1)*k^(m-1)
          *(n*h'*k-m*h*k').                               (12)

The prefactor has degree

    (n-1)mE+(m-1)nE
      =2mnE-(m+n)E,                                       (13)

exactly the bound in (11). Hence

    deg(n*h'*k-m*h*k') <=0.                               (14)

The factor cannot be zero, because that would make `h^n/k^m` constant and `P-Q` either zero or of full degree, contrary to the nonzero extremal difference. Thus

    n*h'*k-m*h*k'=C !=0.                                  (15)

So extremal Davenport--Zannier pairs supply actual constant-Wronskian terminal angular pairs, not only combinatorial lookalikes.

When the difference polynomial in an extremal tree has distinct roots, it gives the exact squarefree third fibre of note 17. In any case the local existence of the constant-Wronskian pair already destroys a coefficient-only impossibility argument.

## 4. Weighted trees are the natural parameter space, not an obstruction

The same source proves the correspondence between extremal pairs and weighted bicolored plane trees. Our margins

    black weighted degree n at mE vertices,
    white weighted degree m at nE vertices               (16)

are therefore not pathological terminal data: they are precisely a standard infinite family of the Davenport--Zannier problem.

The cut formula of note 17 and its forced white leaves remain correct, but pruning such a tree is a combinatorial transformation **inside an existing nonempty moduli set**. It cannot by itself contradict (1)--(2).

This also independently agrees with the known square/cube case: extremal Davenport--Stothers triples exist for every order.

## 5. Consequence for H10 strategy

A universal terminal contradiction must use information absent from the isolated angular contact:

- the exact original H6 inverse-polynomial marks;
- the opposite endpoint;
- the finite radial center `A(tau)` and its descent equations;
- or an equivalent whole-pair incidence/source obstruction.

The following inferences are now explicitly forbidden on this branch:

1. `minimal abc degree => impossible`;
2. `weighted tree has leaves => contact impossible`;
3. `Euclidean pruning of the abstract tree => a legal marked H9 adapter`;
4. `constant Wronskian has no high-degree polynomial solutions`.

All four are false or unsupported at the required scope.

## 6. What survives from notes 17--19

The useful terminal information is not local nonexistence but the **rigid interface**:

- the angular pair lies in the extremal DZ locus;
- the scalar global defect has a squarefree/minimal third-fibre leading face on an actual terminal solution;
- the complete homogeneous deformation complex has no local obstruction, so global marks are necessarily load-bearing;
- the original-plane Euler potential `S` has strict highest-y cancellation and the forced terminal row `-(H*kappa/D) v tau^((m+n)D)`.

These are exact extra equations to feed into the complete marked incidence system.

## 7. Revised next executable route

**PIVOT from fallback D to the whole-pair marked incidence/dual route.** Use R10-04's split kernel theorem: on every Keller fibre, all freedom in the mate is the finite composition span `1,P,...,P^floor(n/m)`. Pull the terminal DZ equations, the global defect face, and the Euler-potential row back through the exact original coefficient dictionary. Then construct a dual functional or augmented-minor certificate on this small composition space.

This route genuinely uses information that Davenport--Zannier theory does not see: both endpoints and the original plane coefficient marks.

## 8. Persistence decision

**PIVOT TO THE SMALL MARKED COMPOSITION SYSTEM.** The dessin-only path is rigorously falsified as a universal exclusion, not merely stalled. The next calculation is to write the terminal contact/Euler/defect constraints on the split centralizer basis and test whether the affine source vector survives the remaining original marks on every H9 terminal stratum.