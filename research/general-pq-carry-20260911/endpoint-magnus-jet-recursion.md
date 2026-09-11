# Nonlinear endpoint Magnus-jet recursion

11 September 2026. AUTHOR PROOF in the normalized signed-strip/Magnus setup;
independent review pending. This upgrades `endpoint-linear-modes.md` by showing
that the discrete endpoint directions are exactly the already fixed Magnus
columns. It is a structural theorem, not an unrestricted JC2 obstruction.

## 1. Exact hatted Magnus expansion

Let

    A(z,t)=t^(beta p)+...,
    B=(sum_r a_r A^(r/p))_+,                             (1)

where the nonnegative effective r include the fixed top coefficient a_q=1;
polynomial columns may be retained with their coefficients or normalized away
by the already recorded target shears. Negative powers have zero polynomial
part and do not contribute directly to B, although they remain in the tail
system.

Use

    x=z^beta,
    w=z^Delta t,
    Ahat=x^(pDelta) A(z,w/z^Delta),
    Bhat=x^(qDelta) B(z,w/z^Delta).                       (2)

For every nonnegative r put

    C_r=(A^(r/p))_+,
    Chat_r=x^(rDelta) C_r(z,w/z^Delta).                  (3)

The monic binomial recursion is homogeneous under (2), hence

    Chat_r=(Ahat^(r/p))_+.                               (4)

Therefore the polynomial target has the exact decomposition

    **Bhat=sum_(r>=0) a_r x^((q-r)Delta) Chat_r.**        (5)

This is an identity in C[x,w] on an actual source-descending branch, not merely
a leading-symbol statement.

## 2. Endpoint filtration

Assume

    Ahat(0,w)=H(w)^p.                                    (6)

Then

    Chat_r(0,w)=H(w)^r.                                  (7)

Fix k>=1 with q-k>=0 and split (5) as

    Bhat=Bhat_<k
         +a_(q-k)x^(kDelta) Chat_(q-k)
         +Bhat_>k,                                       (8)

where

    Bhat_<k=sum_(r>q-k) a_r x^((q-r)Delta)Chat_r,
    Bhat_>k=sum_(0<=r<q-k) a_r x^((q-r)Delta)Chat_r.

Every term of Bhat_>k is divisible by x^((k+1)Delta). Consequently

    [x^(kDelta)](Bhat-Bhat_<k)
       =a_(q-k) H^(q-k).                                 (9)

If the q-k column is absent or normalized to zero, the right side is zero.

Thus, after all columns that began earlier have been subtracted, the k-th
Delta-spaced endpoint jet has exactly one possible new fixed-power term, with
its already fixed Magnus coefficient.

## 3. No new endpoint constants

Equation (9) gives a nonlinear recursive interpretation of the linear mode
theorem. At an x-order not divisible by Delta, no new Magnus column starts, so
Bhat is determined entirely by the x-expansions of columns already active.
At x=kDelta, the only new term is

    a_(q-k)H^(q-k).                                      (10)

In particular the scalar multiplying the mode H^(q-k) is NOT an additional
endpoint parameter: it is the fixed global Magnus coefficient a_(q-k).

This is stronger than the linear ODE classification alone, which permitted an
unspecified scalar c_k. The ODE shows no other polynomial direction exists;
(9) identifies c_k with the fixed normalized data after earlier-column
contributions are removed.

## 4. Current p=6,q=9 consequence

The first positive lower column is r=8. It starts at

    x^Delta a_8 Chat_8,

with leading endpoint slice

    a_8 H^8.                                              (11)

The next columns start at 2Delta,3Delta,... according to q-r. Thus in the
Delta=7 shallow branch whose first A-remainder occurs at x^4, the order-four
B correction contains no new Magnus mode: it is completely determined by the
already active top q=9 column and is therefore composition-tangent, exactly as
`endpoint-linear-modes.md` predicts.

The first possible non-compositional endpoint contribution occurs at x^7 and
its new part is precisely

    a_8 H^8.                                              (12)

There is no free scalar to tune at that order.

## 5. Relation to the post-scalar constant ladder

The endpoint theorem concerns positive-x jets of the polynomial target Bhat.
The post-scalar theorem `source-character-constant-ladder.md` concerns deeper
negative Laurent-tail coefficients after the prescribed scalar. They are
compatible but distinct:

* endpoint x-jets acquire only the fixed Magnus columns (9);
* deeper tail blocks acquire at most one new COMPLEX integration constant per
  beta-block, in the constant-in-t carry coefficient.

Neither introduces arbitrary rational functions of the coefficient-field
variable.

## 6. Next target

The remaining endpoint problem is no longer to classify possible first-order
directions. It is to show that repeated insertion of the fixed modes (10),
together with original descent and the small approximate-root remainder, must
terminate in composition/degree reduction or contradict a marked endpoint.

For the current Delta=7 branch, the leading data through x^7 are finite:

    Rhat_4=c(w-kappa)^14,
    the x^4 B correction is composition-tangent,
    the first new fixed mode at x^7 is a_8 H^8.

Expanding the original descent condition at that order is the next finite
calculation. No terminal contradiction is asserted here.