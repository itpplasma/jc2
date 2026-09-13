# Universal finite Magnus contact and the active-gcd obstruction

13 September 2026. Contact, inertia and source budget: PROVED HERE,
independently audited. The final exclusion additionally invokes the
QUOTED/CHECKED two-characteristic-pair theorem through its separately
audited actual polynomial-key bridge. Original unrestricted JC2 is OPEN.

## Packet and scope

TERMINAL CLAIM: remove the coprimality restriction from actual finite
Magnus contact, and use it to eliminate unrestricted parameter families.

ESTABLISHED INPUT: an actual polynomial Keller pair P,Q in the primitive
literal monic signed-strip source chart, with

    0<alpha<beta, gcd(alpha,beta)=1, Delta=beta-alpha,
    q>p>=1, n=beta*p, m=beta*q, J(P,Q)=kappa!=0;
    |P|=x^(alpha*p)y^n, |Q|=x^(alpha*q)y^m;
    deg_x P=alpha*p, deg_x Q=alpha*q.

The monic chart is literally x=z^beta,
y=z^(-alpha)t-kappa0*z^(-beta), A=P(x,y), B=Q(x,y), with A depressed.
The actual endpoint/attachment theorem gives ord_x y_i>-1 and Q(x,y_i)
regular at x=0 for every generic root P(x,y_i)=s. The source rectangle
and signed strip are retained. No source multiple of P is used as A.

FIRST GAP ADDRESSED: leading characteristic factors only distinguish the
reduced degree ratio. Constant pre-scalar modes can split those factors
further; their refinement must remain coefficientwise regular in x.

FALSIFIER: a packet-cluster refinement requiring an x-dependent separation
unit; an elementary coefficient with a forbidden residual-orbit exponent;
or an inertia index that misses an active finite-jet denominator.

FORBIDDEN INFERENCES: full contact follows from the leading characteristic
face alone; a fixed degree ratio determines the source root lattice;
finite contact means equality with a finite Laurent polynomial; an
original-plane polynomial is regular on every escaping divisor.

CHECK: monic shift/rescale Hensel refinement over C[x][[u]], exact residual
orbit phases, coefficientwise specialization, and actual divisor degrees.

## 1. Actual coefficients, norm and packet multiplicities

In the monic root Z=A^(1/n), the complete second coordinate has expansion

    B=sum_(i<=m) b_i(z) Z^i, b_i(z) in C(z).

The full Keller equation and the primitive source deck character give

    b_i in C for i>1-n,
    b_i=0 in that range unless beta divides i,
    b_(1-n)=-kappa/(p*Delta)*z^Delta.                 (1)

These facts come from holding Z fixed in the Jacobian equation:
partial_z B=-(kappa*beta*z^(Delta-1)/n)Z^(1-n)*partial_Z t,
with partial_Z t=1+O(Z^(-2)). The deck identity is
b_i(zeta*z)=zeta^(-alpha*i)b_i(z), zeta^beta=1. The nontrivial scalar
character eliminates its integration constant. Every later b_i remains
arbitrary subject to the actual source pair; it is not assigned zero.

Put a_r=b_(beta*r) for 1-p<=r<=q, so a_q=1, and define

    U_eta(s)=sum_(r=1-p)^q a_r*eta^r*s^(r/p), eta^p=1.

These are the actual pre-scalar packets. An optional representative term
a_(-p)/s may be restored at the end; choosing no such term does not assert
that an independently chosen packet constant is zero.

Let

    d=gcd(p,q),
    g=gcd(p, all r in [1-p,q] for which a_r!=0).

Thus g is a positive divisor of d. The p expressions U_eta have exactly
p/g distinct values. Each value corresponds to beta*g of the original
n source-root conjugates: the stabilizer inside mu_n is mu_(beta*g).

The actual characteristic norm

    C(x,s,T)=product_(P(x,y_i)=s)(T-Q(x,y_i))

belongs to C[x,s,T], monic of degree n in T. Indeed its coefficients
initially lie in C[x,x^(-1),s]; the attachment input makes every root
value x-integral and removes every negative x coefficient. This is the
original source norm, not an auxiliary algebraic packet.

Put

    u=s^(-1/p), V=u^q*T, N=p+q,
    C_tilde(x,u,V)=u^(q*n)*C(x,u^(-p),u^(-q)*V).

The generic s-infinity root degree bound proves C_tilde in C[x,u,V].
For each distinct packet set

    F_eta(u)=u^q*U_eta(u^(-p))
            =sum_(r=1-p)^q a_r*eta^r*u^(q-r).

These are distinct complex-coefficient polynomials, all of degree at
most N-1. Every root V in the corresponding generic source-root block is

    V=F_eta(u)+O(u^(N-1/beta)).                       (2)

Since beta>=2, the error order is strictly larger than N-1. Thus every
coefficient at which two packet polynomials first differ is constant in
x and is reached before any forced or later scalar term.

## 2. A monic constant-prefix refinement lemma

Here is the needed coefficient-ring statement. Let H be monic in V over
R[[u]], R=C[x]. Suppose over the generic coefficient field its roots have
distinct polynomial prefixes F_lambda in C[u], of degree at most L,
with the indicated multiplicities, and every error has order greater
than L. Then the generic root blocks with identical F_lambda are monic
factors H_lambda in R[[u]][V]. No element of C[x] is inverted.

Proof: reduce H modulo u. Its root values are the constant coefficients
of the prefixes. Distinct such values are complex constants with nonzero
differences. Ordinary Hensel factorization separates these blocks in
R[[u]][V], because the reduced factors have constant nonzero resultants.

For a block of degree k with common constant c, substitute V=c+u*W and
divide the resulting polynomial by u^k. Generically all roots W are
integral, so every coefficient of this normalized monic polynomial has
nonnegative u order. Its coefficients initially lie in R((u)); hence
each possible negative coefficient is identically zero in R. The result
lies in R[[u]][W]. Its reduction is again a polynomial with complex
constant roots, now the next coefficients of the prefixes.

Repeat this step until all distinct prefixes have separated. The process
ends by level L. Each shift/rescale divides only a power of u, whose
divisibility was proved coefficientwise; each factorization inverts only
a nonzero complex separation constant. Reverse scaling sends a monic
factor G(W) of degree k to u^k G((V-c)/u), which is monic with coefficients
in R[[u]]. Reversing all levels therefore yields the required factors.
Their generic root blocks specify them uniquely. This proves the lemma.

Applying the lemma to (2) gives, for every distinct packet, a monic
factor C_eta of degree

    k=beta*g

in C[x][[u]][V]. Although different packet factors may coincide modulo
u, their higher constant prefixes define their exact generic root
blocks. Ordinary one-step Hensel coprimality at u=0 is not being assumed
for these already refined factors.

Zero strata are included: for each fixed actual pair, g and its distinct
prefixes are defined using its nonzero coefficients. If a coefficient
vanishes, the corresponding split is skipped and g is recomputed. The
argument does not assert one factorization polynomial in all Magnus
parameters across merging strata, and does not remove strata by saturation.

## 3. Exact residual-orbit coefficient bounds

Shift one factor by its full packet and write

    C_eta(x,u,F_eta(u)+W)
      =W^k+sum_(ell=1)^k c_ell(x,u) W^(k-ell),
    c_ell in C[x][[u]].                              (3)

Fix z with z^beta=x and one original n-th root phase. The k roots of (3)
are the scalar-and-later tails of the complete source expansion, as that
phase runs through mu_k. Before normalization by u^q they have terms
b_i(z)*zeta^i*s^(i/n), with i<=1-n. This is a full orbit of the ACTUAL
source-root expansion, not a new packet cover.

An elementary coefficient of order ell is invariant under this mu_k
orbit. Consequently an exponent sum I=i_1+...+i_ell that occurs in it
must be divisible by k. Each i_j<=1-n, so

    I <= -ell*n+ell.

Since k divides n, for 1<=ell<k the largest permitted multiple of k is
-ell*n. Reintroducing u^q gives

    ord_u c_ell >= ell*N, 1<=ell<k.                  (4)

For ell=k there is just one permitted exponent above -k*n, namely
I=k*(1-n). It can come only from the product of all k leading scalar
terms. Therefore

    c_k(x,u)=gamma_eta*x^(Delta*g)*u^(k*N-g)
                       + O(u^(k*N)),
    gamma_eta in C*.                                (5)

The x exponent is exact: (1) contributes z^(Delta*k)=x^(Delta*g).
There are no intermediate u orders between k*N-g and k*N: permitted
index sums differ by k, hence normalized u exponents differ by g.

For precision, normalization itself does not spoil orbit invariance:
g divides q because a_q=1, so k=beta*g divides beta*q. Thus multiplying
each tail by u^q leaves the mu_k invariance intact. All lower b_i may
have z poles; their elementary coefficients in (3) are nevertheless
x-regular by section 2. No individual lower coefficient is declared
regular and no leading-degree-to-x-order inference is used.

At x=0 the unique deficient term (5) vanishes because Delta*g>0. Hence
every specialized coefficient in (3) has order at least ell*N. A root
W with order less than N would make W^k uniquely lowest in the monic
equation; that is impossible. Thus every root q_0(s) of C(0,s,T), in
every Puiseux expansion at infinity, has for some packet

    q_0(s)-U_eta(s)=O(s^(-1)).                       (6)

This is universal finite contact, for arbitrary gcd(p,q).

### Independent coefficient-ring proof of the bound

There is a shorter check of (4)-(5). Put v=u^g and M=N/g. A term
c(x)*s^l*T^(n-j) of C contributes
c(x)*u^(q*j-p*l)*V^(n-j) to C_tilde. Its exponent is nonnegative
by the characteristic degree bound and divisible by g since g|p,q.
Thus C_tilde belongs to C[x,v,V]. Every F_eta also belongs to C[v],
of degree at most M-1. Its root error has v order M-1/k>M-1.

Apply the constant-prefix lemma over C[x][[v]]. In a shifted factor,
the elementary coefficient of order ell has generic order at least
ell*(M-1/k). Its integer v exponents force order at least ell*M when
ell<k. Only the constant coefficient can have the deficient order
k*M-1; its coefficient is the product of the leading scalar terms,
gamma_eta*x^(Delta*g). Every later order is at least k*M. Returning
to u proves exactly (4)-(5).

This changes the parameter in the actual characteristic coefficient
ring, not the original source deck group, and assumes no unproved
full reduced-denominator expansion. Uniqueness of the generic packet
blocks identifies these factors with those already constructed above.

## 4. The order -1 coefficient and exact finite-jet denominator

There is a polynomial H in C[x,y] with

    dH=P dQ+kappa*y dx.

On P=s the x derivative of H-sQ is kappa*y. The endpoint slope greater
than -1 therefore makes H regular on each actual x=0 branch. Let h_0,q_0
be the respective residues. Holding x fixed gives h_0'=s*q_0', hence

    q_0 ds=d(s*q_0-h_0).

The residue of this exact differential at any place above s=infinity
is zero. A term c/s in q_0 would contribute its nonzero ramification
multiple to that residue. The packet U_eta as defined has no s^(-1)
term, so (6) strengthens to

    q_0-U_eta has only s exponents strictly below -1. (7)

With an optional packet term a_(-p)/s, the difference instead retains
-a_(-p)/s; none of the following arithmetic depends on that choice.

At a place of any actual residue field above s=infinity, let e_infty
be the ramification index. Choose the actual local parameter with
s=t^(-e_infty), which is possible in characteristic zero. All exponents
of q_0 in t are integers. Every active r in the packet has r/p>-1 and
therefore its nonzero coefficient agrees exactly in (7). It follows that

    p divides e_infty*r for every active r,
    equivalently (p/g) divides e_infty.               (8)

The last equivalence is the integer Bezout characterization of the gcd.
It holds even if the coefficient that supplies the last gcd reduction
has negative r. Distinct exponents cannot cancel, and the unknown tail
in (7) is strictly below all of them. Thus the finite jet has exact
denominator p/g for this inference; no equality q_0=U_eta is asserted.

## 5. Refined actual source budget

Let E run over escaping places of the generic P=s fibre above x=0, with
e_E=v_E(x)>h_E=-v_E(y)>0 and residue field F_E. At every place of F_E
above infinity, (8) applies. Hence

    [F_E:C(s)]=(p/g)*ell_E, ell_E>=1.

The same argument on the actual finite source line gives

    deg_y P(0,y)=(p/g)*ell_0, ell_0>=1.

Nonconstancy of P(0,y) follows from the monic characteristic norm and
the Keller identity, as in the integral-characteristic theorem.
The x-map degree is beta*p and the finite x=0 branches are unramified
for generic s. Thus

    sum_E e_E*ell_E=beta*g-ell_0.                     (9)

Every y pole lies above x=0, since the leading y coefficient is a unit
away from x=0 and the rectangle makes x^(-alpha*p)(P-s) monic regular
at x=infinity. The degree of the y map is alpha*p, giving

    sum_E h_E*ell_E=alpha*g.                         (10)

There is an escaping E because alpha*g>0. Subtracting yields

    g*Delta-ell_0=sum_E (e_E-h_E)*ell_E >=1,
    in particular g*Delta>=2.                       (11)

These are actual divisor-degree identities. In the earlier d-budget,
every old ell is divisible by d/g, and (9)-(11) are precisely that
budget divided by d/g. They do not change the source variables or the
original polynomial map.

## 6. The maximal active gcd is impossible

Assume g=d. All active pre-scalar r are divisible by d. Put

    A_eff=alpha*d, B_eff=beta*d,
    u_eff=p/d, v_eff=q/d, Delta_eff=d*Delta.

Then gcd(u_eff,v_eff)=1 and the actual expansion can be written

    Q=sum_(j=1-u_eff)^v_eff a_(d*j)*(P^(1/u_eff))^j+F,
    |F|=-kappa/(u_eff*Delta_eff)
         *x^(1-A_eff*u_eff)*y^(1-B_eff*u_eff).       (12)

This is an exact rewriting of the established finite window, not an
assumed reduced-denominator expansion. If u_eff=1, the sum is polynomial
in P, while its nonzero difference from Q has negative y degree. That
already contradicts polynomiality.

If u_eff>=2, apply the actual numerical-semigroup construction in
`source-key-polynomial-characteristic-consumer.md`, sections 2-4 and 6, to (12). With
k_0=u_eff*v_eff-u_eff-v_eff, it constructs K in C[P,Q] whose leading
term is

    -kappa/Delta_eff
      *x^(A_eff*k_0+1)*y^(B_eff*k_0+1).

The genuine first key gcd is B_eff and the next is one. The published
two-characteristic-pair exclusion applies with these effective source
exponents. Neither the numerical-semigroup proof nor that published
consumer requires gcd(A_eff,B_eff)=1 once expansion (12) is supplied.
No source deck group of order B_eff is asserted or used.

The external result used here is the final two-characteristic-pair
calculation of Makar-Limanov, *On the Newton polyhedron of a Jacobian
pair*, Izvestiya: Mathematics 85:3 (2021), 457-467, section 8, pp.464-465,
with the strict estimate in section 7.2, p.462. Its hypotheses and the
actual polynomial-key bridge are checked in that repository proof note.
[Primary publisher text](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&paperid=9067&what=fullteng),
[author version](https://arxiv.org/html/2106.06869).
This exclusion is quoted/checked prior art, not a new historical theorem.

Consequently every surviving actual source pair must satisfy the new
universal arithmetic restrictions

    1 <= g < d=gcd(p,q),
    g*Delta >=2.                                    (13)

In particular all d=1 source pairs are excluded; for Delta=1, every
prime d is excluded. This includes, but is not limited to, the entire
effective-gap-two family d=2, Delta=1. If d is prime and Delta=1, the
only proper positive divisor g would be one, contradicting (11).

## 7. Nonclaims, control and exact dependencies

The control s=t^2-1, q=t^3-(3/2)t has finite contact above order -1 with
U=s^(3/2)-(3/8)s^(-1/2), but its expansion has a nonzero s^(-3/2) term.
It is not an actual source deformation here. It confirms that (7) is
finite contact rather than equality and that negative modes are not
universally zero without the denominator/divisor argument.

For noncoprime actual powers p=4,q=6, a mode a_5!=0 refines the leading
two blocks at constant prefix order one; it changes g from two to one.
The proof includes this refinement and its zero stratum. It does not
confuse reduced ratio 2:3 with actual primitive powers 4,6.

Source support read for the extraction: `research/general-pq-carry-20260911/
finite-magnus-transverse-packet.md`, sections 1-2, SHA256
ee1513e760290398d5e6bd3dd3f8634b0118ccd4d70d531db4176dc33a8e6f48.
This file's header is AUTHOR PROOF pending independent review; its exact
extraction is reconstructed in section 1 above.

The actual integrality/primitive argument is
`integral-characteristic-magnus-contact.md`; the present sections 1-5
remove its coprimality restriction with a coefficientwise refinement
and the active-gcd denominator. The old coprime statements are preserved
at their scopes, not used to infer the general case.

The polynomial-key proof and maximal-active-gcd extension are
`source-key-polynomial-characteristic-consumer.md`, with independent
audit hashes recorded there. The unrestricted counterexample coverage is
`unrestricted-minimal-source-front-end.md`, already independently audited.
Thus the source-family restrictions apply to a hypothetical globally
minimal unrestricted counterexample. They do not provide all four inverse
identities.

The current prior-art inventory is
`prior-art-audit-unrestricted-front-end-20260913.md`. Characteristic
integrality and two-characteristic-pair exclusion have acknowledged
published antecedents; the present exact transfer proof is not a novelty
certificate.

Independent review input: candidate SHA256
`87bf94da31038eb3f11d74edce394979c7f544b82cbce7521f6b3f908aa632ad`,
at base `ac0e98056e782a35b36ec6c7e045ff5173bf9703`.
Independent PASS review SHA256:
`95b43a2749ec51893d0fd25314d7373bfb043af479f4a54e54dde66b2a8c14f2`.
The review checks constant-prefix factors without x inversion, the full
original-root orbit and all active negative indices. Formal controls
support the algebra but are not the universal proof.
