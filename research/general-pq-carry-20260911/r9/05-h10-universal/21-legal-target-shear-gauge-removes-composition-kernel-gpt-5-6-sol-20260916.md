# R9-05: the complete composition kernel is a legal target gauge before H9

16 September 2026. GPT-5.6 Sol. **AUTHOR PROOF relative to the reviewed H6 source marks and the quoted CMW centralizer theorem where uniqueness of mates is invoked.** This is a reduction, not H10 emptiness.

Branch: `worker/r9-05-h10-universal-20260915`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.

## 1. H6 source data

Work with a prepared H6 polynomial pair

    P,Q in C[x,y], J(P,Q)=kappa!=0,                       (1)

with

    supp P subset [0,mU]x[0,mV],
    supp Q subset [0,nU]x[0,nV],
    1<m<n, gcd(m,n)=1.                                    (2)

The top corners are nonzero and the strict successor gives

    j-i <= m(V-U) for every monomial x^i y^j of P,

with equality only at `(mU,mV)`, and analogously at size `n` for Q. Let the actual starting normal be `(rho,-h)` and write the size-one starting weight `W`; H6 gives the common-power faces

    in P = a_m R^m,
    in Q = a_n R^n                                       (3)

at weights `mW,nW`.

Let

    d=floor(n/m).                                          (4)

Coprimality and `m>1` imply

    d*m < n.                                               (5)

## 2. Every bounded composition shear preserves the H6 envelope

Take an arbitrary polynomial

    p(T)=sum_(k=0)^d a_k T^k                              (6)

and define the target shear

    Q_tilde=Q-p(P).                                        (7)

It is induced by the polynomial target automorphism `(r,s)->(r,s-p(r))`, so

    J(P,Q_tilde)=kappa                                    (8)

and polynomial automorphy/nonautomorphy of the pair is preserved in both directions.

### Rectangle

Every monomial of `P^k` lies in

    [0,kmU]x[0,kmV]

and (5) puts this rectangle strictly inside the size-n rectangle. Thus (7) preserves (2).

### Strict upper strip

Every monomial of `P^k` satisfies

    j-i <= km(V-U) < n(V-U),                              (9)

so no power `P^k`, `k<=d`, can alter the unique size-n strict upper boundary row/corner of Q.

### Starting face

The `(rho,-h)` face of `P^k` has weight `kmW`, whereas Q's starting face has weight `nW`. By (5),

    kmW<nW.                                                (10)

Therefore the entire prescribed common-power starting face `a_n R^n` of Q is unchanged by (7), including its roots, multiplicities and internal zero coefficients.

### Highest-y and highest-x rows

`P^k` has y-degree at most `kmV<nV` and x-degree at most `kmU<nU`. Hence the pure highest-y row, the upper-right corner coefficient and the corresponding size-n endpoint data are unchanged.

Thus `Q_tilde` is again a prepared H6 pair with the **same frozen starting corner data** and all load-bearing H6 source-envelope marks. Interior coefficients may change, as they are allowed to; if a later H9 continuation record depends on them, rerun the universal H9 theorem on the sheared pair rather than pretending the old continuation is unchanged.

## 3. Canonical gauge by power-pivot coefficients

Let

    M_k=x^(kmU)y^(kmV),  k=0,...,d.                       (11)

The coefficient matrix of the actual powers

    1,P,...,P^d                                           (12)

on rows `M_0,...,M_d` is triangular with diagonal

    1,tau,tau^2,...,tau^d,                                (13)

where `tau=[x^(mU)y^(mV)]P !=0`.

Reason: `P^l` cannot contain `M_k` when `k>l`, because the total degree of `M_k` is larger than the maximum total degree of `P^l`; the diagonal term comes uniquely from the top corner chosen in every factor.

Therefore there is a **unique** polynomial `p` of degree at most d such that

    [M_k](Q-p(P))=0 for all k=0,...,d.                    (14)

Call the resulting mate

    Q_red.                                                 (15)

The construction uses only division by powers of the prescribed nonzero top scalar tau. No generic coefficient, root separation or fraction field is used.

## 4. Uniqueness among bounded Keller mates

Invoke the quoted Cheng--McKay--Wang theorem at its exact complex-polynomial scope:

    J(P,H)=0 and P has a Keller mate => H in C[P].         (16)

If `Q_1,Q_2` are two polynomial mates of P with the same source bound (2) and the same constant Jacobian, then

    J(P,Q_1-Q_2)=0,

so

    Q_1-Q_2=p(P).                                          (17)

The x-degree bound gives `deg p<=floor(n/m)=d`. If both mates satisfy the gauge (14), triangularity (13) forces every coefficient of p to vanish. Hence

**Theorem 1 (canonical reduced mate).** For a fixed P and kappa, there is at most one polynomial mate in the size-n rectangle satisfying (14). Every bounded mate is target-equivalent to that reduced mate by a unique shear (6).

This is an existence/uniqueness statement, not a proof that the reduced mate exists.

## 5. Consequence for the R10-04 small system

R10-04 proves that on every nonzero-source fibre the complete raw Jacobian kernel in the size-n rectangle is exactly

    span{1,P,...,P^d}.                                    (18)

The parameters left after maximal-rank Jacobian elimination are therefore exactly the target shears (6). The gauge (14) fixes all of them.

Thus the remaining full marked H10 problem can be studied with **no composition parameters at all** after first replacing the hypothetical counterexample by its unique H6-equivalent reduced representative and rerunning H9.

In particular the residual rank variation of the small matrix `Bpow` is a gauge issue for the universal existence problem; it need not be turned into a source-separation theorem if one works modulo legal target automorphisms before freezing the H9 continuation.

## 6. Interaction with terminal contacts

Let the reduced pair be routed by the universal H9 alternative to a terminal radial contact. Since every nonconstant term `P^k`, k<=d, has terminal radial top exponent at most

    kmD<nD,                                                (19)

target shearing never changes the terminal top angular polynomial `k(v)` of Q. Therefore the Davenport--Zannier contact interface of notes 17 and 20 is gauge-invariant.

The lower radial coefficients do change, which is why the shear is fixed **before** the H9 route and not performed on a frozen terminal record.

## 7. What this removes and what remains

Removed universally:

- every unexplained extra Jacobian-kernel stratum (R10-04/CMW);
- every bounded composition parameter, by the legal gauge (14);
- every ambiguity between two reduced mates for the same P.

Remaining:

> prove that the unique reduced mate cannot satisfy the whole H9 terminal marked incidence with kappa!=0.

This is now a statement about one forced mate per P, not an affine family modulo powers of P.

The whole-pair Euler potential and scalar defect are target-shear covariant but their lower rows change; compute them on the reduced representative before routing.

## 8. Persistence decision

**FOLLOW THROUGH on the reduced-mate incidence.** The next executable step is to combine the gauge conditions (14) with the exact inverse terminal source dictionary. Because the mate is unique, any terminal coefficient equation that reconstructs a nonzero power-pivot coefficient is immediately a contradiction rather than something that can be repaired by adding P^k.