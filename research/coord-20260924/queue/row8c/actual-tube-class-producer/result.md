# Full source lifts do not select the component-tube class

24 September 2026. **AUTHOR-PROOF; fresh Luna review pending.** This is a
conditional source-level ambiguity theorem for `ROW8C_CONNECTOR`. It proves
that the current G18 endpoint and source-lift data cannot determine the full
relative path class. It does not assert that either path constructed below is
the independently prescribed geometric tube.

## Claim

Fix an actual Keller source `F=(P,Q)` satisfying the literal split first-free
G18 hypotheses, with complete reduced nonproper divisor `D`, full complement
`U=A^2 minus D`, fixed generic-`P`-fibre basepoint `b`, source sheet set `Omega`,
and actual transitive monodromy of degree `mu>1`

```text
rho: pi_1(U,b) -> Sym(Omega).
```

Use the complete G18 based frame. For every nonvertical divisor puncture keep
its chosen connector `alpha_j`, positive meridian `m_j`, and
`gamma_j=alpha_j*m_j*alpha_j^(-1)`. Keep every other active and inactive
puncture and every vertical lasso in the presentation; retain all source
primes and sheet labels, including the two distinct `(e,f)=(3,1)` primes and
the forced third active component when their images are distinct. No component
or prime frame is identified with another.

Take the source-certified producer's selected active `j`, marked sheet
`s in A_*`, cycle length `e_j>1` of `rho(gamma_j)` containing `s`, endpoint
`q_j`, and path

```text
tau_prod = gamma_j^(-e_j)*alpha_j.
```

Let `N_j` be the order of the finite permutation `rho(gamma_j)`. Then
`N_j>=e_j>1`. For each integer `k`, set

```text
sigma_k = gamma_j^(k*N_j),
tau_k   = sigma_k*tau_prod.
```

These paths all have endpoint `q_j`, and every lift of `tau_k` from every
label in `Omega` has the same endpoint as the corresponding lift of
`tau_prod`. For `k != 0`, however, `sigma_k` is nontrivial in the full
complement group. Thus endpoint data plus even the complete source lift on
all sheets do not determine the relative class `sigma_j` or the comparison
`c_j` in `pi_1(U,b)`.

## Proof

The producer path is endpoint-matched in the fixed G18 frame. Its first loop
`gamma_j^(-e_j)` returns `s` to itself, so the lift from `b_s` ends at the
same marked point over `q_j` as the lift of `alpha_j`. This is the reviewed
source-certified producer result; no tube identity is used here.

Since `rho(gamma_j)` is a permutation of the finite set `Omega`,
`rho(sigma_k)=1`. Path lifting therefore gives the same endpoint over `q_j`
for every starting label, not just `s`. In the left-to-right concatenation
convention, `tau_k=sigma_k*tau_prod`, so the based difference from
`tau_prod` is exactly `sigma_k`.

Let `f_j` be a reduced equation of the irreducible component met by `m_j`.
Because that component is removed in `U`, `f_j|_U:U->C*` is defined. Its
winding homomorphism `nu_j:pi_1(U,b)->Z` takes value `+1` on the chosen
positive meridian `gamma_j`; the based whisker does not change winding.
Consequently

```text
nu_j(sigma_k) = k*N_j.
```

For `k != 0` this is nonzero, proving `sigma_k != 1` in the retained full
complement. In particular, the exact based van-Kampen word differs by
`k*N_j` copies of the retained active generator `gamma_j`, even though its
permutation on all source sheets is the identity.

The corresponding G18 comparison is

```text
c_k = alpha_j*tau_k^(-1)
    = c_prod*sigma_k^(-1)
    = gamma_j^(e_j-k*N_j),
c_prod = alpha_j*tau_prod^(-1) = gamma_j^(e_j).
```

For `k != 0`, winding distinguishes `c_k` from `c_prod` as full-complement
classes, while `rho(c_k)=rho(c_prod)` because `rho(sigma_k)=1`. Any complete
marked trace that recovers the based full-complement class must preserve this
difference; sheet transport alone erases it.

## Exact assumptions and dependencies

- The source is conditional and hypothetical: it is an actual Keller map in
  the literal split first-free G18 carrier (`t=xy`, `B=x^3y^2=1+ts`, exact
  E poles `(2,3)`, P-leading coefficient `[s(s-1)]^2`, and same-coordinate
  complete active projection gate `deg(P|B_i)>=2`). The output coordinates
  remain `X=P,Y=Q`.
- `D` is the complete reduced nonproper divisor and `U=A^2 minus D`. No vertical
  component, inactive puncture, index-one prime, or source sheet is filled,
  discarded, or relabelled. The transitive source action is the actual
  finite-etale action on `F^{-1}(U)`.
- The chosen `j,s,e_j,alpha_j,q_j` and `tau_prod` satisfy the reviewed
  source-certified producer's hypotheses. In particular `rho(gamma_j)` has
  the marked `e_j`-cycle containing `s`.
- The same construction works with any path from `b` to `q_j` in place of
  `tau_prod`: prefixing it by `gamma_j^(k*N_j)` preserves its lift on all of
  `Omega` and changes its full relative class for every nonzero `k`.
- The winding calculation uses the reduced equation of the component met by
  `m_j`, with the G18 positive-meridian orientation. It only certifies
  nontriviality in `pi_1(U,b)`; it does not give a reduced word in a smaller
  quotient or identify a geometric tube.
- The reviewed full-fibre G18 result supplies the complete based meridian and
  vertical-lasso frame and the actual transitive monodromy. The reviewed
  producer supplies `tau_prod`. The tube-class interface and its review state
  that G18 does not independently select the intended tube. The full-J and
  projection-lasso controls remain scoped as written; neither determines the
  active-meridian power `sigma_k` geometrically. The G18 marked-braid audit is
  included as context for the missing complete trace, not as a reviewed proof
  input to this kernel argument.

## First invalid bridge and minimal additional invariant

The first invalid bridge is from endpoint matching or source lifting to
`sigma_j=1` in the full complement, or to the claim that `tau_prod` is the
independently prescribed tube. The explicit `sigma_k` above lies in
`ker(rho)` but has nonzero full-complement winding. This is source-compatible:
for every actual source in scope, the same finite etale cover supplies the
kernel element. It is not an abstract permutation-group example.

For equality in the full complement, the minimal missing invariant is the
actual endpoint-fixed relative class of the prescribed tube, equivalently
`sigma_j=[tau_j^tube]*[tau_prod]^(-1)` in the common based frame. To recover
it from geometry requires an actual tube or an isotopy relative to its
endpoints and its ordered full marked-divisor P-braid / van-Kampen trace.
That record must keep every active and inactive puncture, vertical lasso,
distinguished arc, prime-cycle mark, and relevant source-sheet lift. The
monodromy permutation, even on all of `Omega`, is insufficient. An orbit-joining
consumer still separately needs support and index charged across all of
`A_*`.

## Cheap falsifier, nonclaims, and next test

For an actual proposed tube, compute its `sigma_j` in the same retained frame.
Any nontrivial based word falsifies identification with `tau_prod`; a nonzero
component winding is a cheap certificate of nontriviality. Matching lifts on
all sheets do not pass this test. If the tube's definition imposes a restricted
geometric isotopy class, the proposed path variants here are not asserted to
belong to it; that restriction must be stated and checked from the tube data.

This packet does not exhibit a Keller map, select an actual geometric tube,
assert `tau_k` is tube-admissible, expand a braid trace not present in G18,
join `H0`-orbits, pay the all-`A_*` support/index costs, enlarge the seven-sheet
census, exclude row 8c, identify Q54, or prove JC2. Its no-go concerns exactly
what the current endpoint and finite-source-lift premises can determine.

**Next test:** freeze one independently specified component tube to `q_j`,
its isotopy class relative to endpoints, lift on every label required by the
consumer, and the complete based marked-divisor braid/van-Kampen trace. Compute
`sigma_j` and then audit its action and support/index over the full `A_*`.

## Exact evidence inputs

See `freeze.json` for hashes of the base commit and the exact G18 proof/review,
producer/review, tube-interface/review, and control files used here.
