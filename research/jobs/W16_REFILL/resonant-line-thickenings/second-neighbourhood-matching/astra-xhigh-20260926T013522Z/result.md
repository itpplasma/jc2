# A simple root of the affine weighted Wronskian is impossible

**AUTHOR-LEVEL — exact proof candidate; independent Astra xhigh review required.**
Worker 1.7, consumer `W16_INTEGRALITY`, 26 September 2026.
Frozen starting HEAD: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The complete power identity compresses this capsule into an affine weighted
Wronskian. Combining that identity with the unchanged pair's constant Jacobian
gives a polynomial derivation. A Laurent coefficient absent from the image of
its leading part obstructs every polynomial eigenfunction. This excludes the
assigned simple-root profile uniformly, subject to independent review.

## Exact source theorem

Let `P,Q in C[s,t]`, `J(P,Q)=P_s Q_t-P_t Q_s=kappa in C*`, and let
`h,k>=2` be coprime integers. Suppose the polynomial identity

```
K(s,t):=k*P_t*Q-h*P*Q_t = A(s)*t+B(s)
```

holds. **Then `A` has no simple root.** Neither chart membership, degree
cutoffs, nor independently chosen transverse germs are hypotheses of this
theorem. The polynomial pair and its nonzero constant Jacobian are essential.

First suppose `a` is a simple root of `A`. We claim `B(a)!=0`. Otherwise
`p=P(a,t), q=Q(a,t)` satisfy `k*p'*q-h*p*q'=0`. If both are nonzero,
`p^k/q^h` is constant, so unique factorization gives `p=c*R^h,q=e*R^k`.
A root of nonconstant `R` makes both derivatives vanish; constant `R` does
so everywhere. Both contradict the specialized nonzero Jacobian. Both
outputs identically zero are also impossible. If only `p=0`, the exact
Jacobian makes `q'=c!=0` and `P_s(a,t)=kappa/c`; hence `P_st(a,t)=0` and
`K_s(a,t)=-h*kappa`, constant in `t`. Thus `A'(a)=0`, a contradiction.
The case `q=0` similarly gives `K_s(a,t)=-k*kappa`. This proves the claim.

Pull back the weighted Euler derivation on the target, using only the same
pair and the scalar inverse `kappa^(-1)`:

```
D = U*partial_s+V*partial_t,
U=(h*P*Q_t-k*Q*P_t)/kappa = -K/kappa,
V=(k*Q*P_s-h*P*Q_s)/kappa.
D(P)=h*P,                 D(Q)=k*Q,
partial_s(U)+partial_t(V)=h+k=:H != 0.
```

Put `x=s-a` only inside this proof. Write
`U=F(x)*t+G(x)`, where `F(0)=0`, `F'(0)=f!=0`, and `G(0)=g!=0`.
Integrating the exact divergence identity in `t` gives, for a polynomial `C`,

```
D=(F*t+G)*partial_x
  +(-F'/2*t^2+(H-G')*t+C)*partial_t.                 (1)
```

The lemma below says (1) has no nonconstant polynomial eigenfunction.
This contradicts `D(P)=hP`; `P` is nonconstant because its Jacobian mate
has `kappa!=0`. The source theorem follows.

## Polynomial eigenfunction obstruction

**Lemma.** For `F,G,C in C[x]`, `F(0)=0`, `F'(0)=f!=0`, `G(0)=g!=0`,
and `H!=0`, the derivation (1) has no nonconstant polynomial `R` satisfying
`D(R)=ell*R`, for any scalar `ell`.

If `R` has `t`-degree zero, its `t` coefficient in this equation is
`F R'=0`, so `R` is constant. Otherwise write its degree as `r>0` and
leading coefficient as `c_r(x)`. The coefficient at `t^(r+1)` is

```
F*c_r'-(r/2)*F'*c_r=0.
```

At the simple root of `F`, this forces `ord_0(c_r)=r/2`. In particular
`r` is even. Give monomials `x^i*t^j` weight `j-i`, and let `M` be the
largest weight in the finite polynomial `R`. Then `M>=r/2>0`.

Write `F=f*x+f2*x^2+...`, `G=g+g1*x+...`. The parts of `D` raising
weight by one and by zero, respectively, are exactly

```
delta=(f*x*t+g)*partial_x-(f/2)*t^2*partial_t,
D0=(f2*x^2*t+g1*x)*partial_x
   +(-f2*x*t^2+(H-g1)*t)*partial_t.
```

All remaining parts lower weight. Put

```
rho=2*g/f != 0,                 Z=x*t^2+rho*t.
```

We have `delta(Z)=0` and the exact polynomial localization identity

```
C[x,t,t^(-1)] = C[Z,t,t^(-1)],
x=(Z-rho*t)/t^2,       delta=-(f/2)*t^2*partial_t |_Z.       (2)
```

Consequently its kernel is `C[Z]`. Since `Z` has weight one, the highest
component `R_M`, annihilated by `delta`, must equal `c*Z^M`, `c!=0`.
The next complete weighted equation is

```
delta(R_(M-1))=(ell-D0)(c*Z^M).                            (3)
```

In the Laurent polynomial ring on the right of (2), direct differentiation
gives

```
D0(Z)=(2*H-g1+f2*rho)*Z-H*rho*t-f2*Z^2/t,
(ell-D0)(c*Z^M)
 =c*(ell-M*(2*H-g1+f2*rho))*Z^M
  +c*M*H*rho*Z^(M-1)*t+c*M*f2*Z^(M+1)/t.                (4)
```

For every Laurent polynomial `L=sum_j L_j(Z)*t^j`, the coefficient of
`t^1` in `delta(L)=-(f/2)*sum_j j*L_j(Z)*t^(j+1)` is zero: only `j=0`
could contribute, and its multiplier is zero. But (4) has nonzero
coefficient `c*M*H*rho*Z^(M-1)` at `t^1`. This contradicts (3).

This is a finite-termination obstruction, valid for every polynomial
degree. A formal series with no highest weight is outside the lemma.
Localization in (2) is an injective calculation on the same polynomial
identity; no source or chart is replaced, and no endpoint is discarded.

## Application to the assigned capsule

Retain exactly the reviewed source carrier `C[s,t]`,
`P,Q in I=C[t,st,s^2*t,s+s^3*t]`, and `J(P,Q)=kappa!=0`. For the
simple-root delta-one profile, write `d=2m>=6`,
`p=dh,q=dk,L=hk-h-k,w=dL+2`, and `Dpow=dhk-w=p+q-2`.
Keep the marked root `a` arbitrary. The reviewed complete power identity,
including its endpoints, gives

```
Omega=k*A_z*B-h*A*B_z=z^(Dpow-1)*(Xi0(s)+Xi1(s)*z),
Xi0(s)=C0*(s-a),                     C0 != 0.
```

Here `P=t^p A(s,1/t)`, `Q=t^q B(s,1/t)`, with the original finite
arrays, and `kp=hq`. Substitution gives the exact identity

```
k*P_t*Q-h*P*Q_t
 =-t^(p+q-2)*Omega(s,1/t)
 =-Xi0(s)*t-Xi1(s).                                     (5)
```

Its `t` coefficient has a simple root at `s=a`, contradicting the source
theorem. Thus **no unchanged polynomial pair satisfies this simple-root
profile and the exact nonzero Jacobian**, for all the stated `d,h,k,a`.
This includes the resonant restriction. The argument uses necessary
consequences of the entire same-pair system; it never weakens the given
membership, endpoint, or nonzero-J hypotheses.

## Controls, review, and next action

The reviewed line and off-line prefix controls have

```
3*p0'*q0-2*p0*q0'
 =-(2440*t^4+2920*t^3-2325*t^2+32*t+31)/512.
```

This is checked directly by `verify_obstruction.py`.
Their nonconstant line Wronskian already violates the necessary constant
value in (5) at `s=a`. Their passing local Jacobian rows therefore do not
test the complete obstruction. Their previously reviewed finite-prefix
claims and recorded global failures remain valid within their scopes.

A stronger positive line control is `p0=t^2+1`,
`q0=t^3+(3/2)t`: its weighted Wronskian is `-3`, and transverse derivatives
`r=(2/3)p0,v=q0` satisfy `r*q0'-p0'*v=1`. Thus a constant line Wronskian
alone is compatible; the proof requires the global affine identity and
polynomial termination. With `H=0`, `delta` itself has polynomial first
integral `Z`. With `g=0`, the derivation
`fxt*partial_x+(-ft^2/2+Ht)*partial_t` has eigenfunction `xt^2`.
These controls defeat omission of the nonzero obstruction factors. Zero-J
controls cannot define the normalized derivation; a nonconstant determinant
does not give its required divergence `h+k`.

The exact checker verifies the coordinate identities, derivation grading,
pullback eigenvalue/divergence algebra, Laurent coefficient for named
degrees, and these hostile/boundary controls. The universal proof is the
coefficient argument (2)--(4), not the finite checks. The lemma calculation
inverts only `f` and `t`; the source derivation also divides by the given
nonzero scalar `kappa`. No saturation, numerical search, or degree cutoff
is used.

**First gap:** no internal gap is claimed; fresh independent Astra xhigh
audit is still required, especially for the all-degree localization and
the source transport (5). This is not controller promotion. Actual chart
entrance, repeated-root profiles, other strict delays, integrality for
other admitted charts, and W16 remain unresolved.

**Surviving conditional suffix:** the reviewed nonresonant line exclusion,
all exact R/J/H identities, and their source-admission limits are preserved.
The existing valuation continuations remain necessary-row statements;
if this proof passes review, further simple-root prefixes are dominated.

**Strongest next discriminator:** independently audit the abstract source
theorem against an arbitrary affine Wronskian, then verify (5) from the
frozen source arrays. Upon a pass, stop second-neighbourhood searches in
this profile. Transfer through the controller to other `delta=1` profiles
having any simple root of `Xi0`; repeated roots require a new local
analysis. There is no automatic transfer to `q>1` source/cover fields or
to `delta>=2`, where the weighted Wronskian need not be affine.

Exact input/result/checker hashes and the additive patch digest are in
`freeze.json`; `verification.json` records the bounded oracle output.
