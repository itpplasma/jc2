# Quintic-simple: equilibrium spectrum excludes the complete profile

26 September 2026. **AUTHOR-LEVEL; independent Astra review required.**
Consumer: W16_INTEGRALITY. Frozen base:
`8d79d4c75b1371c08145689836c485408e20c8ab`.

## Result and exact scope

**Candidate uniform exclusion.** There is no unchanged polynomial pair in
the selected `q_chart=1,n=3,beta=s` carrier satisfying the complete
delta-one `[5,1]` profile, for any distinct complex roots `a,b`, even `d>=4`,
coprime integers `h,k>=2`, and nonzero constant Jacobian.
This uses a finite, exact polynomial-ideal calculation whose specification
and eliminants are in `verify.py`. It is not an extrapolation from checked
degrees. No independent review or controller promotion has occurred.

Retain exactly

    I=C[s,t] intersect C[u,c], u=1/s, c=s^3*t+s,
    P,Q in I, J(P,Q)=kappa != 0,
    p=dh, q=dk, L=hk-h-k, w=dL+2, D=p+q-2,
    rho=(s-a)^5(s-b),
    A0=rho^(p/2), B0=rho^(q/2), G0=gamma*rho^(w/2), gamma!=0,
    B^h-A^k=z^D*G, P=t^p A(s,1/t), Q=t^q B(s,1/t).

The output scalars have been normalized by invertible scalar multiplication;
`kappa` and `gamma` denote their resulting nonzero values. Every coefficient
of the finite power identity, the full Jacobian, both ordinary-t endpoints,
and every literal membership row remain hypotheses. No source coordinate is
translated to assert membership in a different ring.

## 1. Compress the complete array into its lifted Euler field

The reviewed finite-support Wronskian argument, applied to this same pair,
gives exact identities

    h*A*B_z-k*B*A_z = z^(D-1)*(C(s)+E(s)*z),
    C=nu*rho, nu=D*gamma != 0,
    E=gamma*rho*((D+1)*Z+(D/p)*A1/A0),
    Z=eta*(2*(s-a)+(b-a))/(3*(b-a)^2*(s-a)^4).

These follow by differentiating `B^h/A^k=1+z^D G/A^k`; finite degrees
leave exactly the two displayed coefficients. Here `rho*Z` is polynomial
of degree three. The first literal membership cap gives
`A1/A0=p*s^(-2)+O(s^(-3))`. Since E is polynomial, therefore

    E=nu*e, where e is a monic quartic in the unchanged s coordinate.

Define the polynomial vector field from the actual pair:

    X=(h*P*Q_t-k*Q*P_t)*partial_s
      -(h*P*Q_s-k*Q*P_s)*partial_t.

It satisfies `X(P)=h*kappa*P`, `X(Q)=k*kappa*Q` and
`div(X)=(h+k)*kappa`. Its first component is `-C*t-E`. Consequently its
second component has the exact form

    X_t=C'/2*t^2+(E'+(h+k)*kappa)*t-F(s), F in C[s].          (1)

The integration coefficient F is the genuine endpoint Wronskian
`h*P(s,0)*Q_s(s,0)-k*Q(s,0)*P_s(s,0)`. It is never set to zero or
independently selected as a source output. This field compression was
already reviewed for `[3,1]`; the new ingredient below is its equilibrium
spectrum, not the compression alone.

## 2. Common roots are excluded by the existing source-line consumer

If `C(alpha)=E(alpha)=0`, then on the actual affine source line `s=alpha`,
`h*P*Q_t-k*Q*P_t=0`. If both restrictions are nonzero, unique factorization
gives `P=A*R(t)^h`, `Q=B*R(t)^k`. A root of nonconstant R, or constant R,
makes both t derivatives zero, contradicting the exact Jacobian. Both
restrictions cannot vanish either. Thus exactly one is zero, and the other
is affine of nonzero slope by the constant Jacobian on that line.

The reviewed Gwozdziewicz source-line consumer then makes `(P,Q)` an
automorphism. This contradicts `C[P,Q] subset I subset C[u,c]`, because
`s=1/u` is not in `C[u,c]`. All its hypotheses concern this actual source
line and the unchanged polynomial pair. Hence

    gcd(C,E)=1; in particular e(a)*e(b)!=0.                 (2)

## 3. A global equilibrium polynomial has degree at most three

Put `theta=(h+k)*kappa/nu`, `j=hk*kappa^2/nu^2`, and `v=F/nu`.
Eliminating t from `X_s=X_t=0`, away from C=0, gives

    N=rho'/2*e^2-rho*e*e'-theta*rho*e-rho^2*v,
    f=N/(s-a)^4.                                         (3)

At a, N has exact order four by (2); at b, N is nonzero. Thus f is a
nonzero polynomial, and `f(a)*f(b)!=0`. Its roots correspond bijectively
to all finite equilibria, with `t=-e/rho`.

At any equilibrium, differentiating the two eigenfunction identities and
using the invertible Jacobian matrix of `(P,Q)` makes `DX` conjugate to
`diag(h*kappa,k*kappa)`. Direct differentiation of (1) also gives

    det(DX)=nu^2*f'(s)/((s-a)*(s-b)) at every root of f.

Therefore every root of f is simple, and

    f divides f'-j*(s-a)*(s-b).                           (4)

Since `j!=0`, polynomial division proves `deg(f)<=3`: for a larger degree,
the dividend has smaller degree than f and cannot vanish identically.
For degree three, necessarily `f'=j*(s-a)*(s-b)`.
This is an all-array, degree-independent obstruction, not an additional
finite prefix. More generally, for `C=nu*rho` with r distinct roots and
`gcd(C,E)=1`, division of N by `rho/rad(rho)` gives degree at most `r+1`.

## 4. Exact elimination of every remaining degree

Only the auxiliary polynomial identity is now normalized: write
`s=a+ell*x`, `ell=(b-a)/3`, and rescale `e=ell^4*e_bar`,
`v=ell*v_bar`, `theta=ell^3*theta_bar`, `j=ell^6*j_bar`.
This is an invertible substitution in (3)-(4), not a claim that the
transformed source pair belongs to the original marked chart. Drop bars.
Now `rho=x^5(x-3)` and write

    e=x^4+A*x^3+B*x^2+C1*x+C0,
    R=j/theta^2=hk/(h+k)^2, so 0<R<1/4.

The bound `deg(f)<=3` first forces v to be affine. Coefficients of degrees
9 and 8 give `v=-x-A-3/2`; the degree-seven coefficient is identically zero.
The degree-six and degree-five coefficients then give, exactly,

    C1=-3*A^2/2-A*B-9*A-3*B-27/2+theta,
    C0=3*A^3/2+A^2*B+9*A^2+3*A*B+27*A/2
        -(A+3)*theta/2-B^2/2.                            (5)

Substitute (5) in (3) and write `f=sum(i=0..4) f_i*x^i`.
All remaining conditions are polynomial equations in `A,B,theta,R`:

| Degree | Equations, in addition to f4=0 | Nonzero saturation |
|---|---|---|
| 3 | f3=j/3, f2=-3j/2, f1=0 | theta |
| 2 | f3=0, 2f2^2+3j f2+j f1=0, f1 f2+j f0=0 | theta*f2 |
| 1 | f3=f2=0, f1^3=j f0(f0+3f1) | theta*f1 |
| 0 | f3=f2=f1=0 | theta*f0 |

Here `j=R*theta^2`. Saturation is encoded by adjoining `zeta*q-1` for
the indicated q, so no zero forcing or lower-degree exception is discarded.
Dropping the additional conditions `e(0)*e(3)!=0` only enlarges these
necessary loci and is safe for exclusion.

Exact characteristic-zero ideal elimination gives the following necessary
equations on R. The executable constructs the ideals from (3), not from
copied row formulas, and verifies membership of the displayed eliminants.

* Degree 0: `1=0`.
* Degree 1: `(144R+343)*(57600000000R^4+232184320000R^3+
  218247837456R^2+5083659144R+387420489)=0`.
* Degree 3: `(13689R^3+1201605R^2-1313525R+360375)*
  (22815R^3+1007386R^2+356724R+40824)=0`.
* Degree 2: the degree-ten eliminant recorded explicitly in `verify.py`
  has strictly positive integer coefficients at every degree 0 through 10.

The degree-one and degree-two eliminants are positive for R>0. The second
cubic factor is positive. On `0<R<=1/4`, the first cubic factor is at least
`360375-1313525/4=127975/4>0`. Thus every possible degree is excluded.
This proves the candidate stated in the first section, subject to independent
audit of the source reduction and exact computation.
Only R is required to be positive, because it equals `hk/(h+k)^2`.
All auxiliary coefficients, roots, and theta are still complex.

## Existing evidence, repair, controls, and next action

The fixed R4/R5 prefix mechanisms are dominated by this proposed full-profile
obstruction once reviewed. The newest unreviewed R6 packet also has a specific
error: its formal oracle uses `B1=8*rho^5*S` instead of `8*rho^3*S` when
`J=rho*S`. Direct convolution repairs its forced A6 to

    -L^3/(54*rho^3)+4*L^2*S^2/(3*rho^2)-24*L*S^4/rho+128*S^6
    +B4*(L/(2*rho)-6*S^2)+6*rho*S*B5+(3/2)*rho^2*B6.

Its `rho|L` polynomiality criterion survives; when `L=rho*T`, the degree cap
is automatic for the stated budgets. Its displayed extra high-degree
condition is unsupported. No old file has been changed.

The verifier checks the vector-field determinant against the independent
linear Keller control `P=s+t,Q=s-t`, and rejects a mutation retaining the
divergence but changing the determinant. It also checks the repaired R6
by direct convolution. Zero-J controls fail the nonzero spectrum hypothesis;
finite-prefix controls fail the full Wronskian identity used in section 1.
For the old `S=s^4+1` family, the degree-six and degree-five coefficients
already have coprime forcing polynomials, excluding every nonzero eta and
every later choice of L and endpoint coefficients.

**First gap:** independent audit of this AUTHOR-LEVEL computation-backed
exclusion. No unproved mathematical bridge is intentionally retained within
the stated `[5,1]` scope. Actual chart admission, other profiles and charts,
literal reciprocal integrality, and W16 itself remain open.

**Surviving conditional suffix:** all reviewed source admission and integrality
consumers remain unchanged; this candidate would remove only the `[5,1]`
delta-one selected-chart branch. Existing correct prefix formulas remain
necessary subsystem identities, without extending to a full array.

**Strongest next discriminator:** independently rebuild (3)-(5), verify the
four saturated ideal eliminants and their positivity, and audit the exact
source-line application establishing (2). After review, transfer the
radical-division equilibrium bound to the degree-six `[3,3]`, `[4,1,1]`,
and square profiles, deriving each one's own polynomial identity. A shared
formula alone does not exclude them.

Run `python3 verify.py` from this directory. `freeze.json` pins the exact
inputs and result files and the base-plus-patch digest. All scratch algebra
and large temporary lift computations stay outside the repository.
