# Monic polynomial obstruction and a surviving positive jet

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Starting main: `6f1c04967a4f6d7559fb0274e7b0722cbb924b13`.
Resynchronized before writing: `a11e09b89656a7c20618d36bcd59c54a87e0d917`.
Concurrent notes 02--03 and the new Y1/Y3--Y7 evidence were preserved.
This note adds a polynomial-source exclusion and a negative interpolation
result. It does not prove JC2, endpoint contraction for all positive jets,
or that the final survivor admits a polynomial Keller realization.

## 1. Input audit and one fixed source

Fix the original ring B=C[x,y], and the injective substitution

    x=z^-m, y=phi(z)+z^k w, k=m+e, m,e>=1.                 (1)

Here phi is a finite Laurent polynomial with exponents <k. Let v be
ord_z and A_v={f in B:v(f)>=0}. Every substituted f is a finite Laurent
polynomial with coefficients in C[w]. Thus v(f)>=0 means that EVERY
negative coefficient vanishes identically before setting w=0.

The nonpositive-jet contraction in SG note156 is correct under (1): if
phi is in C[z^-1], P,Q in A_v specialize to constants, and the polynomial
curve (t^m,phi(t^-1)) has nonzero tangent at t=1. A nonzero constant
Jacobian cannot annihilate that tangent. In fact quasi-finiteness suffices.
This is an applicability audit, not another independent review of note156.

The reviewed Y2 endpoint does not itself give (1) as a local isomorphism
at q. The generic normal form and c_m=0 remain dependencies at their
recorded evidence status. Concurrent note02 proposes an algebraic cover
reaching q; the theorems below do not need or certify its special-point
extension. All calculations use the SAME x,y and v in (1).

## 2. Three mechanisms and their verdicts

### A. The full Jacobian on the central source curve

Write p(z)=P(z^-m,phi(z)), q(z)=Q(z^-m,phi(z)), and

    a(z)=z^k P_y(z^-m,phi(z)),
    b(z)=z^k Q_y(z^-m,phi(z)).

If P,Q belong to A_v, all four are in C[z]. The chain rule for J(P,Q)=1
gives the exact relation

    p' b-q' a=-m z^(e-1).                                 (2)

Thus gcd(p',q') can have no nonzero root and has order at most e-1 at
zero. This is consistent with the stronger horizontal normalization
restrictions already derived in concurrent note03; it is not claimed as
a second discovery of them.

As a standalone mechanism (2) fails: p=-(m/e)z^e, q=0, a=0, b=1 satisfy
it for EVERY allowed phi. They come from the exact polynomial chart map
(-(m/e)z^e,w), whose Jacobian is -m z^(e-1). What is missing is simultaneous
membership of those two chart functions in B. The original-source
polynomial lifting step cannot be dropped. Verdict: retain (2) as a
necessary identity; its autonomous obstruction is falsified.

### B. Primitive descent on the central curve

Let phi have a positive exponent, and put d=gcd(m,{r:c_r!=0}), t=z^d,

    R_phi=C[z^-m,phi(z)] subset C[t,t^-1].

**Lemma 1 (principal-part surjectivity on this curve).** The map

    R_phi -> C[t,t^-1]/C[t]                               (3)

is onto. Consequently, once c_m=0, specialization of the polynomial
primitive requirement supplies NO further principal-part obstruction.

**Proof.** The field of R_phi is C(t): inside the cyclic extension
C(z)/C(z^m), the subgroup fixing phi consists exactly of the d-th roots
of unity. Its normalization is C[t,t^-1]. Indeed the two generators have
poles collectively at both 0 and infinity, and nowhere else on P1_t;
the finite normalization of their affine image therefore removes exactly
those two points. This also follows from the explicit integrality
argument in concurrent note03.

Choose a nonzero conductor element h(t) with h(0)!=0 and
h C[t,t^-1] subset R_phi. Such h exists because normalization of an
affine curve is finite; multiplying a Laurent conductor generator by a
power of the unit t gives this form. For any Laurent polynomial f, t is
invertible modulo h, so choose q in C[t] with q=-f modulo h. Then
f+q lies in R_phi and has the same class in (3). QED.

In particular the negative part of the primitive of x dy is

    B_phi=sum_(r<m) r c_r/(r-m) z^(r-m),                  (4)

with the r=m term absent. Its exponents are multiples of d, so Lemma 1
realizes (4) as the principal part of some polynomial in the source
coordinates, RESTRICTED TO w=0. A correction of degree <deg h suffices.

This does not solve the generic divisorial requirement: that same source
polynomial can acquire additional negative terms involving w. Nor does
it prove dR_0=Q dP+x dy on the whole source. Verdict: the central-curve
principal-part obstruction is falsified; transverse polynomial membership
and the exact global identity remain available mechanisms.

### C. A monic polynomial with nonconstant boundary residue

Suppose also that v(y)=-n<0, its leading coefficient is c!=0, and
gcd(m,n)=1. Seek a source polynomial H, MONIC of y-degree m, with

    H(z^-m,phi+z^k w)=z^a(theta(w)+higher z terms),         (5)

where theta is a nonconstant polynomial. This is a check on one actual
source polynomial, not an assumed finiteness/trace adapter.

**Theorem 2 (monic polynomial contraction).** Under these hypotheses,

    A_v subset C+H B.                                    (6)

In particular J(P,Q) is divisible by H for every P,Q in A_v. No
quasi-finite polynomial map with both components in A_v exists.

**Proof.** Since H is monic of y-degree m, B has the unique C-basis

    x^i y^j H^ell, i,ell>=0, 0<=j<m.

The value and leading coefficient of this monomial are

    -m i-n j+a ell,       c^j theta(w)^ell.               (7)

For a fixed value and a fixed ell there is at most one pair (i,j):
coprimality and 0<=j<m force j, then i. Contributions with different
ell cannot cancel because distinct powers of the nonconstant theta are
linearly independent over C. Thus the value of every source polynomial
is EXACTLY the minimum of its normal-monomial values in (7).

For ell=0 every monomial other than 1 has negative value. Hence an
element of A_v has constant remainder on division by H, proving (6).
Writing P=P_0+H U and Q=Q_0+H V gives explicitly

    J(P,Q)=H[U J(H,V)+V J(U,H)+H J(U,V)].                 (8)

The nonconstant H cannot divide a nonzero constant. Moreover V(H) is a
nonempty curve contracted by (P,Q), contradicting quasi-finiteness. QED.

If a<0 the proof gives A_v=C; if a=0 it gives A_v=C[H]. No assumption
that H is irreducible, theta is linear, or theta has no zero is needed.
This is a theorem about all source polynomials, with no degree bound.

Verdict: survives. It couples the valuation to division by a GLOBAL
monic polynomial and rules out a positive-jet class not excluded merely
by the absence of positive coefficients.

## 3. Explicit all-parameter positive-jet exclusion

Take m>=2,n>=1 with gcd(m,n)=1, c,d in C*, and

    phi=c z^-n+d z^r,  1<=r<k=m+e, r!=m, m divides n+r.
    L=(n+r)/m, j_0=floor(n/L), s=m[(j_0+1)L-n]>0.

Define the GLOBAL monic polynomial

    H=y^m-sum_(j=0)^(j_0) binom(m,j)c^(m-j)d^j x^(n-jL).

All displayed x exponents are nonnegative. The remaining part of phi^m
has first exponent s and a nonzero coefficient. The first w term in H
has exponent a=k-(m-1)n and coefficient m c^(m-1)w. Terms involving
w^ell, ell>=2, start strictly later by (ell-1)(k+n).

**Corollary 3.** If

    k-(m-1)n <= s,                                       (9)

no polynomial Keller pair, or even quasi-finite polynomial pair, is
regular at this valuation. At equality theta is a nonzero constant plus
m c^(m-1)w; below equality it is m c^(m-1)w. Both satisfy Theorem 2.

Thus an actual missing divisor with this two-term jet must satisfy the
strict bound e>(m-1)n+s-m. This is a valuation-class restriction, not a
bound on all possible jets or an assertion that the complementary class
is realizable by a Keller pair.

For example m=2,n=3,r=1,c=d=1 gives

    H=y^2-x^3-2x, s=2, a=e-1.

Every e=1,2,3 is excluded, despite the positive essential coefficient
of z. The equality case e=3 is included even at theta(w)=1+2w=0,
because the argument uses the generic polynomial coefficient in w.

## 4. Exact survivor and controls

At m=2,n=3,r=1,e=4 the same formal chart gives

    x=z^-2, y=z^-3+z+z^6 w,
    H=z^2+2z^3w+2z^7w+z^12w^2,
    K=xH-1=2zw+2z^5w+z^10w^2.                            (10)

H has positive value with CONSTANT leading coefficient. K has
nonconstant leading coefficient but is NOT monic in y: its leading
coefficient is x. Thus neither satisfies Theorem 2's full premises.
H,K are algebraically independent, so A_v has transcendence degree two.
Their own map is not quasi-finite (H=0 is contracted), and
J(H,K)=-2yH is not constant.

The same polynomial R_0=(3/5)xy-(8/5)yH has generic divisorial principal
part (3/5)z^-5-z^-1, exactly (4). Therefore this survivor also passes
the primitive principal-part requirement; no exact global potential or
Keller pair has been constructed. It demonstrates the next obstruction,
not a counterexample to Corollary 3.

| Mandatory control | Mechanism A | Mechanism B | Mechanism C |
| --- | --- | --- | --- |
| Note156 polynomial degree-12 control | Full J=1 premise fails. | Positive central curves permit interpolation. | Displayed branches have the other coordinate bounded/vanishing; n>0 fails. |
| Localized J=1 node family | Exact chart identity can hold. | Nonpositive central jet is outside Lemma 1. | Rational target functions are not elements of B; polynomial divisibility cannot be applied to them. |
| P=x^r y^s-y coherent shadows | Finite-depth identities are not (2) from an exact mate. | No new obstruction to the formal shadows. | No asserted monic H adapter; their no-mate result remains separate. |
| F_m=(x,xy^m+y) | Nonconstant Jacobian. | Escaping positive monomial section is compatible. | One escaping coordinate has a positive, not negative, companion order. |
| G_N=(xy,y^N) | Non-Keller. | Does not supply a Keller primitive. | Contracted curves are permitted: quasi-finiteness is absent. |
| Cyclic/separate-cyclic, node/cusp, unibranch germs | Local volume identities alone permit the formal map in A. | No whole-source conductor adapter is supplied. | No global monic source basis is supplied; no local model is excluded by assumption. |
| B_* and boundary-unit controls | Missing global J=1 polynomial-plane premises retained. | No claim of global divisorial exactness. | Localizations, or the non-Keller source map, do not supply the theorem's complete input. |
| Polynomial automorphisms | Identity is respected. | No missing curve is inferred. | Cannot have both components regular at a valuation satisfying Theorem 2. |

## 5. First unsupported implication and finite Luna handoff

The first missing implication for universal use of Theorem 2 is exactly:

    Every surviving actual Keller missing valuation, after legal
    polynomial source changes, admits the monic H and coprime polar
    orders required in (5).

No proof is given. Nonmonic K in (10), nonnegative companion-coordinate
orders, multiple Puiseux pairs, and constant leading residues survive.
No source-labelled filling quotient is claimed. Finite special endpoints,
cusps, infinity relations and other missing primes were not discarded;
the theorem applies at any one qualifying generic prime and supplies no
universal argument that such a prime must occur.

Finite review tasks: check the monic division basis and no-cancellation
argument; independently expand Corollary 3 including a=s; replay (10),
J(H,K) and the stated principal part of R_0; verify that Lemma 1 claims
only w=0 interpolation, not divisorial or global primitive exactness.
An all-degree proof is supplied above; finite parameter checks supplement
it and must not be reported as universal certification. No CAS or gate
receipt is claimed by this author. The controller owns execution and
integration; PLAN and the canonical graph are unchanged by this note.

**Verdict: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.**
