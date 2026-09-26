# Factor identity follow-up: what it says on the generic factor

26 September 2026. **SCOPED NARROWING.** The full identity has a clean
factor-local interpretation, but the available packet does not turn it into a
relation on the two marked boundary coefficient tables.

Let `A=C[x,y]`, let `G=Q^2-P(P+1)^2=h C`, and suppose `J(P,Q)=1`. In
`Omega_A^2/(h)`, differentiation gives the exact coefficient identity

`C dh wedge dP = dG wedge dP = -2Q dx wedge dy`.

At the generic point of the irreducible curve `h=0`, both `C` and `Q` are
nonzero: `C` is coprime to `h` by squarefreeness. If `Q` vanished identically
on `h`, the equation `G=0` there would force `h` to divide `P` or `P+1` as
well. In either case, modulo `h`, both `dP` and `dQ` are multiples of `dh`;
hence `dP wedge dQ=0 mod h`, contrary to `J(P,Q)=1`. Consequently
`dh wedge dP` is a generator of
the conormal determinant at the generic point. Equivalently, the map induced
by `(P,Q)` from the normalization of `h=0` to the smooth locus of the target
cubic `Q^2=P(P+1)^2` is generically unramified. This is the factor-local
meaning of the equation; it does not itself select a boundary branch.

The needed missing bridge is a comparison between this generic conormal
trivialization and the expansions at the two specified source valuations.
The packet gives the orders and initial products `H_i(h)H_i(C)=G_i`, but no
map from those initial forms (including the double root at `w_0=0`) to a
normalization place of `h=0`, nor a residue/degree formula transporting the
conormal identity to such a place. Without that comparison, taking orders of
the displayed identity in the ambient two chart valuations only recycles the
full product valuation; it does not assign the double root or restrict the
seven-root partition.

**Hostile falsifier boundary.** Finite-jet source lifts can satisfy source-ring
membership, both chart substitutions, and any prescribed finite truncation of
the Jacobian coefficient equations. They can therefore falsify a proposed
argument that obtains a global chart/branch constraint from bounded
coefficient data alone. They are not exact-J sources and do not carry the
required global factor/cofactor identity, so they are not counterexamples to
an implication using the entire exact-J tower. The signed-factor control is
also non-Keller (`J(0,0)=0`) and is not an exact-J falsifier.

**Disposition:** no nontrivial common-table or root-grouping constraint is
established from this packet. The precise gap is the missing transport of the
generic conormal module identity to the marked valuation places, with its
residue or degree data controlled on the normalization of the actual factor.
