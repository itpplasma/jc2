# All-column source-layer normal form for the Laurent carrier

12 September 2026. AUTHOR PROOF / exact replay; original unrestricted plane
JC2 remains OPEN.

## Statement

Fix `beta>=3`, put `Delta=beta-1`, and take the source-invariant Laurent
digit family

    D=t^beta+d,   U=z*t^Delta,
    C_0=lambda_0 U, C_1=lambda_1 U, C_2=lambda_2 U,

with all three `lambda_i` nonzero. For `p=4` write

    M(D)=lambda_2 D^2+lambda_1 D+lambda_0,
    A=D^4+U*M(D).

For a finite effective Magnus expression

    S=sum_r a_r A^(r/4),

where the effective indices are the nonmultiples of four, define the Laurent
polynomial

    H(D)=sum_r a_r*binom(r/4,Delta)*D^r,

and

    K(D)=(D-d)^(Delta-1)*M(D)^Delta*H(D).

Then the complete coefficient of source degree `z^Delta` in the canonical
negative D-adic expansion satisfies, for every `j>=1`,

    [z^Delta] R_j = z^Delta*t * [D^(4*Delta-j)] K(D).       (1)

Here `[D^n]` is Laurent coefficient extraction. In particular the source
components of the first three pre-scalar rows and of the scalar carrier are

    ell_j = [D^(4*Delta-j)]K,    j=1,2,3,4.               (2)

This is an all-column formula: no Magnus column or coincident multi-index is
discarded.

## Proof

At total digit multiplicity `Delta`, the generalized-binomial expansion gives

    [z^Delta] S
      = U^Delta*M(D)^Delta*D^(-4*Delta)*H(D).              (3)

Since `Delta^2=beta*(beta-2)+1`,

    U^Delta=z^Delta*t*(D-d)^(beta-2)
              =z^Delta*t*(D-d)^(Delta-1).                 (4)

Substitution of (4) into (3) gives

    [z^Delta]S
      =z^Delta*t*K(D)*D^(-4*Delta).                       (5)

Every nonnegative power of `D` in `t*K(D)*D^(-4*Delta)` is polynomial in
`t` and belongs to the polynomial part. Every negative power `D^(-j)` is
strictly negative in the `t`-adic Laurent expansion because
`D=t^beta+d`. Thus the canonical coefficient of `D^(-j)` is exactly (1).
The argument is coefficientwise and retains zero/discriminant values of the
`lambda_i` as limits; the displayed cancellation below uses the nonzero
three-digit torus.

## Corrected coefficient of the recorded collision

The collision in the effective column

    r=2*beta-5=2*Delta-3

uses

    (nu_0,nu_1,nu_2)=(j,Delta-2*j,j).

Its exact contribution to the carrier coefficient `ell_4` is

    a_r*binom(r/4,Delta)*
      sum_j Delta!/(j!^2*(Delta-2*j)!)
        *lambda_0^j*lambda_1^(Delta-2*j)*lambda_2^j.     (6)

The binomial factor is `binom(r/4,Delta)`, not a falling factor of length
`Delta-j`: the full D-adic compiler uses the total multiplicity
`nu_0+nu_1+nu_2=Delta`. The all-`C_1` term proves that (6) is not the zero
polynomial in the digit multipliers.

## Exact non-saturation cancellation at the source layer

Assume `r_0=Delta-3` is effective, equivalently `beta` is not zero modulo
four. Add only the column `a_(r_0)`. Its contribution to `K` is

    a_(r_0)*binom(r_0/4,Delta)
      *(D-d)^(Delta-1)*M(D)^Delta*D^(Delta-3).             (7)

The degree of (7) is at most

    (Delta-1)+2*Delta+(Delta-3)=4*Delta-4.                (8)

Consequently it contributes zero to `ell_1,ell_2,ell_3`. Its contribution to
`ell_4` is the nonzero leading coefficient

    a_(r_0)*binom(r_0/4,Delta)*lambda_2^Delta.             (9)

Therefore, for every value of the displayed collision coefficient (6), the
choice

    a_(r_0)= - H_collision /
      (binom(r_0/4,Delta)*lambda_2^Delta)                 (10)

cancels it in `ell_4` while leaving the three source-layer pre-scalar
coefficients unchanged. No digit, collision polynomial, or discriminant is
inverted in deriving (1)--(9); (10) is only an explicit torus witness.

When `beta` is zero modulo four, `r_0` is a multiple of four and this
particular witness is polynomial/absent from the effective expression. The
coefficient formula (1) still holds, and other effective `H` modes may still
cancel the carrier; no noncancellation statement is made in that congruence
class.

## Full pre-scalar obstruction for the three-active-digit family

The preceding cancellation is only a single source layer. The complete
pre-scalar system has a stronger top-source obstruction whenever
`lambda_2!=0` and the normalized top index `q>4` is effective.

Define

    phi(m)=m+ceil(m/beta).

Since `phi(m+1)-phi(m)` is either one or two, every interval of three
consecutive integers contains a value of `phi`. Hence for every `q>=5` there
are `m>=1` and `j` in `{1,2,3}` such that

    q+j=phi(m).                                         (12)

Put `f=floor(m*Delta/beta)=m-ceil(m/beta)`. Equation (12) is equivalent to

    q+f+2*m=4*m-j.                                       (13)

At source degree `z^m`, the same expansion as above gives

    [z^m]S
      =z^m*t^(m*Delta-beta*f)*(D-d)^f*M(D)^m*D^(-4m)*H_m(D),

    H_m(D)=sum_r a_r*binom(r/4,m)*D^r.                  (14)

The largest `D`-degree in the factor before `H_m` is `f+2m`, with leading
coefficient `lambda_2^m`. Since `q` is the largest Magnus index and
`a_q=1`, the coefficient of `D^(q+f+2m)=D^(4m-j)` in (14) is uniquely

    binom(q/4,m)*lambda_2^m.                             (15)

It is nonzero: `q/4` is nonintegral for an effective top column, so none of
its falling factors vanishes, and `lambda_2!=0`. By (1) with `Delta` replaced
by `m` (or directly by (14)), this is a nonzero coefficient of the `j`-th
canonical pre-scalar row. Therefore

    R_1=R_2=R_3=0

is impossible for the complete Laurent family with `lambda_2!=0`, for every
`beta>=3` and every effective `q>=5`. This uses all Magnus columns through
the top-source filtration and does not invert a collision polynomial or
discard a discriminant component.

The proof does not cover the separate zero stratum `lambda_2=0`, where the
degree of `M` drops and a different top-source filtration is required. It also
does not cover an independently moving `D` with source-dependent coefficients.
Those are retained as distinct G0 questions; the theorem closes the exact
constant-`d`, three-active-digit Laurent family that generated the recorded
`H_beta` carrier.

## Frontier meaning and non-claims

This proves that the named `H_beta` carrier is not protected by the three
pre-scalar equations on its own. The full equations also contain every lower
source layer, the normalized top coefficient, the remaining scalar rows,
both endpoints and the original-plane attachment. The explicit adjustment
(10) is not asserted to satisfy those additional equations and is not a
Keller pair or a complete pre-scalar survivor.

The first unsupported G0 implication is now exact:

    all lower source layers and the full Magnus normalization
      force the source-layer coefficient ell_4 to vanish.              (11)

Any proof of (11) must supply a cross-source-layer invariant or use the full
endpoint/plane identities. A carry-map Fitting ideal or a one-column
noncancellation argument cannot supply it.

For the exact family with `lambda_2!=0`, (11) is now supplied by (12)--(15):
the lower source layers cannot cancel the unique top `D`-degree term in the
selected source layer. The residual G0 frontier moves to `lambda_2=0`,
source-dependent moving `D`, or Laurent digit states not proportional to one
common `U`.

Replay: `check_laurent_hatted_all_column_source_jet_normal_form.py`.
