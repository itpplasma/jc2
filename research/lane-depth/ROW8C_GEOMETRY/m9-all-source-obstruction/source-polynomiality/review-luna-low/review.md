# Independent review: two-curve polynomial lifting control

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** The two-curve construction and the
arbitrary finite-order Jacobian lifting induction are valid as stated. This is
a finite-jet control on an artificial pair of closed source curves. It does
not construct a full Keller source, an exact polynomial Keller pair, an actual
finite normalizer, or a row-8c exclusion.

## Provenance and replay

The packet freezes base commit
`7cbec3cf9e09ff3fbeab7935191d982dea2bfb44`. The SHA-256 digests for
`result.md`, `candidate.patch`, `verify.py`, `verification.txt`, and
`source-pins.json` match `freeze.json`. I checked all 17 source pins against
their Git blobs at the frozen base; there were no mismatches. The current
checkout is at `6394badb430c8f11807453686d1e1b80dbb5bf05`, so this review relies
on the packet's explicit frozen-base policy rather than treating current
uncommitted authority files as the source snapshot.

I ran the named replay command. It returned:

```text
PASS: both restrictions, both component coefficient pairs, both unit identities, and the one-curve Jacobian control
```

This exact symbolic replay supports the displayed polynomial identities. The
all-order result is supported by the induction below, not by the script.

## Mathematical reconstruction

For distinct nonzero `c0,c1`, put `s=x^3 y^2`, `hi=s-ci`, and
`Theta=h0 h1`. The affine curves are smooth and disjoint: on `hi=0`, both
coordinates are nonzero and the gradient of `hi` is nonzero; the equations
`h0=0`, `h1=0` cannot hold together. With `t=xy`, each curve has coordinate
ring `C[t,t^-1]` and parametrization
`x=ci t^-2`, `y=t^3/ci`. Thus the omitted point `t=0` has coordinate orders
`(-2,3)`. The interpolation classes `e0=(s-c1)/(c0-c1)` and
`e1=(s-c0)/(c1-c0)` restrict to `(1,0)` and `(0,1)` on the two components.
Consequently `P0=e0 u0^2+e1 u1^2` and
`Q0=e0(u0^3+u0)+e1(u1^3+u1)`, with `ui=alpha_i+ci y`, restrict on `Ci` to
`(ui^2,ui^3+ui)` and `ui=alpha_i+t^3`.

On component `Ci`, writing `j=1-i`, direct differentiation modulo `hi`
gives

```text
J(Theta,Q0) = 3 ci^2 (ci-cj) (3 ui^2+1)/x
J(P0,Theta) = -6 ci^2 (ci-cj) ui/x.
```

Since `x` and `ci(c_i-c_j)` are units there, the displayed combination
`x/(3 ci^2(ci-cj))` times the first coefficient plus
`x ui/(2 ci^2(ci-cj))` times the second equals one. The coefficients
therefore generate the unit ideal in each `S/(hi)`. As `h0,h1` are comaximal,
they generate the unit ideal in `S/(Theta)` as well. This verifies the key
surjectivity needed to correct an arbitrary prescribed residue error.

For the initial step, choose `A,B mod Theta` with
`A J(Theta,Q0)+B J(P0,Theta)=1-J(P0,Q0)`. Expanding
`J(P0+Theta A,Q0+Theta B)` modulo `Theta` leaves exactly this linear term,
so the resulting `P1,Q1` retain their restrictions and have Jacobian one
modulo `Theta`.

For the induction, assume `J(Pn,Qn)=1+Theta^n Rn`. The restrictions modulo
`Theta` are unchanged, hence the two linearized coefficients still generate
the unit ideal modulo `Theta`. Choose `An,Bn` with
`An J(Theta,Qn)+Bn J(Pn,Theta)=-Rn/(n+1) mod Theta`, and add
`Theta^(n+1) An`, `Theta^(n+1) Bn`. Differentiating a correction against the
other output contributes `(n+1) Theta^n` times the displayed coefficient
modulo `Theta^(n+1)`; the derivative terms in which a derivative lands on
`An` or `Bn` have an extra factor `Theta`. The cross determinant of the two
corrections has order at least `2n+1`, hence at least `n+1` for `n>=1`.
Thus the chosen congruence cancels `Theta^n Rn`, giving
`J(Pn+1,Qn+1)=1 mod Theta^(n+1)`. This proves every finite `N` by induction.
The compatible sequence also converges in the `Theta`-adic completion, where
continuity of polynomial differentiation gives formal Jacobian one. That
limit is not shown to belong to `C[x,y]`.

Finally, `H(U,V)=V^2-U(U+1)^2` vanishes on `(u^2,u^3+u)`. Thus each `hi`
divides `H(PN,QN)` and, by comaximality, `Theta` divides it. The stated
single-component first-lift determinant is also exactly replayed by the
script. No displayed identity supplies the missing global equality
`J(P,Q)=1` in the polynomial ring.

## Scope and first missing bridge

The control has one common ambient polynomial pair for both curves, exact
restrictions to both target coordinates, a shared target-curve factor, and
`J(PN,QN)=1 mod (h0 h1)^N` for any selected finite `N`. It therefore refutes
an attempted obstruction that uses only these curve restrictions and any
fixed finite transverse Jacobian jet order.

It is not an actual Keller source: the construction does not impose the full
normalizer, the actual curves `B_i`, restrictions on `M_i`, other retained,
missing, or exceptional primes, or a source-wide divisor/contact ledger. It
does not give an exact polynomial Keller pair off the curves. An exact pair
with these restrictions would itself be a noninvertible plane Keller pair,
as the packet explains, so this does not provide a shortcut to its existence
or nonexistence. The first missing bridge is a source-global constraint or
extension theorem that connects the actual normalizer data to an exact
polynomial pair with `J=1` everywhere, including all other branches. No
bad bridge was found inside the stated induction; the transfer from the
model curves to that actual-source problem remains open.
