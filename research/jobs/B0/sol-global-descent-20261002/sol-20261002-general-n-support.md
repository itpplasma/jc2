# General-N strict key supports and complete infinity selector

2 October 2026. Consumer `B0_NEW_GLOBAL_INPUT`. Small source-support
extension, conditional on the EXACT frozen general-N algebra candidate
SHA256 `06b44ebab675140401412a93e9a05a0fcee61a58a942f6f0383685d76bea23a0`.
That file is unchanged. Fresh independent review and controller promotion
are required. No full inverse or mixed-branch exclusion is claimed.

## Quantified before and after

Use ONE actual polynomial Keller source and ALL the general-Phi hypotheses
and produced polynomials of `sol-20261002-general-n-algebra.md`. Thus
`p>q>=2`, `gcd(p,q)=1`, `d=rg,e=sg`, `g>=1`, `1<r<s` coprime,
and every canonical N and every finite Phi support in the reviewed cutoff
are retained. In particular the principal residual `g>=3,N>1` is covered.
The separate q=1 source-gap adapter remains absent.

Before: the general-N algebra construction supplied ordinary leading
forms for each scalar key G_i and terminal transverse key Z.
After: their ACTUAL polynomial supports have strict gaps in BOTH source
coordinates:

    G_i=alpha_i*M^nu_i*(1+XY*A_i),
    Z=alpha_Z*xy*M^B*(1+XY*A_Z),                (1)
    A_i,A_Z in C[[X,Y]], alpha_i*alpha_Z!=0,
    M=x^p*y^q, X=1/x, Y=1/y.

Thus every lower G_i monomial has x exponent<p*nu_i AND y
exponent<q*nu_i; every lower Z monomial has x exponent<p*B+1 AND
y exponent<q*B+1. With the existing actual P support, this extends
the complete both-polar selector and both unit-edge exclusions to all N.
Combining the already all-N heavy-axis theorem leaves only extensions
with y a pole and x a ZERO. Their full contribution remains open.

## Coordinatewise proof

Write U0=`1+XY*C[[X,Y]]`. Products and inverses of elements of U0
remain in U0. Since `rho=M*f^(1/d)` with `f in U0`, every integral
power of rho is M to the same power times an element of U0.
A scalar difference whose leading power is rho^j and whose other
powers have smaller integer exponents is a nonzero constant times
rho^j times an element of U0. Every lower exponent contributes at
least X^p Y^q relative to that leading power.

The source delta has the form

    delta=C*xy*rho^-d*(1+XY*H).

For EVERY retained exponent `j>=1-d`, its relative support satisfies

    delta/rho^j in C*X^(p*(d+j)-1)*Y^(q*(d+j)-1)*U0,
    p*(d+j)-1>=1, q*(d+j)-1>=1.                (2)

At an intermediate characteristic key, the matching conjugate factor
has leading scalar `c_(j_i)*rho^j_i`. All other conjugate factors have
earlier nonzero leading differences. Equation (2) places delta strictly
below each leading factor in BOTH coordinates. Their finite product is
therefore `const*rho^nu_i` times an element of U0.

Now use the polynomialization in the frozen algebra proof. A discarded
negative-P coefficient term in its previous digit basis is

    const*P^-a*prod_(l<i)G_l^b_l,
    a>=1, 0<=b_l<n_l,
    lambda=sum_(l<i)b_l*nu_l-a*d<=B_prev<=nu_i-1.

Inductively each prior key is its scalar rho-power times an element
of U0. Relative to rho^nu_i this discarded term is a constant times
rho^(lambda-nu_i) times an element of U0. The exponent is at most
-1, so its ratio lies in XY*C[[X,Y]]. Subtracting every such term
preserves the intermediate strict scalar support in (1). The base key
G_1=Q has the same support directly from the source Phi/delta identity.

For the final full-Phi minimal relation, the matching factor is EXACTLY
-delta. Every other factor is its leading scalar difference times U0
by (2). The product consequently equals

    const*xy*rho^B*(1+XY*T), T in C[[X,Y]].

Every discarded digit term now has scalar exponent lambda<=B. Dividing
it by the final leading `xy*rho^B` gives

    const*XY*rho^(lambda-B)*(1+XY*T'),

which lies in XY*C[[X,Y]], including the equality case lambda=B.
Thus the polynomialized terminal Z retains strict double support as
well. Replacing rho by its normalized binomial expansion proves (1).

These are formal SUPPORT identities used only to identify finite
polynomial coefficients. Only after polynomial support is established
are valuations applied. No formal series is evaluated on a mixed branch.

## Complete both-polar selector with residual h

Let `h=gcd(d,{j:c_j!=0})` be the explicit final gcd. From the algebra
theorem `gcd(d,nu_1,...,nu_m)=h` and h divides B. Choose Bezout
integer exponents producing an ACTUAL rational H0 in K with leading
form M^h from P and the scalar keys. Set

    B0=Z/(alpha_Z*H0^(B/h)).

At ANY both-polar valuation the finite strict supports give
`v(H0)=h*(p*v(x)+q*v(y))`, `v(B0)=v(x)+v(y)` and the corresponding
leading multiplicative residues. Let `v0=-deg`, `w=v0|K/e0`, and
`G=gcd(h*(p+q),2)=e0`. The ACTUAL degree-zero K-function

    H0^(2/G)/B0^(h*(p+q)/G)

has ordinary residue `(x/y)^(h*(p-q)/G)`, transcendental over C.
Every extension of w inherits that residue field injectively.

For another both-polar extension, write its coordinate orders as
`v(x)=-a,v(y)=-b`, and set `c=e(v/w)/e0>0`. Restricting the values
of H0 and B0 gives

    p*a+q*b=(p+q)*c, a+b=2c.

Thus a=b=c. The inherited transcendental residue forces x/y to have
transcendental residue. In `C(y/x)(1/x)` this is the ordinary infinity
valuation multiplied by a; normalization forces a=1. Hence the only
both-polar extension is v0, with its exact `e0*f0=h*(p-q)` contribution.
No other extension or contribution is discarded by this argument.

## Unit edges and the remaining complete family

If `v(y)=-a<0,v(x)=0`, the top-y coefficients of P and Z are units,
and their strict polynomial gaps give

    d*q*a=d*(p+q)*c,
    (B*q+1)*a=(B*(p+q)+2)*c.

Subtracting B/d times the first equation gives a=2c; substitution
then forces p=q, impossible. The x-pole/y-unit edge gives the same
contradiction with p in place of q. This argument does not require
constant or nonconstant residue of the coordinate unit.

Both coordinates nonnegative are impossible because w(P)<0. The
complete selector and edge exclusions therefore leave only pole/zero
extensions. The independently reviewed heavy-axis theorem applies to
P's strict corner `(dp,dq)` with `p>q`, without any N assumption, and
excludes x-pole/y-zero. All remaining extensions have y a pole and
x a zero. No bound or exclusion of their sum `sum e_i*f_i` follows.

This is a source-global N extension of the EXISTING selector, not a
terminal theorem. It keeps h>1, every analytic extension and residue
degree, and the same original source and target fields. A further
opposite-corner producer remains necessary for a complete degree bound
or lawful descent. No source covers or synthetic controls are used.

## Frozen inputs

Base `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`; full HEAD binary
diff SHA256 `936d8f69f991520cbf2cb7a76bfff8a6003d97be7dc82f8aba5f3cdfc8360d23`.
All input hashes and byte copies of the two untracked inputs are in
`/tmp/jc2-sol-general-n-support-20261002/freeze.json`, beside the exact
tracked patch. The dependent algebra input has the exact hash above.
No frozen candidate edit, child, shared-state edit, commit, push, host
or cluster work occurred. Independent support review is pending.
