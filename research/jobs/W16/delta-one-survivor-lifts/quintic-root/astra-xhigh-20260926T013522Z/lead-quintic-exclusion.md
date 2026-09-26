# Quintic delta-one profile: Euler equilibrium obstruction

26 September 2026. **AUTHOR-LEVEL; independent review required.** Lead 1,
consumer W16_INTEGRALITY. Frozen input base
`8d79d4c75b1371c08145689836c485408e20c8ab`.

## Statement and source scope

Assume the exact selected carrier `I=C[t,st,s^2*t,s^3*t+s]`, one unchanged
pair `P,Q in I`, `J_(s,t)(P,Q)=kappa!=0`, coprime integers `h,k>=2`, and
`p=dh,q=dk`, `W=Q^h-lambda P^k` of degree
`w=d(hk-h-k)+2`. Assume the quintic ODE profile: the strict Wronskian's
leading coefficient is a nonzero multiple of `(s-s0)^5`.
Then no such pair exists. This covers the conditional quintic-root capsule,
for all its source-relevant even `d>=6`, in both exponent orientations.
It does not prove chart admission, another ODE profile, W16, or JC2.

The proof below establishes the slightly more general statement for every
positive `h,k` with the displayed degree ratio and strict Wronskian profile.

## 1. The finite Euler operator of the same pair

Put `H=h+k`, `D=d(h+k)-2`, and define polynomial functions

    F=h*P*Q_t-k*P_t*Q,
    E=(F/kappa)*d_s + ((k*Q*P_s-h*P*Q_s)/kappa)*d_t.

Direct inversion of the constant Jacobian matrix gives
`E(P)=hP`, `E(Q)=kQ`. Direct differentiation gives `div E=H`.
The full power identity implies `deg_t F=1`. To see this without a cutoff,
write `P=t^p A(s,z),Q=t^q B(s,z),z=1/t` and
`B^h-lambda A^k=z^D G`. The logarithmic derivative shows
`Omega=k*A_z*B-h*A*B_z` is divisible by `z^(D-1)`. Its highest possible
coefficient cancels because `kp=hq`, so `deg_z Omega<=p+q-2=D`.
Thus `F=t^(p+q-2)*Omega(s,1/t)=Xi0(s)*t+Xi1(s)`.
Its leading coefficient is nonzero; the reviewed quintic ODE profile says
`Xi0/kappa=C*(s-s0)^5`, `C!=0`.

Write `E(s)=a(s)t+b(s)`. Its divergence then fixes

    E(t)=-(a'/2)*t^2+(H-b')*t+c(s).

We derive the global restrictions from full literal membership, preserving
the original chart `u=1/s,v=s^3*t+s`. First `F/s^3` is polynomial in
`u,v`, since it equals `hP Q_v-kP_v Q`. Substitution gives

    F/(kappa*s^3)=u^6*a(1/u)*v-u^5*a(1/u)+u^3*b(1/u).

Therefore `deg a<=6`, `deg b<=4`, and `b4=a6`, where subscripts denote
coefficients in the original `s` coordinate. The transported determinant
is `J_(u,v)(P,Q)=-kappa*u`; inversion of this matrix implies both
components `E(u),E(v)` have at most a simple pole at `u=0`.
The constant-in-v coefficient of the directly transported E(v) is

    s^3*c(s)+(2*a-s*a'/2)/s^2+s*b'-2*b-s*H.

Eliminating powers `s^j`, `j>=2`, gives
`c(s)=-a6*s+a5/2-b3` (the `s^2` coefficient vanishes identically).
For `a=C*(s-s0)^5`, this says `deg b<=3` and `c=C/2-b3` is constant.
Translation `x=s-s0` is now used only to express this same polynomial
operator: `a=C*x^5`; the cubic coefficient of b is unchanged.

## 2. All equilibria have determinant hk

At a zero of E, its eigenfunction equations imply `P=Q=0`. Conversely
`P=Q=0` implies `E=0` because `J(P,Q)` is invertible. Differentiating
the eigenfunction equations at such a point conjugates `dE` to
`diag(h,k)`. Every equilibrium is therefore simple and has determinant
`hk>0`. This uses the same polynomial pair; a vector-field model alone
does not supply this property.

Define

    N=a^2*c+a*b*b'-H*a*b-(a'/2)*b^2.

For `a(x)!=0`, solving `E(x)=0` gives `t=-b/a`; the remaining component
is `N/a^2`. Differentiation along this solution gives

    det(dE)=-N'(x)/a(x) at each zero of N with x!=0.

Consequently every such zero is simple and the rational differential
`a(x)/N(x) dx` has residue `-1/(hk)` there.

If `b(0)!=0`, N has order exactly four at zero, so `a/N dx` is regular
there and N is nonzero. If `b(0)=0`, put `beta=b'(0)`. On the line x=0,
E equals `((H-beta)t+c)*d_t`. The case `beta=H,c!=0` cannot occur:
the polynomial restrictions of P,Q would obey `c*f'=h*f` and `c*g'=k*g`,
forcing both to vanish identically and contradicting the Jacobian.
The case `beta=H,c=0` has a line of equilibria and is likewise impossible.
Otherwise this line has one equilibrium, and its triangular linearization
has eigenvalues `beta,H-beta`. Hence `beta in {h,k}`. N has order exactly
six at zero, with leading term

    C*[-(3/2)*beta^2-H*beta]*x^6.

The residue of `a/N dx` there is
`-1/[beta*(3*beta/2+H)]`, a strictly negative real number.

We claim `deg N<=6`. If instead `deg N>=7`, the rational differential
has zero residue at infinity since `deg a=5`. Every finite residue just
computed is strictly negative real, and at least one exists: either zero
is a pole (`b(0)=0`), or N of degree at least seven and order four has
an off-zero root (`b(0)!=0`). The sum of residues on the projective line
cannot be zero, a contradiction. This is the elementary partial-fraction
residue identity, with every finite pole accounted for.

## 3. The remaining coefficients cannot have the required equilibria

Write `b=b3*x^3+B*x^2+b1*x+b0`. The coefficients of N above degree six
must vanish. Degree ten first gives `(C/2)*(b3-C)^2=0`, hence `b3=C`.
The degree-nine coefficient then vanishes identically. Degrees eight and
seven give, with `y=B^2/C`,

    b1=-H-y/2,     b0=B*(H+y)/(2*C),     c=-C/2.

The whole polynomial is now

    N=C*x^4*q(x),
    q(x)=A2*x^2+A1*x+A0,
    A2=-H^2/2-5*H*y/2-15*y^2/8,
    A1=(3*H+2*y)*b0,     A0=-(5/2)*b0^2.

If b0=0, either B=0 or y=-H; respectively b1=-H or b1=-H/2.
Both contradict the already required `b1 in {h,k}`.
Hence b0 is nonzero, A0 is nonzero, and every root of q is nonzero.

If q is quadratic, its roots must be distinct by simplicity of equilibria.
At each root, the determinant condition is `-q'(x)/x=hk`.
The linear polynomial `q'(x)+hk*x` therefore has two distinct roots,
forcing `A1=0,A2=-hk/2`. Since b0 is nonzero, A1=0 forces
`y=-3H/2`, but then `A2=-31H^2/32`. This gives
`hk=31H^2/16`, contrary to `hk<=H^2/4`.

If q is linear, A2=0 gives `15*y^2+20*H*y+4*H^2=0`.
Thus `y/H=(-10 +/- sqrt(40))/15` is real, and `3H+2y` is nonzero real.
At its unique root, the determinant condition becomes

    hk=A1^2/A0=-(2/5)*(3H+2y)^2<0,

again impossible. If q is constant, A1=A2=0; A1=0 already forces
`y=-3H/2`, for which A2 is nonzero. Every possibility is excluded.

## Evidence and exact gap

The algebraic coefficient reduction was checked independently by expanding
N over `Q[C,H,B,x]` after the displayed substitutions. The uniform proof
is the argument above, using positivity only for the prescribed integer
eigenvalues h,k and the residue sum. No finite search proves the result.
The first gap is **fresh independent review** of this author-level proof
and its frozen quintic-profile adapter; no mathematical gap is asserted.
Root alone may promote the result after review.
