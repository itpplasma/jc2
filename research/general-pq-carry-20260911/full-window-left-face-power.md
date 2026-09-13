# Full-window control of actual maximal left-face powers

13 September 2026. **PROVED HERE at the stated scopes; independent
Astra/max audit PASS. Original unrestricted JC2 remains OPEN.**

The reviewed candidate has SHA256
`ee00e8127dd4390832de4e6ec85cd74f86b5631cc52770465681c77e73701ad9`;
the independent review has SHA256
`5c79ea63166e91fc7b4139dfec6f27503b0e0fcbf3770ce1a20be82207276ba5`.
Review base: main `aea7b2796d83a975bcc13291c7d379a384fc6374`.
The narrow source-window reconstruction checked in that review is included
in section 1.1. This does not promote the broader finite-packet module.

## 1. Exact general theorem and scope

Let P,Q be an actual source polynomial Keller pair, J(P,Q)=kappa!=0,
with leading y terms

    x^(alpha*p)y^(beta*p), x^(alpha*q)y^(beta*q),
    0<alpha<beta, beta>=2, p>=2, q>p.

Use the actual finite Magnus window, with its original root choice
Y=P^(1/p) leading x^alpha*y^beta:

    Q=sum_(r=1-p)^q a_r Y^r + O(y^(1-beta*p)),
    a_r in C, a_q=1.                                  (1)

Here (1) is the complete pre-scalar root-coordinate window, not a bound
on the weights of the remaining coefficients. The scalar and every later
coefficient are retained. Section 1.1 proves this precise input from the
literal source equation and covariance. An application without those chart
hypotheses must retain (1) explicitly when K>1.

Let w=(-e,h), where 0<h<e are coprime integers, and suppose the ACTUAL
maximal left face F=P_w contains the source corner
(alpha*p,beta*p), is nonmonomial, and has positive weight

    w(P)=p*K, K=beta*h-alpha*e>0, delta=e-h>0.

Define the actual active gcd

    g=gcd(p, every r in [1-p,q] with a_r!=0), N=p/g.

Then the whole original polynomial face F is an N-th power in C[x,y].
More precisely, let A0(Z)=F(1,Z), and let m_a be all its positive root
multiplicities, including that at Z=0 when zero is a root. Put

    c_F=gcd(p, all m_a), nu=p/c_F.

Then

    nu divides every active r, hence nu|g,
    N divides every m_a,
    F=H_w^N for an explicitly constructed H_w in C[x,y]. (2)

This is a statement about the actual maximal face containing the source
corner. It is NOT asserted for an arbitrary later Newton face, where the
needed q:p weighted-degree ratio has not been established. It does not
make P itself an N-th power or place its full root in the original field.

### 1.1. The complete pre-scalar window in the literal source chart

This is the narrow source lemma used here, independently of any later
canonical division, integral-cover or transverse-detector assertions in
`finite-magnus-transverse-packet.md`. In the actual chart write

    x=z^beta, y=z^(-alpha)*s-kappa0*z^(-beta),
    gcd(alpha,beta)=1,
    Abar=P(x,y), Bbar=Q(x,y), n=beta*p.

The polynomial Abar is monic of degree n in s, and the original Jacobian
is J_zs(Abar,Bbar)=kappa*beta*z^(Delta-1), Delta=beta-alpha. Take its monic
degree-one root U=Abar^(1/n), invert s=s(z,U), and expand

    Bbar(z,s(z,U))=sum_i c_i(z)*U^i, c_i in C(z).

Differentiating at fixed U gives the exact equation

    partial_z Bbar(z,s(z,U))
      =-(kappa*beta/n)*z^(Delta-1)*U^(1-n)*partial_U s.

Since partial_U s=1+O(U^(-2)), every c_i with i>1-n has derivative zero
and is constant. No depression assumption or vanishing later row is used.
Under the literal source deck action

    (z,s) -> (zeta*z,zeta^alpha*s), zeta^beta=1,

monic-root uniqueness gives U -> zeta^alpha*U. Therefore
c_i(zeta*z)=zeta^(-alpha*i)*c_i(z). For a nonzero constant c_i,
coprimality forces beta|i. The integers beta*r>1-beta*p are exactly
r>=1-p; the top index is beta*q. Moreover U^beta is the pullback of
the chosen Y, by its leading term and p-th power. Undoing the affine
change of Laurent variable preserves the remainder degree 1-beta*p.
This proves (1), including all its active negative indices.

Only this pre-scalar sublemma is asserted here. The broad finite-packet
module retains its separately recorded review status.

## 2. The second actual coordinate has weight q*K

Set v=w(Q). Its corner gives v>=q*K>0. The highest possible weight of
J(P,Q) is p*K+v+delta>0, so J(F,Q_w)=0. Weighted Euler gives

    (Q_w)^(p*K)=c*F^v, c in C*.

Since deg_y F=beta*p, degree comparison gives
deg_y(Q_w)=beta*v/K<=beta*q. Therefore v<=q*K, and equality follows.
The actual Q_w also contains its source corner. Monicity gives

    (Q_w)^p=F^q.

No coprimality of p,q or assumption on all Magnus indices is used.
In particular the literal normalized polynomials

    A(t,Z)=t^(p*K)*P(t^e,t^(-h)*Z),
    B(t,Z)=t^(q*K)*Q(t^e,t^(-h)*Z)                    (3)

belong to C[t,Z], are monic of degrees n=beta*p and beta*q, and
A(0,Z)=A0(Z). They are transforms of the ORIGINAL polynomials; the
ramified source parameter t is not identified with an auxiliary root field.

## 3. Exact weighted root-coordinate equation

Take the monic degree-one formal root T=A^(1/n). Its inverse is

    Z=Z(t,T)=T+z_0(t)+sum_(j>=1) z_j(t)*T^(-j),
    z_j in C[t].

Finite monic coefficient recursion proves these coefficient rings: only
complex integer denominators are divided out. Depression is not needed.
Consequently

    Btilde(t,T)=B(t,Z(t,T))=sum_(j<=beta*q) b_j(t)*T^j,
    b_j in C[t],
    Z_T=1+O(T^(-2)).

The original Jacobian, before any projection, becomes

    t*J_(t,Z)(A,B)-p*K*A*B_Z+q*K*A_Z*B
        =kappa*e*t^L, L=(p+q)*K+delta.

Using P=t^(-p*K)T^n and differentiating while fixing T gives the exact
identity

    (t*partial_t+(K/beta)*T*partial_T-q*K) Btilde
      =-(kappa*e/n)*t^L*T^(1-n)*Z_T.                 (4)

This identity supplies the weighted-order estimate. A y-Laurent degree
bound alone would not imply the t-order estimate below.

## 4. A uniform bound on every retained tail row

Let D0=K*(p+q-1). For a row j<=1-n, its right side in (4) is divisible
by t^L. If a coefficient [t^k]b_j with k<L is nonzero, (4) requires

    k=K*(q-j/beta)
      >=K*(q+p-1/beta)>K*(q+p-1)=D0,                 (5)

where beta>1 is essential. Thus, simultaneously for every j<=1-n,

    b_j in t^(D0+1)*C[t].                            (6)

The original finite window (1), with
Y=t^(-K)*T^beta, identifies every higher row exactly. It follows that

    Btilde-sum_(r=1-p)^q a_r*t^(K*(q-r))*T^(beta*r)
       in t^(D0+1)*C[t]((T^(-1))).                  (7)

No tail row has been set to zero. Possible homogeneous later terms and
the entire forced scalar series satisfy the same lower bound (6).
The optional a_(-p)/P representative would first occur at order
K*(p+q)>D0, so it is not discarded or constrained by (7).

For K=1, the pre-scalar row pattern can also be reconstructed without
using the source-covariance part of (1): a row j>1-n satisfies
t*b_j'+(j/beta-q)*b_j=0; a nonzero polynomial solution has the form
c*t^(q-j/beta), forcing beta|j. These are precisely the active integer
r in [1-p,q]. For general K we DO retain the full-window premise (1),
rather than incorrectly assuming that polynomial t coefficients alone
force beta|j.

Substitute T=A(t,Z)^(1/n) in (7). Every coefficient of this monic root
and its integer powers has nonnegative t order. For any fixed Laurent
power of Z, only finitely many T rows contribute, since their degrees
are bounded above. Therefore substitution preserves (7) coefficientwise:

    B(t,Z)-sum_(r=1-p)^q a_r*t^(K*(q-r))*A(t,Z)^(r/p)
       in t^(D0+1)*C[t]((Z^(-1))).                  (8)

This justifies substitution coefficientwise, without inferring a weight
bound from a leading D row.

## 5. Successive t orders detect all active initial characters

The bounded-above Laurent ring in (8) embeds in C((Z^(-1)))[[t]]:
every t coefficient still has a bounded upper Z degree, and multiplication
has only finitely many contributions to each coefficient. In the latter
ring, monic-root uniqueness with the same t=0 value identifies the root
expanded first at Z=infinity with the t-adic root. Work in that ring,
using the monic root of A0 at Z=infinity.
For each integer r, binomial expansion gives

    A(t,Z)^(r/p)
      =A0(Z)^(r/p)*(1+(A-A0)/A0)^(r/p).             (9)

Each fixed t coefficient of the second factor is rational in Z. This
holds for arbitrary moving coefficients of A and for negative r.

Proceed downwards through the nonzero a_r. At order k=K*(q-r), lower
indices have not yet appeared. All higher active indices r' already
have A0^(r'/p) rational by induction, so ALL their contributions at this
order are rational by (9). The coefficient from the actual B is polynomial
in Z. Since k<=D0, (8) consequently implies

    a_r*A0^(r/p) in C(Z).

As a_r!=0, A0^(r/p) is rational. For r=q this starts directly with
B(0,Z)=A0^(q/p), so no induction premise is missing.

By valuations at the distinct roots of the monic polynomial A0,

    A0^(r/p) in C(Z)
      iff p divides r*m_a for every root a
      iff nu divides r.                            (10)

Necessity is integer valuation; sufficiency is the explicit product of
the integer powers (Z-a)^(r*m_a/p). Negative exponents are permitted in
this rationality test, so negative active Magnus modes are NOT removed.
Equation (10) proves nu|g and N|m_a.

Finally write the actual face as

    F=x^l*y^r0*product_i(x^h*y^e-c_i)^S_i.

The root multiplicities of A0 are r0 at zero and S_i at each root of
Z^e=c_i, so N divides r0 and every S_i. As the face contains its corner,

    l=alpha*p-h*sum_i S_i

is also divisible by N. Dividing these displayed exponents constructs
H_w in C[x,y] and proves the ORIGINAL polynomial assertion F=H_w^N.
No field membership or polynomial descent of the full root is inferred.

## 6. Complete rational ODE classification at Delta=2

Now Delta=beta-alpha=2. The rational-slice theorem and pole inequality in
[the universal left-face proof](universal-left-face-slope-obstruction.md)
give K=1 and the slice used below. Write the face as in section 5,
and abbreviate r0 by r. Set

    eta=(r-l)/p>0, lambda_i=delta*S_i/p>0,
    eta+sum_i lambda_i=2.

Its necessary rational slice tau=xy*phi(u), u=x^h*y^e, satisfies

    p*u*phi'+p*(eta+sum_i lambda_i*u/(u-c_i))*phi=-1. (11)

Every possible finite pole has order one: it requires eta=1 at zero
or lambda_i=1 at c_i, since all these positive numbers are strictly
less than two. At infinity the polynomial part of phi is -1/(2p).

If eta>1, all lambda_i<1 and there is no allowed pole, impossible.
If eta=1, any allowed pole other than zero requires lambda_i=1 and
there can be only one c_i. If no such pole is used, phi has only its
possible simple pole at zero and at most one finite zero; every c_i
must be a zero of phi to cancel its coefficient pole. Again there is
only one c_i. Thus this is exactly Type I below.

If eta<1, some lambda_1=1 is required, and at most one lambda_i can
equal one. The only possible pole is c1, so phi has precisely one pole
and at most one zero. Every other c_i is that zero. Since their total
lambda mass is 1-eta>0, there is exactly one other level c2. Evaluating
(11) at zero gives c1=eta*c2/2. Direct substitution proves sufficiency
and the unique Type II formula below.

Here 'one or two roots' means distinct nonzero u levels c_i. The
polynomial A0(Z) has e or 2e distinct nonzero Z roots, respectively.

### Type I

There is one nonzero level c, eta=lambda_1=1. Necessarily delta|p.
Put v=p/delta. Then

    l=(h-1)*v, r=(e-1)*v, S_1=v.

The FULL rational-slice family, including all pole cancellation strata, is

    phi=(-u^2/2+c*u+C)/(p*u*(u-c)), C in C.           (12)

The constant C is free; one must not replace this family by only a
particular solution. The initial power denominator is

    nu=delta.

### Type II

There are exactly two nonzero levels, labelled so lambda_1=1 and
lambda_2=1-eta. Both delta|p and delta|(r-l) are forced. Put

    v=p/delta, j=(r-l)/delta, 0<j<v,
    l=h*j-v>=0, r=e*j-v,
    S_1=v, S_2=v-j,
    c1=(j/(2v))*c2, c2!=0.

The condition h*j>=v retains the l=0 stratum and is necessary for the
actual polynomial face. The unique rational solution is

    phi=-(u-c2)/(2p*(u-c1)).                         (13)

Its initial power denominator is

    nu=delta*v/gcd(v,j).

These two types exhaust the rational ODE under the stated positive
integer source multiplicities. No generic-root or squarefree assumption
has been imposed.

For either type, the upper corner gives

    alpha*delta=2*h-1, beta*delta=2*e-1.

The same identities follow directly from K=1 and Delta=2. In particular
delta is odd. Combining the classification with sections 1-5 gives

    Type I: delta|g,
    Type II: delta*v/gcd(v,j)|g.

Both imply delta|g, hence delta|d=gcd(p,q), but the assertion about g is
strictly stronger and includes every active negative index. Equivalently,
in Type II, N=p/g divides BOTH v and j. This is an actual full-window
invariant, not a divisibility conclusion from top degrees alone.

## 7. Behavioral controls and nonclaims

Run `python3 research/general-pq-carry-20260911/check_full_window_left_face_power.py`.
The checker combines the author and independent review's declared controls.
It verifies both symbolic ODE families,
integer face reconstruction, negative-index valuation tests, moving
coefficient rationality, and the strict general-K threshold.

The genuine polynomial automorphism family

    P=x+y^n, Q=y+P^k, J(P,Q)=1

provides an oracle for the FULL weighted PDE and its nonzero retained
tail. It has alpha=0,beta=1 and is explicitly OUTSIDE the residual source
theorem. With K=h, p=n,q=n*k, and a=e+n*h,b=(n*k-1)*h, its normalization is

    A=Z^n+t^a, B=A^k+t^b*Z,
    Z=T*(1-t^a*T^(-n))^(1/n).

The first tail coefficient of Btilde is exactly
`-(1/n)*t^((p+q)*K+delta)*T^(1-n)` and is nonzero. All its later binomial
coefficients are nonzero for n>1. The symbolic recurrence for every tail
order, and seven such coefficients in each of three genuine controls,
verify (4) without deleting the infinite tail. This family does NOT verify
the residual source hypotheses or substitute for the proof of (2).

The old failed inference is precisely 'low y/D degree controls weighted
tail order.' It is not used or reinstated: (4), coefficient integrality,
and (5) are the NEW prerequisite that repairs this implication for these
actual normalized pairs.

Additional hostile controls retain a nonzero constant term in the inverse
root, the Type II l=0 stratum, a general-K integral pre-scalar row not
divisible by beta, and the failure of strict tail separation when beta=1.
They guard the stated hypotheses; passing finite controls is not the proof.

The independently reviewed results concern the actual corner-containing
face and its Delta=2 rational ODE. No later-face chain, full-P power, Keller
mate, degree reduction, inverse identity, or general Delta=2 exclusion is
claimed.
