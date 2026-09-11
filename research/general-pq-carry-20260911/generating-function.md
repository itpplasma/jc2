# Universal generating function for the block recursion

11 September 2026. AUTHOR PROOF; independent review pending. This note records
an exact p,q-independent structure behind the block compiler. It is not a
claim of scalar-tail emptiness or original JC2.

## 1. One Laurent series generates every block

Let

    A=D^p+LD+E

and retain the effective normalized Magnus columns

    S=sum_r a_r A^(r/p).

Introduce a formal variable z=D^(-1). Then

    G(z;L,E)
      =sum_r a_r z^(-r)(1+L z^(p-1)+E z^p)^(r/p)
      =sum_r a_r (z^(-p)+L z^(-1)+E)^(r/p).              (1)

If

    G=sum_k F_k z^k,

then F_k is exactly the numerator of the D^(-k) block used throughout the
carry packets. Expanding (1) gives

    k=(p-1)i+p j-r

for a monomial L^i E^j from column r, recovering the block compiler without
any sparse-support assumption.

## 2. Differential chain

Put

    W=z^(-p)+L z^(-1)+E.

Since

    partial_L G=z^(-1) partial_E G,

coefficient extraction gives, for every integer k,

    partial_L F_k=partial_E F_(k+1).                      (2)

This rederives the separately proved differential-chain theorem and shows it
is an integrability identity of one generating function, not a sequence of
coincidental coefficient cancellations.

## 3. Weighted Euler equation

Let

    Rop=sum_r r a_r partial_(a_r)

act only on the Magnus coefficients. Because

    Rop G=p W partial_W G,

and

    z partial_z W=-p z^(-p)-L z^(-1),

one obtains

    z partial_z G
      =-Rop G+(p-1)L partial_L G+pE partial_E G.          (3)

Therefore each block satisfies

    (k+Rop)F_k
       =(p-1)L partial_L F_k+pE partial_E F_k.            (4)

Equation (4) is the exact weighted homogeneity relation corresponding to the
block number. Together, (2) and (4) give a closed differential skeleton for
the universal blocks before any division by the actual polynomial D.

## 4. Relation to the universal F_p syzygy

For k=1 the block arithmetic plus omission of polynomial columns integrates
the differential skeleton to the exact boundary identity

    F_p=-(L/p)F_1.

The direct termwise proof in `proof.md` remains the proof used for that
identity; (1)-(4) explain why such relations are natural and provide the
correct language for searching for their higher analogues.

## 5. What this changes strategically

The detailed 6,9 proof is still special because, for p=2d,q=3d, the fixed
A^(3/2) quadratic chain enters blocks d-2,d-1,d. Thus d=3 and d=4 cross
polynomial-part thresholds at different block numbers. However the object
that must be generalized is now explicit:

    universal block Laurent series G
       + Euclidean polynomial-part extraction against D.

The next general theorem should describe how the quotient/remainder operation
on consecutive F_k interacts with (2)-(4). That would be a genuinely
p,q-indexed carry recursion; copying the hard-coded 6,9 five-block equations
would not.

The completed modular pattern campaign is consistent with this picture but is
not used as proof. Its observed order skeleton is a conjecture-mining guide to
which F_k first enter each quotient level. The recorded refutation of the
"actual first order" leading-degree proxy remains binding: (1) is an expansion
in powers of D^(-1), and a negative D-power can have an earlier Laurent tail
than its leading t-degree suggests.

No historical novelty is claimed, and no transfer from this auxiliary block
series to the finite Keller normalization is asserted here.
