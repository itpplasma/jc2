# Early zero-end remainder slices vanish by marked multiplicity

11 September 2026. AUTHOR PROOF conditional on the signed-strip original-descent
statement and the exact zero-end sixth-power result. Independent review pending.
This is an endpoint divisibility lemma, not a sector exclusion or unrestricted
JC2 proof.

## 1. Setup

Keep the current

    p=6, beta=9, s=7, Delta=beta-alpha,

signed-strip chart. Put

    u=w-kappa,
    Ahat=Dhat^6+Rhat,
    deg_w Rhat<=16.

The exact zero-end argument gives

    H(w):=Dhat(0,w),
    H divisible by u^Delta,
    Rhat(0,w)=0.                                         (1)

Original polynomial descent gives, for the x^r slice A_r(w) of Ahat,

    u^max(6Delta-r,0) divides A_r(w).                    (2)

Write

    Dhat=H+sum_(r>=1) D_r(w)x^r,
    Rhat=sum_(r>=0) R_r(w)x^r.                           (3)

## 2. Multiplicity in the sixth power

Fix 1<=r<=5. Every monomial contributing to [x^r]Dhat^6 is a product of six
slices D_(r_1)...D_(r_6) with

    r_1+...+r_6=r.

At most r of the indices r_i can be positive. Hence at least 6-r factors are
D_0=H. Therefore

    u^((6-r)Delta) divides [x^r]Dhat^6.                  (4)

For Delta>=1,

    6Delta-r >= (6-r)Delta                               (5)

because their difference is r(Delta-1). Thus (2) also implies

    u^((6-r)Delta) divides A_r.                          (6)

Subtracting the two slices in Ahat=Dhat^6+Rhat gives

    u^((6-r)Delta) divides R_r,        1<=r<=5.           (7)

No information about the unknown positive-x slices D_r is required beyond the
number of unavoidable H factors in each sixth-power monomial.

## 3. Degree sixteen forces actual x-slice vanishing

Every R_r has w-degree at most sixteen. Consequently

    (6-r)Delta>16  =>  R_r=0.                            (8)

Together with R_0=0 from (1), let

    q(Delta)=1+max({r in {1,...,5} : (6-r)Delta>16} union {0}).

Then

    x^q(Delta) divides Rhat.                              (9)

For the beta=9 coprime possibilities Delta=9-alpha one obtains

    Delta :  1  2  4  5  7  8
    q     :  1  1  2  3  4  4.                          (10)

(The excluded values Delta=3,6 correspond to non-coprime alpha.)

## 4. Propagation through monic Euclidean division

The decomposition

    Rhat=Lhat Dhat+Ehat

is monic division in w over C[x]. Division is C[x]-linear, so (9) implies

    x^q | Lhat,
    x^q | Ehat.                                          (11)

The quotient chain consequently has the baseline divisibilities

    x^(2q) | Pihat,
    x^(3q) | Nhat,
    x^(4q) | Qhat,
    x^(4q) | R3hat.                                      (12)

The valid first-five relation may strengthen these bounds further; for example
`zero-end-tail-boost.md` proves x^(4Delta+2)|Nhat and
x^(4Delta+3)|Qhat,R3hat. Equation (12) is independent of that tail equation and
comes solely from original descent plus the small remainder degree.

## 5. Interaction with the root-correction dichotomy

Let a=ord_x Lhat. Equation (11) gives

    a>=q(Delta).                                         (13)

The separately proved root-correction dichotomy states

    either a>=ceil((3Delta+1)/2),
    or the first nonzero x-slice of Lhat has w-degree<=5. (14)

Thus the shallow branch is now constrained simultaneously in x-order and
w-degree. At the actual beta=9 endpoint the pairs of lower bounds are

    Delta=1 : a>=1,
    Delta=2 : a>=1,
    Delta=4 : a>=2,
    Delta=5 : a>=3,
    Delta=7 : a>=4,
    Delta=8 : a>=4,                                      (15)

unless the stronger first alternative of (14) applies.

## 6. Scope and next use

This argument does not prove that Dhat itself satisfies the original descent
condition with exponent Delta; no such unsupported root-descent statement is
used. It exploits only the unavoidable powers of H in the coefficient of
Dhat^6 and the global bound deg_w Rhat<=16.

The next endpoint step is to combine (11)-(15) with the marked factor

    H=(w-kappa)^Delta J(w),      deg J=alpha,

and the full Jacobian/first-five equations. In particular the remaining shallow
case has a first Lhat slice of degree at most five and begins no earlier than
(15). No terminal contradiction is claimed here.