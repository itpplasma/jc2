# The full valuation algebra of the first nonmonic positive-jet survivor

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Originally derived against `main@65d72fbe` and resynchronized through `ab0a22d5`; before integration it was reconciled again against current `main@96256c37`. Preserve review163 and
`04-monic-key-contraction-and-positive-jet-survivor-luna-review.md`. The reviewed `06-global-euler-missing-sheet-identity.md` is preserved.
This is a new all-polynomial calculation for the nonmonic survivor in that
packet, not a repeat of its monic contraction proof. No JC2 closure is claimed.

## 1. The exact surviving valuation, with the original polynomial ring

Let B=C[x,y] and substitute

    x=z^-2,  y=z^-3+z+z^6 w.                                  (1)

Let v be the restriction of ord_z to Frac(B), and set

    A_v = {b in B : v(b)>=0}.

There is no hypothetical Keller pair assumed in the calculation below.
The source is the actual polynomial ring; (1) is an injective rational
substitution. The local volume is dx wedge dy=-2 z^3 dz wedge dw, so
this is the m=2,phi=z^-3+z chart from the monic-key packet.
If it is an actual missing prime dominating a finite target curve, its
transverse index must be e=4.

Define the following ORIGINAL SOURCE POLYNOMIALS:

    H=y^2-x^3-2x,             K=xH-1,
    L=xK^2,                  U=yK^3,
    V=yHK,                   W=yH^2.                          (2)

The expansions of the first two are exact:

    H=z^2+2z^3 w+2z^7 w+z^12 w^2,
    K=2z w+2z^5 w+z^10 w^2.

In particular their values and leading coefficients are

    (v(x),lc(x))=(-2,1),  (v(y),lc(y))=(-3,1),
    (v(H),lc(H))=(2,1),   (v(K),lc(K))=(1,2w).

The use of a generic residue variable w is essential. Specializing w to
zero before computing a valuation changes the problem.

## 2. Exact normal form for EVERY source polynomial

**Theorem 1.** A C-basis of B is

    x^i y^j H^ell K^h,
    i,ell,h>=0,  j in {0,1},  i*ell=0.                        (3)

For a nonzero linear combination in this basis, its v-value is the
minimum of the normal-monomial values

    -2i-3j+2ell+h.                                            (4)

No cancellation can raise this minimum.

**Proof of the basis.** Present B as

    C[x,y,H,K]/(y^2-H-x^3-2x, xH-1-K).

Eliminating H,K gives exactly C[x,y], so this presentation has no hidden
relations. In lexicographic order y>x>H>K, the two displayed leading
monomials are y^2 and xH. They are relatively prime, so their two defining
polynomials are a Groebner basis. The standard monomials are exactly (3).
This is also an elementary terminating division algorithm.

**Proof of exact valuation.** The leading term of (3), after (1), is

    z^(-2i-3j+2ell+h) (2w)^h.

Fix a value d and an exponent h. Parity in
2(ell-i)-3j=d-h determines j in {0,1}. It then determines ell-i;
i*ell=0 determines i and ell uniquely. Thus distinct normal monomials
of the same value and same h do not exist. For different h their leading
coefficients are distinct powers of the transcendental variable 2w and
are C-linearly independent. This proves the assertion for every finite
source polynomial, without any degree bound. QED.

This argument is different from the monic H argument in note04. Here the
constant leading coefficient of H is retained, and the nonmonic K is an
explicit extra basis variable; no illegal division by x is performed.

## 3. A finite exact presentation by generators of the surviving algebra

**Theorem 2.** The ENTIRE nonnegative valuation algebra is

    A_v = C[H,K,L,U,V,W] subset C[x,y].                        (5)

**Proof.** All six displayed polynomials have nonnegative value, so the
right side is contained in A_v. By Theorem 1, an element of A_v contains
only normal monomials of nonnegative value. Such a monomial can be
factored into the six generators as follows.

If ell=0 and j=0, its condition is h>=2i and it equals

    L^i K^(h-2i).

If ell=0 and j=1, its condition is h>=2i+3 and it equals

    L^i U K^(h-2i-3).

If i=0 and j=0, it is already H^ell K^h. For i=0,j=1,
nonnegative value is 2ell+h>=3. If ell=0 use U K^(h-3);
if ell=1 use V K^(h-1); and if ell>=2 use W H^(ell-2)K^h.
All exponents in these factorizations are nonnegative. QED.

This is not a finite-degree search. Equation (5) decides membership in
A_v for arbitrary polynomial degrees by reduction to (3).

Some exact relations, useful for implementations, are

    H L = K^2(1+K),
    H U = K^2 V,
    H V = K W,
    V L = (1+K)U,
    W^2 = H[(1+K)^3+2(1+K)H^2+H^4],
    W V = K[(1+K)^3+2(1+K)H^2+H^4],
    V^2 = (1+K)^2 L + H^3 K^2 + 2(1+K)H K^2.              (6)

Only (5) and the explicit embedding in C[x,y] are used as the algebra
presentation in the theorem. The list (6) is NOT asserted to be the full
kernel of a six-variable presentation without an elimination proof.

## 4. Boundary residue and associated graded are both completely regular

Taking the constant z coefficient maps A_v into C[w]. From (2),

    H,K,W -> 0,   V -> 2w,   L -> 4w^2,   U -> 8w^3.

Consequently its image is ALL of C[w], and the kernel I_E={v>0} has

    A_v/I_E = C[w].                                         (7)

For the valuation filtration F^d A_v={v>=d}, d>=0, one has the stronger
identity

    gr_v A_v = C[Wbar,Vbar],
    deg Wbar=1, deg Vbar=0.                                  (8)

Indeed the initial-term map embeds this graded ring into C[w,z], since
all substituted source polynomials are Laurent polynomials with
polynomial w coefficients. The initials of W and V are respectively
z and 2w, so they already generate the entire receiving ring. Injectivity
on each graded piece is built into the definition of valuation filtration.
This proves (8).

Thus finite generation of the valuation algebra, an affine-line residue
ring, and a polynomial associated graded ring ALL hold in this precise
positive-essential survivor. None of them alone supplies a Keller pair,
polynomial coordinates on Spec(A_v), or a contradiction. In particular,
a completed coordinate construction must not be mistaken for polynomial
coordinate recovery.

## 5. Why the earlier contraction does not simply extend to nonmonic K

Restrict the source polynomials to the curve H=0. There K=-1, hence

    L|_(H=0)=x,   U|_(H=0)=-y.                              (9)

Therefore the restriction A_v -> B/(H) is SURJECTIVE. The whole algebra
A_v does not contract this curve; its restrictions separate the full
embedded coordinate ring. A proposed extension of note04 claiming
A_v subset C+H B is false for this survivor.

Nor is the issue fixed by using K. At K=0, xH=1, and H and W recover
x=H^-1 and y=W H^-2 in the localized curve ring. This is not a legal
inversion in the whole source, but it further explains why the two
nonmonic/monic divisors cannot be discarded by the previous basis proof.
No statement that a selected pair of A_v elements is quasi-finite follows.
For example (H,K) still contracts H=0 and satisfies J(H,K)=-2yH.

## 6. Exact reduced mathematical target

For THIS valuation class, any hypothetical polynomial Keller pair regular
at the missing divisor would have to be TWO elements of the explicit
algebra (5) with

    J_(x,y)(P,Q)=1.                                        (10)

Conversely any such pair would satisfy the same nonnegative valuation
condition. To represent the desired MISSING PRIME, one must also require
that at least one residue Pbar(Vbar), Qbar(Vbar) is nonconstant. Without
that condition the auxiliary axis might be contracted; quasi-finiteness
on the original source does not prohibit contraction of an exceptional
curve outside it. This extra source-to-divisor condition is not assumed
to follow from (10).

We do not assume that (10) is impossible or that it has a solution.
The useful advance is replacing a nonmonic formal-jet ambiguity by an
exact all-degree source algebra, while rigorously eliminating the proposed
common-curve contraction shortcut. This permits the actual retained-prime
ideal and other boundary restrictions to be expressed in one concrete
ring. Merely taking the ideal generated by all pairwise Jacobians would
be weaker than finding or excluding a SINGLE pair; do not conflate them.

This is a subclass calculation, not a reduction of every positive jet to
(1). Its field-degree compatibility must also respect the global Euler
budget and low-sheet literature; see `heavy-missing-primes-and-classical-euler-adapter.md` and the reviewed `06-global-euler-missing-sheet-identity.md`.

## 7. Uniform completion for the entire phi=z^-3+z family

The same method handles ALL surviving transverse indices e>=4, not just
e=4. Put h=e-3>=1 and use

    x=z^-2, y=z^-3+z+z^(h+5) w.

The source polynomials H,K in (2) are unchanged. Their exact expansions are

    H=z^2+2z^(h+2)w+2z^(h+6)w+z^(2h+10)w^2,
    K=2z^h w+2z^(h+4)w+z^(2h+8)w^2.

Hence vH=2, vK=h, and the SAME standard basis (3) has exact values

    -2i-3j+2ell+h*q

when q is the exponent of K. The uniqueness proof with fixed q and value
is unchanged. Write A_h for the nonnegative valuation subring.

**Theorem 3 (all e>=4).** The following are explicit finite generating
sets of the ENTIRE A_h:

- h=1: H,K,xK^2,yK^3,yHK,yH^2, as already proved.
- h=2: H,K,xK,yK^2,yHK,yH^2.
- h>=3: H,yH^2; all x^i K for 0<=i<=floor(h/2); all x^i yK for
  0<=i<=floor((h-3)/2); and, when h is odd, also x^h K^2.

These sets are not claimed minimal.

**Proof.** For ell=0,j=0, the exponent condition is 2i<=hq. When h=2d
is even, distribute i among q factors x^a K with 0<=a<=d. When h=2d+1
is odd, first remove r=max(0,i-dq) copies of x^h K^2; the condition gives
r<=floor(q/2), and the remaining exponent is nonnegative and at most
d(q-2r). It is distributed among the remaining q-2r factors as above.

For ell=0,j=1, one has 2i+3<=hq. For h=1 or 2, factor respectively
yK^3 or yK^2 and use the j=0 case. For h>=3 choose

    i0=max(0, i-floor(h(q-1)/2)).

The displayed inequality gives 0<=i0<=floor((h-3)/2). Factoring x^i0 yK
leaves a j=0 monomial handled above. Necessarily q>=1 here.

For i=0,ell>0,j=1, ell>=2 is handled by yH^2. If ell=1, the condition
forces q>=1: use yHK for h<=2 and H*(yK) for h>=3. All remaining cases
are products of H,K. This proves the claimed all-degree generating sets.

For EVERY h the residue ring is C[w] and gr_v A_h is a polynomial ring
with one degree-zero and one degree-one generator. The degree-one initial
is always that of W=yH^2, namely z. A source polynomial with initial 2w
is yHK if h=1; x^(h/2)K if h is even; and x^((h-3)/2)yK if h>=3 is odd.
Their initials and z generate C[w,z], proving the assertion as in (8).

Finally A_h -> B/(H) remains onto for every h. For h=1 use (9); for h=2
use xK and yK^2; and for h>=3 use xK and yK. Since K=-1 modulo H,
these recover x,y up to nonzero signs. QED.

Thus the whole fixed two-term family is now separated into the e<=3
monic-contraction exclusion already in note04 and explicit all-degree
nonmonic algebras for e>=4. Every algebra in the latter family has a full
affine-line residue ring and polynomial associated graded, so these facts
cannot by themselves supply the missing obstruction. If the chart comes
from an actual missing Keller prime, note08 further requires N>=e+3.
That degree restriction uses the global source and is not a condition
for existence of the abstract valuation algebra.

## 8. Controls and evidence

- The note04 survivor is exactly (1), not a nearby generic family.
- The polynomial non-Keller endpoint controls are not excluded by (5),
  because (5) describes one specified valuation and imposes no J=1 claim.
- Localized Jacobian-one targets need not lie in C[x,y], so they need not
  lie in this six-generator algebra. No contradiction is inferred for them.
- A polynomial automorphism cannot have both coordinates in A_v: its
  polynomial inverse would put x in A_v, contradicting v(x)=-2.

The proofs above are author proofs, not an independent Luna review.
A small direct symbolic verification checks (6), the leading terms and
J(H,K); it is supplemental, not proof of the universal basis claim.
The fresh review obligation is the exact normal-monomial basis,
no-cancellation argument, six factorizations, and the distinction between
associated-graded coordinates and actual polynomial coordinates.
No full repository gate was executed and no remote push is represented
as completed by this note's local patch generation.
