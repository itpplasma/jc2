# Relative module: fiberwise zero versus a global Keller mate

Consumer B0_NEW_GLOBAL_INPUT. Author evidence; no promotion. This packet
computes one relative module exactly and retains the full original Keller
source in its final assertion. It produces a precise block, not an inverse
theorem or an additional localized-source control.

## Frozen inputs

Base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
SHA256 of `git diff HEAD --binary`, including staged shared changes:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
Input SHA256:

- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `sol-vanishing-cycles.md` in this directory:
  `1a32f91948d082cf4bc45326b885ca386beccffe9fdf36b6e6db616a7060b348`.

Contract previously read in full. Only this worker file is written.
Coefficient field C; S=C[x,y]; no source localization in the final claim.

## 1. Exact module of f=x+x^2 y

Let D=J(f,-)=(1+2xy) partial_y-x^2 partial_x and

    M_f=S/D(S), a C[f]-module.

The polynomial canonical relative form

    eta=4y^2 dx+(2xy-1)dy

satisfies df wedge eta=-dx wedge dy, so it trivializes relative one-forms.
Relative differentiation sends H to -D(H) eta. Thus M_f is relative
H^1_dR(S/C[f]), with [1] representing eta. It is also the Brieskorn
volume quotient Omega^2/(df wedge dS), with volume dx wedge dy.

The complete module is

    M_f = C[f] [x] direct_sum T,
    T isomorphic C[f,f^(-1)]/C[f].

Here T is nonzero divisible f-primary torsion. This statement concerns
an algebraic module, not a localization of the source for the final claim.

Proof. Direct monomial relations from D(S) are

    [(2j-i)x^(i+1)y^j+j x^i y^(j-1)]=0.

For k>=1, use i=k-1 to reduce [x^k y^j], unless k=2j+1. The surviving
resonant monomials are [x^(2j+1)y^j]=f^j[x]: expand f^j x and reduce
all lower y powers to [x^m] with m>=2, which vanish. All other monomials
reduce to these resonant classes, [y^n], or zero. In particular M_f is
spanned by f^j[x], j>=0, and [y^n], n>=0.

Also D(xy)=f, and for n>=1 the monomial relations give

    f[1]=0,
    f[y^n]=-n/(4n+2) [y^(n-1)].

Indeed [xy^n]=-[y^(n-1)]/2 and
[x^2 y^(n+1)]=(n+1)[y^(n-1)]/[2(2n+1)]. Define

    e_0=[1],
    e_n=(-1)^n product_(j=1)^n ((4j+2)/j) [y^n].

Then f e_0=0 and f e_n=e_(n-1). The class e_0 is nonzero: if D(H)=1
for a polynomial H, the chart x!=0 with c=f gives

    D=-x^2 partial_x, H=1/x+A(c), A in C[c],

which cannot extend polynomially through x=0. Hence all e_n are nonzero
and linearly independent (multiply a finite relation by the appropriate
highest power of f). They form precisely a copy of C[f,f^(-1)]/C[f],
with f^(-n-1) mapping to e_n.

Finally, inverting f makes x invertible and identifies the source ring
with C[f,f^(-1),x,x^(-1)]. Its D-cokernel is C[f,f^(-1)][x]: the
derivatives of Laurent monomials leave only the x coefficient. This
proves that the displayed free classes have no relation and intersect T
trivially, completing the decomposition.

## 2. All specializations miss the nonzero canonical class

For every c, base change of this cokernel is the de Rham cohomology of
the complete fiber:

    M_f/(f-c)M_f = H^1_dR(f=c).

This follows directly from the polynomial relative complex and right
exactness of cokernels, not from proper smooth base change. The module
T/(f-c)T is zero for every c: multiplication by f is surjective on T;
for c!=0 multiplication by f-c is invertible on each finite nilpotent
submodule. Consequently every specialization has dimension one, generated
by [x], while e_0=[1] specializes to zero everywhere.

This includes the disconnected fiber f=0: its A1 component contributes
no H^1, and its C* component contributes one dimension. A concrete first
divisibility identity is

    H0=-y-2xy^2,
    D(H0)=-1-6yf,
    [1]=-6f[y]=f e_1,

even though f[1]=0. Thus there is no contradiction between nonzero
global obstruction and exactness on EVERY fiber. The entire infinite
f-divisible tower is invisible to every specialization. In particular
M_f is not finitely generated over C[f].

## 3. What the actual polynomial mate adds on the entire A2

Now let P,Q in S satisfy J(P,Q)=kappa!=0, without replacing S or
discarding any fiber. The forms dP,dQ are a polynomial basis of Omega^1_S.
Their dual polynomial derivations are

    delta_P=(Q_y partial_x-Q_x partial_y)/kappa,
    delta_Q=(-P_y partial_x+P_x partial_y)/kappa.

They commute and satisfy delta_P(P)=delta_Q(Q)=1 and the other two
coordinate derivatives zero. Put

    M_P=S/delta_Q(S).

This is both relative H^1 for P (using dQ as basis) and the Brieskorn
volume quotient, up to the nonzero constant kappa. The actual source
mate gives [1]=[delta_Q(Q)]=0 globally, BEFORE fiber specialization.
Indeed every element of C[P,Q] has a polynomial antiderivative in Q,
so the entire target polynomial subalgebra maps to zero in M_P.
This is strictly stronger than the fiberwise-zero phenomenon above.

There is also an exact new consequence of the entire A2 ambient complex:

    delta_P:M_P -> M_P is bijective.

Injectivity: if delta_P(b)=delta_Q(a), then a dP+b dQ is closed.
Since H^1_dR(A2)=0, it is dH, so b=delta_Q(H) and [b]=0.
Surjectivity: given b, exactness of polynomial two-forms gives a,c with
b=delta_P(c)-delta_Q(a), so [b]=delta_P[c]. This uses
H^2_dR(A2)=0 as well as H^1=0. No kernel description of delta_Q is needed.
The induced connection obeys [delta_P,P]=1.

Every nonzero pencil L=aP+bQ has the SAME conclusion after choosing
M=uP+vQ with av-bu=1 and replacing P,Q by L,M. Thus global canonical
exactness and ambient acyclicity hold simultaneously in every direction.

## 4. First unsupported bridge and surviving suffix

The first unsupported bridge is

    the actual mate kills [1], all pencil versions do so,
    and each transverse connection is bijective
    => the remaining relative module vanishes, or has no finite
       parameter singularity / omitted-boundary contribution.

None of the displayed exact identities proves this implication. Ambient
acyclicity says that the base connection has zero kernel and cokernel;
it does not say its carrier is zero. As an algebra-only check, the Weyl
module C[t,t^(-1)]e with

    partial(t^n e)=(n+1/2)t^(n-1)e

has [partial,t]=1 and partial bijective, but is nonzero. It is a regular
singular module with nontrivial monodromy and is not finite over C[t].
This is NOT a purported polynomial Keller source or a simultaneous-pencil
falsifier; it checks only the inference from connection bijectivity to
carrier vanishing. The full actual-source and all-direction producer is
still required.

The absence of denominators in the source derivations does not imply
coherence over C[P] of their cokernel: the exact f example already has
polynomial source and vector field but an infinite divisible tower.
Its lack of a mate is now identified exactly, so it cannot be recycled
as a counterexample to the stronger Keller hypotheses. Likewise a
source with no pole divisor does not automatically remove poles or
singular support from a parameter Gauss-Manin module.

Surviving suffix: the source has a global exact canonical class in each
pencil, all target-polynomial classes vanish in each relative quotient,
and all transverse connections on these quotients are bijective. The
residual is a source-full theorem excluding the remaining relative
carrier / finite-parameter singular support using the SAME joint P,Q
extension. No such producer is supplied here; no boundary is removed,
and no rationality or properness assumption is substituted for it.
