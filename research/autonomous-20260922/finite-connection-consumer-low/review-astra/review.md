# Independent audit: finite stable submodules

22 September 2026. Fresh Astra Low review using proof-audit.

VERDICT: PASS.

REVIEWED SCOPE: For the actual normalized plane Keller pair and the literal
module H=C[x,y]/Jac(u,C[x,y]), every finite C[u]-submodule stable under
the displayed connection vanishes. This establishes the consumer, not its
missing finiteness producer. The separate genus-zero checkpoint is reviewed
below only at its explicitly conditional scope.

FIRST BAD BRIDGE: none in the frozen main proof.

## Frozen inputs and sources

Base: 28f19566fb3eeab8d2a34c99e74668c6b950328e.
Proof SHA-256: 0bb5e4879a0f4ba7a146345ad923df1e074dc009286213c2693397d8858a4820.
Patch SHA-256: 44ed0d2708d019e5b9715dda3dedb70c681ad4d4d7557a26343b4dadf713bc83.
Both file hashes were independently checked. The patch contains the main
proof, not the genus-zero checkpoint. These checks establish provenance,
not mathematical validity.

I read PLAN/frontier, the mathematical transfer/literature contract, the
candidate, and the three-dimensional normalization control. For the separate
checkpoint I reused the unchanged scoped constant-adjoint-residue and
marked-constancy reviews; their geometric producers were not re-audited.

Primary source read: Deligne's [author-hosted LNM 163 scan](https://publications.ias.edu/sites/default/files/Number9.pdf),
II.6.13 (printed p.106), II.7.9 (p.118), its proof through II.7.10
(pp.119–120), and II.5.9 (p.97), with adjacent setup. II.6.13 supplies the
required finiteness and comparison after shrinking; II.7.9 has no properness
hypothesis. II.5.9 supplies full faithfulness for regular algebraic
connections. I also read the full [April 1971 erratum](https://publications.ias.edu/sites/default/files/Erratum%20to%20SLN%20163.pdf):
it deletes II.1.23–24 and repairs II.4.1, retaining the imported conclusions.
This is verification of exact cited statements and applicability, not an
independent reconstruction of the book's dependency closure. The author's
PDF digest was not independently recomputed.

## Reconstruction

The coframe du,dv is globally invertible since its determinant is one.
Its dual derivations are epsilon,delta with the stated signs; their
commutator annihilates both coframe coordinates and is zero. Consequently
epsilon descends to H and obeys the connection Leibniz rule.

If epsilon(a)=delta(b), then d(a dv+b du)=0. Polynomial contraction with
the Euler field supplies a polynomial primitive f; comparison in the
coframe gives a=delta(f). Thus ker(nabla:H->H)=0. No primitive on a
punctured or completed source is substituted for a polynomial primitive.

For finite stable N, its torsion T is stable because p n=0 implies
p^2 nabla(n)=0. The finite module T has a common nonzero annihilator.
Differentiating p t=0 and using stability shows that Ann(T) is closed
under differentiation. Minimal degree forces this ideal to contain 1.
Thus T=0 and N is finite free over C[u]. This argument does not prove H
torsion-free: the common annihilator depends on finiteness. Localization
therefore embeds N_K in H_K even if H itself has torsion.

The generic fibre is a smooth affine curve, and its entire relative
differential module is S_K dv. The relative de Rham complex is exactly
S_K --delta--> S_K dv, so its degree-one cohomology is H_K. Lie derivative
by the lift epsilon fixes dv and differentiates its coefficient. This
identifies the actual connection with Gauss–Manin, including its sign,
rather than merely identifying two vector spaces. The trivial coefficient
connection is regular; shrinking the smooth base invokes the verified
imports and gives a regular geometric connection with this generic fibre.

The horizontal generic inclusion can be spread out after clearing finitely
many denominators and removing rank-drop points. More directly, at infinity
tensor with C((t)), t=1/u. Intersect a logarithmic lattice of the ambient
connection with the resulting differential subspace. The intersection is
finite free over the DVR, contains suitable t-multiples of a subspace basis,
and is stable under t nabla_(d/dt). It is thus a full regular lattice for
N. At finite points N already has a polynomial connection matrix, hence
has no singularity. This proves precisely the regularity needed for II.5.9.

A polynomial linear system has an entire horizontal solution for each
initial vector; uniqueness and simple connectedness remove monodromy.
Taking a nonzero initial value gives a nonzero analytic horizontal map
from the trivial connection. Both algebraic connections are regular, so
full faithfulness algebraizes that map into a global section of N. Its
image in H contradicts the kernel calculation. This step would fail for
the rank-one exponential connection, whose infinity singularity is irregular.

The plane restriction is real: a single derivation cokernel computes the
whole relative H1 only in the displayed relative-curve situation, and the
two-term equation produces a closed form because du,dv span all source
one-forms. The dimension-three control lacks these identifications.

## Separate checkpoint: conditional pass

Reviewed additional file: genus-zero-checkpoint.md, SHA-256
b87ff860cbc946db6215037660097d9583bf6c6bfcdbd91fba7dfab5569ccd8b.
This is a separate snapshot, not part of the frozen main proof above.

For a member of the reviewed marked logarithmic space, the only poles of
its generic differential are simple poles at the marked rational sections.
In genus zero these sections identify the complete curve with P1_K.
Matching the constant residues by a constant sum of dlog functions leaves
a holomorphic differential, hence zero. Lie differentiation of each dlog
is relatively exact. The resulting rational primitive has no pole at a
retained source point because its differential is regular there in
characteristic zero. This proves generic horizontality in H_K.

Generic horizontality alone does not imply horizontality in H. The
checkpoint correctly identifies this missing inference: C(u)/C[u] with
derivative is a nonzero torsion connection module. No finite stable lattice
has been produced by the generic argument.

The stated additional condition that every original affine u-fibre is
connected repairs this particular torsion issue. Smooth connected curves
have a single component; a function killed by the nowhere-vanishing tangent
derivation is constant. Reducing delta(b)=(u-c)a modulo u-c therefore gives
b=b0+(u-c)d, and cancellation gives a=delta(d). This proves injectivity
of every u-c on H and hence torsion-freeness. Then generic horizontality
becomes global and the main kernel calculation kills the class. A nonzero
complete logarithmic differential cannot be rationally exact: a pole of
a primitive would give a pole of order at least two in its derivative;
without poles the primitive is constant. Thus the conditional exclusion
passes whenever the marked logarithmic space has positive rank. Rank zero
supplies no contradiction. Connected complete fibres do not establish the
needed connectedness after deleting boundary points.

REPLACEMENT ARGUMENT: none needed for the main proof. The checkpoint's
connected-affine-fibre condition is a valid additional hypothesis, not an
unconditional repair of the missing source producer.

CONDITIONAL SUFFIX THAT SURVIVES: A nonzero injective logarithmic carrier
would contradict the main theorem if its differential closure were finite.
The genus-zero checkpoint establishes generic horizontality and its stated
connected-affine-fibre conditional exclusion only.

UNNECESSARY DEPENDENCIES: Main theorem needs neither special-fibre
irreducibility, genus/residue bounds, unit-ideal generation, nor finiteness
of the entire H. Analytic full faithfulness avoids a separate growth proof.

NON-CLAIMS: No finite-closure producer, universal torsion-freeness of H,
unconditional genus-zero exclusion from this checkpoint, inverse identity,
novelty determination, CAS result, or formal verification. JC2 stays open.

REOPENING CONDITION: A changed geometric adapter or coefficient connection
requires review. To advance the consumer, produce a nonzero finite stable
submodule; to advance the checkpoint, supply lawful global torsion control
or the stated original-affine-fibre connectedness.

Only this review file was written. No authority, author file, index, commit,
or push was changed.
