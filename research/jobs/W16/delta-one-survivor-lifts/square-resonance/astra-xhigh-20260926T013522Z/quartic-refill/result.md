# Square-quartic exclusion from the global polynomial Euler field

26 September 2026. **AUTHOR-LEVEL: pending fresh independent Luna review.**
Consumer: `W16_INTEGRALITY`. No shared status is promoted.
Frozen base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Frontier and theorem

Mode: REPAIR / PROVE. The proposed residue step can be replaced by elementary
polynomial root counting, with every exceptional case retained.

There is no pair `P,Q` satisfying all of the following exact conditions:

```
P,Q in I=C[t,st,s^2*t,s+s^3*t] inside C[s,t],
J(P,Q)=P_s*Q_t-P_t*Q_s=kappa in C*,
p=deg_t(P)=dh, q=deg_t(Q)=dk,
d>=3, h,k>=2, gcd(h,k)=1,
x=s-r, r arbitrary in C,
lc_t(P)=alpha*x^(2p), lc_t(Q)=beta0*x^(2q),
alpha,beta0 in C*, lambda=beta0^h/alpha^k,
W=Q^h-lambda*P^k, deg_t(W)=w=d(hk-h-k)+2.
```

This is the entire square-quartic profile, including every resonance constant
and root position. Membership, full power cancellation, and exact nonzero
Jacobian concern one unchanged source pair, with both actual endpoints.
There is no finite degree cutoff or assumption of a compatible truncated jet.
No chart admission, q>1 transfer, other root-profile exclusion, literal target
ring integrality, W16 as a whole, or JC2 conclusion is asserted.

The first possible falsifier is an error in transporting full membership to
the Euler field; the second is a polynomial eigenfunction missed by the formal
coordinate calculation. Both are exposed below. No algebraic group action,
properness, surjectivity, or existence of a common zero is assumed.

## 1. Exact power cancellation produces a quartic slope

Write `A0=alpha*x^(2p)`, `B0=beta0*x^(2q)`, and `G0=lc_t(W)`.
Set `D=kp-w=d(h+k)-2>0`. The exact chain identity
`J(P,W)=h*kappa*Q^(h-1)` and the equality `q(h-1)=p+w-2`
give, at the highest possible coefficient,

```
w*A0'*G0-p*A0*G0'=0, hence x*G0'=2w*G0.
```

Thus `G0=gamma*x^(2w)` for a nonzero constant gamma. Define, on this
same polynomial source, the normalized Euler derivation

```
E=F*partial_s+G*partial_t,
F=(h*P*Q_t-k*Q*P_t)/kappa,
G=(k*Q*P_s-h*P*Q_s)/kappa.
```

Direct calculation yields `E(P)=hP`, `E(Q)=kQ`, and `F_s+G_t=H`,
where `H=h+k` and below `K=hk`. Differentiating the full power identity gives

```
kappa*Q^(h-1)*F=P*W_t-k*W*P_t.
```

The right side has exact t-degree `p+w-1`, with leading coefficient
`-D*A0*G0`. Consequently

```
F=a(x)*t+b(s), a(x)=C*x^4,
C=-D*alpha*gamma/(kappa*beta0^(h-1)) != 0,
G=-a'/2*t^2+(H-b')*t+c(s).
```

Here b and c are the actual lower Wronskian coefficients of P,Q. They are
not assigned independently. The primes are derivatives in s, equivalently x.

## 2. Full membership forces deg(b)<=3 and c=-b3

Keep the original marked chart `u=1/s`, `chi=s^3*t+s`. Translation to
`x=s-r` is only polynomial source notation; the chart still uses s.
Since P,Q belong to `C[u,chi]`, differentiation in chi shows

```
u^3*F=(h*P*Q_chi-k*Q*P_chi)/kappa in C[u,chi].
```

Substitution `t=u^3*chi-u^2` shows the contribution `u^3*a*t` is
polynomial (deg_s(a)=4); hence `u^3*b(1/u)` is polynomial and `deg(b)<=3`.
Write `b=b0+b1*x+b2*x^2+b3*x^3`; b3 is also its leading s coefficient.

Moreover `J_(u,chi)(P,Q)=-kappa*u`. Solving the two eigenfunction equations
in this chart therefore gives `E(chi) in u^(-1)*C[u,chi]`. By direct chain
rule, its coefficient of chi^0 after `t=(chi-s)/s^3` is

```
2*a/s^2-a'/(2*s)-2*b+s*b'-H*s+s^3*c(s).             (1)
```

Every s-power above one in (1) must vanish. For quartic a the s^2 term of
`2*a/s^2-a'/(2*s)` cancels, so this part has highest s-power at most one.
For cubic b the only power above one of `-2*b+s*b'` is `b3*s^3`.
Since c is polynomial, (1) forces exactly `c=-b3`. This holds for every r.
No sufficiency of these necessary chart conditions is claimed or needed.

## 3. The exact equilibrium condition

At any affine zero v of E, its eigenfunction equations force P(v)=Q(v)=0.
Differentiating there gives

```
D(P,Q)(v)*DE(v)=diag(h,k)*D(P,Q)(v).
```

The Jacobian matrix is invertible, so every equilibrium is nondegenerate and
has determinant K and spectrum {h,k}. This is a consequence at existing
zeros; it does not assume the pair has a zero.

For x!=0 solve F=0 as `t=-b/a` and put

```
N=a^2*c+a*b*b'-H*a*b-a'*b^2/2=C*x^3*q(x),
q=b3^2*x^6+(-C*b3+b2*b3)*x^5-H*b3*x^4
  -(H*b2+b0*b3+b1*b2)*x^3
  -(H*b1+2*b0*b2+b1^2)*x^2-(H+3*b1)*b0*x-2*b0^2.
```

Indeed `G(x,-b/a)=N/a^2`. Implicit differentiation of F=0, or the raw
Jacobian of (F,G), gives at every nonzero root rho of q

```
det DE(rho,-b/a)=-N'(rho)/a(rho)=-q'(rho)/rho=K.     (2)
```

Thus every such root is simple. Equation (2) fixes the determinant sign.

## 4. The transverse root fibre b0!=0 is impossible

Now `q(0)=-2*b0^2!=0`. All roots of q are therefore nonzero and simple.
If n=deg(q)>=3, (2) says `q'+K*x` vanishes at all n roots, although its
degree is n-1. This is impossible. Hence deg(q)<=2. Its x^6 and x^3
coefficients respectively force

```
b3=0, c=0, b2*(b1+H)=0.
```

The remaining coefficients are

```
q2=-2*b0*b2-b1^2-H*b1,
q1=-(3*b1+H)*b0, q0=-2*b0^2.
```

All low-degree exceptions are as follows.

* Degree two: the two distinct roots force `q'+K*x=0` identically.
  Thus q1=0, b1=-H/3, b2=0, and q2=2H^2/9. But then
  `2*q2+K=4H^2/9+K>0`, contradiction.
* Degree one: q2=0 and `b2*(b1+H)=0` force b2=0 and b1=0 or -H.
  At the unique root, `-q'/rho=q1^2/q0` equals respectively
  `-H^2/2` or `-2H^2`, neither of which is K>0.
* Degree zero: q1=0 forces b1=-H/3, then b2=0, and q2=2H^2/9!=0.

The inequalities involve the positive integers h,k; no reality condition is
imposed on C, r, b0, or the other initially complex coefficients.

## 5. The invariant root fibre b0=0 leaves one normal form

On x=0 the field restricts to `((H-b1)*t-b3)*partial_t`.
If b1=H and b3=0, the whole line consists of equilibria and their linear
matrices have determinant zero, contradicting K!=0. If b1=H and b3!=0,
the polynomial restrictions f=P(r,t), g=Q(r,t) satisfy
`-b3*f'=h*f` and `-b3*g'=k*g`. Comparison of highest degrees forces f=g=0.
Then x divides both P,Q, making J(P,Q) divisible by x, contradiction.

Thus H-b1!=0. There is an equilibrium on x=0 at `t=b3/(H-b1)`.
Its triangular linear matrix has eigenvalues b1,H-b1, so
`b1 in {h,k}`. Write `beta=b1`; in particular beta>0.

Since b0=0, factor `q=x^2*R(x)` with
`R(0)=-beta*(beta+H)<0`. Suppose n=deg(R)>=1.
All its roots are nonzero; (2) becomes `-rho*R'(rho)=K`.
They are simple. The polynomial

```
x*R'+K-n*R
```

has degree less than n and vanishes at all n roots. It is zero identically.
At x=0 this says `K=n*R(0)<0`, impossible. Hence R is constant.
Its leading x^4 coefficient is b3^2, forcing b3=c=0; its remaining x
coefficient is `-(H+beta)*b2`, forcing b2=0. Thus necessarily

```
E=beta*x*partial_x+(H-beta)*t*partial_t
  +C*x^3*t*(x*partial_x-2*t*partial_t),
beta in {h,k}, C!=0.                              (3)
```

This justifies the provisional `deg(N)<=5` conclusion without a residue
assumption. The argument has covered no-equilibrium cases as well.

## 6. An actual polynomial eigenfunction cannot have weight beta

Put `z=x^3*t`, `L=H+2*beta>0`, and `w0=L+C*z`. Equation (3) gives

```
E(z)=z*(L+C*z), E(w0)=C*z*w0,
U=x/w0, V=t*w0^2,
E(U)=beta*U, E(V)=(H-beta)*V, J_(x,t)(U,V)=L.
```

Because w0(0,0)=L!=0, U,V belong to `C[[x,t]]` and are invertible formal
coordinates at the origin. An explicit inverse is

```
x=L*U/(1-C*U^3*V),
t=V*(1-C*U^3*V)^2/L^2.
```

Therefore on the entire formal power-series ring, E is exactly
`beta*U*partial_U+(H-beta)*V*partial_V`.
A series of weight beta can contain only monomials satisfying
`beta*i+(H-beta)*j=beta`, for nonnegative integers i,j.
Both weights are positive, coprime integers at least two. The unique solution
is (i,j)=(1,0): for j>0 one would need the other weight to divide beta.
Consequently the formal eigenspace of weight beta is exactly `C*U`.

The original output P if beta=h, or Q if beta=k, is a nonzero polynomial of
this weight, so equals a nonzero scalar times U in `C[[x,t]]`.
Multiplication by w0 gives the polynomial identity `w0*P=c0*x`
(or the same with Q), with c0!=0. It is impossible: w0 is a nonconstant
polynomial coprime to x, since `w0 mod x=L!=0`. The injection of the
polynomial ring into its completion justifies this return to polynomials.

No output translation has been made. Both output constants at this equilibrium
are forced to vanish by their eigenfunction equations. The exceptional L=0
case cannot occur because H,beta are positive. This finishes the theorem.

## Evidence and review boundary

The proof above is universal; `verify.py` supplies only named exact behavioral
oracles: direct chart transport and equilibrium determinant, the rational
coordinate identities, actual Keller/nonconstant-J/zero-J controls, and an
independent degree-nine linear-algebra spectrum check for weights (2,3) and
(3,2). A deliberately changed rational coordinate fails its eigen-equation.
The finite spectrum check is not the proof of the unbounded eigenspace claim.

The known corrected quartic J2 prefixes remain valid finite prefixes. This
argument excludes their completion to the required full pair. It never uses
the stale J2 display, endpoint independence, or a zero-J pair as nonzero-J
information. The completed constant-profile argument is not repeated.

First gap: none identified in this author-level theorem; fresh independent
review must audit sections 2, 4-5, and 6 before controller promotion.
The sextic profile and other surviving profiles require separate work.
Exact input and output SHA256 values and the scoped patch digest are in
`freeze.json`; supporting result and verifier digests are also recorded below.

## Exact freeze hashes

SHA256 values (the result itself and scoped patch are hashed in `freeze.json`):

- `verify.py`: `a51a8844c30c1ac3fa80821210733c0de0eebc8d653cadbf84b5c0bbc0ff302b`.
- `verification.json`: `2cd33c7de2a9903ec8c32670ab0058190950b57a39c50eccd84210121bfeee1e`.
- `proposed-refill.md`: `c04358a9ab37fc45708674cb218adadaa59a1ab8d88ed6592a7012ea9a62968c`.
- `input-provenance.json`: `7c3d0d0f753e75ec4410a840c40b255830a41014034a280b71e3cee94af40a1d`.
- Exact-system input: `7c80b8270331c9b4573b4feb77665400b50f4b26564fa9b39ce0f3c2c27ccc39`.
- Corrected J2 review input: `ff11d498f57a23f8f483c932d43e6a27368a26c5f6a608d8d9d2a444806eb9b0`.
