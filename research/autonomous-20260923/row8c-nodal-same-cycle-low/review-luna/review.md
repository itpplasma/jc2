# Independent Luna review — nodal same-prime fibre transport

23 September 2026. Fresh review of the frozen author packet. I did not edit the
proof, its patch, or authoritative files.

## Frozen inputs

- Frozen base: `cfc6e0915d2db4322cc1991bc7ce360f79e82db5`, equal to the
  checkout inspected for this review.
- Proof SHA-256:
  `a5df153f95458f320069301015423f1253b708ff8649e023e44d5ff7100b07dc`.
- Candidate patch SHA-256:
  `d0cbfd34ac2e05e42eb3e2e2f90fda811415619ddd95985baaaf6fb7cede6aca`.
- Both hashes agree with `freeze.json`; the patch adds precisely the proof
  recorded in the packet.

## Verdict

**PASS-WITH-SCOPE** for the restricted monodromy transport theorem. Under the
stated actual-source assumptions—global polynomial normalization of degrees
(2,3), an ordinary node isolated from other components of the complete
nonproper divisor, one residue-degree-one missing prime (M), and normal
index (e=3)—the marked positive weighted fibre satisfies

\[
  \rho(h)|_{S_M}=\rho(m)^4|_{S_M}=\rho(m)|_{S_M}.
\]

Thus its action on this selected cluster is a 3-cycle, not the identity
obtained in the cuspidal case. The proof does not realize such a nodal
component in a noninvertible Keller map. It supplies no contradiction for the
separated \((N)/(1,9)\) leaf when that leaf has the stated component-peripheral
marking, and it does not identify an arbitrary full-link JSJ fibre with that
marking. No JC2 conclusion follows.

## Reconstruction of the geometric transport

The normalization form is correct. After translating the parameter and
applying affine changes, the degree-(2,3) coordinates have the form
\((t^2,t^3+a t)). The zero coefficient gives the cusp; a nonzero coefficient
can be rescaled to \(-3\). For
\[
  \gamma(t)=(t^2,t^3-3t),
\]
the only self-identification is \(t=\sqrt3\) with \(t=-\sqrt3\), and
\(\gamma'\) is nonzero at both points and everywhere else. These are two
separate preimages on (M), because its degree-one map to the normalization
is an isomorphism.

The proposed frame is transverse:
\[
 n(t)=(1/3,t/2),\qquad \det(\gamma'(t),n(t))=1,
 \qquad \det D\Phi=1-z/6.
\]
Removing discs around the two node labels and all cross-component
intersections leaves a compact parameter domain on which \(\gamma\) is
embedded. Compactness and the inverse function theorem then give a thin tube
on the finitely many compact paths used. The proof correctly avoids claiming
a tube through the node or a uniform tube over a noncompact parameter domain;
the critical value (z=6) also explains why the weighted radial path cannot
be substituted for the thin section.

For each deleted point, the selected local (M)-cycle is an orbit in the
finite étale cover off its own smooth image branch. At a cross-component
intersection, disjointness of missing primes lets one isolate the source
neighborhood of the point of (M); no ramification divisor over the other
component meets that neighborhood. At either node label, the same argument
applies to the corresponding smooth node branch. The opposite node branch
has no missing-prime divisor in this local component, so the selected cover
extends étale across it. In the nonrotating normal frame, the boundary loop
around the deleted parameter disc is nullhomotopic in the complement of the
selected branch. Its restricted action is therefore the identity. This
argument is applied separately at both node preimages and transports each
cluster by its own connector; it does not relabel or identify the two local
clusters at the node.

The positive normal section is a section of the same trivialized normal
tube throughout the punctured parameter domain. Thus the outer parameter
circle is the product of the whiskered deleted-disc circles with no added
normal meridian. Each factor is identity on the transported (S_M), giving
\(\rho(\lambda_R)|_{S_M}=1\). This restricted-action argument is compatible
with the Fable-B crossing control: it makes no claim about all retained
sheets or about an anonymous component-curve cover.

## Peripheral framing and sign

The curve equation is \(f=y^2-x(x-3)^2\). Substitution of the proposed tube
gives
\[
 f(\Phi(t,z))=z\bigl((1-z/12)t^2-3+(2/3)z-z^2/27\bigr).
\]
I independently expanded this polynomial identity over the rationals. For a
fixed small positive \(z\) and \(t=R e^{i\theta}\), the leading term has
winding 2, so \(\operatorname{lk}(\lambda_R,C)=2\). The positive weighted
(2,3) fibre runs once longitudinally and has linking number 6: its leading
homogeneous representative has leading value of (f) with winding 6. Since
a positive meridian has longitudinal degree zero and linking one, the
peripheral coordinates give
\[
 h=\lambda_R m^{6-2}=\lambda_R m^4.
\]
The +4 sign and exponent are correct. On the three-letter meridian cycle,
\(m\) is a 3-cycle, hence \(m^4=m\).

## Controls and scope boundary

- **C/285:** the proof uses one explicit normal frame and one connector system.
  It does not use independently rewhiskered local groups or infer subgroup
  generation from an abstract permutation fingerprint; the S3 wrong-frame
  countercontrol is not triggered.
- **Fable-B:** the proof transports only the same (M)-cycle. At a node it
  justifies filling the other branch only in the selected local component;
  it does not assert that omitted cross-component factors vanish on arbitrary
  retained sheets.
- **C3 control:** this is a two-dimensional normal tube around a plane curve
  and its knot peripheral torus. The three-dimensional control has a surface
  branch locus and a five-sphere end, so this statement does not apply to it
  and gives no dimension-free invertibility inference.

The weighted fibre in the theorem is the component's own knot-peripheral
class. A consumer may infer (o=3) only when its target fibre is exactly this
marked class; the component hypotheses alone do not settle the marking of a
full-link JSJ fibre. The first possible failure of a broader use is that
marking identification, not the local node transport or the +4 framing.
