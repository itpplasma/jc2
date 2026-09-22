# All rational mates of the fixed Lane A control

22 September 2026. **AUTHOR-PROOF**, independent review required.
Source base: `f6a32fc40fafbd32a2098e8617a653afc511c728`.
Mode: DISCOVER/FALSIFY. Reader: the controller and the next Lane A author.

The rational model in `../frontier-max/proof.md`, Section 7, has no
polynomial mate with its first coordinate fixed, even after arbitrary rational
first-integral corrections. This removes that section's composition-ansatz
restriction for this particular first coordinate. The general obstruction is
already the reviewed R28 componentwise polar class; this packet computes its
exact value for the current control and records the boundary condition a new
Lane A producer would have to preserve.

## 1. Rational mates in the original source field

Work in `S=C[s,t]`, `L=C(s,t)`, with the convention
`D(R)=J_(s,t)(P,R)=P_s R_t-P_t R_s`. Put

```text
k=1+s^2 t,  b=3k-2,  p(k)=k(3k-2),  v(k)=k^2(k-1),
a=-4/27,   P=s p(k),   Q0=t/b^2=v(k)/P^2.
```

**Theorem.** Every rational `Q` satisfying `D(Q)=1` is uniquely

```text
Q=Q0+h(P),                         h in C(P).             (1)
```

None belongs to `S`. More precisely, for `A(z) in C[z]`,

```text
there is T in S with D(T)=A(P)  iff  z^2 divides A(z).     (2)
```

When divisibility holds, all such polynomial solutions are
`T=A(P)v(k)/P^2+r(P)`, with `r in C[z]`.

**Proof of (1).** The rational changes of variables have explicit inverses:

```text
L=C(s,k)=C(P,k),
s=P/p(k),       t=(k-1)p(k)^2/P^2.
```

These are function-field identities; no divisor is deleted from `S`.
Direct differentiation gives

```text
D(P)=0,   D(k)=s^2 p(k)=P^2/p(k),
D=(P^2/p(k)) partial_k on C(P)(k).
```

In characteristic zero the constants of `partial_k` on `C(P)(k)` are
`C(P)`. Since `v'=p`, we have `D(v/P^2)=1`, proving (1).

## 2. The complete zero fibre

The three irreducible components of `P=0` in the original source are

```text
E_s: s=0,       E_k: k=0,       E_b: b=0.
```

They are pairwise disjoint and each occurs with multiplicity one. Indeed
`k=0` and `b=0` force `s!=0`, their coordinate rings are `C[s,s^-1]`,
and their `k` values differ. On `E_s`, `k=b=1`.

The mate `Q0=t/b^2` is regular at `E_s` and `E_k`. At `E_b` it has a
double pole: `t=-1/(3s^2)` is a unit at that generic point. A pole of
`h(z)` at `z=0` produces a pole of `h(P)` on every component of `P=0`.
Thus (1) cannot be regular on both `E_s` and `E_b`: regularity at `E_s`
requires `h` to be regular at zero, leaving the pole at `E_b` unchanged.
This proves that no polynomial mate exists, with no degree bound or mate
ansatz. For `D(Q)=kappa!=0`, replace `Q0` by `kappa Q0`.

The full principal part can also be read without a series expansion:

```text
v-a=b^2(3k+1)/27,
Q0-a/P^2=(3k+1)/(27 s^2 k^2).                          (3)
```

Relative to the common fibre parameter `P`, the coefficient vector at
order two is `(0,0,a)`, ordered as `(E_s,E_k,E_b)`; all other negative
coefficients are zero. Its class modulo the diagonal is nonzero.
Multiplying by `A(P)` erases this class exactly when `z^2` divides `A(z)`.
An elementary version of the same argument proves (2): if `A` has order
zero or one at zero, `A(P)Q0` remains polar on `E_b` and regular on `E_s`,
so no addition of `h(P)` can make it polynomial. If `P^2` divides `A(P)`,
the displayed polynomial solution works because `D(v)=P^2`.

Finally `S intersect C(P)=C[P]`. If a reduced rational function `h(z)`
has a finite pole at `c`, any irreducible factor of the nonconstant
polynomial `P-c` gives a source pole of `h(P)`. This proves the assertion
about all polynomial solutions. In the notation of R28, the distinguished
class `[1]` in `S/D(S)` has exact annihilator `(P^2)`.

## 3. Pole cancellation can preserve the Jacobian

Equation (3) cancels the pole on `E_b` while keeping `D=1`. It creates
double poles on `E_s` and `E_k`; it creates no critical curve on its domain
of regularity. The obstruction is simultaneous regularity on the complete
source fibre.

Even full polynomialization need not create ramification. The coordinate
example

```text
P=x,       Q0=y+1/x,       Q0-1/P=y
```

has Jacobian one before and after removing its pole. Therefore a universal
statement that a retained pole cannot be canceled without ramification is
false unless its hypotheses identify a nonzero invariant of all allowed
first-integral corrections.

For the current `P`, the attempted D0 repair cannot succeed while `P` and
the source ring remain fixed. A construction changing `P` is outside this
exclusion.

## 4. A boundary condition restricting first-integral corrections

The source marking can impose a stronger correction rule than the unmarked
R28 problem. Let `V` be an integral surface containing the source plane `X`
and a reduced boundary curve `M`. Suppose `P` is regular on `V`,
`P|M:M -> A1` is finite and nonconstant, and `ker D=C(P)` in its function
field. If two rational exact mates `Q0,Q1` are each regular on an open
neighborhood of the **entire** `M`, then

```text
Q1-Q0 is in C[P].                                      (4)
```

Indeed `Q1-Q0=h(P)`. A finite pole `c` of `h` would make `h(P)` nonregular
at every point of `M` over `c`: its reduced numerator is a unit there,
whereas its denominator is a positive power of the nonunit `P-c`.
The finite nonconstant map is surjective, so such a point always exists.
Thus `h` has no finite pole and is a polynomial.

Consequently a rational exact mate regular near all of `M` but genuinely
polar on `X` excludes a polynomial exact mate that also extends regularly
to `V`. This is conditional on producing the polar mate on the same source.

In the present surface, the chart has

```text
P=c(3cu-2),   Q0=u^2(cu-1)/(3cu-2)^2,   M={u=0}.
```

Thus `P|M=-2c` and `Q0` is regular near all of `M`. The correction in (3)
fails this condition at `(c,u)=(0,0)`. Regularity at the generic point of
`M` alone would allow `1/P` and all rational functions of `P`; it does not
prove (4).

## 5. Existing results and the missing producer

The reviewed R28 result
`../../r28-integrable-systems/02-native-polar-torsion.md`, Sections 2--3,
already gives the componentwise principal-part criterion and the exact
annihilator for a supplied rational time of a nonsingular primitive `P`.
Its Section 5 contains other all-degree examples with nonzero time class.
The present `P` is nonsingular: if `P_t=s^3 p'(k)=0`, then either `s=0`,
where `P_s=1`, or `k=1/3`, where `P_s=p(1/3)=-1/3`. Its rational
constant-field condition was proved above. Thus this application satisfies
those reviewed hypotheses; it does not establish a new general mechanism.

R28 also proves that when all fibres are irreducible, any supplied rational
time can be made polynomial by a rational function of `P`. An unmarked
fixed-`P` polar-torsion programme must account for that existing reduction.
The separate [W16/Kaliman adapter](../w16-kaliman/adapter.md) addresses
compatibility with the same W16 source at AUTHOR-PROOF status. Compatibility
with the historical RNS normalization is still not claimed.

No comparison map from the A0/C0 trace class or the E bounded lattice to this
source-pole class is proved. They are different objects; a sum of the present
component coefficients discards the simultaneous regularity condition.
The concrete addition over the existing A control is exhaustion of every
rational mate for its fixed `P`; D0 should not spend a new construction
search on corrections of this form.

The first missing universal adapter is an actual-source construction that,
from an admitted smooth W16 source with exact Jacobian, produces a rational
exact mate regular near **all** of the same `M` and proves a nonzero source
pole modulo the allowed polynomial corrections. The hypothetical polynomial
mate already supplies a rational mate, so mate existence is not that
producer. Neither local chart integration nor the mere presence of a pole
certifies the required nonzero class. The marked lemma (4) is a conditional
consumer, and unrestricted A1 and JC2 remain open.

## 6. Evidence and source pinning

The direct original-coordinate replay is `check_exact.py`; it differentiates
the two rational mates separately, computes their orders at all three fibre
components, and checks the coordinate positive control and the forbidden
generic-boundary shortcut. Those finite checks support the identities;
the rational-function-field argument proves the all-mate quantifier.

Source hashes at the stated base:

```text
frontier-max/proof.md
4b825d72d9144b3ac3ef0bf9496d0ed1fe551e4d5fc6f9575cd29df716dea605
frontier-max/review-luna-20260922/review.md
c694a9d975f3305e76bfb94c03cc1e7a17458150b7e0d3b87d3dbbb6d0b6301f
r28-integrable-systems/02-native-polar-torsion.md
8bfb66679c6bb296b8e76cae4dfd6bf4048cf5da9755871dd457734be9a740ee
r28-integrable-systems/review-20260920-luna-native-polar-torsion.md
5ef1b45676e350f7254342589bcdb3beb653ec0152bd68faf9767e585a2862d1
```
