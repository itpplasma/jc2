# Whole q=1 key support and exact unresolved infinity families

2 October 2026. B0_NEW_GLOBAL_INPUT. Author candidate, not promoted.
Public job B0/whole-source-completion-sol-20261002/q1-full-key-algebra.
Fresh independent review required. Every response/tool call <=300 lines/~8k tokens.

## Arbitrary actual source and gain

ONE actual polynomial Keller source, S=C[x,y], R=C[P,Q], K=Frac R,
L=Frac S, with closed corners (rgp,rg),(sgp,sg), p>=2,g>=3,
coprime 1<r<s, d=rg,e=sg. Keep the reviewed q=1 source adapter:

    M=x^p*y, D=p+1>2, P=rho^d=M^d*f, f in1+X*C[X,Y],
    Phi(T)=sum_(j=1-d)^e c_j*T^j, c_e=beta,
    Q=Phi(rho)-delta,
    delta=C*xy*rho^-d*(1+X*H), C=-kappa/[d*(p-1)]!=0.

The normalized unit form follows from the reviewed S0(X)+XYG gap;
replacing M^-d by rho^-d changes only a unit in1+X*C[[X,Y]].
No single A-root, N=1, h=1, missing component or generic root is assumed.
The ACTUAL top-y edges remain A(x)^r,beta*A(x)^s, with a^g=A,
a~x^p, b=B_edge/a, b_infinity=c_(1-d), b'=-kappa/(d*a).

NEW GAIN: all monic characteristic keys have x-STRICT/y-WEAK finite
supports. Ordinary infinity is the unique both-polar extension; every
x-pole extension is excluded. Every extra extension has y a pole and
x tending to a FINITE CONSTANT in the complete actual boundary root set
of A and terminal facet L_Z. Unit residues at those roots remain INCLUDED.
No bound on their total contribution, properness or inverse is proved.

## 1. Exact construction transfer and coordinatewise finite support

Use the finite characteristic/minimal-relation/negative-P polynomialization
recipe of the frozen general-Phi algebra theorem. Its conductor induction
and monic digit basis depend only on d,e, the finite cutoff1-d and the
strict gcd drops. Its ordinary comparison uses deg rho=D and

    deg(delta/rho^j)=2-(d+j)*D<=2-D<0.

These conditions hold on THIS q=1 carrier. The binomial rho/M unit has
strictly smaller ordinary-degree corrections because its factor is X.
Thus the same finite recipe produces ACTUAL monic scalar keys G_i with
initials alpha_i*M^nu_i and ACTUAL terminal Z with initial
alpha_Z*xy*M^B, B=sum_i(n_i-1)*nu_i-d>0. No q>=2 support conclusion
is imported. The known monic recipe's uniqueness gives h=gcd(d,nu_i),
h dividing B, and initial field C(M^h,xy); its ordinary summand is only
h*(p-1), not mu. The companion full-algebra worker owns that theorem's
separate review; the coordinatewise proof below reconstructs the new delta.

Let U_X=1+X*C[[X,Y]], closed under products and inverses. Every rho-power
is M to that power times U_X. Lower scalar powers normalized by a larger
rho-power have positive X exponent and NONNEGATIVE Y exponent. For EVERY
retained exponent j>=1-d,

    delta/rho^j=C*X^(p(d+j)-1)*Y^(d+j-1)*U_X,
    p(d+j)-1>=1, d+j-1>=0.                          (1)

At the resonant slot j1-d the Y gap is exactly ZERO, not positive.
Each intermediate conjugate product therefore has scalar normalized unit
U_X. A discarded negative-P prior digit term has scalar exponent
lambda<=S_prev-d<=nu_i-1. Dividing by rho^nu_i gives a negative rho-power
and hence lies in X*C[[X,Y]]. This preserves the inductive scalar support.
For the terminal relation the matching factor is exactly -delta, giving
const*xy*rho^B*U_X. A discarded term has lambda<=B; relative to that lead
its form is XY*rho^(lambda-B)*U_X, still divisible by X (in fact XY).
Thus the constructed ACTUAL finite polynomials satisfy

    G_i=alpha_i*M^nu_i*(1+X*A_i),
    Z=alpha_Z*xy*M^B*(1+X*A_Z), A_i,A_Z in C[[X,Y]]. (2)

Every lower G_i term has x degree<p*nu_i and y degree<=nu_i; every lower
Z term has x degree<p*B+1 and y degree<=B+1. These are coefficient
support identities transferred to finite polynomials BEFORE valuating;
no infinite unit is evaluated on a mixed branch.

## 2. The FULL terminal top-y facet, including all phase blocks

Write L_Z(x)=[y^(B+1)]Z, a nonzero actual polynomial. Negative-P digit
terms have y degree at most lambda<=B, by (2) and P_y degree d.
They therefore CANNOT change this complete terminal facet. This applies
to all finite negative-P coefficients, not just the first or a generic one.

Let c=b_infinity, and let k=gcd(d,{j>1-d:c_j!=0}). Let S_> be the sum
of leading difference exponents over nonidentity distinct conjugates of
Phi_>(T)=sum_(j>1-d)c_j*T^j. Minimal edge degree m_A divides k, but
k=m_A is NOT assumed. All Phi resonances remain in these conjugates.

If c!=0, final h=1. Put nu_*=S_>+1-d, so B+1=k*nu_*.
The k conjugates in mu_k ALL tie at the critical y-order1-d; their product
must be retained. Other conjugates contribute total scalar exponent k*S_>.
Consequently, for a nonzero constant gamma,

    L_Z=gamma*a^(k*(nu_*-1))*(B_edge^k-c^k*a^k).       (3)

Both powers of a are polynomial because m_A divides k. With A0=a^m_A,
the complete norm factor is

    B_edge^k-c^k*a^k
      =prod_(xi^(k/m_A)=1)(B_edge^m_A-xi*c^m_A*A0).   (4)

No phase block can be omitted without a theorem proving k=m_A.
A single critical-factor formula is invalid in this resonant source.
If c=0, the final stabilizer is k and the complete facet instead is

    L_Z=gamma*B_edge*a^B.                            (5)

These formulas concern exact finite polynomial coefficients and preserve
all roots of A. At roots away from A, a is a unit and b'!=0; (3)'s norm
roots are simple, since b^k-c^k has nonzero derivative whenever b^k=c^k.
This simplicity is NOT an existence/count theorem for extensions.

## 3. Complete infinity selector; retain every unit-edge root

Let v0=-ordinary_degree, w=v0|K/e0, and nu any normalized extension.
Set c_nu=e(nu/w)/e0>0. Bezout on d,nu_i supplies H0 in K with topM^h,
and B0=Z/(alpha_Z*H0^(B/h)) has topxy. At BOTH-polar valuations the
finite weak supports suffice: every correction has positive X valuation.
Their values force equal coordinate pole orders; the inherited transcendental
residue of H0^(2/G)/B0^(hD/G), G=gcd(hD,2), rules out constant-ratio
contact valuations. Normalization then forces nu=v0. This argument does
not claim dominance where x has nonnegative value.

Suppose x has pole alpha>0 and y is a UNIT. By (2), the actual top-x rows
of P,Z are monomials in a unit; their other terms have smaller x degree.
Thus p*alpha=D*c_nu and (p*B+1)*alpha=(BD+2)*c_nu. Subtraction gives
alpha=2c_nu and D=2p, impossible because D=p+1,p>=2.
If x has a pole and y a ZERO, the reviewed heavy-axis theorem applies to
P with m=dp>n=d>0 and [x^dp]P=y^d. Its proof permits every lower closed
rectangle coefficient and any valuation extension; no pure top-y edge,
strict-y gap, nonresonance, N or root-A hypothesis is needed. This excludes
the whole x-pole/y-zero family. Both coordinates nonnegative are impossible
because w(P)<0. Hence every extra extension has y a pole and x nonpolar.

Write alpha=-nu(y)>0. If res(x) is transcendental, BOTH nonzero boundary
polynomials A^r and L_Z evaluate to units. If res(x)=xi is a finite constant
away from every root of A*L_Z, the same is true. In either case,

    alpha=D*c_nu, (B+1)*alpha=(BD+2)*c_nu,

forcing alpha=2c_nu and p=1, impossible. Thus every extra extension lies
at a finite boundary center x=xi with A(xi)*L_Z(xi)=0. This includes
nu(x)=0,xi!=0 (the retained UNIT edge) and nu(x)>0,xi=0.

The exhaustive unresolved families are therefore:

1. y-pole extensions over EACH actual root of A, with all lower-coefficient
   cancellations, ramification and residue degrees retained.
2. y-pole extensions at the remaining complete terminal-facet norm roots
   away from A, retaining EVERY phase block in (4).

This is a necessary complete selector, not an assertion that every listed
root supplies an extension. The stronger existence/weighted-valuation/count
claim at simple outside-A roots requires a SEPARATE frozen theorem and
fresh review. No such stronger conclusion is hidden in this baseline file.

## Falsifiers and exact remaining producer

Replacing top-y A^r by x^(dp), replacing S0 by C, or deleting a norm phase
block can erase actual finite-unit source centers. The two-coordinate gap
has only x-strict/y-weak support; pretending the equality case in (1) is
strict-positive Y reproduces precisely the forbidden q>=2 transfer.
The next source producer must control the sum of e_i*f_i over BOTH complete
families above. This file supplies no upper bound on mu, opposite-corner
contradiction, lawful degree decrease or any original polynomial inverse.

## Freeze

```json
{
  "base": "71ee03fef92c6170a1cfb046ac8cf2dbf0798586",
  "captured_utc": "2026-10-02T17:19:51.706940+00:00",
  "patch_path": "/tmp/jc2-q1-key-support-hftoqsci/tracked-worktree.patch",
  "patch_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "job_sha256": "eb9c44125a89a328ff0e05a03e7d8da90704d657fc917de5d47f10a5a0f8fdfd",
  "job_path": "/tmp/jc2-q1-key-support-hftoqsci/public-job.yaml",
  "inputs": {
    "docs/agent/mathematical-contract.md": "9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5",
    "docs/agent/rules.md": "d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2",
    "research/coord-20260926/proof-paths/b0-path.md": "ada024153c083463da4f872b92d5260276696044be732a094e3334f4a3f097ae",
    "research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md": "6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4",
    "research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-audit.md": "d8014f429b44ec7b6b3e8d570d5c90f05b775355b357a570ad83dfa5557e3152",
    "research/jobs/B0/sol-global-descent-20261002/sol-20261002-general-n-algebra.md": "06b44ebab675140401412a93e9a05a0fcee61a58a942f6f0383685d76bea23a0",
    "research/jobs/B0/sol-global-descent-20261002/sol-20261002-general-n-algebra-review.md": "25aba9a08af81c5bfa9c3b5c7cf77b15637b7f8a12390fdb7c5646a54bde285f",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-corner-obstruction-20261002/x-pole-exclusion.md": "0b0501ee58530e556b18dafdb040181f3d71dc181111e48cadb1e5cc0e9a44ec",
    "/tmp/jc2-q1-source-adapter-sol-20261002/freeze.json": "457802043e090b238c3281ff89a2468af192647dded6282d6f7348cfd9c484e4"
  },
  "untracked_input_copies": {},
  "external_uncommitted_input_copies": {
    "/tmp/jc2-q1-source-adapter-sol-20261002/freeze.json": "/tmp/jc2-q1-key-support-hftoqsci/input-08-freeze.json"
  }
}
```
