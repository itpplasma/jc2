# Uniform closure of the quadratic-W source system

1 October 2026. Frozen controller addendum for independent Luna MAX audit.
This is a proposed source theorem, not a proof of unrestricted JC2.

## Claim, inputs and scope

For actual monic P,Q in C[x,y] with x-degrees n,m>=3 and
J=P_x Q_y-P_y Q_x=kappa!=0, the weighted Wronskian
W=n P Q_x-m P_x Q cannot have x-degree two. Together with the
previously reviewed autonomous and linear exclusions, deg_x W>=3.
No bound on output degrees, coefficient degrees or gcd is imposed.

Use the source normalization, all-root resultant bound, and degree<=2
c exclusion in quadratic-wronskian.md, with the exact affine-resonance
repair from its independent review. Those give, for a hypothetical pair,

    E=(alpha(y)x+d(y)) partial_x-(x^2+c(y)) partial_y,
    alpha=c'+lambda, lambda=(n+m)kappa,
    E(P)=n kappa P, E(Q)=m kappa Q,
    H=d^2+c alpha^2!=0, deg H<=deg c,
    deg c=2k, deg d=3k-1, k>=2.

Both outputs retain their x-degrees and nonzero constant leading
coefficients. Rescale them by nonzero constants to make them monic
again. No restriction on their remaining Laurent coefficients is used.
The remaining lemma uses just P, the cofactor n*kappa, and the shared
lambda; the second output supplied that lambda and the resultant bound.

The formal coordinate below is an injective expansion of this same
actual polynomial source. It is not a substituted algebraic cover source,
a claim of localized monicity, or a formal inverse of the Keller map.
Literal R=C[P,Q] and its fraction field remain those of the actual pair;
only polynomial identities are embedded in a formal Laurent ring.

## 1. A formal normal form with controlled error

The actual affine changes already described normalize
c=-y^(2k)+O(y^(2k-2)). In C((y^-1)), choose

    u=sqrt(-c)=y^k(1+O(y^-2)).

Since H=d^2-alpha^2 u^2 has degree at most 2k, the leading sign of d
can, after the actual source reflection x->-x if necessary, be chosen
so that d has leading coefficient +2k. Then

    d=-alpha u+epsilon,
    epsilon=H/(d-alpha u)=O(y^(1-k)).

The denominator has nonzero leading term of degree 3k-1, so this is
an exact Laurent-series identity, not an unproved cancellation.
Set v=u^(1/k)=y+O(y^-1). This formal series has an inverse
 y=v+O(v^-1). Substitution embeds C[x,y] injectively into
C((v^-1))[x]; coefficients are Laurent series bounded above.
It preserves x-degree and the constant leading x^n coefficient.
Let b=dv/dy=1+O(v^-2), expressed in this ring. It is a unit.

In (x,v), u=v^k and u_y=k v^(k-1)b. Therefore the conjugated E,
divided by the unit b, is

    D=D_0+(lambda/b) D_1+(epsilon/b) partial_x,
    D_0=-2k v^(2k-1)(x-v^k) partial_x
        -(x^2-v^(2k)) partial_v,
    D_1=(x-v^k) partial_x.

For the embedded F=P(x,y(v)), its exact eigenfunction equation is

    D F=(n kappa/b) F.

Give x weight k and v weight one. D_0 raises weight by 2k-1;
D_1 preserves weight; (1/b-1)D_1 lowers weight by at least two;
(epsilon/b)partial_x lowers weight by at least 2k-1.
The same order-two bound holds for multiplication by 1/b-1 on the
right. These statements hold for complete infinite Laurent tails.
Every fixed weight contains finitely many x monomials, so extraction
of a homogeneous weight is legitimate.

## 2. Kernel of the leading field and the first cofactor equation

For any homogeneous Laurent polynomial F_A=v^A R(t), t=x/v^k,
with R a polynomial, direct calculation gives

    D_0 F_A=v^(A+2k-1) [k(t-1)^2(t+2)R'+A(1-t^2)R].

If R!=0 lies in this kernel, its logarithmic derivative is

    R'/R=(A/k)(t+1)/((t-1)(t+2)).

Thus R is a constant times (t-1)^(2A/(3k))(t+2)^(A/(3k)).
A polynomial solution requires A=3k*j, j a nonnegative integer,
and then R has degree 3j. In the Laurent coefficient ring,
these kernel elements are exactly constant multiples of

    G^j,  G=(x-v^k)^2(x+2v^k).

Let A be the largest weight of F. It exists because the finitely
many coefficient series are bounded above. Monicity gives A>=kn,
while D_0 F_A=0 and deg_x F_A<=n give A=3kj<=kn. Consequently

    A=kn, n=3ell, ell>=1, F_kn=G^ell.

For each h=1,...,2k-2, the weight kn+2k-1-h equation is
D_0 F_(kn-h)=0: every other term has weight at most kn.
But 0<h<2k-1<3k, so kn-h is not a multiple of 3k.
Hence all these intervening homogeneous pieces vanish.

At weight kn the only remaining equation is

    D_0 F_B=n kappa G^ell-lambda D_1 G^ell,
    B=kn-(2k-1)=k(n-2)+1.

Write F_B=v^B R(t), initially with deg R<=n. Using
D_1 G^ell=n G^ell(t+1)/(t+2), the equation is

    k(t-1)^2(t+2)R'+B(1-t^2)R
      =n[(kappa-lambda)t+(2kappa-lambda)]
          (t-1)^(2ell)(t+2)^(ell-1).                 (*)

If r=deg R>=n-1, the left side has degree r+2 with nonzero leading
factor kr-B=k(r-n+2)-1, while the right side has degree at most n.
Therefore deg R<=n-2, independently of all lower coefficients of P.
This equation is extracted from the full actual eigenfunction identity;
no coefficient-degree cutoff or discarded negative parameter is used.

## 3. Two root orders force an impossible cofactor

The right side of (*) is nonzero since lambda and kappa cannot
both vanish. At t=1 it has order at least 2ell. If R has order j
there, the left side has leading order j+1 with coefficient
3k*j-2B. For j<=2ell-2 this coefficient is nonzero:
its largest possible value is -2k-2<0. Thus

    ord_(t=1) R>=2ell-1.

At t=-2 the right side has exactly order ell-1, since its remaining
linear factor is lambda!=0. If R has order h there, its leading
coefficient on the left is 9k*h-3B. For h<=ell-2 it is nonzero
(its largest possible value is -12k-3<0), so

    ord_(t=-2) R>=ell-1.

These two root orders sum to 3ell-2=n-2, the upper degree bound.
Therefore R=C(t-1)^(2ell-1)(t+2)^(ell-1), with C!=0.
Substitution into the left side of (*) gives exactly

    C(k-1-t)(t-1)^(2ell)(t+2)^(ell-1).

Comparison of its linear factor with the right side yields

    C=n(lambda-kappa),  C(k-1)=n(2kappa-lambda),
    k*lambda=(k+1)*kappa.

But lambda/kappa=n+m>=6, whereas (k+1)/k<=3/2 for k>=2.
This contradiction excludes every remaining even coefficient degree
at once. Along with the all-root argument's lower-degree exclusions,
quadratic W is impossible for n,m>=3. The theorem is complete
subject to fresh independent review of both frozen packets.

## Oracle, non-claims and next distinct action

verify_quadratic_uniform.py checks the exact normal-form substitution,
leading kernel and root-order operator for symbolic n=3ell and k,
and the forcing identity for the proposed R. These checks supplement
but do not replace the universal Laurent-series argument.
The actual automorphism P=x^2+y,Q=P^2+x attains quadratic W with
n=2, so the threshold cannot be removed. An actual cubic triangular
pair has W of degree three, so the new bound is also sharp.

Neither this theorem nor the previously reviewed linear exclusion
forces an arbitrary hypothetical noninverse to have low W degree.
All general higher-W systems, literal integrality, and JC2 remain OPEN.
Next: investigate whether the formal leading-kernel/cofactor mechanism
extends to arbitrary W-degree, or produces a source-faithful reduction.
Do not call the formal embedding a polynomial coordinate change.
