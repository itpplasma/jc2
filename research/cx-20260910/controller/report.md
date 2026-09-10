# CX controller: the boundary data of the counterexample, and what it kills

10 September 2026. Controller findings, author level. All numbered claims are
verified exactly by `check.py` (15 assertions, two fresh processes, identical
stdout, SymPy 1.14.0; hashes in `evidence.json`). Terminal JC2 status unchanged.

## 1. Phase 1 result: the non-properness set is the trace discriminant

For the fixed control F=(a,b,c) of docs/control-normalization.md, with the field
certificate t=y+1/x, g(t)=c t^3-2t^2+bt-2a=0, g'(t)=2/x:

**(C1)** Disc_t(g) = -4(27a^2c^2-18abc+16a+b^3c-b^2), which is exactly the trace
discriminant (C2) of the normalization. It is IRREDUCIBLE over Q.

**(C2)** A preimage escapes exactly when x=infinity, i.e. g'(t)=0, i.e. t is a
multiple root of g. Hence the non-properness (Jelonek) set is

    S_F = V(Disc_t(g)),

a single irreducible surface. Over its generic point g has a simple double root:
TWO of the three sheets escape and one finite preimage remains (verified on a
constructed double-root point).

**(C3)** {c=0} is NOT in S_F. There g drops to a quadratic with two roots, and
the third preimage is the point of the plane {x=0}, which maps isomorphically
onto {c=0} (this is the sole affine-plane section of Theorem AS). The fiber
over a generic point of {c=0} has three points.

**(C4)** The collision image (-1/4,0,0) is NOT on S_F: its discriminant value is
16. All three colliding preimages are finite. The non-injectivity of F is
therefore not produced by non-properness at that point.

**(C5)** In the slice {a=0}, Disc = 4b^2(1-bc). Its two components {b=0} and
{bc=1} are exactly where the fiber inside that plane drops from 3 to 1.

## 2. Correction to the sheets lane

The sheets lane (research/cx-20260910/sheets/) derived the correct sheet
equation B(1-CB)x^2+2(1-BC)x-C=0 with discriminant 4(1-BC), but then read it
over R: it reports "BC<1: 2 sheets; BC=1: 1 double root, total 2; BC>1: 0
sheets, escape". Over C this is wrong. A negative discriminant gives two
distinct complex roots, not zero roots. The correct statement, verified in
`check.py`:

- BC != 1 and B != 0: two distinct sheets, total 3.
- BC = 1: the leading coefficient B(1-CB) AND the linear coefficient 2(1-BC)
  both vanish while the constant -C does not; the equation becomes -C=0 with no
  solution. BOTH sheets escape (the roots behave like (-1 +/- (1-BC)^(-1/2))/B).
  Total 1, not 2.
- B = 0: the leading coefficient vanishes, one root escapes; sheet 1 also
  escapes because its parametrization needs y=-B/2 != 0. Total 1.

This matches (C5) exactly. The lane's symbolic derivations are otherwise
correct and its sheet-1 open-immersion statement stands.

## 3. Phase 2 falsification: the boundary budget does NOT separate

The generic point of S_F has a simple double root, so the sole branch divisor of
the degree-three extension has ramification index e=2 and residue degree f=1,
with correction b=0. The repository's plane budget

    mu = 1 + sum_j e_j f_j + sum_(j,t) b_j(t)

then reads 3 = 1 + 2 + 0. This is EXACTLY a configuration the plane theorems
permit: SR states that every e=2 component is a smooth A^1 with f=1, k=1,
ell=m+1, b=m-1, and b=0 forces m=1, a smooth image branch.

Likewise the Euler-characteristic bookkeeping is dimension-free and gives no
asymmetry. With 3 preimages off S_F and 1 over it,

    1 = chi(C^n) = 3(1-chi(S_F)) + chi(S_F)  =>  chi(S_F) = 1,

the same value a plane boundary line A^1 has. Both the budget and the Euler
characteristic are therefore REFUTED as candidate separating ingredients: the
counterexample satisfies the plane-permissible values, not exceptional ones.

## 4. The one surviving asymmetry, and why it is not yet universal

F has a SOLE irreducible branch divisor whose generic inertia is a
transposition: support 2 out of mu=3 sheets, i.e. support > mu/2.

The plane half-sheet theorem HS (docs/uniform-small-support-monodromy.md)
asserts, for a sole injectively normalized branch, the existence of a generic
inertia with support at most half. For mu=3 that means support <= 1, hence
support 0, hence unramified, contradicting the divisor being a branch divisor.
So the exact configuration F realizes is excluded in the plane by the
repository's own theorem, and HS's proof uses plane-specific input (Palka's
contractible-curve classification and a local-to-global fundamental-group
isomorphism). This is a genuine dimension-two-specific mechanism that F evades.

It is NOT a universal ingredient. Nothing forces a counterexample to have a
sole branch divisor, and HS's own recorded scope says additional branch curves
destroy its premise. Phase 2 for this ingredient therefore fails as stated: the
property is plane-impossible but not universally necessary.

## 5. Status

Phase 1 delivered exact boundary data. Phase 2 has refuted the two most
attractive ingredients (budget, Euler characteristic) and shown the third
(sole-branch large-support inertia) to be plane-impossible but not universal.
No universal necessary ingredient survives so far. The family lane may still
produce one; the stopping rule in prompts/final-attack-cx.md applies.

NON-CLAIMS: no JC2 result; no exclusion of any plane degree; no assertion that
S_F is the only obstruction; no independent review of HS, SR, QS or the budget,
whose author-proof status is unchanged.
