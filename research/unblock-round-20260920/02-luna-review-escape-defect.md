# Luna Max review: unconditional escape defect

Reviewer: Luna Max, 20 September 2026. Frozen base:
`3639de37c09e4731bc221df94eb85be1568df3f1`.

Reviewed packet and exact controls:

- packet: `research/unblock-round-20260920/packets/P-S05-kaliman-escape-bound.md`
  (SHA-256 `42ea54990538e649e787d6c77133f087599c05c962f83bc0b5c9bfb4a3a00f87`);
- Theorem-A controls:
  `research/unblock-round-20260920/packets/P-S05-kaliman-escape-bound-thmA.py`
  (SHA-256 `cab3c1181137ed1e5cb8eecbf91f4afeff798a97313a974ae31ea320dac02f7e`);
- global-identity controls:
  `research/unblock-round-20260920/packets/P-S05-kaliman-escape-bound-glob.py`
  (SHA-256 `8436501cfe4d8d2ff6acef58055881945d2acf72c6f4a2af425cc9d022d1b443`).

## Verdict

**PASS WITH SCOPE.** The fibrewise escape identity, its Keller specialization,
the branch lower bound, the global budget, and the Kaliman inequality are
correct at the stated hypotheses. The packet also correctly records that its
pointwise multibranch additivity is not proved. The old seed inequality using
curve-point counts is therefore not promoted through singular or special
points, and this packet does not exclude a nontrivial Keller degree.

## Independent reconstruction

For a reduced fibre (F_c) and a target line not contained in the nonproper
set or discriminant, normalize each component and let (psi=Qcirc
\nu). The generic degree sum of the component maps is (mu). On a projective
normalization, Riemann--Hurwitz with affine ramification retained gives

\[
 d_C=\chi(C)+E_C+R_C.
\]

At a finite target value, the degree of the projective fibre splits into the
indices at affine points, finite-valued punctures, and affine ramification.
The normalization-to-fibre gluing defect is the difference between the number
of normalization points and the number of affine fibre points. Summing over
values therefore gives

\[
 \mu=\chi(F_c)+\sum_d(\mu-|F^{-1}(c,d)|),
\]

with finite support exactly when the line is not contained in the nonproper
set. The controls include the deliberately inadmissible line of
`(x,xy^2+y)`; there the degree deficit makes the sum infinite, as required.

For a Keller pair, etaleness removes the discriminant and the Chau input keeps
the first target coordinate nonconstant on each nonproper component. Hence
every target line is admissible and

\[
 E(c)=\sum_{q\in l_c\cap S_F}(\mu-|F^{-1}(q)|).
\]

Finite-normalization flatness identifies the defect with the length of the
missing part of the fibre. Etale local sections imply, for (q\in h_i),
\(\mu-|F^{-1}(q)|\ge m_i\); at an intersection of components this only gives
the maximum of the branch contributions, not their sum.

Writing the local defect as
\[
 \delta(q)=\sum_{i\ni q}m_i b_i(q)+\varepsilon_q
\]
and summing Euler additivity over the (P)-fibration gives the global relation

\[
 \mu-1=\sum_i m_i+\sum_q\varepsilon_q.
\]

The same calculation uses normalization counts \(\rho_i(c)\), not counts of
curve points \(\nu_i(c)\):
\[
 E(c)=\sum_i m_i\rho_i(c)+\Theta(c),
 \qquad \Theta=\sum_q\varepsilon_q.
\]
The global sign \(\Theta\ge0\) is supplied by the recorded Orevkov input (and
the packet gives an independent derivation); pointwise
\(\Theta(c)\ge0\) is **not** established at multibranch points.

Under Kaliman's irreducible-fibre input, an \(\mathbb A^1\) fibre would make
the fibre equation a variable by Abhyankar--Moh--Suzuki and the Keller pair an
automorphism. Thus for \(\mu>1\), every fibre has Euler characteristic at
most zero, and the exact identity yields
\[
 E(c)=\mu-\chi(F_c)\ge\mu.
\]
This is a valid sharpened escape bound, not a detector: it is compatible with
the non-Keller control and leaves the nontrivial-degree case open.

The packet's smooth-component exclusion is also correct conditional on its
named theorem-level inputs. A smooth nonproper component is an embedded
\(\mathbb A^1\), hence can be made a target coordinate line by
Abhyankar--Moh; Chau's target-coordinate degree statement then contradicts
that line being a component. This target change must not be combined with an
RNS normalization or minimal-degree conclusion.

## Exact controls

Both frozen scripts exit zero. Theorem-A controls check the identity, affine
ramification, gluing, Laurent punctures, reduced non-etale maps, and the
forbidden line contained in the nonproper set. The global controls check the
Euler ledger, the `+1` term in the global identity, and the sharpened bound on
proper and nonproper examples. The mutation outputs are behavioural checks,
not proofs of the universal statements.

## Scope and first unresolved ancestor

Promote only the following claims:

1. the exact fibrewise identity and Keller form (E(c)=\sum_q\delta(q));
2. the local lower bound \(\delta(q)\ge m_i\) and its maximum-at-intersections
   consequence;
3. the global budget and the normalization-count correction, with global
   excess sign supplied by the recorded Orevkov theorem;
4. the Kaliman consequence (E(c)\ge\mu), and the stated smooth-component
   exclusion, under their named AMS/Chau/Kaliman hypotheses.

Do **not** promote the seed claim
\(\sum_i m_i\nu_i(c)\ge\mu-1\) at singular or special values, the
pointwise sign \(\varepsilon_q\ge0\) at multibranch points, or any all-degree
passport consequence. The first mathematical gap is the missing pointwise
multibranch additivity / source-faithful intersection control. No external
literature search was performed in this review, so theorem-level applicability
of AMS, Kaliman and Chau remains at the repository's recorded scope.

Promotion: **INDEPENDENT-PASS-WITH-SCOPE** for
`UNBLOCK_20260920_ESCAPE_DEFECT_UNCONDITIONAL`, with the boundaries above.
