# R9-02: angular-infinity common-power dichotomy for every terminal radial contact

Status: **PROVED HERE** from the original source rectangle, the exact composite radial chart, and the constant source. This is a global same-pair theorem, not a contact-germ statement.

## Setup

Use the standard source pair and the exact final chart already proved in `002-adapter-transport.md`:

`x=A(t)+z*t^R,   y=t^(-H)`,

with `A in C[t]`, `R>H>=1`, and

`J_zt(F,G)=-H*kappa*t^(R-H-1)`.

The original source supports satisfy

`deg_x P=mU`, `deg_x Q=nU`,

and their highest-y coefficients are

`[y^(mV)]P=tau_m*x^(mU)`,
`[y^(nV)]Q=tau_n*x^(nU)`,

with `tau_m,tau_n !=0`. The actual common-power H6/R7 chain fixes

`Lambda=tau_n^m/tau_m^n`.

At the terminal radial contact write

`F=h(z)t^(mD)+lower_t`, `G=k(z)t^(nD)+lower_t`,

with `deg h=mE`, `deg k=nE` and nonzero contact source. Hence `E<=U` will follow below.

## Theorem 1: exact angular-infinity leading pair

Write F and G as polynomials in z:

`F=a(t) z^(mU)+lower_z`,
`G=b(t) z^(nU)+lower_z`.

Then `a,b` are nonzero Laurent polynomials and satisfy

`m*a*b' - n*a'*b = 0`.                                  (1)

Consequently there are a nonzero Laurent polynomial `r(t)` and constants `alpha,beta in C*` such that

`a=alpha*r^m`, `b=beta*r^n`,

with

`beta^m/alpha^n = Lambda`.                              (2)

In particular the complete global defect

`Delta=G^m-Lambda F^n`

has

`deg_z Delta <= mnU-1`.                                 (3)

### Proof

If

`P=sum p_ij x^i y^j`,

then the coefficient of `z^(mU)` after the exact substitution is

`a(t)=t^(mUR)*sum_j p_(mU,j)t^(-Hj)`.

The term with `j=mV` is present with coefficient `tau_m`, so a is nonzero and `deg_z F=mU`. Likewise `deg_z G=nU` and

`b(t)=t^(nUR)*sum_j q_(nU,j)t^(-Hj)`

is nonzero.

The source `J_zt(F,G)` is independent of z. The coefficient of the highest possible z-power `z^((m+n)U-1)` is therefore zero. Direct differentiation gives that coefficient as

`mU*a*b' - nU*a'*b`.

Since `U>0`, this is exactly (1).

Equation (1) says `(b^m/a^n)'=0` in `C(t)`, so

`b^m=lambda_inf*a^n`

for some `lambda_inf in C*`. The Laurent ring `C[t,t^-1]` is a UFD and `gcd(m,n)=1`; comparing irreducible valuations gives the common-power factorization (2), up to nonzero constants.

It remains to identify the scalar. The lowest t-exponent of a comes from the unique maximal y-exponent `j=mV`, hence its coefficient is `tau_m` and its exponent is

`mUR-HmV`.

Similarly the lowest t-term of b has coefficient `tau_n` and exponent

`nUR-HnV`.

Comparing the lowest terms in `b^m=lambda_inf*a^n` gives

`tau_n^m=lambda_inf*tau_m^n`.

Thus `lambda_inf=tau_n^m/tau_m^n=Lambda`, proving (2). The coefficient of `z^(mnU)` in `Delta` is `b^m-Lambda*a^n=0`, proving (3). QED.

## Theorem 2: exact degree-collapse dichotomy

At the terminal radial top row,

`deg_z h=mE`, `deg_z k=nE`,

while Theorem 1 gives

`deg_z F=mU`, `deg_z G=nU`.

Therefore

`E<=U`.                                                   (4)

There are exactly two cases.

### Case A: E=U

The terminal top row already reaches the complete angular degree of both components:

`deg_z h=deg_z F=mU`,
`deg_z k=deg_z G=nU`.

Thus the **degree-collapse clause** required by the H9 pole-lemma interface is achieved at this radial terminal contact. No lower radial row can contain a higher z-degree.

This statement is deliberately limited to the degree-collapse clause; any consumer that additionally asks for a separately normalized polynomial-root shape must still use its recorded dictionary.

### Case B: E<U

The terminal contact is genuinely noncollapsed. The missing angular degree is not an abstract support possibility: Theorem 1 proves that the SAME complete pair has a second common-power boundary at angular infinity, carried by its actual highest-z coefficients `a(t),b(t)` and the SAME global scalar Lambda.

Equivalently, noncollapse forces the exact chain

`terminal finite-z contact  <-->  angular-infinity common-power edge`

inside one globally marked pair. The angular-infinity edge includes the original highest-y terms through the lowest t-terms of a,b, so it cannot be replaced by an independently chosen germ.

## Corollary: whole angular-infinity defect face cancels

Case B does not merely kill one coefficient. Since `b^m=Lambda*a^n` as complete Laurent polynomials in t, the entire coefficient polynomial multiplying `z^(mnU)` in the global defect vanishes. Thus every remaining defect term has angular degree at most `mnU-1`.

This is the angular counterpart of the whole upper-y-face cancellation already proved in packet 002. Both use the same Lambda and the same global Delta.

## Route decision

**FOLLOW THROUGH on Case B only.** Case A supplies the terminal degree-collapse exit. The unresolved positive-contact sector is now exactly the noncollapsed case `E<U`, where the same pair has an angular-infinity common-power edge. The next step is to apply the complete source equation to the first lower radial correction away from that edge, retaining the opposite endpoint and source-image marks; a local common-power germ alone is known to be soluble and is not enough.
