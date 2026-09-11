# Universal discrete endpoint modes from the full Jacobian equation

11 September 2026. AUTHOR PROOF; independent review pending. This theorem is
p,q-independent once an endpoint has exact common-root form

    A_0=H^p, B_0=H^q.

It classifies the FIRST x-correction to that endpoint. It is not by itself an
unrestricted JC2 obstruction.

## 1. Full hatted Jacobian equation

In the signed-strip chart the original Jacobian equation has the form

    x(A_x B_w-A_w B_x)
      +Delta(q A_w B-p A B_w)
       =c x^(Delta*(p+q)).                                (1)

Assume at x=0

    A(0,w)=H(w)^p,
    B(0,w)=H(w)^q,                                       (2)

with H nonconstant. Let r>=1 be the first x-order at which the pair departs
from (2), after any common lower corrections already included in H(x,w):

    A=H(x,w)^p+x^r a(w)+O(x^(r+1)),
    B=H(x,w)^q+x^r b(w)+O(x^(r+1)),                       (3)

where H(0,w)=H(w), and at least one of a,b is nonzero. For the leading-x
calculation only H(0,w) matters: terms containing H_x together with a or b
start one x-order later because of the explicit x in the first Jacobian term.

Assume

    r<Delta(p+q),                                        (4)

so the x^r coefficient on the right of (1) is zero.

## 2. Composition defect and its ODE

Define the linear composition defect

    Phi=p b-q H^(q-p) a.                                 (5)

Then the x^r coefficient of (1) is

    -H^(p-1)[Delta H Phi'+(r-qDelta)H'Phi].              (6)

Consequently

    Delta H Phi'+(r-qDelta)H'Phi=0.                      (7)

Proof. The x-multiplied ordinary Jacobian contributes

    r H^(p-1)H'[qH^(q-p)a-pb]
      =-r H^(p-1)H'Phi.

The linear part of the second term is

    Delta[q a'H^q+pq H^(p-1)H'b
          -pq aH^(q-1)H'-pH^p b'].

Substituting p b=Phi+qH^(q-p)a reduces this exactly to

    -Delta H^(p-1)(H Phi'-qH'Phi).

Quadratic a,b terms start at x^(2r). This proves (6)-(7).

## 3. Complete polynomial classification

If Phi=0, the correction is tangent to the composition locus:

    p b=qH^(q-p)a.                                       (8)

Suppose Phi is nonzero. Equation (7) implies in the rational function field

    (Phi/H^(q-r/Delta))'=0.                              (9)

Equivalently, comparing degrees at infinity already gives

    deg Phi=deg(H)*(q-r/Delta).                          (10)

In the residual signed-strip setting deg H=beta and

    gcd(Delta,beta)=gcd(beta-alpha,beta)=1.              (11)

Since deg Phi is an integer, (10)-(11) force

    Delta divides r.                                     (12)

Write

    r=k Delta.                                           (13)

Equation (9) then integrates inside C(w):

    Phi=c_k H^(q-k),          c_k in C.                  (14)

Polynomiality forces

    1<=k<=q.                                              (15)

For q<k<p+q, a nonzero polynomial Phi would require a negative power of H,
so only the tangent alternative (8) is possible.

**Endpoint-mode theorem.** Before the forced Jacobian order
Delta(p+q), the first non-compositional x-correction can occur only at

    r=Delta,2Delta,...,qDelta,                            (16)

and at r=kDelta its defect is a single scalar multiple of

    H^(q-k).                                             (17)

There are no additional polynomial linear modes.

## 4. Relation to fixed Magnus columns

The modes (17) are exactly the powers expected from the normalized Magnus
expansion. At the endpoint A=H^p, a lower column A^(j/p) specializes to H^j.
The mode H^(q-k) occurs at the x-shift kDelta dictated by the source-root
rescaling. Thus the full original Jacobian equation independently recovers the
same discrete family of endpoint directions:

    composition tangent + fixed-power Magnus modes.      (18)

This does NOT prove that the scalar c_k in (14) equals a particular stored
Magnus coefficient without matching the complete normalized expansion; it
proves that no other first-order polynomial direction is available.

## 5. Current p=6,q=9 endpoint

Here

    Phi=6b-9H^3a=3(2b-3H^3a).

Up to the harmless factor three, the theorem gives the equation already found
in the beta=9 endpoint calculation:

    Delta H Phi'+(r-9Delta)H'Phi=0.

A nonzero defect at r=kDelta is therefore

    Phi=c_k H^(9-k),      1<=k<=9.                       (19)

In particular every correction order r not divisible by Delta is forced to be
composition-tangent. This is compatible with the current zero-end remainder
and root-correction divisibility results.

## 6. Scope and next use

The theorem classifies only the first correction relative to the already chosen
common endpoint root. After a nonzero earlier correction, higher orders acquire
nonlinear forcing from previous slices and require a recursive version of (7).

A promising next theorem is to subtract the finitely many fixed Magnus modes
(17) successively and prove that the remaining endpoint jet stays tangent to
the composition locus until original descent or the forced scalar produces a
contradiction. Such a result would connect the universal block/ladder structure
to the actual polynomial endpoint rather than merely to the normalized tail
matrix.

No such nonlinear termination theorem is asserted here.