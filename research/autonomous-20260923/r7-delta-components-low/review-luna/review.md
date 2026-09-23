# Independent Luna review: nodal node-tangency control

Status: **INDEPENDENT PASS WITH SCOPE** for the exact affine-complement claim below.

Frozen input: base `1073459e7022bdc998d67676587638ee3ccc27ea`; candidate patch SHA-256 `f71845f0f3b82e2455a5697823ec72fe357765318a36ae91450a2cdd6dfd4b7b`. I verified this digest against `candidate.patch` and checked the per-file hashes in `freeze.json`. The review covers that frozen patch only.

## Claim audited

For

\[
 C_1:y^2=x(x+1)^2,\qquad
 C_2:(y-e)^2=(x-b)(x-b+c_1)^2,
 \quad (b,e,c_1)=(-8/9,4i/27,-1/3),
\]

the affine complement group of the literal two-component curve has a nonabelian quotient isomorphic to (A_4), and hence is not \(\mathbb Z^2\). This is a counterexample to promoting the sampled \(\mathbb Z^2\) result to every point on the union of the two named Delta loci. It is not an actual Keller source, does not meet the source-local OB marking claim, and does not exclude this support in R7.

## Checks

1. **Carrier and singularities.** The parameter has (e^2=-16/729), and exact substitution gives
   \[
   b^3+b^2+4e^2=0,\qquad
   27b^3+108b^2+144b+64+108e^2=0,
   \]
   while (b^3+2b^2+8e^2\ne0). Thus it lies on the C2-through-​n1 and mutual-tangency discriminant factors, and not the C1-through-n2 factor. The three elimination resultants recorded in the proof recompute to \(-4b^3\), \(4(9b+8)^2\), and \(4(3b+2)(3b+8)^2\).

   Both cubics are irreducible: each is a monic quadratic in (y) with a nonsquare cubic right-hand side. Each has one ordinary node from its nonzero double root and simple remaining root. For (C_1), the normalization \((x,y)=(t^2,t^3+t)\) has the two node preimages (t=\pm i), both mapping to ((-1,0)). On (C_2), its node is at ((b-c_1,e)=(-5/9,e)).

2. **Marked node contact.** Substituting the (C_1) normalization into the equation of (C_2) gives, by exact algebra,
   \[
   (t^3+t-4i/27)^2-(t^2+8/9)(t^2+5/9)^2
   =-\frac{8i}{27}(t-i)^2(t+i).
   \]
   Since (dx/dt=2t\ne0) at both (t=\pm i), the two branches of (C_1) are immersed there and have intersection multiplicities 2 and 1 with (C_2). This verifies the special node-tangency configuration claimed in the packet. I independently recomputed the factorization.

3. **Complement presentation and quotient.** I reran the exact x-projection command under local Sage 10.9. Its presentation agrees word-for-word with `node-tangent-correct.log`:
   \[
   \langle a,b\mid a^{-1}ba^2b^{-1}a^{-1},
   (aba^{-1}b^{-1})^2,
   bab^{-3}a^{-1}b^2\rangle.
   \]
   Sage's Zariski--van Kampen implementation uses interval-isolated roots and computes the affine complement presentation; the input here is exact in \(\mathbb Q(i)\), with `projective=False`. The assignment
   \[
   a\mapsto(12)(34),\qquad b\mapsto(123)
   \]
   sends each of the three *literal* relators to the identity. The two images do not commute and generate the 12-element group (A_4). I independently evaluated these words by permutation composition. This supplies a surjection from the presented group onto (A_4), so the group is nonabelian and cannot be \(\mathbb Z^2\). The packet's finite closure check reaches all 12 elements; no classification of the presented group itself is needed.

   The stated rewrite of the relators is also valid: the first is equivalent to \([a^2,b]=1\), the second is \([a,b]^2=1\), and the third is equivalent to \([a,b^3]=1\). The quotient witness above uses the literal presentation, so this rewrite is not a hidden dependency.

4. **Sheared projection.** I reran the `x=X-y/5` computation. It returns a three-relator presentation with the same nonabelian signature. It is a useful projection cross-check, but it is not an independent topology engine and the changed meridian dictionary is not used to make a marked-source assertion. The unsheared exact presentation alone proves the control claim.

## Scope boundary

This proves one exact nonabelian affine-complement control at a simultaneous nodal degeneration. It refutes an unstratified/Delta-wide extension of the sampled \(\mathbb Z^2\) claim, while leaving the generic open strata, source-local OB actions, inactive decorations, and all actual-Keller exclusion claims unresolved. In particular, no argument here transfers the quotient to a marked source complement or produces a Keller map.

Reproduction commands from the packet completed successfully (each below 120 seconds):

```
timeout 120 sage zvk_gen.sage '-8/9' '4*I/27' '0'
timeout 120 sage zvk_gen.sage '-8/9' '4*I/27' '1/5'
python3 check.py
```
