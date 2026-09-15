# R9-07 reconstruction of the full `m0=0` fixed-source norm system

Status: AUTHOR PROOF of the algebraic/differential identities and exhaustive divisor split below. This note does not yet exclude either divisor branch.

Work in one of the two actual-source branches. Thus

    m0=mu3=0,
    b=mu2=xi^2 !=0,
    c=[y^2]A=-3b,
    mu1=0,
    mu0=bc/3=-b^2.                                        (1)

The corrected normalized equation is

    6(A-q^2/4-b y/6)^2
      -4yAA' - b^2 y^2/6 + b y q^2 +2bc y^3 =0,           (2)

with

    q(0)=q'(0)=0,
    A(0)=0, A'(0)=b, [y^2]A=c,
    deg q=d, q monic, deg A=2d.                            (3)

No relaxed equation is used below.

## 1. Dimensionless full equation

Put

    p=2d-1,
    x=(c/b)y=-3y,
    D=A/y,
    F(x)=D((b/c)x)/b=D(-x/3)/b,
    Q(x)=(c/b)^d q((b/c)x)=(-3)^d q(-x/3),
    psi=c^p/b^(p-1)=(-3)^p xi^2.                          (4)

Then

    F(0)=1, F'(0)=1, deg F=p,
    Q monic of degree d, x^2|Q.                            (5)

Choose temporarily `s` with `s^2=psi` and define

    H=Q/(2 s x),
    G=F-xH^2.                                              (6)

The sign of `s` changes only `H->-H`; all equations below use `H^2`.

Direct substitution in (2) gives, after division by the nonzero scalar factor `b^4 x^2/c^2`,

    3G(G-1)+x = 2F(F+xF'-1).                              (7)

For clarity, the substitution uses

    A=(b^2/c)xF,
    q^2=(4b^2/c)x^2H^2,
    A'=b(F+xF').                                           (8)

Expanding (7) with `G=F-xH^2` gives

    2xFF'-F^2+F-x = 3xH^2(xH^2-2F+1).                    (9)

Since `F(0)=1`,

    L=2F'+(1-F)/x+6H^2                                   (10)

is a polynomial, and (9) is exactly

    F L = 1+3H^2+3xH^4.                                  (11)

This is the FULL fixed-source equation after the reversible changes (4)-(6), not a partial residual or norm-only consequence.

The fixed source enters globally through

    lc(H)^2=1/(4psi),
    lc(F)=lambda/psi,                                     (12)

with the exact branch pairing `(lambda_+,xi_+)` or `(lambda_-,xi_-)` proved in the preceding checkpoint.

## 2. Original-variable differential complementary factor

For divisor bookkeeping it is useful to eliminate the temporary square root. Put

    D=A/y,
    S=q/y,

and define the polynomial

    T=4D'-2(D-b)/y+3S^2.                                  (13)

The apparent quotient is polynomial because `D(0)=b`.

A direct expansion of (2) gives

    E=-(y^3/8) [8DT-(3yS^4+12bS^2+16bc)].                (14)

Hence every full solution satisfies

    8DT=3yS^4+12bS^2-48b^2.                              (15)

This step retains repeated roots and uses no division by `D,T,S`.

## 3. The fixed-source quadratic cover

The source value `c=-3b` makes the natural cover

    z^2=1+4y,
    y=(z^2-1)/4.                                          (16)

Let

    W=yS^2,
    P(z)=2b-(1-z)S(y(z))^2/4.                             (17)

Then

    (1+z)P(z)=W+2b+2bz,
    (1-z)P(-z)=W+2b-2bz.                                 (18)

Multiplying (15) by `y` and using (16),

    8yDT
      =3[(W+2b)^2-4b^2 z^2]
      =3(1-z^2)P(z)P(-z)
      =-12y P(z)P(-z).

Cancelling the polynomial factor `y` yields the exact norm identity

    P(z)P(-z)=-(2/3) D(y(z)) T(y(z)).                     (19)

This is the fixed-source specialization of the quadratic-cover norm, derived here directly from the full corrected equation.

## 4. Sheet coprimality and the branch point

From (17),

    P(z)-P(-z) = (z/2) S(y(z))^2.                         (20)

Thus `P(z)` and `P(-z)` have no common nonzero root: at such a common root (20) would force `S=0`, while (17) gives `P=2b!=0`.

A common root can occur only at `z=0`. If `P(0)=0`, then `S(-1/4)^2=8b` and, because `dy/dz=z/2`,

    P'(0)=S(-1/4)^2/4=2b!=0.                              (21)

So the branch root is simple on each sheet.

Since `y+1/4=z^2/4`, equation (19) now implies:

**Lemma 1.** `D` and `T` never have a common root at the branch value `y=-1/4`. If `D(y)T(y)` vanishes there, exactly one of `D,T` has a simple root there.

Proof. If `P(0)!=0`, the norm is nonzero. If `P(0)=0`, `P(z)P(-z)` has exact order two in `z` by (21). A root of total `y`-multiplicity `r` in `DT` has `z`-order `2r`; hence `r=1`. QED.

## 5. Exhaustive divisor split

There are exactly two cases.

### Case A: `gcd(D,T)=1`

Every nonbranch root of `D` has two cover points. By (19)-(20), at exactly one of them the entire multiplicity is carried by `P(z)` and at the reflected point by `P(-z)`. The branch case, if present, is simple by Lemma 1. Selecting the sheet carrying each root of `D` constructs a polynomial `U`; selecting the sheet carrying each root of `T` constructs `V`. Multiplicities are retained, so no squarefreeness is assumed.

Because

    deg D=2d-1=p,
    deg T=2d-2=p-1,
    deg P=4d-3=2p-1,

there are nonzero constants `delta,eta,kappa` such that

    D(y(z))=delta U(z)U(-z),
    T(y(z))=eta V(z)V(-z),
    P(z)=kappa U(z)V(z),                                  (22)

with

    deg U=p,
    deg V=p-1.                                            (23)

The norm (19) gives the scalar relation

    kappa^2=-(2/3)delta eta.                               (24)

This is a factor-selection theorem, not an emptiness theorem.

### Case B: `gcd(D,T)!=1`

By Lemma 1 every common root `alpha` is nonbranch. Let its multiplicities in `D,T` be `e,f>=1`. Over the two unramified cover points, (19)-(20) show that exactly one sheet polynomial has multiplicity `e+f>=2`, and the reflected sheet carries the same multiplicity over the reflected point.

Thus every common `D-T` root forces an explicit NONBRANCH multiple root of `P`. No common-root case is hidden at the cover branch.

Cases A and B are exhaustive and retain every repeated-root stratum.

## 6. Endpoint and source marks retained

At `y=0`, the two cover points are `z=+/-1`. Since `q(0)=q'(0)=0`, `S(0)=0`; therefore

    P(1)=P(-1)=2b!=0.                                     (25)

Hence neither endpoint is accidentally allocated as a spectral zero. The original marked source is present on both sheets.

## First gap

Neither Case A nor Case B is yet excluded.

- In Case A, the norm factorization permits many algebraic factor selections. The next required input is the differential definition (13), transported through (22), together with the fixed leading data (12); a raw norm/root count is insufficient.
- In Case B, one must show that the special polynomial (17) cannot have the required nonbranch multiple roots while simultaneously satisfying the differential equation. The multiple-root condition alone is not a contradiction over C.

## PERSISTENCE DECISION

FOLLOW THROUGH. The complete `m0=0` source fibre is now reduced without losing either divisor branch. Next executable step: derive the differential equation on the selected factor `U` in Case A and the exact equations `P=P'=0` in Case B, then search for a branch-uniform global residue/resultant identity at the fixed source value. If those identities leave admissible selections, pivot to the full complementary differential factor rather than the norm alone.
