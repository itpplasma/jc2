# Two commuting logarithmic derivations and the angular logarithmic obstruction

2026-09-16. Evidence: AUTHOR PROOF for the abstract differential-field reduction; identification with the concrete H10 `I_1` coordinate remains a target, not a theorem.
Decision: FOLLOW THROUGH.

## 1. A polynomial lift of the full target two-torus Lie algebra

Retain the Keller pair and derivations of 01:

    dP(P)=1, dP(Q)=0,
    dQ(P)=0, dQ(Q)=1,
    [dP,dQ]=0.                                           (1)

Define the two polynomial logarithmic derivations

    EP=P*dP,
    EQ=Q*dQ.                                             (2)

They commute:

    [EP,EQ]=0.                                           (3)

The R10 terminal Euler field is

    V=m EP+n EQ.                                         (4)

Since gcd(m,n)=1, choose integers a,b with

    a*m+b*n=1.                                           (5)

Define a second polynomial derivation

    W=-b EP+a EQ.                                        (6)

Then

    [V,W]=0.                                             (7)

On the target field `K=C(P,Q)` define

    r=P^a Q^b,
    zeta=Q^m/P^n.                                       (8)

Although r may be rational rather than polynomial, it is a valid target-field coordinate. Direct calculation gives

    V(r)=r,       V(zeta)=0,
    W(r)=0,       W(zeta)=zeta.                         (9)

The exponent matrix

    [[a,b],[-n,m]]

has determinant one, hence

    K=C(r,zeta).                                        (10)

Therefore on K exactly

    V=r*d/dr,
    W=zeta*d/dzeta.                                     (11)

The inverse derivation relations are

    EP=a V-n W,
    EQ=b V+m W.                                         (12)

Thus every Keller pair carries, on the original source polynomial ring, polynomial lifts of BOTH logarithmic target-torus directions, even though their flows need not be complete on the source.

## 2. Any radial eigenfunction has one angular logarithmic class

Let `F` be any differential field extension of K on which V,W extend and commute. Let `0!=Y in F` solve

    V(Y)=alpha*Y                                         (13)

for constant alpha. Define

    g=W(Y)/Y.                                            (14)

Then

    V(g)=0.                                              (15)

Proof:

    V(WY)=W(VY)=alpha*WY,
    V(Y^-1)=-alpha*Y^-1,

so the two terms cancel in V((WY)/Y).

Hence

    g in Const_V(F).                                    (16)

This is the exact angular datum left after solving the radial homological equation.

If `phi in Const_V(F)^*`, then

    Y1=phi*Y                                             (17)

still has V-weight alpha, while

    W(Y1)/Y1=g+W(phi)/phi.                              (18)

Therefore:

**Theorem 2.1 (radial-to-angular reduction).** After one nonzero solution of the radial eigen-equation `VY=alpha Y` is fixed, the obstruction to choosing a simultaneous eigenfunction

    V(Y1)=alpha Y1,
    W(Y1)=beta Y1                                       (19)

is exactly the one-variable logarithmic-derivative equation in the V-constant field

    W(phi)/phi=beta-g.                                  (20)

No H9/H10 special coordinates have been used in this reduction.

## 3. On the target field the obstruction is literally one rational logarithmic ODE

For F=K, `Const_V(K)=C(zeta)` by 02. Since W=zeta d/dzeta, (20) is

    zeta * phi'(zeta)/phi(zeta)=beta-g(zeta).            (21)

For rational `g`, existence of rational phi is completely determined by the divisor/logarithmic-residue data of `(beta-g) d zeta/zeta`:

- at every finite nonzero pole its residue must be an integer;
- polynomial/principal parts must match a logarithmic derivative;
- the residues at 0 and infinity account for the monomial power of zeta.

Over a finite algebraic constant-field extension the same statement is a divisor/principal-parts problem on the corresponding smooth projective constant curve.

Thus a two-variable H9/H10 compatibility problem becomes a one-dimensional logarithmic divisor problem once the radial eigenfunction is supplied.

## 4. Simultaneous eigenfunctions are even more rigid globally

Suppose `Y in L` is algebraic over K and satisfies (19). Using (12),

    EP(Y)=(a*alpha-n*beta)Y,
    EQ(Y)=(b*alpha+m*beta)Y.                             (22)

Let `r0=[K(Y):K]`. Taking the norm to K as in 02 shows that the norm is simultaneously an EP and EQ eigenfunction. A simultaneous rational eigenfunction of `(EP,EQ)` is

    const * P^u Q^v                                    (23)

with integer u,v (there is no nonconstant common invariant because EP and EQ span the target tangent directions). Hence

    r0*(a*alpha-n*beta)=u in Z,
    r0*(b*alpha+m*beta)=v in Z.                          (24)

If Y is integral over C[P,Q], its norm is a polynomial, so

    u>=0, v>=0.                                         (25)

But then its V-weight is

    m*u+n*v=r0*alpha.                                   (26)

Therefore alpha<0 is impossible.

This reproves the negative integral-eigenfunction obstruction and shows that a simultaneous torus eigenfunction has no hidden invariant factor: its norm is a single monomial.

## 5. Application to the H9 terminal formal correction

At a supplied terminal positive contact,

    alpha=-c=-H/D<0.                                    (27)

R10-07 constructs a unique formal radial correction with leading source term y satisfying the V-eigen equation in the terminal radial completion, conditional only on solving the infinite lower-row homological recursion.

For any such nonzero completed solution `Yhat`, define

    ghat=W(Yhat)/Yhat.                                   (28)

By Theorem 2.1, `ghat` is V-invariant. Thus the ENTIRE failure of the radial solution to become a simultaneous torus character is one angular logarithmic class.

This suggests a precise H9/H10 merger target:

    prove that the complete U1 endpoint/source marks force
    ghat = beta + W(phi)/phi                              (29)

for some algebraic/integral V-constant phi and constant beta.

Then `Y1=phi^-1 Yhat` is a simultaneous negative-weight eigenfunction. If the same marks force Y1 to be integral over the target normalization, section 4 gives an immediate contradiction.

Even without integrality, (24) puts an arithmetic/divisor constraint on every possible globalization.

## 6. Why this is a plausible location of the last H10 moment

R10-09 proves after H9/r-collapse that the complete residual system is triangularly equivalent to moments `I_j`, with only

    I_1'=-kappa*C_0,
    I_2'=-kappa/M^2,
    I_j'=0 (j>=3),                                      (30)

and after the one-root reduction the sole remaining sourced compatibility is the one-dimensional rational-primitive equation for I_1.

Equation (20) is ALSO a one-dimensional logarithmic-primitive equation after the radial V direction is solved. Both are insensitive to the homogeneous radial modes and retain only angular/global mark compatibility.

This note does NOT identify I_1 with ghat. That is the next concrete theorem to attempt. The required check is to write V and W in R10-09's collapsed `(s,w)` coordinates and compare the coefficient/residue defining I_1 with the logarithmic connection coefficient `W(Yhat)/Yhat`.

## 7. Exact boundary

Nothing here proves that the terminal formal Yhat globalizes, is algebraic over the global target field, or is target-integral. Nor is it proved that H10 equation (30) is exactly (20). Those are the remaining bridges.

What is proved is the abstract reduction:

    radial eigenproblem solved
      => one V-invariant angular logarithmic class g;

    killing that class modulo logarithmic derivatives
      => simultaneous target-torus eigenfunction;

    global target-integral simultaneous eigenfunction of negative V-weight
      => impossible.

NEXT ACTION: compute the `(V,W)` pair and g-class in the collapsed H10 chart, or, if the coordinate dictionary is insufficient, construct the same logarithmic class directly from the complete raw coefficient module of R10-04.