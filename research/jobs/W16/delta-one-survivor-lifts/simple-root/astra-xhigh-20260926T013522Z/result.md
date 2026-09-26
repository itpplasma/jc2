# Simple-root exclusion by Newton support and a residue

26 September 2026. **AUTHOR-LEVEL: exact proof candidate; independent review
required.** Worker 1.4, consumer `W16_INTEGRALITY`. Base commit:
`8d79d4c75b1371c08145689836c485408e20c8ab`.

## Delta and exact scope

The entire assigned simple-root delta-one profile is excluded, conditional
on the reviewed source-to-array hypotheses. This includes every coprime
`h,k>=2`, every even `d=2m>=6`, every marked `a`, both fibre alternatives,
and all previously surviving `A1` valuations, including `A1=0`.
The proof uses the full polynomial identities and both polynomial endpoints;
it does not extend a finite row prefix. No chart admission or W16 closure is
claimed. The queued R3/E4 task is dominated by the reviewed continuations,
including the correction leaving `m=6, ord(A1)=8` open to those rows.

Here is the slightly stronger, local formulation actually proved. Let
`P,Q in C[s,t]`, `J(P,Q)=kappa!=0`, `x=s-a`, and set

```text
h,k>=2 coprime, m>=1, L=hk-h-k,
nu=mh, mu=mk, rho=mL+1,
p=2nu, q=2mu, w=2rho, D=2m(h+k)-2.
P=t^p A(x,z), Q=t^q B(x,z), W=Q^h-lambda P^k=t^w G(x,z), z=1/t.
```

Assume these are the actual finite polynomial arrays of the same `P,Q,W`,
with `deg_t P=p`, `deg_t Q=q`, `deg_t W=w`, and

```text
A(x,0)=alpha*x^nu + O(x^(nu+1)),
B(x,0)=beta*x^mu + O(x^(mu+1)),
G(x,0)=gamma*x^rho + O(x^(rho+1)),
alpha*beta*gamma!=0, lambda=beta^h/alpha^k.
```

Then no such pair exists. In the assigned capsule the O-terms vanish.
For the original selected carrier we retain `P,Q in I=C[t,st,s^2*t,c]`,
`c=s^3*t+s`, all literal H rows in the original `s`, and `m>=3`.
The stronger statement needs only their consequence `P,Q in C[s,t]`.

## 1. The full identities, with their endpoints

The reviewed same-array identities are

```text
B^h-lambda*A^k = z^D G,                                  (R)
A_x*(wG-zG_z) - (pA-zA_z)*G_x = h*kappa*z*B^(h-1).       (E)
```

They follow directly from `W=Q^h-lambda P^k` and
`J(P,W)=h*kappa*Q^(h-1)`. Initially `A,B,G` have z-degrees at most
`p,q,w`. All coefficients and all rows are retained. Below we make exact
substitutions in `C[x,z]` and `C[Y,z,z^(-1)]`; no substituted pair is
declared a new source, and no H row is translated or discarded.

## 2. A uniform Newton-support lemma

Consider every monomial `x^v z^i`, `i>0`, in each of `A,B,G`. Assign it
the number `(e-v)/i`, with `e=nu,mu,rho` respectively, and let `r` be
their maximum together with zero. Finiteness makes this a maximum.
Suppose `r>1/2`. For weights `wt(x)=1, wt(z)=r`, the three minimum-weight
forms `F,V,H` have weights `nu,mu,rho`; they contain respectively
`alpha*x^nu,beta*x^mu,gamma*x^rho`. At least one has another monomial.

Since

```text
D*r+rho - h*mu = D*(r-1/2)>0,
nu+rho-1 = (h-1)*mu,
```

the lowest-weight parts of the *full* R and E identities give

```text
V^h=lambda*F^k,
F_x*(wH-zH_z)-(pF-zF_z)*H_x=0.
```

The forcing in E has weight `(h-1)*mu+r`, strictly higher than its
possible left-hand weight `nu+rho-1`. Weighted Euler identities reduce
the second equation to

```text
(2-1/r)*(rho*F_x*H-nu*F*H_x)=0.
```

Thus `F^rho/H^nu` is independent of `x`. Its limit as `x` tends to
infinity over `C(z)` is `alpha^rho/gamma^nu`, because the displayed
x-monomials are its leading x-terms. Consequently

```text
(F/alpha)^rho = (H/gamma)^nu,
(V/beta)^h = (F/alpha)^k.
```

Unique factorization in `C[x,z]` and `gcd(h,k)=1` first give
`F/alpha=M^h`, `V/beta=M^k`, with M monic in x of x-degree m.
The other equality gives `M^rho=(H/gamma)^m`; here cancellation of
hth powers has no root-of-unity ambiguity because both sides are monic.
Since `gcd(m,rho)=gcd(m,mL+1)=1`, unique factorization now gives

```text
F=alpha*T^nu, V=beta*T^mu, H=gamma*T^rho,
T monic in x, deg_x T=1.
```

In particular `T=x+f(z)`. The weighted homogeneity of `F` forces
`f(z)=b*z^n`, `n*r=1`, unless f is zero: use the coefficient
`nu*f(z)` of `x^(nu-1)` in `T^nu`. Zero f would make all three forms
single monomials, contrary to the definition of r. Thus `b!=0` and
`n>=1`. Since `r>1/2`, necessarily `n=1` and `r=1`.

Make the single substitution `x=y-bz`. It preserves R and E exactly:
the extra `-b` terms in the z-derivatives of A and G cancel in E.
The least ordinary total-degree forms become `alpha*y^nu`,
`beta*y^mu`, `gamma*y^rho`. All other terms have strictly larger total
degree, including terms coming from the O-terms at z=0. Hence the new
maximum r is strictly less than 1. If it were still greater than 1/2,
the same argument would force it to equal 1, a contradiction.

If the original maximum was at most 1/2, take `b=0`. In either case,
every monomial `y^v z^i` in the translated arrays satisfies

```text
2v+i >= 2nu for A,  >= 2mu for B,  >= 2rho for G.          (S)
```

This is an all-support conclusion after at most one translation, with
no inductive row cutoff and no degree-dependent exceptional case.

## 3. Lawful transport and the obstruction

Substitute `y=Yz^2` into S and divide by the original powers of z.
It follows that the unchanged functions extend as polynomials

```text
Ptilde(Y,z)=P(a-bz+Yz^2,1/z) in C[Y,z],
Qtilde(Y,z)=Q(a-bz+Yz^2,1/z) in C[Y,z].                    (T)
```

This is a birational identity on `z!=0`, with inverse
`z=1/t`, `Y=(s-a)t^2+b*t`. Its Jacobian satisfies
`ds wedge dt=-dY wedge dz`. This is an explicit extension of the same
pair to a second chart, not an assumption of integrality or admission.

**Elementary extension obstruction.** No constant nonzero-J polynomial
pair admits T, for any `a,b in C`. Indeed the polynomial one-form

```text
theta=P*dQ-kappa*s*dt
```

is closed, because `dP wedge dQ=kappa*ds wedge dt`. A closed polynomial
one-form on `C^2` has a polynomial primitive K: integrate its ds
coefficient in s, then integrate the remaining t-only coefficient in t.
Thus `theta=dK`.

Pull this identity back by T and restrict to `Y=0`. The term
`Ptilde(0,z)*dQtilde(0,z)` is a polynomial differential, with zero
`z^(-1)dz` coefficient. Meanwhile

```text
s*dt = (a-bz)*d(1/z) = -a*z^(-2)dz+b*z^(-1)dz.
```

The derivative of `K(a-bz,1/z)`, a finite Laurent polynomial, also has
zero `z^(-1)dz` coefficient. Comparing residues gives `-kappa*b=0`,
hence `b=0`. Now T at `Y=0` says both `P(a,1/z)` and `Q(a,1/z)`
are polynomials in z. They already belong to `C[z^(-1)]`, since the
original P,Q are polynomials in t. Thus both are constants. Both
`P_t(a,t)` and `Q_t(a,t)` vanish, contradicting `J(P,Q)=kappa!=0`.
This proves the stated exclusion.

## Controls, first gap, and handoff

`verify.py` is a bounded exact SymPy oracle over rational function fields.
It reconstructs E from derivatives in the original source, checks the
translation identity and weighted Euler calculation (including the singular
weight 1/2), and checks the residue sign on an explicit Jacobian-one pair
`P=s+t^2, Q=t+P^2` with an explicit polynomial primitive. A sign mutation
fails closedness. These finite checks support the algebra; they are not the
universal proof above. Run `timeout 120 python3 <this-directory>/verify.py`.

The hostile controls are respected:

- The full-membership off-line prefix is reproduced exactly. It still has
  `deg_t(Q^2-P^3)=33>8`, nonconstant full J, and poles of orders 4 and 6
  in the unshifted proposed chart. Thus it fails the full identities needed
  by the Newton lemma, even though its initial rows pass.
- With `X=(s-a)t^2+b*t`, the exact zero-J pair `P=X^2+1`,
  `Q=X^3+(3/2)X` has `W=-(3/4)X^2-1` and extends under T for every b.
  This m=1 control belongs to I; it is allowed by the proof because the
  residue condition is `kappa*b=0` and the final contradiction uses
  `kappa!=0`. Adding s to Q gives an extending pair with nonconstant J.
- The known `[3,1]` zero-J control with `X=s^3(s-1)t^2` extends at its
  simple root `s=1`; the local units in the stronger theorem cause no
  exception. It still has zero J. The reviewed arbitrary-jet control has
  nonconstant full determinant and cannot supply the closed form theta.
- The reviewed `m=3, ord(A1)=4` Taylor compatibility is preserved. Its
  normalized candidate first face `F=(x^2+bz)^3`, `H=(x^2+bz)^2`,
  `b!=0`, would require `V^2=(x^2+bz)^9` from full R, impossible in
  `C[x,z]`. Finite row compatibility did not impose this full face.

**First gap:** no unproved mathematical implication is claimed inside the
stated polynomial theorem. The outstanding gate is fresh independent
Astra xhigh review, especially (i) selecting one maximum over all three
finite supports, (ii) the UFD exponent argument and one-step termination,
and (iii) the residue obstruction with the unchanged source endpoints.
Actual source/chart admission and the other W16 profiles remain external
gaps. No shared state is promoted by this packet.

**Surviving conditional suffix:** all reviewed local row formulas and their
compatible prefixes retain their stated scopes, including the corrected
m=6 boundary. If the Newton bridge is challenged, the elementary extension
obstruction remains a separate exact consumer: producing T for the same
pair suffices for contradiction. Membership is unchanged throughout.

**Strongest next discriminator / changed action:** independently attack the
uniform support lemma and residue proof instead of extending R/E prefixes.
If passed, retire the assigned simple-root full-array search.
For cross-profile transfer, check a *simple root of S_ode* in the same
delta-one arrays: `ord_a(r)=d/2=m` gives orders
`mh,mk,mL+1`, with arbitrary local units, exactly the theorem above.
This suggests the quartic/quintic profiles having a simple ODE root and
the `[3,1]` profile. It is not a transfer to square resonance, multiple-only
ODE roots, delta>=2, or q>1. The controller must verify each adapter.

`freeze.json` records the exact input/output hashes, frozen base, and the
digest of the additive `candidate.patch`; the short oracle output is in
`oracle.txt`. No commit, push, shared-file edit, or independent review was
performed by this worker.
