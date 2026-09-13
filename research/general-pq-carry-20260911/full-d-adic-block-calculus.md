# Full D-adic block calculus for arbitrary approximate-root remainder

11 September 2026; reviewed 13 September. PROVED HERE at the displayed
universal algebraic scopes; see `finite-packet-and-suffix-independent-review.md`.
This removes the low-remainder restriction from the universal block compiler.
It is a structural theorem, not an unrestricted JC2 proof.

## 1. Finite D-adic compression of the complete remainder

Let A be monic of degree n=beta*p and let D be its unique monic approximate p-th root of degree beta. By the defining approximate-root cancellation,

    deg_t(A-D^p)<(p-1)beta.

Repeated monic Euclidean division by D therefore gives unique polynomials

    C_0,...,C_(p-2),       deg_t C_h<beta,

such that

    **A=D^p+sum_(h=0)^(p-2) C_h D^h.**                  (1)

There is no D^(p-1) digit. Thus the apparently large arbitrary remainder range is a finite state of p-1 coefficient polynomials, each of t-degree <beta.

The earlier low-remainder notation

    A=D^p+LD+E

is exactly the special case in which C_1=L, C_0=E and every C_h for h>=2 vanishes.

## 2. All-column multi-digit block rule

Retain the normalized Magnus series

    S=sum_(r<=q) a_r A^(r/p).

The upper bound q is finite, as in the actual Magnus packet. The convergence
and finite-influence estimate for its raw blocks is proved in section 5 of
`canonical-d-adic-tail-normal-form.md`; no unbounded positive-index sum is
being substituted into a Laurent completion.

For a multi-index nu=(nu_0,...,nu_(p-2)) in N^(p-1), put

    |nu|=sum_h nu_h.

Expanding (1), a contribution from column r and digit multiplicities nu is

    a_r * binom(r/p,|nu|) * multinomial(|nu|;nu_0,...,nu_(p-2))
      * prod_h C_h^(nu_h)
      * D^( r-sum_h (p-h)nu_h ).                         (2)

Hence it belongs to the numerator F_k of D^(-k) exactly when

    **k=sum_h (p-h)nu_h-r.**                             (3)

This is the complete arbitrary-remainder block compiler. No sparse support ansatz and no small remainder-degree hypothesis is used.

For the old two-digit state C_1=L,C_0=E, (3) becomes

    k=(p-1)i+p j-r,

recovering the previous compiler.

## 3. One generating function for every digit and block

Put z=D^(-1) formally and define

    W=z^(-p)+sum_(h=0)^(p-2) C_h z^(-h),

    G(z;C_0,...,C_(p-2))=sum_r a_r W^(r/p).               (4)

If

    G=sum_k F_k z^k,

then F_k is exactly the block numerator defined by (2)-(3).

This packages the complete approximate-root remainder, including every possible D-adic digit, into one Laurent generating function.

## 4. Multi-digit differential integrability

Since

    partial_(C_h) G=z^(-h) partial_(C_0)G,

coefficient extraction gives, for every integer k and every 0<=h<=p-2,

    **partial_(C_h) F_k = partial_(C_0) F_(k+h).**        (5)

More symmetrically, for any h,j,

    **partial_(C_h)F_k
       =partial_(C_j)F_(k+h-j)**                         (6)

whenever the displayed block index is interpreted in the same formal Laurent expansion.

Thus the earlier chain

    partial_L F_k=partial_E F_(k+1)

is only the h=1,j=0 slice of a (p-1)-direction integrability system.

Repeated derivatives give a complete mixed ladder: for a multi-index mu,

    partial_C^mu F_k

can be shifted to derivatives in any chosen digit by changing the block index by the corresponding sum of digit-index differences. This is an exact coefficient identity over the universal rational coefficient ring.

## 5. Weighted Euler equation

Let

    Rop=sum_r r a_r partial_(a_r)

act on Magnus coefficients. Because Rop G=p W partial_W G and

    z partial_z W=-p W+sum_h (p-h)C_h z^(-h),

one gets

    z partial_z G
      =-Rop G+sum_h (p-h) C_h partial_(C_h)G.             (7)

Therefore every block satisfies

    **(k+Rop)F_k
       =sum_(h=0)^(p-2)(p-h)C_h partial_(C_h)F_k.**       (8)

Equations (5)-(8) are the full-D-adic replacement for the previous two-variable differential skeleton.

## 6. Why this changes the proof programme

The full approximate-root range no longer requires separate remainder-degree campaigns. For fixed p,beta there are only

    p-1 digits C_h, each of degree <beta.

For the cheapest genuine (72,108) tuple

    (alpha,beta,p,q)=(4,5,8,12),

one has seven digits

    C_0,...,C_6,

and every digit has t-degree at most four. The complete n=40 scalar problem can therefore be organized blockwise in a finite state of seven degree-four polynomials rather than by a remainder whose degree may run through the entire interval below 35.

Likewise the true tuples with p=6 use five digits C_0,...,C_4, not an unbounded carry hierarchy.

The next theorem should combine this finite digit state with monic D-division: quotient extraction against D moves information between the C_h blocks, while (5)-(8) supply the integrability constraints before division. A termination theorem can now be formulated on a finite D-adic state for arbitrary admissible p,q.

## 7. Scope

This note does not assert that every digit state is realizable by an original Keller pair, nor that the block equations are inconsistent. It proves only the exact finite compression and universal identities. Original polynomial descent, fixed Magnus constants, source characters, the nonzero forced scalar, and endpoint conditions remain mandatory.

No historical novelty is claimed; the identity should be compared with the full approximate-root literature before publication.
