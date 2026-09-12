# Generic invertibility of the pre-scalar digit Jacobian

11 September 2026. AUTHOR PROOF; independent review pending. This proves that the square zero-root system in the full D-adic digit variables is generically isolated for fixed approximate root D. It does not prove invertibility on the residual endpoint locus.

## 1. The map

Fix p,q,beta and the Magnus constants. Use the complete D-adic state

    A=D^p+sum_(h=0)^(p-2) C_hD^h,
    C_h in K[t]_<beta.

Write the canonical negative-tail coefficients as

    S_-=sum_(k>=1) R_kD^-k,
    deg R_k<beta.

The pre-scalar digit map is

    Phi_D:(C_0,...,C_(p-2)) |-> (R_1,...,R_(p-1)).       (1)

Source and target both have dimension beta(p-1).

We prove that the determinant of its Jacobian is not the zero polynomial.

## 2. Exact monomial control point

Specialize

    D=t^beta,
    C_0=...=C_(p-2)=0.                                   (2)

Thus

    A=t^(beta p).

Set every negative Magnus coefficient to zero. Positive polynomial columns may be arbitrary; assume only

    a_1 !=0.                                              (3)

At (2), every positive A^(r/p)=t^(beta r) is polynomial, so the negative tail itself is zero. Hence (2) is a point of the zero-root system

    R_1=...=R_(p-1)=0.                                   (4)

We now compute its tangent map exactly.

## 3. Linearized tails

Vary one scalar coefficient of one digit:

    delta C_h=t^c,
    0<=h<=p-2,
    0<=c<=beta-1.                                        (5)

Then

    delta A=t^c D^h=t^(c+beta h).                        (6)

For a positive Magnus column 1<=r<=p-1,

    delta(A^(r/p))
      =(r/p) A^(r/p-1) delta A
      =(r/p)t^(c+beta(h+r-p)).                           (7)

Put

    j=p-h-r.                                              (8)

If j>=1, (7) contributes to the negative tail at order

    ell=beta*j-c.                                        (9)

If j<=0 it is polynomial and contributes no tail. Negative Magnus columns are zero in the chosen control.

Thus, for each fixed coefficient residue c, the derivative from digit index h to root-block index j is

    M_(j,h)=((p-h-j)/p) a_(p-h-j)                        (10)

when p-h-j>=1, and zero otherwise.

## 4. Anti-triangular determinant

Order rows by j=1,...,p-1 and columns by h=0,...,p-2. The entry on the anti-diagonal

    h=p-j-1                                               (11)

has

    r=p-h-j=1,

so

    M_(j,p-j-1)=a_1/p.                                   (12)

For h>p-j-1 one has r<=0, hence the entry is zero in the present positive-column control. Therefore M is anti-triangular with constant anti-diagonal a_1/p.

Consequently

    det M = +/- (a_1/p)^(p-1).                           (13)

Different c in (5) land in distinct tail-order residue classes modulo beta by (9), so the full beta(p-1) by beta(p-1) digit Jacobian is the direct product of beta such blocks, up to row/column permutation.

Hence

    **det dPhi_D = +/- (a_1/p)^(beta(p-1)) !=0**          (14)

at the control point (2)-(3).

Therefore the determinant of the digit Jacobian is a NONZERO polynomial/rational function on parameter space.

## 5. Consequences

For fixed D and fixed Magnus constants in a Zariski-open set,

    R_1=...=R_(p-1)=0                                    (15)

is locally zero-dimensional and etale in the full digit variables.

Thus the full-D-adic reorganization has not merely matched equation and variable counts: its digit subsystem is GENERICALLY ISOLATED.

The unresolved residual branches can only exploit the discriminant locus where this digit Jacobian degenerates, together with the proper-power endpoint varieties and the forced-scalar carrier.

This is where any two-ended endpoint-image producer must live. The endpoint
image is finite but carry-corrected; the naive square-convolution defects in
`two-ended-digit-defects.md` are refuted by its linked countercontrol.

## 6. Genuine (4,5,8,12) size

For beta=5,p=8,

    beta(p-1)=35.

At the monomial control the 35 by 35 digit Jacobian has determinant

    +/- (a_1/8)^35.                                      (16)

So the 35 zero-root equations are generically an etale system in the 35 digit coefficients for fixed degree-five D.

The proper-power endpoint instead collapses the seven digits to three gcd-root digits and lies on a highly singular/degenerated boundary locus of this generic picture.

## 7. Scope

Generic invertibility is not invertibility on the actual residual branch. A counterexample branch may lie entirely in the digit discriminant locus. The next producer must therefore control that discriminant locus, ideally by showing that its two-ended component is forced into the global square-convolution locus and hence contradicts the unit Jacobian.
