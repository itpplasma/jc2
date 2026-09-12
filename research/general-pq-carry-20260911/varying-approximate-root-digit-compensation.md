# Varying approximate roots can compensate digit-tail jets

12 September 2026. AUTHOR PROOF; corrected exact SymPy diagnostic; independent
review pending. This is a local coefficient-algebra calculation, not a Keller
pair and not progress toward a terminal unrestricted JC2 proof. Original
unrestricted JC2 remains OPEN.

## 1. Purpose

The unresolved arbitrary-`p,q` producer needs to separate a source-varying
digit defect from variation of the approximate root `D`. The fixed-`D` digit
Jacobian is generically invertible, but that fact does not answer the actual
moving-root question. This note gives an exact small-state witness where the
first zero canonical tail rows have mixed `D`/digit tangent directions.

The computation uses the smallest mixed-digit test

    p=3, q=5, beta=2,

with the complete normalized index set

    r in {-2,-1,1,2,4,5}.

Every displayed Magnus coefficient is retained and nonzero.

## 2. Exact finite compiler and canonical normalization

Write

    D=t^2+d_1*t+d_0,
    C_1=u_1*t+u_0,
    C_0=v_1*t+v_0,
    A=D^3+C_1*D+C_0.

For a normalized column `a_r A^(r/3)`, a digit monomial
`C_0^j C_1^i` has raw block index

    k=3*j+2*i-r,

and coefficient

    a_r*binomial(r/3,i+j)*binomial(i+j,i).

The checker compiles every raw block through `k=5` and repeatedly divides
from high to low by the monic quadratic `D`. The blocks `R_1,R_2,R_3` are
the resulting degree-less-than-two canonical remainders. The quotient from
the `k=1` division must be carried into the `D^0` block; omitting that carry
changes the polynomial part. Blocks `k>=6` cannot reach any of these three
rows: the numerator degree is at most `floor((k+5)/2)`, whereas reaching row
`j` requires degree at least `2*(k-j)`.

## 3. A noncomposition zero-tail witness

Specialize

    D=t^2,
    C_1=1,
    C_0=t-1,

and take

    a_1=17/9,  a_2=1,  a_4=1,  a_5=1,
    a_(-1)=-19/81,  a_(-2)=46/81.

All six normalized constants are nonzero and `a_5=1` is the top column.
Exact canonical reduction gives

    R_1=0,
    R_2=0,
    R_3=-(5/81)*t.

Thus the two pre-scalar rows vanish while the scalar row has a nonzero
linear carrier. The digit state is not the zero/composition state:
`C_1=1` and `C_0=t-1`.

## 4. Mixed tangent calculation

Order the variables as

    (u_1,u_0,v_1,v_0,d_1,d_0),

and the four zero-tail equations as

    ([t]R_1,[1]R_1,[t]R_2,[1]R_2).

At the witness, the exact Jacobian is

    [  0       4/9       0      10/9    -5/9      0   ]
    [ -10/27   0         4/9     0       0       -5/9 ]
    [ -5/27   -10/9      0       4/9    -2/9      0   ]
    [ -4/27   -5/27    -10/27    0       0       -2/9 ].

The digit block has rank four, so the fixed-`D` map is etale at this
witness. The two `D` columns have rank two, however, and the full matrix
still has rank four. In particular, both vectors below are exact null
vectors:

    h_1=(0,0,0,1/2,1,0),

    h_2=(-4107/2363, 2775/4726, -1875/9452,
         -555/2363, 0, 1).

They preserve `R_1=R_2=0` to first order while moving `D`. The `h_1`
direction is not admissible for the normalized approximate root because it
changes the `t`-coefficient `d_1` of `D`; depressedness requires `d_1=0`.
On the depressed variable set `(u_1,u_0,v_1,v_0,d_0)`, the Jacobian of
`([t]R_1,[1]R_1,[t]R_2,[1]R_2,[t]R_3)` has determinant

    28154/1594323 != 0.

Thus no depressed tangent preserves the first two zero rows and fixes the
linear scalar carrier at this witness. The admissible `h_2` instead changes
the scalar row by

    (delta([t]R_3), delta([1]R_3))=(14077/85068,0).

So even the scalar carrier can vary while the scalar constant term remains
fixed at first order. This is the precise local algebraic reason that a
fixed-`D` digit determinant cannot be promoted to source-digit divisibility.

## 5. Full polynomial part and corrected boundary

For the bracket calculation, the polynomial part is the complete sum of the
negative-index blocks and the carried `D^0` block,

    B = sum_(k=-5)^(-1) F_k D^(-k) + F_0^(carried).

The earlier diagnostic used only the uncarried `D^0` block. Consequently its
reported degree-seven bracket was a truncation artifact. With the complete
polynomial part, the admissible `h_2` direction gives

    [delta A,B]-[A,delta B] = 14077/14178 = 6*delta(sigma),

a constant. This remains only a local tangent calculation: it does not
integrate to a Keller branch.

The witness is not claimed to satisfy the source-root character, both
proper-power endpoint conditions, or original-plane polynomial descent. A
complete polynomial-part calculation gives the first-order bracket

    (delta A) B_t-A_t(delta B)=14077/14178,

which is constant, and the same invertible Jacobian recursively integrates the
witness to an all-order formal `C[[z]]` family with bracket one. Thus the
unweighted tail equations and their complete Keller bracket do not exclude
the moving-root compensation. The calculation identifies, rather than
removes, the missing global coupling.

The first unsupported implication remains:

> use the endpoint, source and original-plane descent hypotheses to show that
> the remaining scalar-compatible moving-`D` directions cannot integrate to
> an admissible two-ended Keller branch.

## 6. Finite-support obstruction for this carrier component

The source-root chart imposes more than local bracket compatibility. For
`alpha=1,beta=2`, `sigma=eta*z`, and the coefficient `u_2` of `t^4`, the
signed-strip bound permits only the `sigma`-exponents `-2,0,2`. Therefore

    E*(E-2)*(E+2) u_2 = 0,
    E = sigma*d/dsigma.

On the depressed five-variable carrier system
`(R_1[t],R_1[1],R_2[t],R_2[1],R_3[t])=(0,0,0,0,sigma)`, the exact Jacobian at
the witness is invertible. Implicit differentiation through third order gives

    E*(E-2)*(E+2) u_2
      = 122237656902332364182960 /
        44774997671276071986717,

which is nonzero. Hence the entire smooth carrier component through this
witness violates the finite Laurent-support identity. Its all-order formal
bracket-one lift is real, but it cannot be the source-compatible coefficient
component of an original Keller map.

This is a component-specific obstruction only. It does not cover other
Magnus zero strata, arbitrary hatted endpoint jets, the opposite endpoint, or
marked descent back to the original polynomial plane. The reusable exact
replay is `check_varying_approximate_root_digit_compensation.py`.

Replay:
`check_varying_approximate_root_digit_compensation.py`.
