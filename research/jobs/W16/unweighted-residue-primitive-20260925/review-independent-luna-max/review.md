# Independent review: unweighted residue primitive

**Disposition: PASS WITH SCOPE.** The conditional regular-volume theorem and
the principal-part/gluing criterion are sound. Residue vanishing without
regularity of `d omega` is insufficient locally. For an admitted hypothetical
Keller source, the regular-volume condition is supplied by the source carrier
and Keller Jacobian identity; this does not give a W16 contradiction.

## Frozen input

- Base commit: `bb3bd1a3ab9a2deb78917c37715110999ae7828f`.
- Worker result: `../result.md`, SHA-256
  `caad489776eeec195dd0cf5464d56b62583b97c8065fe1bac44f2958ddba9674`.
- Worktree patch: the sole new file `result.md` relative to the base; patch
  SHA-256 `33d7277cff12268f484275ae2ec2e2a8cfb7d44a4a49cb7faf09f87db8740116`.
- The shared checkout contains many unrelated modifications/untracked files;
  they are excluded from this review patch and none were modified.

## Audit

The sheaf sequence
`0 -> O -> O(*E) -> O(*E)/O -> 0` is exact, and differentiation induces
the stated map of principal-part sheaves because `d(O)` is regular. A global
principal part `sigma` with `d sigma = -p(omega)` lifts to a meromorphic
function precisely when its connecting class in `H^1(O)` vanishes. Such a
lift has poles only on `E`, hence is regular on `Sbar\\E = A^2`, and therefore
is a polynomial. This proves the criterion in both directions.

For the local step, regularity of `d omega` makes the polar class closed.
At smooth points and SNC crossings, Laurent integration of the finite polar
terms removes every closed polar term except the `du/u` (and, at a crossing,
`dv/v`) classes. Their coefficients are the component normal residues.
Thus zero residues give the local primitives under the regular-volume
hypothesis. Including all exceptional curves in `E` ensures quotient points
and their crossings are covered; subsequent blowups preserve regularity of a
pulled-back regular two-form.

Every smooth projective compactification of `A^2` is a smooth rational
surface, so birational invariance gives `H^1(Sbar,O)=0`. The connecting
obstruction therefore vanishes. This validates simultaneous polynomial
regularization in the stated complete SNC carrier.

Residues alone do not suffice: `x=u^-1, y=v` gives `omega=u^-1 dv`, zero
normal residue, and `d omega=-u^-2 du wedge dv`. Since `d(omega+dh)=d omega`,
no meromorphic `h` regularizes it. This is a valid local countermodel only;
it does not satisfy the regular-volume condition or establish a full
normalization-source counterexample.

## Application to the hypothetical Keller source

In the memo's admitted carrier, `Y=Spec(A)` has `P,Q` regular, and its
resolution pulls them back regularly. The Keller identity
`dP wedge dQ = kappa dx wedge dy` then makes `dx wedge dy` regular on the
resolved boundary. Further blowups preserve regularity. Thus the added
regular-volume hypothesis is established for a source satisfying those
carrier premises; it is not an independent missing source producer within
that admitted setup.

For an actual Keller pair, the polynomial primitive of
`P dQ-kappa x dy` on `A^2` also gives all-component residue vanishing, as the
prior volume-boundary result records. The present conditional theorem neither
constructs such a nontrivial pair nor contradicts the primitive identity.
No W16 status follows. Keep the residue-only claim separate from this
regular-volume Keller-source application.

## Limit and status

No decisive gap found in the stated theorem. The local formal Laurent
countermodel should not be described as a full-carrier example. This review
does not promote W16 or alter authority state.
