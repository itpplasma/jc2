# Zero-endpoint regularity and actual escaping branches

13 September 2026. **PROVED HERE at the stated scopes; independently
audited.** The source-residue theorem now excludes an entire family of
actual signed-strip pairs and constructs actual boundary divisors for the
remaining source branches. Original unrestricted JC2 remains OPEN.

The input is `logarithmic-root-trace-primitive-elimination.md`, section 4:
for an actual polynomial Keller pair, the literal monic depressed chart has
kappa0=0, and an integral monic hatted first coordinate has zero endpoint
w^(beta*p). No full-polynomial power or packet-field descent is assumed.

## 1. The consecutive-slope coprime family

Let beta>=2, alpha=beta-1, q>p>=1 and gcd(p,q)=1. There is no polynomial
Keller pair P,Q with J(P,Q)=kappa!=0 satisfying

    x=z^beta,      t=z^alpha*y+kappa0*z^(-1),
    A(z,t)=P(x,y), B(z,t)=Q(x,y),
    deg_t A=n=beta*p,      deg_t B=m=beta*q,

where A is monic depressed, B is monic, the substitutions are literal,
and

    f(x,w)=x^p P(x,(w-kappa0)/x) in C[x,w],
    w=zt=xy+kappa0.

The result holds without a degree cutoff or a nonzero-coefficient stratum.
It concerns these explicit chart hypotheses; unrestricted front-end
coverage is not a premise supplied by this note. No integral hatted second
coordinate is needed for the argument.

### 1.1 Every free resonance coefficient is regular

The source-residue theorem gives kappa0=0 and f(0,w)=w^n. Put
g=gcd(n,m)=beta and take the monic approximate common root

    D(z,t)=(A(z,t)^(g/n))_+
          =t^beta+sum_(j=2)^beta d_j(z)*t^(beta-j).

Here + means the polynomial part in the monic Laurent expansion at t
infinity. Scaling preserves the sign of the t exponent, so

    Dhat(x,w)=x*D(z,w/z)=(f(x,w)^(1/p))_+.

The right side lies in C[x,w], since its coefficients are rational
polynomials in the coefficients of monic f. It reduces to w^beta at x=0.
Writing Dhat=w^beta+sum dhat_j(x)w^(beta-j) gives

    x divides dhat_j,
    dhat_j(z^beta)=z^j*d_j(z),
    ord_z d_j >= beta-j >= 0,       2<=j<=beta.           (1)

Thus every free resonance coefficient d_2,...,d_(g-1) belongs to the DVR
E=C[z]_(z). A zero coefficient satisfies this conclusion as well.

### 1.2 The full compatibility equations propagate regularity

The full chain rule gives J_zt(A,B)=kappa*beta. Monic root-coordinate
differentiation of the actual B gives complex constants nu_i, nu_0=1,
such that

    B=[sum_(i=0)^(m+n-2) nu_i A^((m-i)/n)]_+,
    [t^(-l)]sum_i nu_i A^((m-i)/n)=0,   1<=l<=n-2.      (2)

For completeness, in Z=A^(1/n)=t+O(t^(-1)) coordinates,
partial_z B|_Z=-(kappa*beta/n)Z^(1-n)*partial_Z t. Hence the root
coefficients at every exponent greater than 1-n are constant. These are
exactly the finite window in (2). Terms at 1-n and lower have no effect
on its polynomial part or its indicated negative coefficients. The full
scalar and later coefficients remain those of the original pair.

Every surviving Magnus constant is retained. Also kappa0=0 makes t=0
the original y=0, so

    A(z,0)=P(z^beta,0) in E,
    B(z,0)=Q(z^beta,0) in E.                             (3)

We prove directly that (1)-(3) make every coefficient of A regular.
Write A=t^n+sum_(j=2)^n u_j(z)t^(n-j). If some u_j has a pole, set

    lambda=max_j(-ord_z u_j)/j > 0.

After a finite ramification of z, all exponents in the following scaling
are integral. The reduction

    A_*(T)=[z^(lambda*n) A(z,z^(-lambda)T)]_(z=0)

is monic depressed and has a nonzero lower coefficient by the definition
of lambda. For each term of (2) the exact scaling is

    z^(lambda*m)nu_i A(z,z^(-lambda)T)^((m-i)/n)
      =z^(lambda*i)nu_i A_lambda(T)^((m-i)/n),
    A_lambda(T)=z^(lambda*n)A(z,z^(-lambda)T).

All coefficients of A_lambda are regular. Every i>0 term therefore
vanishes in the reduction, and the scaled B has reduction
B_*=(A_*^(m/n))_+. The same argument applies to the finite negative window
in (2), giving

    B_*-A_*^(m/n)=O(T^(1-n)).

The polynomial W=n*A_*B_*'-m*A_*'B_* has degree at most zero. Equations
(3), multiplied by positive scaling powers, give A_*(0)=B_*(0)=0.
Thus W=0. Monicity and unique factorization imply

    A_*=D_*^(n/g),    B_*=D_*^(m/g),    D_*(0)=0,

where D_* is monic depressed of degree g. Reduction commutes with the
finite approximate-root extraction. By (1), all coefficients d_j for
2<=j<g vanish after multiplication by z^(lambda*j). Hence
D_*=T^g+d_*, and D_*(0)=0 forces d_*=0. This makes A_*=T^n, contrary
to the chosen nonzero lower coefficient. All u_j are therefore regular.

Every coefficient of B is a polynomial expression in the u_j and fixed
nu_i, so it too is regular. This argument includes n=2, when the negative
window is empty and the required O(T^(-1)) remainder is automatic.
It is a direct rational-point proof of the previously audited
relative-finiteness consumer; no nilpotent or associated-graded assertion
is needed here.

### 1.3 Contradiction on the original source line

Since alpha>0 and kappa0=0,

    P(z^beta,y)=A(z,z^alpha*y),
    Q(z^beta,y)=B(z,z^alpha*y).

Regularity of all A and B coefficients makes every positive-y coefficient
vanish at z=0. The actual polynomials P(0,y) and Q(0,y) are consequently
constant. Both y derivatives vanish on x=0, contradicting the nonzero
constant J(P,Q). This proves the family exclusion.

For general Delta=beta-alpha and d=gcd(p,q), the source theorem gives only

    ord_z d_j >= beta-Delta*j,      2<=j<g=beta*d.        (4)

This proof uses the nonnegativity of every required bound, as supplied by
Delta=1,d=1. It does not remove the other indices by saturation or discard
their negative valuations.

## 2. The complete target coordinate on an escaping branch

Now allow arbitrary 0<alpha<beta and p>=1. Assume the literal source
conditions give

    [y^n]P=x^(alpha*p),       n=beta*p,
    f(x,w)=x^(p*(beta-alpha))P(x,w/x) in C[x,w],
    f(0,w)=w^n,

with P,Q an actual polynomial Keller pair. These are consequences of the
preceding source-residue theorem when its chart hypotheses hold; they are
not hypotheses on an auxiliary Kummer cover.

Let s be an indeterminate and k an algebraic closure of C(s). The formal
Newton-Puiseux theorem puts each root of P(x,y)=s in k((x^(1/e))) for some
finite e. This one-variable formal statement holds over every algebraically
closed characteristic-zero coefficient field; see the introduction,
pages 1-2, of [Rond](https://arxiv.org/pdf/1303.1921). No analytic
convergence or several-variable expansion theorem is used.

Every root w of f-s*x^(p*(beta-alpha)) has positive order, because that
polynomial is monic and reduces to w^n. Thus each original root is

    y(x,s)=sum_(r>-1) c_r(s)*x^r,
    r in (1/e)Z,       c_r(s) in k.                       (5)

The derivation partial_s extends uniquely to k and acts coefficientwise
on k((x^(1/e))), fixing x^(1/e). Only finitely many terms contribute to
each product coefficient, so this defines a derivation formally. It cannot
introduce a smaller exponent. Differentiating P(x,y)=s gives

    y_s=1/P_y,       ord_x y_s>-1.

The generic polynomial P-s is separable; therefore P_y is nonzero on
each branch. On the same complete branch the actual Q satisfies

    dQ/dx=Q_x-Q_y*P_x/P_y=-kappa/P_y=-kappa*y_s.          (6)

A negative leading exponent nu of Q would give the nonzero leading
exponent nu-1<-1 in its derivative. Equation (6) rules this out. Hence

    ord_x Q(x,y(x,s))>=0.                                (7)

More precisely, with q0(s) its constant coefficient,

    Q(x,y(x,s))=q0(s)
      -kappa*sum_(r>-1) c_r'(s)*x^(r+1)/(r+1).            (8)

Every denominator is nonzero. This is the complete actual Q, not a
projected Magnus expression. The algebraic coefficients make q0 algebraic
over C(s).

At least one branch escapes: the product of all n generic roots y is

    (-1)^n*(P(x,0)-s)/x^(alpha*p),

which has negative valuation -alpha*p. Every escaping branch satisfies
-1<ord_x y<0 and (7).

## 3. Attachment to the actual finite normalization

Use the original rings R=C[P,Q] subset S=C[x,y] and L=C(x,y). Let
mathcal A be the integral closure of R in L. The established normalization
construction in `../../docs/proof.md`, sections 1, 3 and 5, makes
X=Spec(mathcal A) finite over Spec R and embeds U=Spec S as an open
subscheme of X. Its boundary image is the actual nonproper-value locus.

The generic polynomial P(x,Y)-s is irreducible over C(s,x): it is
irreducible in C(x)[Y,s] by its unit linear coefficient in s, and Gauss's
lemma applies. Its quotient field identifies with L through s=P, Y=y.
Evaluation at the chosen root therefore embeds the original L into the
Puiseux field. This is not a valuation on a substitute packet field.

Restrict the branch valuation to L, and write O_v for its ring. It is
nontrivial and discrete, with values in (1/e)Z. Its target residues are

    res(P)=s,       res(Q)=q0(s).

Thus R is contained in O_v and the target center

    mathfrak p=ker(R -> k, P->s, Q->q0(s))

has height one: R/mathfrak p=C[s,q0(s)] has transcendence degree one.
The target curve V(mathfrak p) dominates the P line.

Integrality and the integrally closed valuation ring give
mathcal A subset O_v. Its center mathfrak q on X lies over mathfrak p.
Since mathcal A is finite over R, the affine dimension formula gives
ht(mathfrak q)=1. Normality makes mathcal A_(mathfrak q) a DVR with
fraction field L, dominated by O_v. These rings coincide: if pi is a
uniformizer, every nonzero element of L is pi^m times a unit of that DVR,
and domination makes its valuation sign the sign of m.

The actual prime divisor E=V(mathfrak q) is outside U when the branch
escapes, because v(y)<0 whereas y is regular on U. The closed boundary
contains E, and the finite map sends E onto V(mathfrak p). This constructs
an actual nonproper component of the original map dominating the P line.
It uses neither convergence nor identification of the packet-Kummer cover
with the original plane. The terms boundary and dicritical here refer to
this explicitly attached divisor and its nonconstant finite target image.

## 4. Evidence and remaining uses

Independent review passed the entire consecutive-slope family proof,
including p=1, n=2, all Magnus constants and every coefficient-zero
stratum. Its frozen packet at base
`3fd22f7a99cf7bec8a7830c3451c12b955fa82eb` had SHA256
`73deb8dc4a94b17d61778c0c1271d7f57ff466f536301b312fe30bf5f560eec3`.
The direct maximal-pole proof removes any need to import a finiteness
theorem into this result.

A separate review checked the branch argument from frozen packet SHA256
`b27af57f482ec02bac3d8f917cfb1f0a857da3941821d83a15e0571144d169f1`
at the same base. It supplied the explicit normalization-center argument
now included in section 3. The repair adds no hypothesis. The formal
one-variable expansion premise is QUOTED/CHECKED at the scope stated in
section 2; the subsequent branch and normalization arguments are proved
here.

Use the existing `check_finite_magnus_transverse_packet.py`,
`check_logarithmic_root_trace.py` and
`check_signed_strip_keller_chart_bridge.py` for the shared extraction,
source and rescaling identities. Their finite replays do not prove the
all-parameter theorems, and no new bounded case search is a premise.

The automorphism P=x+y^n has no leading-coefficient degree drop at x=0,
so the escaping-root argument does not apply there. Its transverse packet
pole remains a valid control. The source result constructs a target
component but does not identify its algebraic q0(s) with the finite Magnus
packet. `integral-characteristic-magnus-contact.md` now proves actual Q
integrality and controlled contact at s infinity, and strengthens the
rectangle case to an exact positive branch budget. Nonprimitive or Delta>1
exclusion, actual packet-field membership, and the unrestricted front-end
audit are not supplied by these results.
