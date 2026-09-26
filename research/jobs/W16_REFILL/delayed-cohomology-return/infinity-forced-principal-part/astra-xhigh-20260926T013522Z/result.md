# Infinity residues and the missing constant in the inverse action

**AUTHOR-LEVEL — genuine narrowing; independent review pending.**
Consumer: W16_INTEGRALITY. Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The reviewed next-forcing differential admits an exact, one-scalar infinity
test on its unbounded residual family. It does not detect a different necessary
condition: **`(A1/A0) ds` must be exact in C(s)**. This follows by tracing one
polynomial primitive of the unchanged source pair. It excludes an entire
coefficient slice that passes both reviewed Kummer differential tests, and
compresses all inverse-coefficient tests into one global identity. It does
not exclude the surviving full family or solve W16.

## Scope and established inputs

Use the selected q_chart=1,n=3,beta=s source and chart, without changing P,Q:

    I=C[s,t] intersect C[u,c], u=1/s, c=s^3*t+s,
    P=t^p A(s,1/t), Q=t^q B(s,1/t), J_(s,t)(P,Q)=kappa!=0.

All polynomial termination, power, Jacobian and membership rows are retained.
For the next-forcing application take every integer d>=4 and

    p=2d, q=3d, R=s^(d+1)(s-1)^(d-1), A0=R^2, B0=R^3,
    w=2d, D=4d, delta=d-1, G0=R^2, B^2-A^3=z^D G.

Thus G=gcd(d,deg R)=d>=4; the source-degree screen does not remove this
family. With T^d=R and v^d=(s-1)/s, K=C(s,T)=C(v), s=(1-v^d)^(-1),
T=s^2 v^(d-1), and ds/T=d dv. The first exactness test passes.

The reviewed next-forcing packet proves, for xi=z*A^(-1/p),

    t=1/z = 1/(T*xi) - A1/(p*A0) + L1*xi + ...,
    L1=T*((p-1)*A1^2/(2*p^2*A0^2)-A2/(p*A0)).       (1)

Its moving-coordinate equation differentiates this series in xi. Hence it
kills the displayed constant term. It requires L1 ds to be exact, but does
not itself test that constant. The existing source-primitive result already
supplies existence of a global primitive: that existence is not a new result
here. The delta is its trace elimination and resulting explicit slice exclusion.

## Complete infinity test for the first unconsumed differential

Put nu=(d-1)/d and C=(p-1)*A1^2-2*p*A0*A2. There are exactly d unramified
places over s=infinity. At each use u=1/s and label the place by eta^d=1 so
that T=eta*u^(-2)*(1-u)^nu. Then, exactly,

    L1 ds = -eta/(2*p^2) * u^(8d-4)
             * (1-u)^(nu-4d+4) * C(1/u) du.          (2)

The full principal part is the negative-power part of (2); this retains
every higher pole and all degree-drop cancellations. More explicitly, writing
C=sum_m c_m s^m and b=nu-4d+4, its coefficient of u^(-r)du, r>=1, is

    -eta/(2*p^2) * sum_(m>=8d-4+r)
       c_m*(-1)^(m-8d+4-r)*binom(b,m-8d+4-r).        (3)

All sums are finite. Membership gives deg(A_i)<=3p-2i: expand the same
chart polynomial sum_j h_j(u)c^j back in s,t, whose t^(p-i) coefficient
has s powers at most 2(p-i)+j<=3p-2i. Thus deg C<=12d-4, although (2)
uses the actual polynomial C and remains valid on every lower-degree stratum.

Both points over s=0 and s=1 are totally ramified. The differential L1 ds
has nontrivial Kummer character T, so its residue at either fixed point is
zero: residues are invariant under automorphisms fixing a place. These and
the d places in (2) are its only possible poles. Since K=C(v), there is no
positive-genus period obstruction. Consequently L1 ds is exact if and only if

    sum_(m>=8d-3) c_m*(-1)^(m-8d+3)
                         *binom(b,m-8d+3) = 0.       (4)

In particular deg C<=8d-4 makes the entire infinity principal part zero.
Membership alone does not force a nonzero value in (4). For the reviewed
negative slice A1=0,A2=A0 the residue is
`-eta*binom(nu,3)/p != 0`; for C=0 it vanishes identically at every place.

## Global trace theorem: the coefficient lost by differentiation

**Theorem.** For any source polynomials P,Q in C[s,t] with nonzero constant
Jacobian, write P=A0(s)t^p+A1(s)t^(p-1)+... with p>=1. Then A1/A0 ds is
exact in C(s). This statement requires the polynomial mate Q and is not a
claim about arbitrary polynomial submersions or rational mates.

Proof. The polynomial form

    alpha=t ds-kappa^(-1) Q dP

is closed, since d(t ds)=-ds wedge dt and d(Q dP)=-kappa ds wedge dt.
Polynomial integration on A^2 gives H in C[s,t] with dH=alpha. Let x be
an independent variable identified with P. The extension

    C(s,x) subset C(s,t),   A0*t^p+A1*t^(p-1)+...=x

has degree p and is separable. Extend the derivation with D(s)=1,D(x)=0.
Then D(H)=t. Trace commutes with this derivation, and the monic polynomial
of t gives Tr(t)=-A1/A0. Therefore

    D(Tr(H))=-A1/A0.                                    (5)

Newton sums show Tr(H) belongs to C(s)[x]: H is polynomial in t, and the
monic equation has coefficients in C(s)[x]. Its x^0 coefficient is a
rational primitive of -A1/A0. This proves the theorem without a truncation,
an external existence assumption, or a choice of per-root constants.

For P,Q in the selected I, the very same H also belongs to I. Indeed
`t ds=(1-u*c)du`, and Q dP is polynomial in the chart. Thus dH is polynomial
there; a rational function with polynomial partial derivatives has no polar
divisor and is polynomial. Both affine endpoints, including s=0 and u=0,
are retained. No cover/source field identification is made for q_chart>1.

Equivalently, at fixed xi=P^(-1/p), d_s H=t ds. Every Laurent coefficient
of t(s,xi) ds must therefore have a primitive in the corresponding leading
Kummer field. This is one all-order necessary identity, including the xi^0
term that the differentiated forcing equation erases. It does not guarantee
that a coefficientwise formal primitive terminates as a source polynomial.

For the residual A0 above, the new test is precisely the two linear equations

    [s^(2d+1)] A1(s)/(s-1)^(2d-2) = 0,
    [y^(2d-3)] A1(1+y)/(1+y)^(2d+2) = 0.              (6)

These are the residues at 0 and 1. The infinity residue is minus their sum;
polynomial parts contribute no residue. Equation (6) tests the entire
rational differential and includes every endpoint.

## Exact separation from the reviewed tests and hostile controls

For every d>=4, choose the top coefficients

    A1=A0/s,
    A2=(p-1)/(2*p)*A0/s^2.                            (7)

They are polynomials. Here C=0, so the first exactness test and all principal
parts of L1 ds pass, but A1/A0 ds=ds/s has residue 1 at zero and -1 at
infinity. **No polynomial P with these top coefficients has any polynomial
Keller mate**, irrespective of all lower coefficients. This exclusion is
strictly beyond the two reviewed differential tests, not beyond full J itself.

The slice is compatible with full intersection membership and a strict
zero-J power control. To see this without finite experimentation, construct
U in I of degree d with top three t coefficients

    R,  R/(2s),  (d-1)*R/(8d*s^2).

For every polynomial f of degree <=3n, its t^n coefficient can be lifted to
I: write a monomial exponent m=3k+r, 0<=r<3; use
`c^k*(s^r*t)*t^(n-k-1)` if k<n and `c^n` if k=n. The next coefficient has
degree at most m-2. First take R*t^d in I (deg R=2d), then lift the next
coefficient, and finally the third. The last required degree is <=2d-2,
which is <=3(d-2) for d>=4. The added tails are kept, not discarded.

Choose a in C with a^2=-4/3 and set

    P=U^2+a, Q=U^3+(3a/2)U,
    Q^2-P^3=-(3a^2/4)U^2-a^3=U^2-a^3.

This finite pair has every membership row, the full power identity and the
declared strict leading data, with the coefficients (7). Its Jacobian is
zero. It is not a Keller source; it shows why the nonzero polynomial-mate
hypothesis in the trace proof cannot be dropped.

A separate all-order falsifier explains the lost constant. Let
`P=s*t^2+t in I`, `Q=-1/t`. Its full rational Jacobian is 1, but its mate has
a retained pole. With xi=P^(-1/2), the inverse branch is

    t=1/(sqrt(s)*xi)-1/(2s)
      +sum_(n>=1) binom(1/2,n)*4^(-n)*s^(-n-1/2)*xi^(2n-1).

Every nonconstant coefficient times ds is exact in C(sqrt(s)), at every
order. The constant coefficient -ds/(2s) is not exact. Thus arbitrarily
many differentiated inverse tests, even all of them, can miss a genuine
source-polynomiality obstruction. This control is not in the residual G>=3
family and is used only to falsify that general inference.

## First gap, surviving suffix, and next action

First gap: the locus satisfying (6), (4), all remaining inverse-action
conditions and every original full-array equation is not excluded. In
particular A1=A2=0 still passes the displayed tests. No full nonzero-J pair,
actual chart admission, reciprocal integrality, or q_chart>1 result is supplied.

The reviewed same-array recurrence and global exactness tests survive as
necessary conditions. The global primitive's existence is dominated by
reviewed work; it should not be repromoted as new input. The new useful
elimination is (5)-(6), with the explicit all-d excluded slice (7).

Strongest next discriminator: impose the two linear trace residues before
any later forcing elimination, and ask whether the single finite H in I with
`dH=t ds-Q dP/kappa` can satisfy the full support constraints. Every differentiated inverse-coefficient test can pass while the omitted
constant coefficient fails rational exactness and no polynomial Keller mate
exists, as the rational-mate control above proves. That control does not have
a full coefficientwise primitive and does not test sufficiency of that
stronger premise. Transfer (5) to other source profiles without moving
their sources, rather than extending a finite L_j prefix.

`verify.py` checks actual chart substitution, the full generic power identity,
zero-J and positive polynomial-Keller controls, the rational-mate control,
and a deliberately mutated infinity residue. Exact samples d=4,5 passed;
the universal statements follow from the proofs above. `freeze.json` records
the exact inputs, result hashes, base and uncommitted evidence patch digest.
