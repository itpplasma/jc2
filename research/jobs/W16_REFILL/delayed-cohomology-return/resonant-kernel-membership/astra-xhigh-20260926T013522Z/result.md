# Full polynomial extensions of the delayed resonant kernel

**AUTHOR-LEVEL / GENUINE NARROWING; independent Astra xhigh review pending.**
Worker 4.3, consumer W16_INTEGRALITY, 26 September 2026.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The reviewed recurrence permits formal integration constants without deciding
which extend to one finite polynomial pair. At a fixed complete P-array, the
full extensions admit an exact description: if one exists, every other is
`Q+f(P)` with `deg(f)<floor(delta/p)`, when the leading residual is fixed.
Thus `delta<p` gives uniqueness, including all later forced and resonant rows.
This is a bound on a fibre over the complete P-array, not an existence test or
a dimension bound when P varies. The imported centralizer theorem is known;
the new capsule delta is its exact delay cutoff and endpoint implementation.

## Scope and inputs

Work over C in the same source `S=C[s,t]` and selected chart
`T=C[u,c]`, with `u=1/s`, `c=s^3*t+s` and `I=S intersect T`.
Keep the full polynomial P fixed, not just A0 or an initial coefficient prefix.
Fix `p=dh`, `q=dk`, coprime `h,k>=2`, leading coefficients
`A0=alpha*R^h`, `B0=beta*R^k`, and `lambda=beta^h/alpha^k`.
For `W=Q^h-lambda*P^k`, fix its degree w and its nonzero leading coefficient
G0, with the strict delayed hypotheses

```
D=h*q-w>=1,  delta=p+q-1-D>=2,  delta<=p+q-2.
```

Let M(P) consist of ALL finite `Q in I` with these data and
`J(P,Q)=kappa_Q in C*`. Every coefficient of the power identity, every
Jacobian row, all source/chart membership rows, and polynomial termination
are imposed. No unlisted endpoint values are prescribed in M(P); exact
endpoint-value constraints are handled separately below. Assume neither
nonemptiness nor a pth-power leading coefficient. The result applies in
particular to residual source profiles `gcd(d,deg R)>=3`.

The starting capsule is dominated at the formal level by the reviewed
homogeneous-chain, resonant-constants, and common-root-network packets.
Their classification is retained. The different implication pursued here is
**formal homogeneous freedom -> full polynomial freedom at fixed P**.

## Exact fibre theorem

Put `N=floor(delta/p)`, and interpret `C[X]_<0={0}` when N=0.
If `Q0 in M(P)`, then

```
M(P) = { Q0 + f(P) : f in C[X], deg(f)<N }.
```

The zero polynomial is always permitted. In particular, M(P) is either empty
or an affine space of dimension N, and all its members have the same nonzero
Jacobian constant. If `2<=delta<p`, it is empty or a singleton.

**Proof.** The centralizer theorem says that for a polynomial Keller pair
`(P,Q0)`, the kernel of `J(P,-)` on S is `C[P]`. Its source adapter is exact:
these are the original source polynomials, the field is C, and the Jacobian
is a nonzero constant. One proof uses the polynomial dependence theorem to
write `P=a(H), F=b(H)` when `J(P,F)=0`; the identity
`a'(H) J(H,Q0)=kappa_0` forces a to be linear. The precise primary reference
is [Moskowicz, arXiv:1802.04685v2](https://arxiv.org/pdf/1802.04685v2),
Proposition 2.1 and Theorem 2.3, page 2;
its theorem and proof were read, not merely its abstract.

For any other Q, apply this theorem to
`Q-(kappa_Q/kappa_0)*Q0`. If the ratio differs from 1, its t-degree is q,
because the two leading coefficients are the same B0. A nonconstant
polynomial in P has t-degree a multiple of p, while `p` does not divide `q`
by coprimality of h,k and h>=2. This is impossible. Thus the constants agree
and `Q-Q0=f(P)`. For nonzero f of degree j, `jp<q`.

The first binomial term strictly dominates every later one, so

```
deg_t((Q0+f(P))^h-Q0^h) = (h-1)*q+j*p.
```

Its leading coefficient is `h*B0^(h-1)*lc(f)*A0^j`, which is nonzero.
Preserving both w AND G0 is therefore equivalent to

```
j*p < w-(h-1)*q = q-D = delta-p+1,
```

or, using integral degrees, `j<=floor(delta/p)-1`. This proves necessity.
For sufficiency, any f with this degree bound has `jp<q`, preserves w and
G0 by the same computation, and has `J(P,Q0+f(P))=kappa_0`.
Since I is a subring containing P, every such Q is in I. Its full power
identity defines W, so all its rows and all finite endpoints hold. This
also proves exact dimension N, since powers of nonconstant P are independent.
Moreover `C[P,Q0+f(P)]=C[P,Q0]`: the literal target subring is unchanged.

If G0 is allowed to vary while w stays fixed, the strict inequality becomes
`jp<=delta-p+1`. The corresponding parameter count is
`floor((delta+1)/p)`. When this exceeds N (exactly when p divides delta+1),
exclude the one affine hyperplane cancelling the leading coefficient of W;
the equality-degree leading factors are proportional by the strict top
relation. Otherwise every parameter preserves w. This separates a fixed leading layer
from a layer that is allowed to move.

The proof uses the full nonzero-J identity. It is invalid if only the delayed
homogeneous PDE or a finite nonzero-J prefix is supplied.

## Exact resonance action

Choose the same formal branch `xi=z*A^(-1/p)=P^(-1/p)`, with `z=1/t`.
Write

```
Bhat=xi^q*Q0,       b=Bhat(0),       b^h=lambda,
E=xi^w*W,          e=E(0)!=0,       ell=log(E/e).
```

The strict leading relation makes e a constant. This ell is precisely
`log(G/G0)-(w/p)*log(A/A0)` in the reviewed recurrence. No coefficient is
assumed to keep its initial-layer value. For
`f(X)=sum_(j=0)^(N-1) a_j X^j`, its entire transformed series is

```
E_f = xi^(-D) * ((Bhat + sum_j a_j*xi^(q-p*j))^h-lambda),
Bhat^h=lambda+xi^D*E,       ell_f=log(E_f/e).
```

This is an exact all-order identity in the existing formal extension of the
same source field. If only a_j is varied, the first changed coefficient of
ell is at

```
r_j=delta-p*(j+1)+1,     1<=r_j<delta,
[ xi^r_j ](ell_f-ell) = (h*b^(h-1)/e)*a_j.
```

All lower coefficients stay fixed; higher ones change according to the full
formula. Ordering these r_j increasingly gives a triangular action with
nonzero constant diagonal. Consequently there is exactly one representative
in each nonempty fibre with all `C_(r_j)=0`, obtained by a legal triangular
target shear. Every other homogeneous constant is then fixed by the complete
P-array, if a full mate exists. These fixed values need not be zero.
This normalization is optional and must obey any additionally fixed endpoint
values; the endpoint refinement below gives their exact restriction.

## Both endpoint restrictions

Membership already retains the whole source and chart, including the distinct
marked lines `s=0` and `u=0`; it does not identify them. Let

```
P_src(t)=P(0,t),     P_miss(c)=Pbar(0,c),
Pbar(u,c)=P(1/u,u^3*c-u^2).
```

If the Q-restrictions on both marked lines are required to equal those of Q0,
then the exact remaining parameter space is

```
{ f in C[X]_<N : f(P_src)=0 and f(P_miss)=0 }.
```

If either P-restriction is nonconstant, this space is zero. If both are
constant, with r distinct values among them, it consists of polynomials
of degree <N divisible by the product of their r distinct linear factors.
Its dimension is `max(0,N-r)`. This follows from injectivity of substitution
by a nonconstant polynomial, or from the ordinary factor theorem for constants.
The same argument handles a prescribed polynomial bottom row `Q(s,0)` by
adding `f(P(s,0))=0`. Thus fixed endpoint data are not silently discarded
when taking the shear quotient.

## Controls and first remaining gap

`python3 verify_kernel.py` completes with exact rational arithmetic (under a
120-second bound). It checks an independent bounded polynomial-kernel matrix
for the genuine source Keller pair `P=s+t^2,Q=t`, direct power expansions on
five degree profiles, the complete generating identity, its triangular
parameter action, and two-endpoint evaluation ranks. The source Keller control
is not in the strict chart class; it validates only the centralizer mechanism.
The all-degree result follows from the proof, not the finite samples.

The hostile full-membership control is

```
P=t^8,  Q=t^12+t^6,  Qtilde=Q+t,
d=4,h=2,k=3,R=1,p=8,q=12,w=18,G0=2,delta=13,N=1.
```

Both pairs have every membership row and the exact power identity with the
same w,G0; both have zero Jacobian. Their difference t is outside C[P], so
the claimed classification deliberately fails without nonzero forcing. This
also tests a surviving `gcd(d,deg R)=4` numerical profile, without claiming a
Keller realization. The reviewed arbitrary-eta resonance control likewise has
zero Jacobian and varies the P-array. Neither can falsify the present fixed-P,
nonzero-J theorem or be used as evidence for a forced extension.

**First gap.** Nothing here decides whether any complete P-array has a mate
in M(P), or bounds the constants as P itself varies. In particular, the
reviewed unbounded family `p=2d,delta=d-1,d>=4` has at most one full mate for
each complete P; its later formal resonance at order d cannot be tuned
independently while that P stays fixed. Its value is not proved to vanish.
The earlier exactness and next-forcing constraints still leave existence open.

**Surviving conditional suffix.** Once a full pair exists, all reviewed
Kummer exactness, next-forcing, endpoint, source-degree, and integrality
consumers remain valid on the same literal target subring. This result proves
no actual chart admission, literal-ring integrality, W16, or JC2 conclusion.

**Strongest next discriminator.** In a surviving G>=3 profile, study the
image of the full finite map `Q -> J(P,Q)` on `I` with the required degree,
leading data, and endpoint conditions, with P still represented by its entire
array. Test whether the class of a nonzero constant lies in that image,
then impose the full residual power-degree condition. The kernel is now
controlled exactly; another search varying independent ODE constants at a
fixed complete P cannot reveal additional full solutions. What remains is
uniform image compatibility as P varies, not a deeper formal prefix.

**Cross-profile transfer.** The same proof works in any same-source q=1
intersection subring containing P: the polynomial centralizer and the cutoff
use source t-degrees and the exact relation `D+delta=p+q-1`. Root multiplicity,
Kummer genus, and the pth-power status of A0 do not enter. A q>1 transfer
requires actual source degrees and a lawful field adapter; cover degrees
cannot be substituted.

The primary-source PDF is retained only in this exclusive directory's
`inputs/`, as required by the worker's write scope, rather than writing the
shared literature directory. See `freeze.json` for exact file hashes and the
review patch digest; the capsule snapshot and routine logs remain in scratch.
