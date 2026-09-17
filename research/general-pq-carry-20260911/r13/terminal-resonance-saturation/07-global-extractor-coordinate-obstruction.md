# The new global H6 extractor does not supply a legal Darboux coordinate change

Status: AUTHOR-PROOF / NEGATIVE CONTROL; independent review pending.
This continuation consumes R12-10/012 at
`f12aeece52852356f0fb6bb0ca9cc1aea8f3981b`. It does not promote H9, H10,
A-DESC, or JC2, and it is not a claimed success-C reduction.

## 1. A polynomial Darboux mate has no rational Jacobian mate

**Theorem NC4.** Let A,B be polynomials over C and suppose

    J(A,B)=c A,        c in C*, A!=0.

There is no R in C(x,y) with J(B,R) in C*.

**Proof.** Suppose J(B,R)=k in C*. Then B,R are algebraically independent;
L=C(x,y) is a finite separable extension of F=C(B)(R). Let

    delta=J(B,-)/k.

It restricts to d/dR on F, and delta(A)=-(c/k) A. For d=[L:F], put
N=Norm_(L/F)(A), a nonzero element of F. Differentiating the product over
all F-embeddings into a normal closure gives

    (d/dR)N / N = Trace_(L/F)(delta(A)/A) = -d*c/k.

The extension of a derivation to a characteristic-zero algebraic field
extension is unique, so this differentiation commutes with the embeddings.
But a nonzero rational function of R has logarithmic derivative O(1/R) at
R=infinity: writing it f/g, the two polynomial logarithmic derivatives have
no nonzero constant term there. The displayed nonzero constant is impossible.
QED.

This prohibits using B itself as a new source coordinate even with a rational,
rather than polynomial, Jacobian mate. It does not prohibit B from being only
a leading common face of some differently constructed pair.

## 2. The natural constant-Jacobian rational chart also has an exact obstruction

Of course U=A, V=B/A are algebraically independent and

    J(U,V)=c.

That fact alone is not a legal polynomial change of source coordinates.

**Theorem NC5.** Suppose an irreducible polynomial f occurs in A to multiplicity
k>=2 and in B to multiplicity exactly one. Then the subring

    C[x,y] intersect C[A,B/A]  inside C(x,y)

contains no polynomial Keller pair.

**Proof.** Use the divisorial valuation at the GENERIC SMOOTH point of f=0.
Write A=a(s)t^k+..., B=b(s)t+..., where t is a uniformizer and a,b are
nonzero elements of the function field of that curve. Write dx wedge dy as
a unit times ds wedge dt. The leading coefficient of J(A,B)=cA gives

    a_s b-k a b_s != 0.

Equivalently theta=b^k/a has nonzero derivative and is therefore
transcendental over C. The leading coefficient of U^(k-1)V^k is theta.
For any polynomial F(U,V), distinct monomials of equal valuation

    weight(U^i V^j)=k i-(k-1)j

differ by an integer multiple of (k-1,k); their leading coefficients differ
by the corresponding powers of theta. A nonzero Laurent polynomial over C
cannot vanish at the transcendental theta. Thus there is NO cancellation
within the minimum-weight face, and

    ord_f F(U,V)=min {k i-(k-1)j : F_ij!=0}.

If F(U,V) is regular on the old source plane, every monomial of F consequently
has nonnegative weight. In particular F(0,V) is constant, since a pure V^j
has negative weight for j>0. The same holds for every other G in the stated
intersection. Thus J_(U,V)(F,G) vanishes on U=0. If J_(x,y)(F,G) were a
nonzero constant, the chain rule and algebraic independence of U,V would give
J_(U,V)(F,G)=constant/c, a contradiction. QED.

This is a field/divisorial theorem with an explicit coefficient-support
conclusion. It is not presented as a coefficient-ring kappa-saturation
certificate and is not substituted for one on nilpotent bases.

## 3. Application to the actual polynomial H6 extractor

R12-10/012 constructs

    v=X^h Y^rho,
    A=X^r Y^s F(v),
    B=X Y f(v),
    J(A,B)=(C/h)A,

with Delta=rho-h>0, W=rho*r-h*s, r>s>=0, F(0)f(0)!=0,
rad(F)|f, and

    (r-s) f+W v f'-Delta v (F'/F)f=C/h !=0.          (1)

The strict-scale theorem gives W/Delta=d_T/g>1. In the genuine nonconstant
extractor sector let p=deg F and q=deg f>=1. Comparing the top coefficient of
(1) gives

    Delta p=W q+(r-s),

hence p>q. Equation (1) also makes f squarefree: at a nonzero root of f of
multiplicity at least two, each term on the left vanishes, including the
logarithmic term because F'/F has at most a simple pole. This contradicts
the nonzero right side.

Since rad(F)|f and p>q, F has a root of multiplicity at least two. The
corresponding binomial X^h Y^rho-a is irreducible and reduced on the source
torus because gcd(h,rho)=1 and a!=0. It occurs simply in B and repeatedly in A.
Theorem NC5 applies.

Consequently BOTH of the following attempts at the new R12-10 state-realization
arrow fail at their explicitly stated scopes:

1. use B as the exact new component: NC4 prohibits a rational mate;
2. descend the original polynomial Keller pair into the exact rational chart
   (A,B/A): NC5 prohibits such polynomial descent.

Neither result rejects a future construction in which B is merely a common
face, with additional lower terms, in an independently justified new state.
Such a construction needs its own legal transformation and decreasing invariant.
The two theorems above cannot be reversed into the existence of that state.

## 4. An all-parameter rational involution with strict extractor scale

The obstruction is not just a formal concern. For integers j>=2, d>=1, set

    h=j d-1, rho=(j+1)d-1, C0=X^h Y^rho-1,
    A=X C0^(j+1), B=X Y C0.

Then h>=1, rho>h, gcd(h,rho)=1. Put

    T(X,Y)=(X C0^(j+1), Y/C0^j)=(A,B/A).

The exact identities

    (j+1)h-j rho=-1,
    C0(T(X,Y))=1/C0,
    J(T)=-1,
    T composed with T = identity

follow by multiplication and differentiation. Thus the natural rational
constant-Jacobian chart is an INVOLUTION, not automatically a descent.

These examples satisfy the elementary H6 extractor identities exactly:

    M(u)=u (u^h-1)^(j+1), S(u)=u(u^h-1),
    W=rho, Delta=d,
    W S'-Delta (M'/M)S=-h,
    deg M=j*rho, deg S=j*d.

The two-dimensional endpoints are

    A: (j*rho,(j+1)*rho),
    B: (j*d,(j+1)*d),

so the advertised extractor scale really drops from d_T=rho to g=d<rho.
That numerical fact coexists with the involutive rational chart. These are
H6 face/extractor controls, NOT complete marked Keller records, and the two
applications of T are not claimed to be admissible moves in any proved
state category. They show exactly why admissibility and a decreasing state
invariant cannot be inferred from the smaller extractor endpoint alone.

For j=2,d=1 this is especially transparent:

    A=x(xy^2-1)^3, B=xy(xy^2-1), V=y/(xy^2-1)^2.

The rational inverse is

    x=U(U V^2-1)^3,
    y=V/(U V^2-1)^2.

Only the first inverse coordinate is polynomial. On xy^2-1=0, U has order 3,
V order -2, and the residue of U^2 V^3 is 1/y. This explicitly realizes the
noncancellation argument in NC5 and the failed polynomial-image mark.

## 5. Status of the terminal mission

This continuation attacks the newest global strict-scale result directly.
It does not provide the missing marked-resonance certificate, H10 Fitting
witnesses, or a qualifying new final theorem. In particular no rational
coordinate chart or logarithmic Darboux identity is being silently promoted
to a polynomial Keller state.
