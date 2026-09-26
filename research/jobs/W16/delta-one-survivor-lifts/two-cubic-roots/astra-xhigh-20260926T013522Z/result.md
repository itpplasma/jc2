# Two cubic roots: finite termination and Euler equilibria exclude the profile

**AUTHOR-LEVEL; independent review pending.** 26 September 2026.
Consumer W16_INTEGRALITY; worker 1.1. Uniform exclusion candidate.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Scope and new delta

Keep the unchanged polynomial source and marked chart
`I=C[s,t] intersect C[u,c]`, `u=1/s`, `c=s^3*t+s`. Suppose one full pair
`P,Q in I` has `J_(s,t)(P,Q)=kappa!=0`, and the assigned two-cubic profile

```text
R=(s-a)^3(s-b)^3, a!=b, n>=2,
p=4n, q=10n, w=6n+2, D=14n-2,
P=sum_(i=0)^p A_i t^(p-i), Q=sum_(i=0)^q B_i t^(q-i),
W=Q^2-lambda*P^5=sum_(i=0)^w G_i t^(w-i),
A0=alpha R^(2n), B0=beta R^(5n), G0=gamma R^(3n+1),
alpha*beta*gamma!=0, beta^2=lambda*alpha^5.
```

**Claim: no such full pair exists, for any n>=2.** All arrays terminate at the
displayed endpoints. Every R/J/H row remains
required. No source translation, cover change, chart admission, or additional
assumption on the lower coefficients is made.

**Necessary condition:** there is a polynomial `T(s)` of degree exactly four,
with leading coefficient `p`, such that

```text
A1=alpha R^(2n-1) T(s).                              (1)
```

Thus `ord_a(A1),ord_b(A1)>=6n-3`. This strictly strengthens the reviewed
R5 bound `>=3n` for every `n>=2`; in particular its R6 equality stratum
`ord(A1)=3n` cannot extend to a full finite pair. The degree cap leaves
four free coefficients in T, independently of n.

There is also a uniform boundary reduction of the *same* pair. Set

```text
eta=-kappa*beta/(2n*alpha*gamma), m=(a+b)/2, Delta=b-a,
Y=R Z=-4eta/Delta^2 *(s-a)(s-b)(s-m), c*=alpha*gamma/beta,
U=-D c* R,
V=-c* ((D+1)Y+(D/p)T),
u_j=[s^j]U, v_j=[s^j]V,
C=-u_6*s+u_5/2-v_3.
```

The polynomial derivation pulled back from the weighted target Euler field
must be exactly

```text
L=(U t+V) partial_s
  +(-U'/2*t^2+(7kappa-V')t+C) partial_t,              (2)
L(P)=2kappa P,       L(Q)=5kappa Q.                   (3)
```

In particular the remaining constant-in-t coefficient C is not an arbitrary
polynomial: all membership rows force the displayed affine polynomial.
Equations (1)-(3) are necessary consequences. Their equilibrium conditions
below yield an exact contradiction, certified over the full parameter ring.

## Finite termination and the first jet

Use the polynomial Wronskian

```text
M=2P Q_t-5Q P_t.
Q M=P W_t-5P_t W.                                   (4)
```

Because `deg_t(Q)=q`, the right side has degree at most `p+w-1=q+1`.
Its leading coefficient is `(w-5p)A0 G0=-D A0 G0!=0`.
Consequently M is exactly linear in t: `M=U t+V`. This is the full
termination bound, also the delta-one case of the reviewed Xi factorization.
It cannot be imposed on an arbitrary truncated B-series.

Compare the two highest coefficients in (4), and use the same-array R1 row
`B1/B0=(5/2)A1/A0`. They give

```text
U=-D A0 G0/B0=-D c* R,
V=c* R (-(D+1)G1/G0+(3D/2+5)A1/A0).
```

The reviewed J1 solution is unique in this nonsquare profile and satisfies
`G1/G0=Z+(w/p)A1/A0`, with Y=RZ as above. The scalar identity

```text
3D/2+5-(D+1)w/p=-D/p
```

therefore gives the exact identity

```text
V=-c*(D+1)Y-(D*gamma/(p*beta))*A1/R^(2n-1).          (5)
```

V and Y are polynomials, and the coefficient of the last quotient is
nonzero. Hence `R^(2n-1) | A1`. This argument treats both cubic roots
simultaneously and does not divide at either root. The highest marked
membership row gives `deg(A1)=12n-2`, `lc(A1)=p*alpha`, while
`deg(R^(2n-1))=12n-6`; these prove (1).

The same V is the *bottom endpoint* expression
`2 A_p B_(q-1)-5 A_(p-1) B_q`. Thus (5) couples leading data to the
actual bottom coefficients. It is not another finite-prefix binomial bound.

## Full Jacobian and the other chart fix C

Define `N=5Q P_s-2P Q_s`. Direct differentiation gives

```text
M_s+N_t=7kappa,
(M partial_s+N partial_t)(P)=2kappa P,
(M partial_s+N partial_t)(Q)=5kappa Q.
```

Since M=Ut+V, polynomial integration in t proves
`N=-U'/2*t^2+(7kappa-V')t+C(s)`. No integration hypothesis is added:
`C=5 B_q A_p'-2 A_p B_q'` is the actual endpoint polynomial.

The fixed chart has `J_(u,c)(P,Q)=-kappa*u`. Solving (3) in that chart
shows both L(u) and L(c) belong to `u^(-1) C[u,c]`; their numerators are
`-(2P Q_c-5Q P_c)` and `-(5Q P_u-2P Q_u)`, respectively.
This uses the complete membership of P,Q and the nonzero exact Jacobian.

Direct transport without changing the source gives

```text
L(c)=(3s^2 U-s^3 U'/2)t^2
    +(U+3s^2 V+s^3(7kappa-V'))t+V+s^3 C.
```

Substitute `t=(c-s)/s^3`. Its constant coefficient in c becomes

```text
2U/s^2-U'/(2s)-2V+sV'-7kappa*s+s^3 C.               (6)
```

Every coefficient may have s-degree at most one, since it is Laurent in s
with pole order at most one at u=0. Here `deg U=6`, `deg V=4`, and
`v_4=u_6`. The terms of (6) outside `s^3 C` have degree at most four,
so first `deg C<=1`. Its s^4 and s^3 coefficients must vanish; they are
`u_6+[s]C` and `-u_5/2+v_3+[1]C`. These force exactly the C in (2).
The s^2 coefficient cancels identically. The c coefficient has no s^3
term because `u_6=v_4`, and its s^2 coefficient cancels identically; the
c^2 coefficient also has degree at most one. Thus no omitted higher pole
condition was used or silently discarded in this transport calculation.

## Common roots give an actual injective source line

First `V(a)V(b)!=0` is necessary. Otherwise, at a common root r of U,V,
the polynomial M vanishes identically on the original line `s=r`. If both
restricted outputs are nonzero, `2P Q_t-5Q P_t=0` makes them scalar multiples
of `H(t)^2,H(t)^5`. A nonconstant H has a root where both t derivatives
vanish; constant H gives the same contradiction everywhere. Both conflict
with the exact nonzero Jacobian. Both outputs identically zero also conflict
with J. Thus exactly one restricted output is zero. The specialized Jacobian
then forces the other output to be affine with nonzero slope. The restriction
of the actual source map to `s=r` is injective.

Gwozdziewicz, *Injectivity on one line*, arXiv:alg-geom/9305008v1,
Theorem 1.1, p. 1, now makes this same polynomial map an automorphism over C.
All hypotheses were checked on the original affine source line. This would
put `s` in `C[P,Q] subset C[u,c]`, contrary to `s=1/u`. This applies the
reviewed injective-line adapter to a newly produced vertical source line;
it does not import the [3,1] profile. The local PDF's theorem and proof on
pp. 1-2 were read; its exact file hash is frozen.

## Normalize the derivation, with its source map explicit

Put `ell=(b-a)/2`, so ell!=0. The polynomial affine isomorphism

```text
s=m+ell*x,       t=y/ell^2
```

is used solely to conjugate L/kappa and its polynomial eigenfunctions.
Its determinant is `1/ell`, so the same pair after substitution still has
nonzero constant Jacobian. No membership in an unchanged chart is asserted:
all chart conclusions have already been transported in (6). The conjugated
derivation is exactly

```text
v=x^2-1, rho=u_6*ell^3/kappa != 0,
Vhat=rho*x^4+b*x^3+c2*x^2+d*x+e,
Lhat=(rho*v^3*y+Vhat) partial_x
     +(-3rho*x*v^2*y^2+(7-Vhat')y-rho*x-b) partial_y. (7)
```

Indeed `Vhat=V(m+ell*x)/(kappa*ell)` and `u_5=-6m*u_6` transform
the endpoint C precisely to `-rho*x-b`. The transformed P,Q are
eigenfunctions with eigenvalues 2,5, and `Vhat(1)Vhat(-1)!=0`.

## Equilibria force four inconsistent polynomial ideals

Define the following polynomial, of degree at most six, with `f_j=[x^j]f`:

```text
f=rho*(-rho*x-b)*v^4 + v*Vhat*Vhat' - 7v*Vhat - 3x*Vhat^2. (8)
```

The cancellations above degree six are identities using the endpoint in (7).
Also `f(1)=-3Vhat(1)^2`, `f(-1)=3Vhat(-1)^2`, so f is not zero and neither
marked point is a root. On the zero locus of the first component of (7),
`y=-Vhat/(rho*v^3)`, the second component equals `f/(rho*v^4)`.
Thus every root r of f gives a finite equilibrium with v(r)!=0.

At any equilibrium, differentiating the two eigenfunction identities and
using the invertible source Jacobian conjugates the linearization to
`diag(2,5)`. Its determinant is 10. Differentiating the preceding restriction
of the second component gives that determinant as `-f'(r)/v(r)`. Hence

```text
f'(r)=-10v(r) != 0 for every root r of f.             (9)
```

In particular f is squarefree and `f | f'+10v`. Degree comparison excludes
degree >=4. For degree j=3,2,1,0 the complete necessary polynomial ideals are
respectively the following (zero coefficients mean ordinary equalities):

```text
I3=(f6,f5,f4, 3f3+10,f2,f1-10),
I2=(f6,f5,f4,f3, 10f1-2f2^2,10f0-f2*(f1-10), loc),
I1=(f6,f5,f4,f3,f2, f1^3-10f1^2+10f0^2, loc),
I0=(f6,f5,f4,f3,f2,f1, loc),
loc=zeta*rho*Vhat(1)*Vhat(-1)-1.
```

The quadratic formulas follow by division by f2; the linear formula is (9)
at `-f0/f1`. These denominators are nonzero in their respective degree cases.
The ideals need not impose that extra nonvanishing: the larger algebraic
loci already are empty. Computation is in `QQ[e,d,c2,b,rho,zeta]`, with
degree reverse lexicographic order in precisely that variable order.

**All four ideals contain 1.** `equilibrium-certificate.sing` computes a
multiplier vector for 1 in each original ideal and then verifies its product
with that original generator vector is exactly 1. This is a characteristic-
zero polynomial-identity certificate, not a parameter sample or finite row
cutoff. It passes for all four ideals. `verify.py` independently reconstructs
(8), every f_j, the equilibrium determinant, and the degree-case equations.
Thus all possible degrees of f are excluded. This contradicts the existence
of (7) coming from the assumed same pair, completing the exclusion candidate.

## Controls, first gap, and next action

The reviewed minimum-order, residual R5, and R6-equality first jets all fail
(1). Their valid prefix work survives: none supplied full termination. The
quartic first-jet locus itself is nonempty and meets the reviewed J2 order
bound; it is excluded here by full termination, boundary transport, and
nonzero-J equilibria, rather than by another binomial row.

`verify.py` also tests a complete power/membership zero-J control at n=1;
it satisfies the linear Wronskian and boundary formula. It is outside the
claimed n>=2, nonzero-J scope. The equilibrium step necessarily fails there:
division by kappa and conjugacy to diag(2,5) are unavailable. Mutating either
coefficient of the forced endpoint C creates a forbidden chart pole.

**First gap:** none identified in the stated conditional profile; fresh
independent review is required before promotion. Highest-risk review targets
are full membership -> the pole bound (6), the lawful conjugacy (7), and the
root/linearization -> ideal translation (9). Actual chart admission, other
profiles, q>1, literal integrality, W16 globally, and JC2 remain open.

**Surviving conditional suffix:** the reviewed R/J/H system and source
integrality consumer remain unchanged. If this candidate passes review, this
two-cubic h=2,k=5 branch has no complete same-array lift, for all n>=2.

**Strongest next discriminator / changed action:** independently audit this
uniform exclusion and its exact certificates; retire further R5/R6-prefix
work on this profile only after controller promotion.

**Cross-profile transfer:** use the delta-one degree-one Wronskian
`hP Q_t-kQ P_t`, its Euler divergence `(h+k)kappa`, and equilibrium determinant
`hk*kappa^2`. Re-derive each root profile's endpoint and ideal system; the
present constants 7 and 10 encode h=2,k=5. This is not a q>1 transfer.

Hashes and the exact additive patch digest are in `freeze.json`. From this
directory run `timeout 120 python3 verify.py` and
`timeout 120 Singular -q equilibrium-certificate.sing`.
