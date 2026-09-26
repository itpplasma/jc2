# Independent audit: rational slices and complete-curve fallback

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`.
Scope: `proofs.md` §§1–3 and `architecture-fallbacks.md` C1–C2, read at
base `075839cf8b...` in the isolated worktree. Result: **PASS WITH SCOPE**.
The claims below are conditional field/curve lemmas; no actual-source adapter
or W16 exclusion is established.

## Rational-slice criterion

The equivalence (RS) is valid. If `A/B` is a nonconstant `D`-constant in
lowest terms, `A | D(A)` and `B | D(B)`. Since `D=delta+partial_T` does not
increase degree in `T`, each quotient is in `K`; the invariant quotient makes
the two logarithmic derivatives equal. For a positive-degree factor with
leading coefficient `a_m`, this common value is `delta(a_m)/a_m`. Dividing
that factor by `a_m` gives a monic `D`-constant polynomial. Its next
coefficient `a` satisfies `delta(a)=-m`, so `-a/m` is a slice. Conversely,
any slice `u` gives the nonconstant invariant `T-u`. This argument also
handles a degree-zero numerator or denominator; if both normalized factors
have degree zero, the invariant lies in `K^delta=C`.

The finite-extension lemma is sound under the stated hypotheses: differentiating
the minimal polynomial of a constant in a finite algebraic extension produces
a lower-degree relation, forcing every coefficient to be a constant of the
base; algebraic closedness of `C` then puts the element in `C`. Multiplying a
derivation by a nonzero field element preserves its kernel.

## Fermat–Hamiltonian family

For `epsilon=ab-a-b>0`, all steps check. The curve `v^a-u^b=1` is smooth
(the two partial derivatives vanish simultaneously only at the excluded
point `(0,0)`) and irreducible by Eisenstein at a simple root of `u^b+1`.
The substitution yields `D(t)=lambda*t` and the displayed `D(u),D(v)`;
with `T=c*t^epsilon/(lambda*epsilon)`, rescaling gives
`Dtilde|K=delta0` and `Dtilde(T)=1`. Here `K(t)/K(T)` has degree `epsilon`,
so the finite-extension constant lemma applies after (RS).

The dual differential is regular at all affine points. There are exactly
`g=gcd(a,b)` branches above infinity, with pole orders `a/g,b/g` for `u,v`;
therefore `ord(omega)=epsilon/g-1`, a nonnegative integer because `g|epsilon`
and `epsilon>0`. Thus `omega` is nonzero holomorphic on the complete smooth
model and cannot be exact. This proves no rational slice and hence constants
`C` in the extended field and in the original source subfield. The two
nonzero eigenfunctions then have constant ratio `P^k/Q^h`, contradicting
algebraic independence. The checks `c=0`, `lambda=0`, `epsilon=0`, and the
affine-only `C(u)` example correctly mark essential limits.

The only field-extension point worth keeping explicit downstream is that
`t^N=H` is an algebraic extension of the original `C(x,y)` and the source
embeds in `K(t)` via `x=t^a u`, `y=t^b v`; the auxiliary curve field is not
being identified with the original source field.

## Exactness and finite covers

C1 is correct. A pole of a primitive of order `n` gives a derivative pole of
order exactly `n+1` in characteristic zero. Hence every primitive lies in
`L(D_omega)`, and exactness is exactly the finite-dimensional membership
`omega in d L(D_omega)`. This does not make a finite ansatz for unrelated
source polynomials. The elliptic example is a valid zero-residue obstruction:
`x dx/y` has a double pole at infinity, while `L(infinity)=C` (nonconstant
affine functions `A(x)+yB(x)` have pole order at least 2), so it is not exact.

C2 is also correct. `delta(u)=1` is equivalent to `du=omega`; the rational-
 slice criterion gives the asserted constant-field test. In a finite separable
extension, trace commutes with the uniquely extended derivation. Thus
`delta(v)=1` upstairs implies
`delta(Tr(v)/[M:K])=1` downstairs; equivalently exactness of a pulled-back
base differential descends by trace. Nonexactness must be checked on the
complete base curve with every relevant place included.

## Scope boundary

No reviewed argument here derives a stable `K(T)` from an actual admitted
source pair, verifies the multiplier on source generators, or proves the
required finite extension for any unresolved profile. Therefore these lemmas
do not themselves exclude an actual chart or imply an actual-source adapter.
For an attempted adapter retain the actual `P,Q`, source inclusion, and
`K_source` versus any Kummer cover; compute the actual complete dual form and
its full `d L(D_omega)` test. Zero residues, genus, affine regularity, or a
leading-form resemblance alone do not settle exactness.
