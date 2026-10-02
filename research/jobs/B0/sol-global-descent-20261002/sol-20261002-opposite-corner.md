# Opposite corner: unit-edge exclusion and whole-algebra derivative block

2 October 2026. B0 global descent support worker. New scoped delta.
No source exclusion, termination or JC2 conclusion. Fresh independent review
required before promotion. The reviewed SAGBI theorem is an INPUT here.

## Source and exact result

Take ONE actual polynomial Keller pair, S=C[x,y], R=C[P,Q], K=Frac R,
L=Frac S, J(P,Q)=kappa!=0, in the reviewed primitive-H N=1 source,
ALL g>=3, coprime 1<r<s, coprime p>q>=2, d=rg,e=sg,
M=x^p*y^q,D=p+q,n=g*(rs-r-s)+1. Retain the complete actual coefficients.
Let v0=-ordinary_degree, w=v0|K/e0, and let nu be ANY normalized extension
of w, with c=e(nu/w)/e0>0. The promoted all-valuations theorem says every
extension other than v0 has one coordinate pole and one nonpole.

NEW GAIN: both valuation-zero nonpole edges are excluded by actual P,V.
Together with the heavy-axis derivative exclusion, every remaining extension
has y a pole and x a ZERO. The derivative mechanism, even applied to EVERY
polynomial companion or pencil in R, cannot exclude this residual family.
Rational saturation that stays polynomial in S and in K gives no larger ring.
N>1 and q=1 receive NO claim; their arbitrary-source obligation remains open.

## 1. Actual double-gap support and zero-order edges

The staged identities imply actual polynomial strict double-gap supports

    P=M^d*(1+XY*A),
    V=eta*xy*M^(dn-1)*(1+XY*B), eta!=0,
    A,B in C[[X,Y]], X=1/x,Y=1/y.                        (1)

These are finite polynomial support statements BEFORE any valuation is
applied; no formal tail is evaluated on a mixed branch. Every lower P term
has y exponent<dq and x exponent<dp; every lower V term has y exponent
<q(dn-1)+1 and x exponent<p(dn-1)+1.

Suppose nu(y)=-alpha<0, nu(x)=0. The top-y coefficients x^(dp) and
eta*x^(p(dn-1)+1) are nu-units. Every lower term has strictly higher
value, regardless of whether the unit residue xbar is constant. Thus

    dq*alpha=dD*c,
    [q(dn-1)+1]*alpha=[(dn-1)D+2]*c.

Subtract (dn-1)/d times the first equation: alpha=2c. The first equation
then forces D=2q, i.e. p=q, impossible. For x-pole/y-unit the identical
finite-polynomial argument forces D=2p, also impossible.

For clarity, the elementary heavy-axis proof also extends to its zero-order
edge: x-pole alpha,y-unit gives cleared P order zero and
alpha=dD/(dp)*c<2c; the derivative inequality on y gives alpha>=2c.
On the opposite unit edge that derivative argument alone is compatible:
alpha=D/q*c>2c. The new P,V coupling is what excludes it.

## 2. Exact whole-algebra support invariant

Use the promoted canonical basis from primitive-h-audit.md:

    P^i*Q^j*U^k*Z^l, i,l>=0, 0<=j<r, 0<=k<g,
    U=Q^r-beta^r*P^s,
    Z=U^g-alpha0^g*beta^(-b0)*P^a0*Q^b0,
    n=r*a0+s*b0, 0<=b0<r.

Here alpha0=r*beta^(r-1)*c_phi is the nonzero U coefficient; c_phi is
not the valuation scale c. Their northeast exponents are

    (A,B)=(p*J+l,q*J+l),
    J=d*i+e*j+n*k+(gn-1)*l.                             (2)

All nonconstant basis elements have J>0 and therefore A>B>0. These
northeast monomials are pairwise distinct by the promoted theorem.

The individual basis elements also have STRICT double-gap support.
For P,Q,U this follows from the source identities. For Z, write
U=alpha0*rho^n*[1-lambda*z*(1+XY*h)+a*T], where
z=xy/rho, a=(c_phi/beta)*rho^(-(d+e-1)), lambda=C/c_phi.
The comparison monomial beta^(-b0)*P^a0*Q^b0 equals
rho^(gn)*(1+a*T2). Subtraction gives

    Z=zeta*xy*M^(gn-1)*(1+XY*T3), zeta!=0.               (3)

Indeed both z and a/z have positive X AND Y exponents because p,q>=2.
Products preserve strict double-gap support. This derives additional finite
polynomial support from the reviewed identities, without re-reviewing SAGBI.

For ANY nonconstant F in R, expand in the canonical basis. Let
N=deg_y F and T=deg F. Only northeast monomials of basis summands with
maximal B contribute to [y^N]F, because their other terms have smaller y
degree. Distinct northeast monomials cannot cancel. Consequently

    [y^N]F=sum_j a_j*x^(A_j), all A_j>N,
    ell=min_j A_j>N, T>=ell+N.                          (4)

This accommodates equal-total-degree sums, nonmonomial initials, all
polynomial target companions, and all pencils in R. No coordinate switch
or selected valuation index is used.

## 3. Why the derivative mechanism fails throughout R

Retain a residual extension nu(y)=-alpha<0, nu(x)=b>0. The Keller two-form
identity gives ord_nu(dx wedge dy)=-1-2c. In the smooth chart u=1/y,x,
its discrepancy is A_nu=2alpha-2c. The inverse-Jacobian derivative bound is

    nu(partial_x G)>=nu(G)-(alpha-2c).                   (5)

Applied to x itself, it yields alpha-b>=2c, hence alpha>2c.
For arbitrary F in R use f(u,x)=u^N*F(x,1/u). By (4), partial_x^ell f
has nonzero constant boundary coefficient plus positive powers of x and
u, so it is a nu-unit. Iterating (5) gives

    N*alpha-T*c <= ell*(alpha-2c),
    alpha >= [(2ell-T)/(ell-N)]*c.                      (6)

But T>=ell+N, so the bracket is <=1. The stronger source inequality
alpha-b>=2c ALREADY implies every inequality (6). Thus these derivative
applications, over the ENTIRE polynomial algebra R, supply no contradictory
constraint on the opposite corner. This is an exact mechanism block, not
an actual Keller counterexample or exclusion of other lower-row arguments.

## 4. Polynomial rational saturation remains in the same cone

For ANY polynomial Keller inclusion, K intersection S=R. Here is the
source adapter: if coprime a,b in C[P,Q] had pullbacks sharing a source
curve, its image would lie in the finite intersection of coprime plane
target curves. Therefore P,Q would both be constant on that irreducible
source curve. Writing P-P0 and Q-Q0 as multiples of its defining prime
then makes that prime divide J(P,Q), impossible. Coprime pullbacks remain
coprime. A rational a/b in K that belongs to S consequently has constant
b, since otherwise b(P,Q) has a source prime factor and cannot divide the
coprime numerator. This proves the intersection assertion.

Hence a denominator saturation or rational companion in K that is polynomial
on the complete original source lies in R and obeys (4)-(6). An algebraic
companion outside K changes the field/carrier and needs its own polynomial
source adapter and terminal decoder; the cone statement is not transferred
to that different ring. Coupled lower coefficients in the original P,Q might
still exclude the residual family by a different argument.

## Remaining producer and falsifier

The first missing producer is a uniform actual-source contradiction/bound for
ALL y-pole/x-zero extensions. Its necessary inequalities are compatible,
and it contributes the presently uncontrolled sum of e_i*f_i. No full-sum
bound, properness or decrease is proved. Any alleged use of symmetry must
identify where p>q reverses the derivative sign. Any claimed new polynomial
same-K companion escaping (4) must violate either the canonical basis or
K intersection S=R; any new algebraic carrier must expose its field change.

N=1 is only the scoped source investigated. The canonical arbitrary N>1
class remains mandatory for a global theorem; no unit-edge/SAGBI statement
here is transported to it without its missing producer.

## Freeze

```json
{
  "promoted_base": "1c31b4fefc97e258b4545d3ac71fca91ccdaab61",
  "observed_head": "1c31b4fefc97e258b4545d3ac71fca91ccdaab61",
  "captured_utc": "2026-10-02T16:09:57.997414+00:00",
  "patch_path": "/tmp/jc2-opposite-corner-fn4vc230/tracked-worktree.patch",
  "patch_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "input_sha256": {
    "docs/agent/mathematical-contract.md": "9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5",
    "docs/agent/rules.md": "d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-corner-obstruction-20261002/x-pole-exclusion.md": "0b0501ee58530e556b18dafdb040181f3d71dc181111e48cadb1e5cc0e9a44ec",
    "research/jobs/B0/sol-global-descent-20261002/primitive-h-audit.md": "56996341659d9166673ba0f27a790854b4fbb117dfd6e61738acf12786487c64",
    "research/jobs/B0/sol-global-descent-20261002/all-valuations.md": "3604ef49df23f068a1067ba85ea135d8a9420d7dcef16798e6705010a70343ad",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-constraints-20261002/general-hamiltonian.md": "3d7009f1f953e2bb23195a186ff38a2852fce0a4a8089556cb3987e224ee7d47",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-corner-obstruction-20261002/root-source-carrier.md": "595956da261161ea42474646a6a35ffadc63b3fc765e9b2abbd5e44f2f5fb950"
  },
  "untracked_read_inputs": []
}
```
