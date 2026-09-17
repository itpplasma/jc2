# R12-09 continuation: coordinate pencils and the marked-monodromy collapse

Date: 2026-09-16
Branch: `worker/r12-09-euler-pencil-20260916`
Evidence: AUTHOR PROOF at the stated interfaces; independent review pending. No unrestricted JC2 claim.

This note continues `01`--`04`. It deliberately pushes beyond affine target lines. The first result is a genuinely stronger invariant family. The second result records a tempting marked-monodromy refinement and proves that its scalar permutation index collapses exactly to the already-known finite different, so that route is not counted twice.

## 1. Every target coordinate gives a submersion pencil

Call `u in C[r,s]` a target **coordinate** if there exists `v` with

    C[u,v]=C[r,s].

After rescaling v we may write `J_(r,s)(u,v)=c in C*`. For a Keller map
`F=(P,Q)` put

    f=u(P,Q),  g=v(P,Q).

Then

    J_(x,y)(f,g)=c*kappa in C*.                                  (1)

Hence every coordinate fibration `f:A2_source -> A1` is a polynomial submersion and g is a polynomial Jacobian mate. Its generic fibre is geometrically irreducible: apply the generic-fibre argument of R12-08 Theorem 2.1 to the Keller pair `(f,g)`. Equivalently, a nontrivial composition `f=h(a)` would force a critical fibre over a zero of h'.

Let `S_i` be the irreducible components of the nonproperness set S, with polynomial normalizations

    nu_i:A1 -> S_i

and generic sheet losses w_i. If S is nonempty for a hypothetical counterexample, R12-06 proves that no S_i is a target coordinate line. Therefore for every target coordinate u,

    d_i(u):=deg(u o nu_i) >= 1.                                  (2)

Define the coordinate weight

    Sigma_u := sum_i w_i*d_i(u).                                 (3)

For generic c, the coordinate curve `{u=c}` meets each S_i at exactly d_i(u) distinct smooth transverse points, avoids all intersections and exceptional sheet-loss points, and is not a component of S. Constructible Euler integration, or applying note 01 formula (5) after the target automorphism `(u,v)`, gives

    chi(f^{-1}(c)) = mu-Sigma_u.                                  (4)

The parallel-pencil correction for the submersion f is nonnegative at every special value and has total

    Lambda_u = Sigma_u-mu+1.                                     (5)

No linearity of u is used.

### Theorem 1.1 (coordinate-complexity obstruction)

If F is not a polynomial automorphism, then for EVERY target coordinate u,

    Sigma_u >= mu+1,                                             (6)
    chi(f_gen) <= -1,                                            (7)
    Lambda_u >= 2,                                               (8)

and f has at least two atypical values.

Proof. The pair `(f,g)` is Keller by (1). Note 01 Theorem 7.2 applies verbatim to this transformed pair: a nonnegative generic Euler characteristic, or at most one atypical value, would produce an A1 component and then a polynomial inverse. Equations (4)--(5) translate the conclusion into (6)--(8). QED.

This is strictly stronger as a *family of tests* than the affine-line pencil: it runs over all polynomial automorphisms of the target. R12-06 Corollary 4 shows that total avoidance cannot occur for such coordinate curves either; what matters here is the weighted cardinality, not emptiness.

For Chau's common degree-ratio normalization of note 04,

    deg(P_target o nu_i)=m_i d,
    deg(Q_target o nu_i)=m_i e,
    A=sum_i w_i m_i,

(6) recovers

    dA>=mu+1,   eA>=mu+1.                                       (9)

The point of (6) is that every other target coordinate gives an additional semidegree inequality. A terminal coordinate-geometry proof would have to produce one coordinate u with `Sigma_u<=mu`; no such producer is proved here.

## 2. Exact special-fibre formula for a coordinate

Let `T` contain the singularities/intersections of S and the exceptional values of the constructible sheet-loss function. With

    epsilon_z=w(z)-sum_i w_i #nu_i^{-1}(z)

as in note 01, and with `e_s(u)` the local degree of `u o nu_i` at a finite normalization point s, the same root-count argument gives

    lambda_u(c)
      = sum_i w_i sum_{u(nu_i(s))=c}(e_s(u)-1)
        - sum_{z in T, u(z)=c} epsilon_z                         (10)

and

    lambda_u(c)=chi(f^{-1}(c))-chi(f_gen)>=0.                    (11)

The sum over c of (10) is (5). Thus a hypothetical counterexample requires the signed collision terms and coordinate ramification to arrange at least two positive effective branch values for EVERY target coordinate.

A useful falsifier is the cusp `nu(t)=(t^2,t^3)`: the coordinate `u=r` has one finite critical value on the normalization. This shows why an arbitrary polynomially parametrized curve is not by itself a model of a Keller nonproperness set satisfying (8); the sheet-loss/collision data are essential.

## 3. Generic inertia permutations

Now retain the finite-normalization data of note 02 and R12-08. At a general smooth point of S_i, write the missing boundary primes as B. Let

    e_B = transverse ramification index,
    f_B = degree(B -> S_i).

Then the generic sheet loss is

    w_i = sum_(B->S_i) e_B f_B.                                 (12)

A small target meridian around S_i acts on the mu sheets as:

- all surviving affine sheets are fixed;
- for each B, there are f_B cycles of length e_B.

Therefore its permutation index (`mu - number of cycles`) is

    rho_i := sum_B f_B(e_B-1)
           = w_i-b_i,     b_i:=sum_B f_B.                        (13)

The canonical boundary mark is exactly `e_B-1`, so rho_i is the residue-degree-weighted canonical/different mark, not merely the scalar support loss.

## 4. The transitivity inequality and why it is not a new obstruction

Fix a target coordinate u and a generic c. The connected affine curve

    C=f^{-1}(c)

maps by g to A1. Delete its finitely many finite branch values coming from boundary points. The resulting finite etale cover has connected total space after deleting finitely many points, hence its monodromy is transitive on the mu generic sheets.

For permutations sigma_1,...,sigma_N generating a transitive subgroup of S_mu,

    sum_j ind(sigma_j) >= mu-1.                                 (14)

Indeed start with the partition into mu singleton orbits. Adjoining sigma can decrease the number of generated-group orbits by at most `ind(sigma)=mu-#cycles(sigma)`. Reaching one orbit requires total decrease at least mu-1.

A generic fibre `{u=c}` meets S_i in d_i(u) points. The inertia permutations there are conjugates of the generic meridian, so (14) becomes

    sum_i d_i(u) rho_i >= mu-1.                                 (15)

At first sight (15) appears to refine the Euler inequality (6), because rho_i remembers e_B-1 while w_i remembers e_B. It does not.

Let `B_fin(g|Cbar)` be the finite-value ramification degree of the meromorphic extension of g to the smooth projective completion Cbar. R12-08 Theorem 2.2 gives precisely

    B_fin = sum_i d_i(u) sum_B f_B(e_B-1)
          = sum_i d_i(u) rho_i.                                 (16)

Riemann--Hurwitz gives

    B_fin = 2 genus(Cbar)-2 + mu + r_infinity >= mu-1,           (17)

because `genus>=0` and `r_infinity>=1`. Thus (15) is exactly the already-known finite-different lower bound. The permutation-index projection of the marked monodromy contains no additional contradiction.

### Negative-control conclusion

Do not claim that replacing sheet loss by permutation index closes the Euler route. At the scalar index level

    marked monodromy = finite different = Riemann--Hurwitz budget.          (18)

Any genuine refinement must retain more than `ind(sigma)`: for example the full cyclotomic character polynomials H_(e,k) of note 02, the singular-point attachment maps, or correlations among the inertia permutations for different coordinate pencils.

## 5. Next exact frontier

The two nonduplicative terminal producers exposed by this continuation are:

1. **COORDINATE-DROP:** construct a target coordinate u for which

       sum_i w_i deg(u o nu_i) <= mu;

   then (4) and Theorem 1.1 force automorphy.

2. **CHARACTER-ATTACH:** prove that the full local characters/canonical marks from note 02 cannot attach globally on the single rational compactification of A2 while satisfying the Chau common-infinity data. The scalar index cannot be used for this, by (18).

Both are stronger and more precise than the already-defeated avoiding-line and scalar-monodromy routes. Neither is silently assumed.
