# R9-08: exact linear-accessory elimination for the next-band v=1 family

Status: AUTHOR DERIVATION / exact reduction. No v=1 emptiness is claimed in this checkpoint.

Assume the full corrected `m=c=0`, one-simple-contact next-band hypotheses

    H=y-1,
    s=deg S=2k-2,
    V=y-r,
    theta^2=k,
    delta=theta z,
    gamma=theta x,
    R=B/A,

with the Laguerre polynomials

    A=L_s^(theta-s-1)(delta),
    B=L_s^(theta-s)(delta).

The source equation gives

    x+1=zR,
    x=zR-1.                                               (1)

The structural units are

    z A B x r(1-r) !=0.                                  (2)

No assumption is made that r is disjoint from the S-roots. If it repeats an S-root, the full residual requires the stronger divisor `V^2|K`; the necessary condition `V|K` used below remains valid.

## 1. Contact equation solves r

For `V=y-r`,

    g=V'(1)/V(1)=1/(1-r).

The exact contact equation is

    2delta(3k-2+theta/(gamma+theta)+g)=theta-2k.

Using `theta/(gamma+theta)=1/(zR)` and `k=theta^2`, divide by theta to obtain

    2z/(1-r)
      =1-2theta-2z(3k-2)-2/R.                           (3)

Define

    C=1-2theta-2z(3k-2)-2/R.                            (4)

Then every full v=1 solution satisfies

    1-r=2z/C,
    r=(C-2z)/C.                                          (5)

All divisions are by structural units: C=2z/(1-r) is nonzero.

## 2. Origin equation loses the accessory factor

The general contact-value identity is

    Q_V=2delta(3k-1+g)+2k-theta
       =2delta gamma/(gamma+theta).                      (6)

Hence

    Q_V=2theta x/R.                                      (7)

The exact origin equation

    3(4k-3)delta B^3 V(1)^2 Q_V
      =2k V(0)^2

becomes, since `V(1)=1-r`, `V(0)=-r`,

    3(4k-3) z x B^3/R (1-r)^2 = r^2.                    (8)

Substitute (5). The complete accessory-free scalar consequence is

    12(4k-3) z^3 (zR-1) B^3/R
      =[C-2z]^2.                                         (9)

Equation (9) retains the endpoint values of the linear accessory polynomial exactly; no p-adic unit assumption was made.

## 3. The quotient root equation remains mandatory

The full residual cubic is

    K(y)=theta(2theta-1)y^3
      +(2delta theta+2gamma theta-3gamma-4k theta-2theta^2+2theta)y^2
      +(2delta gamma-4gamma k-2gamma theta+6gamma+4k theta-theta)y
      +gamma(4k-3).                                      (10)

Because `V|K`, the r reconstructed from (5) must satisfy

    K(r)=0.                                               (11)

If the V-root repeats an S-root, `V^2|K` additionally gives `K'(r)=0`; (11) is still necessary and is enough for any exclusion derived from the pair (9),(11).

Thus the exact linear-accessory necessary system is the pair

    (9), (11),                                             (12)

with (1),(4),(5). A root of (9) alone is not a candidate solution.

## 4. Why v=1 is arithmetically distinct

Here

    theta^2=k,

so there is no degree-independent ramified prime analogous to the v=0,2,3 fields. In particular the 3-adic uniformizer `theta^-1` is not always of positive valuation and no previous ramified-place theorem is imported.

The next attacks should therefore be tried in this order:

1. exploit the odd total noncontact degree `deg(SV)=2k-1` to seek a real/Galois or residue obstruction;
2. compute the exact subresultant pattern of (9),(11) for small k only as reconnaissance, recording coefficient predictions before any extrapolation;
3. use the sparse polynomiality congruence if the pair (12) admits algebraic candidates.

## Persistence decision

**FOLLOW THROUGH.** Build a bounded exact reconnaissance for k=2,...,5. If the gcd is always one, inspect the first Euclidean remainder for a closed recurrence in k; if it is not stable, pivot to a valuation at a prime selected from k or 4k-3 rather than forcing the v=2 three-adic mechanism onto this family.
