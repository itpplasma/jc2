# Independent review: trace ideal, codifferent, and valuative test

19 September 2026. Review of
`frontier-cross-domain-20260919/07-trace-ideal-codifferent-and-valuative-test.md`
against `main@0da885758373ed8543542ad9749020c5a39a70f7`.
The reviewed packet hash is
`4875db32054d70bfe4e4aec8e133269652923449f4002c3d024497bf8a0172f0`.
This note covers TD-1/TD-2: (2), (3), (4), and (5)--(6), including the
trace-module convention, the finite-flat adapter from packet 05, the
retained/missing divisor distinction, the analytic/algebraic field adapter,
and the separate-factor controls. It does not review or promote the later
source-uniform discovery tasks.

## Verdict

**PASS WITH SCOPE.** Claims (2), (3), and (4) are valid under packet 05's
finite-normalization/finite-flat hypotheses. The implication from (4) to
(5)--(6) is also valid after the packet's explicitly required local
retained-divisor and analytic-field checks. No mathematical repair to the
trace/codifferent chain is needed, but the valuation conclusion must not be
read as unconditional source-uniform geometry.

## First unsupported bridge

The first non-automatic bridge is the sentence

```text
global J_k = S intersect d^k B  ->  (J_k)_q = (c^k)
```

at an arbitrary smooth point `q` of the finite normalization. This equality
requires an exact local computation of the *retained* height-one divisors
through `q`, with their actual pullback multiplicities, and no contribution
from missing boundary divisors. Cartierness of a chosen `c` alone does not
prove the equality. The packet correctly says that it “must” be checked;
therefore (5)--(6) pass only conditionally on this check. The next required
adapter is equally explicit: analytic germs `f(P,Q),g(P,Q)` live in the
meromorphic function field of the analytic source germ, and cannot silently
be treated as elements of `C(x,y)` or assigned algebraic valuations without a
certified analytic-to-algebraic model.

This is a scope boundary, not a contradiction in the displayed derivation.
If a later application uses either equality or an algebraic valuation without
these certificates, that application needs repair.

## 1. Trace-ideal containment (2)

The argument is sound. For `s in J_k`, the quotient
`b=s/d(P,Q)^k` is in the original polynomial ring `B`. For every target
polynomial `H`, `H(P,Q)b` is still polynomial, so packet 05's exact identity
applies to

```text
H Tr(s) dU wedge dV / d^k.
```

The primitive is single-valued and has poles only on the actual divisor `D`;
its integral over the local complete-intersection cycle is therefore zero.
Writing

```text
d^k = u^k f^k g^k
```

is essential: the residue numerator is `H Tr(s)/u^k`, not `H Tr(s)`.
The unit `u` is harmless only after this division, because multiplication by
`u^k` preserves `(f^k,g^k)`.

Since `(f,g)` is primary in the two-dimensional regular analytic local ring,
`(f^k,g^k)` has finite colength and is a complete intersection. Polynomial
target jets surject onto its finite quotient. The Grothendieck-residue pairing
on `O/(f^k,g^k)` is nondegenerate, so vanishing against every polynomial
multiplier forces `Tr(s)/u^k` into `(f^k,g^k)`. O-linearity gives

```text
Tr(J_k) O contained in (f^k,g^k) O.
```

This is a trace-module statement. It never uses, and must not be rewritten
as, closure of the scalar image `Tr(B)` under multiplication. The `k` by `k`
node mixed block and the length `k^2 I(f,g)` tangency control are valid
consequences, not separate global claims.

## 2. Finite-flat codifferent identity (3)

Packet 05 supplies the needed adapter: `S` is finite over `A`, normal of
dimension two, and finite over the regular surface `Spec A`; the normal
surface is Cohen--Macaulay, so the finite map is flat. After the analytic
base change at `p`, `S_O` is finite locally free over `O`, and its algebra
trace is the base-changed field trace. Characteristic zero makes the generic
trace pairing nondegenerate (with the usual product-of-fields interpretation
after splitting the generic algebra).

For a finite free `O`-basis and its trace-dual basis,

```text
S_O^vee = { z : Tr(z S_O) is contained in O }
         = Hom_O(S_O,O)
```

inside the generic total quotient algebra. For any ideal `I` of `O`, the same
basis identifies

```text
{ z : Tr(z S_O) is contained in I }
   = Hom_O(S_O,I)
   = I Hom_O(S_O,O)
   = I S_O^vee.
```

No principal-codifferent assumption is used. This identity is local and does
not assert that the scalar trace image is a ring.

## 3. Module inclusion (4)

Because `J_k` is an `S`-ideal, `s s'` belongs to `J_k` for every `s' in S`.
Applying (2) to all such products gives

```text
Tr(s S_O) contained in (f^k,g^k) O.
```

The codifferent identity with `I=(f^k,g^k)` is exactly the assertion that
`s` belongs to `(f^k,g^k) S_O^vee`. Extending O-linearly gives (4). This is an
actual finite-module containment using the retained-prime ideal; it is not a
trace-ring assertion and it supplies no sufficiency or classification of a
candidate normalizer.

## 4. Valuation inequality (5)--(6)

Assume the first bridge above has been independently certified at a smooth
`q`, so `(J_k)_q=(c^k)` for every `k`, with `c` formed from precisely the
retained divisor components. The localized codifferent is finite, hence a
fixed nonzero `a` clears its denominators. Localizing (4) then gives

```text
a c^k belongs to (f(P,Q)^k,g(P,Q)^k) T
```

for every `k`. For any centered divisorial valuation of the meromorphic
function field of this analytic source germ, elements of `T` have
nonnegative value, so

```text
v(a) + k v(c) >= k min(v(f(P,Q)), v(g(P,Q))).
```

The same fixed `a` works for every `k`; dividing by `k` and taking arbitrarily
large `k` proves (6). A strict integer deficit `Delta` is witnessed already
by any `k > v(a)/Delta`, so the finite-precision conclusion is correct.

At a smooth point outside the retained divisor, `c` is a unit while both
branch factors vanish. The exceptional divisor of the blowup at that point
then gives the stated violation, provided the local source ring and valuation
are the certified analytic ones. This recovers the retained-sheet special
case but does not remove the adapter requirement.

The optional integral-closure/Rees-valuation language is correctly kept
conditional: replacing all valuations by Rees valuations requires the exact
local ideal and a certified blowup computation in the same analytic or
algebraic category.

## 5. Controls and preserved nonclaims

The separate cyclic control `U=s^e, V=t` passes: its retained equation is
`c=t`, the inequality is automatic, and the codifferent generator
`1/(e s^(e-1))` gives the stated membership. The symmetric factor is the
same. Thus the R25 product control is not accidentally excluded and no
separate-factor local-flatness contradiction has been smuggled in.

The control with both ramified axes missing has `c` a unit and fails (6) at
the origin's exceptional valuation, but its etale source is a torus open,
not `A^2`; it is a source-exactness negative control only. A unibranch cusp
does not admit the required `f*g` partition, so (2) is not being applied to
a fictitious second branch.

The packet proves neither a source-uniform valuation deficit nor a universal
normalizer obstruction. It does not identify the trace image with a ring,
does not include missing divisors in `J_k`, does not replace analytic branch
factors by rational functions without an adapter, and does not assert any
sufficiency from passing (4) or (6). The downstream TD-3--TD-5/source-
coverage obligations remain open exactly as stated.

## Reopening condition

Reopen this review if a candidate application cannot exhibit the exact
retained-prime localization `(J_k)_q=(c^k)`, uses a different pullback
multiplicity, or invokes algebraic function-field valuations for analytic
branch factors without a certified model. Subject to those checks, the
reviewed trace/codifferent/valuation chain is independently acceptable.
