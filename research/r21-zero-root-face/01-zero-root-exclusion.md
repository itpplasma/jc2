# The first shared face always has a nonzero root

17 September 2026. **AUTHOR-PROOF**, independent review pending. This closes
only `R20_ZERO_ROOT_FACE_GAP`. The split-cluster gap
`R20_HGEN_GAP` remains OPEN, so the terminal verdict remains OPEN.

Checker: `check_zero_root.py`. Independent oracle: `oracle_zero_root.py`.

## 1. Exact statement

Assume the hypotheses and notation of the independently passed shared
signed-face adapter. Thus `P` has northeast support point `(ru,rv)`, its top
`y` row is the single monomial `x^(ru)y^(rv)`, `P(0,y)` is nonconstant, and
for the first positive slope `rho=A/B` in lowest terms the signed initial
form is

    f = in_(A,-B)(P) = H_E^r,

where `A,B>0`, `H_E` is an actual polynomial in `C[x,y]`, and its northeast
monomial is `x^u y^v`. Put

    C(X) = H_E(X,1).

Then `C` has a root in `C*`. In particular `C` cannot equal `c X^h`, and the
first mixed face `G_P=C^r` cannot have only the zero root.

The statement retains arbitrary numbers of terms and every zero coefficient
stratum. It uses only nonzero support coefficients and never divides by a
coefficient.

## 2. The minimizing support point makes the face nonmonomial

For each support point `(i,j)` of `P` with `i<ru`, the adapter defines

    rho(i,j) = (rv-j)/(ru-i)

and takes `rho` to be the minimum. The set is nonempty because
`P(0,y)` is nonconstant. It is finite, so choose a support point `(i0,j0)`
attaining the minimum. Since `rho=A/B`,

    A(ru-i0) = B(rv-j0),

or equivalently

    A i0-B j0 = A ru-B rv.                         (1)

Thus both `(ru,rv)` and `(i0,j0)` occur in `f`. They are distinct because
`i0<ru`, and both coefficients are nonzero by the definition of support.
Consequently `f` is not a monomial.

Since `f=H_E^r`, the polynomial `H_E` is not a monomial: the positive
integer power of a monomial is a monomial. This implication is valid for a
face with two, three, or arbitrarily many terms; it does not use the false
converse that every nonmonomial is not a perfect power.

## 3. Specialization at `y=1` cannot merge terms

Every monomial `x^a y^b` of `H_E` has the same signed weight

    A a-B b = A u-B v.                               (2)

This is part of the signed homogeneous factor supplied by the adapter. It
also follows directly from `H_E^r=f`: the least and greatest signed-weight
parts of a finite polynomial cannot disappear in its positive power, so a
power supported in one weight forces its base to be supported in one weight.

The projection `(a,b) -> a` is injective on the line (2). Indeed, if two
points on (2) have the same `a`, then `B(b-b')=0`, and `B>0` gives `b=b'`.
Therefore distinct monomials of `H_E` become distinct powers of `X` under
`y=1`; no coefficients combine or cancel. Since `H_E` is nonmonomial,
`C(X)=H_E(X,1)` is nonmonomial too.

Let `h` be the smallest exponent of `X` in `C`. Then

    C(X) = X^h R(X),

where `R(0) != 0`. Because `C` has at least two terms, `R` is nonconstant.
The fundamental theorem of algebra gives a complex root `alpha` of `R`, and
`R(0) != 0` gives `alpha != 0`. Hence `C(alpha)=0` with `alpha in C*`.

This proves the statement.

## 4. Audit of the inherited checker

The inherited `check_zero_root.py` did not prove this result. It correctly
checked the weight-tie identity, but then invoked the fact that a genuine
two-term polynomial is not an `r`-th power. The established premise was only
that `f` has *at least* two terms. A general perfect power can have many
terms; for example

    (1+X+X^2)^2 = 1+2X+3X^2+2X^3+X^4.

Thus that binomial lemma did not apply. The repaired proof never tries to
contradict `f=H_E^r`. It uses that equality to transfer nonmonomiality from
`f` to `H_E`, then uses the injective exponent projection on a signed-weight
line.

**BLACKLISTED INFERENCE:** from "`f` has at least two terms" one may not infer
that `f` has exactly two terms or apply a binomial-only perfect-power lemma.

The old checker's second family, which tried to continue the branch at
`X=0` under a new hypothesis `(H-gen-0)`, is unnecessary. The exact RNS
hypotheses ensure that a nonzero root exists before any zero-root branch is
constructed. Those toy calculations did not establish `(H-gen-0)` and are
removed from the evidence for this node.

## 5. Controls and boundary

- If the source-line input is removed, `H_E=x^u y^v` gives
  `C=X^u`, so the conclusion can fail. The proof visibly uses the input when
  it chooses `(i0,j0)`.
- Missing intermediate coefficients cause no problem. The proof works with
  support, and the exact checker enumerates all intermediate zero strata in
  bounded signed-weight families.
- More-than-two-term faces are the main positive control. Both checker paths
  raise sparse signed-homogeneous polynomials to powers and recover the slope
  from the expanded support rather than assuming a binomial face.
- The argument happens to remain valid at `r=1` under the same signed-face
  and source-line hypotheses. This does not exclude the identity or shear
  automorphisms: they do not satisfy the coprime RNS survivor hypotheses
  `1<r<s`, `u,v>0` consumed by the adapter.
- A nonzero root of `C` may still give a split Puiseux cluster. Nothing here
  proves total ramification or the per-sub-branch graph construction.
  Therefore `R20_HGEN_GAP` remains exactly the geometric gap.

AUTHOR-PROOF. Terminal verdict: OPEN.
