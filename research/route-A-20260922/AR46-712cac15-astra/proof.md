# Quartic/sextic chart integrality with a nonsquare leading factor

22 September 2026. Astra author packet. **AUTHOR-PROOF; independent reconstruction required.**

Initial live source: `712cac157cef9397eb4439c141eb3b1bd7db293c`.
Mathematical dependencies unchanged through pre-write main
`4defacbe4c22d21801b8b3bc743d58736ee9a6fe`.

This is a new proposed implication for the Route-A chart residual, not a proof
of the direct trace producer or a closure of Route A. The source-to-chart
entrance is not supplied. No canonical graph status is promoted by this file.
The concurrent GT packet at final dependency read `18a3e6c9` supplies a new
author-level non-plane etale control; it changes none of the polynomial-chart
premises below and is not used as a proved dependency.
Novelty relative to the whole literature remains unresolved.

## 1. The exact result

Throughout this packet `F,G` are **chart polynomials**, not the original
Keller pair. Write

    J(F,G) = F_u G_c - F_c G_u.

This sign convention is the negative of the CI packet's `J_(c,u)`; integrality
and the retained-reciprocal consumer are insensitive to that sign.

**Theorem 1 (nonsquare-leading quartic/sextic charts).** Let

    F,G in C[u,c], deg_c F=4, deg_c G=6,
    J(F,G)=rho(u), 0 != rho in C[u].

The leading coefficients have the form `alpha h^2, beta h^3`, where
`alpha,beta in C*` and `0 != h in C[u]`. If `h` is not a square in `C(u)`,
then `u` is integral over `C[F,G]`.

There is no bound on the u-degrees, no restriction to generic roots of h, and
no condition that the line u=0 is noncontracted. Constant rescaling of the two
target components normalizes their leading coefficients to `h^2,h^3` and
does not change the target subring.

A stronger conditional result includes square h as well. For a Laurent
series at c=infinity, `[ ]_+` denotes its polynomial part in c. Fix the formal
square root of F with leading term `h c^2`.

**Theorem 2 (the complete even-Magnus sector).** Under the normalized
hypotheses of Theorem 1, suppose

    G = [F^(3/2) + b F + d F^(1/2)]_+ + e,
    b,d,e in C.                                          (1.1)

Then u is integral over C[F,G], whether or not h is a square.

Thus Theorem 1 is not an assumption of the pure sector: a field-symmetry
argument proves (1.1) from the nonsquare hypothesis. The result below also
classifies this sector and produces an explicit equation of degree `4 deg H`
for u. It does **not** classify all quartic/sextic charts when h is square.

## 2. Leading coefficients and formal-power support

Let the leading coefficients of F,G be a(u),b(u). The coefficient of c^9
in J is `6 a' b - 4 a b'`. Its vanishing says that `b^2/a^3` is a nonzero
complex constant. Unique factorization in C[u] gives

    a=alpha h^2, b=beta h^3.

Normalize the constants as in Section 1.

We record explicitly the formal-power argument used here. Its basic expansion
and exponent restrictions are classical Magnus material; see literature.md.
The present proof includes the adaptation to a univariate nonconstant Jacobian.

**Lemma 3 (formal constants and Kummer support).** Suppose F has
c-degree d>=2, leading coefficient a, and G has c-degree N, with J(F,G) in C(u).
Let E=C(u,theta), theta^d=a. Choose

    f=F^(1/d) in E((c^-1)), f=theta c+lower terms.

Then the coefficients of nonnegative powers in the unique expansion
`G=sum_(j<=N) C_j f^j` are complex constants. Consequently

    G = sum_(j=0)^N C_j [F^(j/d)]_+, C_j in C.           (2.1)

If an automorphism of E/C(u) sends theta to zeta theta, it sends f to zeta f,
and any nonzero C_j in (2.1) must satisfy zeta^j=1.

*Proof.* The field E is a finite function-field extension of C(u). Extend
`d/du` uniquely. Its constants are exactly C: if a nonconstant z in E were
annihilated, E would be finite separable over C(z), and the zero derivation of
C(z) could extend only as zero, contradicting `(d/du)(u)=1`. An element
algebraic over C already lies in C.

Formal inversion of f gives c as a Laurent series in f over E, so the expansion
of G is unique. At fixed f, hence at fixed F,

    (partial_u G)|_f = G_u-G_c F_u/F_c = -rho/F_c.

The right side has f-degree at most 1-d. Therefore C_j'=0 for j>1-d, in
particular for every j>=0. Negative powers of f have no polynomial part in c,
which proves (2.1). The algebraic automorphism acts coefficientwise on the
Laurent series, fixes G and all complex constants, and changes f to zeta f;
uniqueness gives the final assertion. QED.

For d=4 and a=h^2 we may take theta=s, s^2=h. If h is nonsquare, E/C(u) has
involution s->-s. Lemma 3 eliminates exponents 5,3,1. The degree-six leading
term normalizes C_6=1. The remaining exponents 6,4,2,0 give exactly (1.1).
This proves Theorem 1 from Theorem 2 without assuming polynomiality of s or sc.

## 3. Lawful target normalization; auxiliary field coordinates

First replace G by G-bF, a polynomial target shear. Then replace F by
F+2d/3. The identity of polynomial parts

    [(F+2d/3)^(3/2)]_+ = [F^(3/2)+d F^(1/2)]_+

holds because the remaining binomial terms have c-degree at most -2.
Finally subtract the constant e from G. These are actual invertible target
changes and leave C[F,G] unchanged. It suffices to consider

    G=[F^(3/2)]_+.                                      (3.1)

Work temporarily over E=C(u,s), s^2=h, and let a_3 be the coefficient of c^3
in the normalized F. The **auxiliary field variable**

    t=s c + a_3/(4s^3)

puts F in the form

    F=t^4+p t^2+q t+r.                                 (3.2)

Here p,r in C(u), q in s^-1 C(u), and therefore q^2 in C(u).
These assertions follow either by expansion or by the involution: t->-t,
p,r fixed, q->-q. If E=C(u), they are immediate. Rational denominators and
zeros of h have not been deleted from the original polynomial ring.

A change of variables in the fraction field gives

    J_(u,c)(F,G)=s J_(u,t)(F,G),

so the latter Jacobian is independent of t and nonzero. The polynomial part
at infinity is invariant under this affine change of c over E: strictly
negative Laurent powers remain strictly negative. Thus (3.1) is the polynomial

    B0 = t^6 + (3/2)p t^4 + (3/2)q t^3
       + (3r/2+3p^2/8)t^2 + (3/4)pq t
       + (3/4)pr+(3/8)q^2-p^3/16.                     (3.3)

No claim that t is an element of C[u,c], much less a polynomial coordinate,
is used anywhere in this argument.

## 4. The complete coefficient identity

It is useful to retain a possible additive function eta in the calculation.
Put

    v=p^2-4r, k=qv, L=v^2-8pq^2.

Direct differentiation, with primes the extension of d/du, gives the exact
identity

    J_(u,t)(F,B0+eta)
      = -4 eta' t^3 -(3/4)k' t^2
        + ((3/32)L'-2p eta')t
        + (3/16)(k p'-4q^2q')-q eta'.                 (4.1)

In particular a t-independent Jacobian forces eta,k,L to be complex constants.
We have already legally removed eta in (3.1). If q were identically zero,
the constant term of (4.1) would vanish; this is forbidden. Hence q != 0.
These are identities in a field, so no division by a value q(u_0) has occurred.

With

    W=t^2+p/2,

two polynomial identities follow from (3.2)--(3.3):

    4W^3-12FW+8G-3q^2=0,                              (4.2)

    16q^2(F-W^2)^2+8kq(F-W^2)+2k^2
      -16q^4W-Lq^2=0.                                (4.3)

The checker verifies (4.1)--(4.3) over an exact polynomial ring with independent
symbols p,q,r and their first derivatives. The proof does not infer a universal
statement from testing values of those symbols.

## 5. Elimination proves integrality before any coordinate descent

Introduce independent variables X,Y,z and retain k,L as constant parameters.
Let

    R(z)=Res_W(4W^3-12XW+8Y-3z^2,
        16z^2(X-W^2)^2+8kz(X-W^2)+2k^2
                      -16z^4W-Lz^2).                 (5.1)

**Lemma 4.** R has z-degree 14 and leading coefficient -12288, independent of
X,Y,k,L.

*Proof without a finite search.* Give W weight 2 and z weight 3, with all
parameters weight zero. The two polynomials have weighted degrees at most
6 and 14 and degrees in W equal to 3 and 4. By the Sylvester determinant, their
resultant has weighted degree at most

    4*6+3*14-3*4*2=42.

The weight-42 component is the resultant of the top parts

    4W^3-3z^2, 16z^2W^4-16z^4W.

At z=1, roots w_i of the first polynomial satisfy w_i^3=3/4. Thus the second
polynomial takes value -4w_i. The resultant is

    4^4 product_i(-4w_i)=256*(-64)*(3/4)=-12288.

As a polynomial in z alone, this top component is therefore -12288 z^14.
All remaining terms have strictly smaller z-degree. QED.

Substitute X=F,Y=G,z=q. Equations (4.2)--(4.3) exhibit a common root W,
so R(q)=0. Division by the nonzero constant -12288 gives a monic equation:
q is integral over C[F,G]. Hence H=q^2 is integral over C[F,G]. But
H lies in C(u), and thus in the fraction field of the normal ring C[u,c].
It is integral over that ring as well, giving

    H=q^2 in C[u].                                    (5.2)

If H were constant, q would be a nonzero complex constant. Then constant k
forces v constant, and constant L forces p constant, hence r constant.
Equation (4.1) would give zero Jacobian. Thus H is a **nonconstant** polynomial.
Its polynomial relation H(u) supplies a monic equation for u over
C[F,G,H] after division by the constant leading coefficient of H. Transitivity
of integrality proves that u is integral over C[F,G]. This proves Theorem 2.

This proof has retained every exceptional branch: q=0 is excluded by the
nonzero Jacobian; k=0 and L=0 are allowed in the resultant; h may vanish;
no resultant leading coefficient depending on a parameter was inverted.

## 6. Polynomial normal form and a smaller certificate

We can now descend more structure. Equation (4.2) makes W integral over
C[F,G,H]. Hence W is integral over C[F,G]. Since W lies in C(u,c), normality
gives W in C[u,c].

Choose a root u_0 of the nonconstant polynomial H. The function q is integral
over C[u] because q^2=H, and vanishes at every prime over u-u_0 in the finite
normalization inside E. In (4.3), all expressions in F,W are regular there.
Reduction at that prime (with c transcendental) therefore gives 2k^2=0.
Consequently k=0, and q!=0 implies v=0 and r=p^2/4.

Put

    V=F-W^2=qt, ell=L/16 in C.

Then V in C[u,c], deg_c V=1, and direct substitution gives

    F=W^2+V,
    G=W^3+(3/2)VW+(3/8)H,
    V^2=HW+ell.                                       (6.1)

Write V=Z(u)c+D(u). Its leading coefficient satisfies

    Z^2=hH,
    rho=-(3/8)Z H'.                                  (6.2)

Indeed Z=sq, and the constant term in (4.1) with k=0 is
`-(3/4)q^2q'`; multiply by s and use H'=2qq'. All entries H,Z,D,W,V
in (6.1)--(6.2) are now proved polynomial. This is descent by integrality,
not an assumption that a field normalization is a source automorphism.

Eliminate W from

    4W^3-12XW+8Y-3T,
    (X-W^2)^2-TW-ell.

The resultant, computed by its Sylvester determinant, is

    R4(T) = -3T^4-64Y T^3
       +96(4X^3-X ell-4Y^2)T^2
       +256(16X^6-24X^4 ell-32X^3Y^2+9X^2 ell^2
                            +24XY^2 ell+16Y^4-ell^3). (6.3)

There is no T-linear term. Substitution X=F,Y=G,T=H gives zero. If H has
degree n and leading coefficient beta, then

    R4(H(T))/(-3 beta^4)                               (6.4)

is an explicit monic polynomial of degree 4n over C[F,G] annihilating u.
In (6.4), X,Y have already been evaluated at F,G, and T is a new polynomial
variable; H(T) denotes the polynomial H with its argument changed.

## 7. Exact monomial-Jacobian classification in this sector

Suppose additionally rho=kappa u^(a-1), with a>=1 and kappa!=0. Since ZH'
is a monomial, every root of Z or H' is zero. Therefore

    Z=c0 u^l, H=beta u^n+gamma,
    c0,beta !=0, l>=0, n>=1.

The polynomial identity Z^2=hH forces H to divide Z^2, so gamma=0,
1<=n<=2l, and l>=1. Comparing (6.2) gives

    H=beta u^n,
    h=(c0^2/beta)u^(2l-n),
    a=l+n,
    kappa=-3c0 beta n/8.                              (7.1)

Conversely choose these constants and integers, ell in C, and D in C[u]
such that

    H divides Z^2,  H divides 2ZD,  H divides D^2-ell.

Define V=Zc+D, W=(V^2-ell)/H and F,G by (6.1). Then F,G are polynomials
of c-degrees 4,6, leading coefficients h^2,h^3, and their Jacobian is (7.1).
They satisfy the pure expansion (3.1): F=W^2+V, with V of c-degree 1,
and the polynomial part of `(W^2+V)^(3/2)` is
`W^3+(3/2)WV+(3/8)H`, using V^2=HW+ell.

This classifies the even sector up to the lawful target changes in Section 3,
not all square-leading charts. In particular, this theorem proves integrality;
it does NOT claim that abstract polynomial chart pairs do not exist.

### 7.1 Monic corollary

For h=1, the centering t=c+a_3(u)/4 is a genuine polynomial chart
coordinate change, so p,q,r are polynomials. Section 6 gives pH=-2ell;
since H is nonconstant, this forces p=ell=0, hence r=0. After the lawful
target changes of Section 3, every monic even-sector pair is therefore

    F=t^4+q(u)t,
    G=t^6+(3/2)q(u)t^3+(3/8)q(u)^2,
    rho=-(3/4)q(u)^2 q'(u),                            (7.2)

with q a nonconstant polynomial. Conversely these formulas give the stated
Jacobian. For rho=kappa u^(a-1), every root of q is zero, so
q=lambda u^l with l>=1, and a=3l. This is a structural classification of
the monic even branch, not a census of examples and not the entire (4,6) case.

## 8. Calibration outside the old affine-deformation hypothesis

Set

    H=u, Z=u, D=1, ell=1,
    V=uc+1, W=uc^2+2c,
    F=W^2+V, G=W^3+(3/2)VW+(3/8)u.                    (8.1)

Then J(F,G)=-3u/8, and the leading coefficients are u^2,u^3: h=u is
nonsquare. The curve u=0 is noncontracted. In fact

    F(c,0)=4c^2+1, G(c,0)=8c^3+3c.

The field centering uses c+1/u, which is not a polynomial coordinate change.
Our proof nevertheless obtains u integral, with the degree-four equation
R4(u)=0 from (6.3) with ell=1.

This is not just the old CI affine-deformation test for the displayed F.
The top two rows of
`F_u=(alpha c+beta_1)F_c+gamma`
force alpha=1/(2u), beta_1=-1/(2u^2), whereas the remaining difference equals

    (4c^2u+c u^2+8c+u)/(2u^2),

which depends on c. The theorem does not require proving that no other target
change could enter an older class; it gives a direct polynomial certificate
without such a change. World novelty is not inferred from this calibration.

## 9. A further exclusion: the isolated linear odd term, monic case

This section removes one additional exact subcase of the remaining odd sector.
It uses polynomial coefficient regularity, so it must not be imported after
an arbitrary rational field centering with nonconstant h.

**Theorem 5.** Let F=t^4+p(u)t^2+q(u)t+r(u), with p,q,r in C[u], and let

    G=B0+epsilon t+eta,
    epsilon in C*, eta in C,

where B0 is (3.3). There is no such pair with J_(u,t)(F,G) a nonzero element
of C[u].

*Proof.* The t^2 and t coefficients in the Jacobian imply, for v=p^2-4r,

    k=qv-(4/3)epsilon p in C,
    l=v^2-8pq^2+(32/3)epsilon q in C.                  (9.1)

If q is constant, the first equation expresses p linearly in v. The second
is a nonzero monic quadratic equation in v with constant coefficients; hence
v,p,r are constant and J=0. This includes q=0.

For nonconstant q, eliminate p from (9.1), obtaining

    (v-3q^3/epsilon)^2=D(q),
    D(T)=9T^6/epsilon^2-6kT^2/epsilon
                         -(32/3)epsilon T+l.           (9.2)

The polynomial D is not a square in C[T]. Indeed any polynomial square root
would have degree three. Its zero T^5,T^4,T^3 coefficients force its quadratic,
linear and constant coefficients to vanish successively; its square would
then have no nonzero T-linear term, contradicting epsilon!=0.

A nonsquare polynomial of even degree over C has at least two distinct roots
of odd multiplicity. If D(q(u)) is a square, each polynomial q-r_i for such a
root must itself be a square up to a constant: polynomials corresponding to
different r_i are coprime, so odd valuations cannot cancel between them.
For two roots r_1!=r_2 this gives polynomial squares A^2=q-r_1 and
B^2=q-r_2 (absorb constant factors over C). Then

    (A-B)(A+B)=r_2-r_1 !=0.

Both factors are units in C[u], hence A,B and q are constant, a contradiction.
This proves Theorem 5. QED.

The proof is an all-degree polynomial obstruction, not a bounded Pluecker or
rank computation. Its failure for rational p,q,r is an explicit scope boundary.

## 10. An explicit surviving equation system, not a claimed source

For monic F, a polynomial centering in c depresses the quartic. After lawful
target changes eliminating the even F and F^(1/2) terms, Lemma 3 gives

    G=B0+alpha B5+gamma B3+epsilon t+eta,
    alpha,gamma,epsilon,eta in C,

    B5=t^5+(5/4)p t^3+(5/4)q t^2
              +(5r/4+5p^2/32)t+(5/16)pq,
    B3=t^3+(3/4)p t+(3/4)q.                            (10.1)

Theorem 2 handles alpha=gamma=epsilon=0. Theorem 5 handles
alpha=gamma=0, epsilon!=0. Thus a remaining monic quartic/sextic candidate
must have (alpha,gamma)!=(0,0). With v=p^2-4r, its exact positive-degree
Jacobian equations are that the following two polynomials are constant:

    I=24qv+10alpha p v+24gamma v-5alpha p^3
                         -20alpha q^2-12gamma p^2-32epsilon p,
    K=3v^2-24pq^2-5alpha p^2q-10alpha qv
                                  -24gamma pq+32epsilon q.     (10.2)

The constant coefficient must additionally satisfy

    32rho = -10alpha p' q^2-10alpha q'pq
       +5alpha r'p^2+40alpha r'r
       +6p'p^2q-24p'qr-24q'gamma q-24q'q^2
       +32r'epsilon+24r'gamma p.                       (10.3)

For the literal Keller chart, rho is a prescribed nonzero monomial (up to
the sign convention). This is a finite system of polynomial *identities in u*,
not a bounded-degree specification; p,q,r have arbitrary degrees. The checker
verifies that (10.2) is equivalent to the positive t-coefficients vanishing.
No solution with (alpha,gamma)!=(0,0) is claimed here, and neither is its
nonexistence. It is an exact smallest-degree residual inside the chart method.

A square but nonconstant h permits all three odd terms after field centering,
with p,q,r rational and possible poles at zeros of h. The polynomial theorem
in Section 9 does not close that case. Higher nondividing degree pairs and
the universal source-to-chart entrance remain outside all statements here.

## 11. Literal Route-A handoff and remaining unsupported implication

Retain the original polynomial source ring S=C[x,y], its Keller subring
R=C[P,Q], and its actual finite normalizer. Suppose the source supplies the
**literal** injective substitution already used in reviewed CI/RL:

    theta(c,u)=(u^(-q0), u^n(c-beta(u^-1))),
    q0,n>=1, beta in C[w],
    F=P o theta, G=Q o theta in C[u,c].                 (11.1)

The chain rule supplies a nonzero monomial Jacobian when (P,Q) is Keller.
If F,G satisfy Theorem 1 or 2, u is integral over C[F,G]. Then u^q0 is
integral over the normal image ring theta(S), while
`u^q0=theta(1/x)` lies in its fraction field. Normality would place 1/x in
C[x,y], a contradiction. This is the existing retained-reciprocal consumer,
reused with a new sufficient integrality hypothesis. It covers either
contracted or noncontracted boundary once (11.1) is actually supplied.

**What this does not prove.** Residue degree one and one missing prime do not
by themselves supply (11.1). No extension of a rational deck action across
exceptional parameters, algebraicity of that action, or equality of all
coordinate pole orders is established here. No trace-regularity theorem is
proved, and the two-trace endpoint is not triggered. The general Route-A
source class, unrestricted JC2, and other global source classes remain open.

The first new uncovered chart implication is not another scalar trace
containment: establish u-integrality (or a lawful actual-source exclusion)
for the nonzero fifth/third Magnus terms (10.1)--(10.3), and for the rational
square-leading analogues, without assuming a rational field change is a
polynomial source automorphism. Separately, a proof bypassing these chart
questions must still establish the original direct trace producer.

## 12. Evidence and decision

The attached exact checker verifies universal displayed identities and
resultants over Q, plus positive and mutated controls. It does not certify
independent review, source coverage, novelty, or Lean acceptance. No repository
gate was run in a checkout. The GitHub connection available to this run
exposed reads only; this packet was not remotely committed or pushed.

Decision: submit Theorems 1--2 and the RL application for fresh independent
reconstruction. Preserve Theorem 5 as a separate author claim. Do not alter
canonical green/red statuses before that review. Continue on the surviving
odd-sector equations or the direct source producer, not on the already
closed even/nonsquare sector.
