# Correction: the terminal radial chart is generally a ramified auxiliary cover

2026-09-16. Evidence correction to R11 note 07.
Decision: FOLLOW THROUGH after repairing the field scope before using it.

## Error identified

R11 note 07 section 5 wrote the terminal radial valuation as though it were a valuation of the original source field `L=C(x,y)` with residue field exactly `C(z)`.

That is too strong when `H>1`.

The terminal chart is

    x=A(t)+z*t^R,
    y=t^-H.                                              (1)

The ambient chart field

    Ltilde=C(z,t)                                        (2)

contains the pullback of the original source field L, but in general is a finite ramified extension because t is an H-th root of y^-1. This is exactly analogous to the original H6 h-fold torus cover. The t-adic place has residue field C(z) in Ltilde; its restriction to L can have a smaller deck-invariant residue field and nontrivial ramification.

Therefore the sentence

    kappa(v)=C(z)

for a place v of L is withdrawn unless the deck/ramification index has separately been shown trivial.

## What remains valid from note 07

The following are unaffected:

1. The abstract Wronskian theorem

       C(h,k)=C(z)

   lives entirely on the terminal angular cover C(z) and is valid.

2. The multiplicative-character identity

       C(R0,psi)=C(z)

   is valid in the same cover.

3. The global constant-field theorem

       C_V = relative algebraic closure of C(zeta) in L

   is independent of terminal residue identification.

4. If a GLOBAL V-eigenfunction Y in L is pulled back to the terminal cover and has leading term `t^-H`, then its invariant combination has pullback residue `R0^q` in C(z). If globally that invariant belongs to C(zeta), its pulled-back residue MUST lie in C(psi). This implication uses only the pullback homomorphism and remains valid without identifying the source-field residue field with C(z).

Hence R11 note 08, whose contradiction is exactly

    global Phi in C(zeta)
      => pulled-back residue R0^q in C(psi)
      => contradiction with the non-Galois passport,

survives this correction.

## Correct formulation of the local/global issue

The honest terminal object is the diagram

    L=C(x,y)  --->  Ltilde=C(z,t)
      ^                 ^
      |                 |
    C(zeta)  --->     C(psi) at residue level,

with an explicit finite deck/ramification action on the right. Global source functions must lie in the deck-compatible subfield of Ltilde. The terminal contact h,k and its Belyi passport are naturally stated on the cover.

Any future use of terminal residues must either:

- work after pullback, as note 08 does; or
- compute the exact inertia/deck-invariant residue subfield before descending to L.

No theorem below may silently identify these two fields.

## Next action

Continue the H10/globalization comparison entirely on the cover, where U1/H6 already retain deck characters explicitly. This is actually preferable: if the complete H10 marks force the formal eigenfunction to be the pullback of a global source rational function, note 08 gives the contradiction directly and the deck condition is part of the premise rather than an ignored descent step.