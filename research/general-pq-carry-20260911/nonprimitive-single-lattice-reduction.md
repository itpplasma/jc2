# A single arithmetic lattice controls nonprimitive endpoints — conditional only

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This combines `nonprimitive-endpoint-mode-lattice.md` and
`nonprimitive-endpoint-order-resonances.md`. The arithmetic identity in
Section 1 is retained, but the positive-mode conclusions in Sections 2 and 6
are suspended: the cited endpoint lattice is not established for polynomial
parts. See `nonprimitive-positive-part-countercontrol.md`.

## 1. Arithmetic identity

Keep

    G=J^e,
    deg G=beta*d,
    Delta=beta-alpha,
    gcd(alpha,beta)=1.                                  (1)

Since J is a polynomial,

    **e | beta*d.**                                      (2)

Also

    gcd(beta,Delta)=gcd(beta,alpha)=1.                   (3)

We claim

    **gcd(d*Delta,e)=gcd(d,e).**                         (4)

Proof prime by prime. Let l be a prime.

- If `l` does not divide Delta, multiplying d by Delta does not change the l-adic gcd with e.
- If `l|Delta`, then `l` does not divide beta by (3). From (2), every l-adic factor of e already occurs in d. Therefore

      v_l(e)<=v_l(d),

  so both gcds in (4) have l-adic valuation `v_l(e)`.

This proves (4).

Put

    c=gcd(d,e),
    d=c*d0.                                              (5)

Then the order-lattice quantity from the endpoint-resonance theorem is

    delta0=(d*Delta)/gcd(d*Delta,e)
          =d0*Delta.                                     (6)

Thus the positive-mode lattice and endpoint-order lattice have the same primitive spacing d0, with the order lattice multiplied only by Delta.

## 2. Positive modes — formerly claimed, not established

The retracted `nonprimitive-endpoint-mode-lattice.md` had given the eligible
positive indices

    r_index in d0*Z.

The former bookkeeping claimed that below `q=3d=3c*d0`, after removing the A
shear at `2d` and the translated `r=d` slot, there are at most

    **3c-3**                                             (7)

potential genuine lower positive slots.

For c=1 the formerly advertised set is empty, but that support conclusion is
not currently available.

## 3. Unique N,Q endpoint resonances depend only on c

The resonance theorem requires

    delta<rho<=3delta/2,
    delta0|rho,

where `delta=d*Delta=c*d0*Delta=c*delta0`.

Hence

    rho=m*delta0,

with the integer m satisfying

    **c<m<=3c/2.**                                       (8)

The number of such integers is

    **floor(c/2).**                                      (9)

For c=1 the set was claimed to be empty, but that conclusion is not currently
available.

## 4. Unique H,R endpoint resonances depend only on c

Likewise

    3delta<a<4delta,
    delta0|a

becomes

    a=k*delta0,

with

    **3c<k<4c.**                                         (10)

There are exactly

    **c-1**                                              (11)

such integers.

Again the count is conditional on the square-core positive-part hypothesis;
it is not an unconditional nonprimitive closure.

## 5. Delayed orders

The delayed-order theorem leaves the finite N,Q resonance set (8), together with the possible scalar order

    3rho=5delta.                                         (12)

The latter exists only when `5c*delta0/3` is integral. Thus even the delayed branch has no continuous order freedom.

## 6. Conditional structural consequence

If the missing positive-support theorem were repaired, the nonprimitive branch
would be stratified by the single divisor

    **c=gcd(d,e) | d.**                                  (13)

Conditionally, for fixed c:

- at most `3c-3` extra positive endpoint modes;
- at most `floor(c/2)` unique N,Q resonance orders;
- exactly `c-1` unique H,R resonance orders;
- balances plus the one constant-tail/scalar-order mechanism already present in the primitive theory.

The factors of e which are coprime to d change the multiplicities of G, but no
unconditional claim about surviving mode indices follows here.

The formerly stated `c=1` endpoint reduction is NOT promoted. A repaired
support theorem would still be needed before it could enter the square core.

## 7. Frontier target

The remaining nonprimitive problem is no longer an unrestricted `e`-campaign. It is:

> prove the full-element Kummer-character/tail statement, then determine whether any surviving positive-part modes force a common power/degree descent, or exhibit an exact full branch surviving both endpoints.

A universal induction in c would close the entire nonprimitive endpoint family. Finite computations should discriminate the first nontrivial stratum c=2, not enumerate arbitrary e or coefficient sets.
