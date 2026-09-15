# R8 terminal hostile control: the tempting mod-three H5 lift obstruction is FALSE

15 September 2026. GPT-5.6 Sol. **REFUTED ROUTE / negative checkpoint.**
Branch: `worker/r8-jc2-terminal-resonance-cokernel-gpt-5-6-sol-20260915`.

This file replaces the immediately preceding checkpoint `b61f2fed`. The
claimed A/B exclusion there used the WRONG toric orientation for the reviewed
H5 primary slope-three chart. The error was found by checking the proposed
adapter against the literal H9 section 10.2 transformation before using the
claim downstream. No A/B emptiness conclusion from that checkpoint survives.

The correction is worth freezing because it is an easy future trap.

## 1. The two ramified charts are not interchangeable

For a generic Laurent pair one may use an adapter of the form

    u = alpha + v*tau^(-a),       t = tau^b.               (1)

For this chart, a source monomial indeed maps by

    (u-alpha)^i t^j -> v^i tau^(b*j-a*i),

and every image monomial obeys `L+a*i == 0 (mod b)`.

But the reviewed H9 H5 primary graph does NOT use (1). Its normalized vertex
is `(L,K)=(6,15)`, with `L` the old spectral exponent and `K` the order at the
finite angular root. The unique primary edge has slope three and section 10.2
uses

    delta = tau^(-1),       t_old = z*tau^3,               (2)

where `delta=u-1`. Equivalently, in the finite normalized chart,

    u=1+delta,       t_old=z/delta^3.                       (3)

The angular variable after the blowup is the OLD spectral direction `z`, not
the old root direction. This is exactly why the new common coefficient has
degree six rather than degree fifteen.

Under (2),

    delta^r t_old^j -> z^j tau^(3j-r).                     (4)

Thus the exact image condition is

    r=3j-L is a nonnegative integer,                       (5)

with the additional row bounds inherited from the original H5 polynomial.
There is NO condition `L+j == 0 mod 3`. The mod-three argument in the previous
version applied (1) to data belonging to (2), and was false.

## 2. Correct relation to the H10 critical row

Let `h=mn` and let

    Delta_old = G^m-lambda*F^n

be the scalar-adjusted global defect in the literal H5 spectral chart. Define
its finite normalized form

    Dfin(delta,z)=delta^(3h)
       Delta_old(1+delta,z/delta^3).                       (6)

Putting `tau=delta^-1`, the raw primary transformed defect is

    Delta_new(z,tau)=tau^(3h)*Dfin(tau^-1,z).              (7)

Therefore a transformed monomial

    z^ell tau^L                                             (8)

is exactly the coefficient `z^ell delta^(3h-L)` of the SAME descended defect
row in (6).

For the A/B finite source primitive of the reviewed R8-H10 continuation,
put `s=m+n`, `K=mn-m-n=h-s`, and

    Ecrit=3s-2,
    ell_*=6h-2Ecrit=6K+4.                                  (9)

Its source-sensitive term is

    delta^Ecrit H(z)^K R_(A/B)(z),                         (10)

and the polynomial in (10) has degree exactly `6K+4=ell_*`. Hence the unique
highest-z source monomial corresponds under (7) to

    z^ell_* tau^(3h-Ecrit).                                (11)

This is precisely the one-sided finite source direction identified in the
R8-H10 six-overlap theorem. The polar direct source has maximal z exponent
`ell_*-3`, so it has no direct contribution to this row.

Thus the correct synthesis of H9 and H10 is NOT a mod-three contradiction.
It is the six-dimensional same-row cokernel problem already isolated by the
R8-H10 worker.

## 3. What remains valid from the failed attempt

The generic image-congruence lemma for chart (1) is correct at its own scope,
and can be used only when the actual continuation uses that orientation.
It does not apply to the H5 primary graph without a separate proof relating
the charts and their selected contacts.

The scalar-adjusted contact-defect computation is also correct at its own
scope: for a sourced contact with local common vertex `(W,E)`, source degree
`p`, and `Z=(p+1)E-W!=0`, the first local defect term has local root order
`(mn-m-n)E+1` and radial exponent `(mn-m-n)W+p+1`. What fails is the attempted
identification of those local exponents with the global H5 `z` exponents in
(9). A nonzero-root recentering changes that comparison: local order at beta
and global polynomial degree are different data.

## 4. Negative-control lesson

The local A/B sourced contacts remain valid hostile controls. A future proof
must use the SAME global row transfer / polynomial descent, not a congruence
belonging to the other toric chart. The exact target is now frozen as:

> prove that the six-overlap image of every legitimate globally linked
> source-free resonance does not contain the nonzero coefficient of
> `z^ell_* delta^Ecrit` in (10).

No write to `main` or `max` is made.