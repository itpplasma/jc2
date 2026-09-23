# Independent Luna review: repaired G44 column and face reduction

23 September 2026. **VERDICT: INDEPENDENT-PASS-WITH-SCOPE (IPWS).** The
necessary polynomial column-and-face reduction follows from the pinned G44
input packets, including the separate \((-3,0)\) aligned-successor case.
The quadratic-field control is an exact degree-\((22,33)\) polynomial pair
with bracket \(-x\), and its ordinary top forms do not have the prescribed
G44 shapes. This retires a face-equation-only exclusion. It does not exclude
the G44 chart, prove arbitrary row-8c admission, or prove JC2.

## Frozen inputs

- Base: `304052a51d8063b6c28fc9f23179b5c07962497d`.
- Candidate patch SHA-256: `d1686ef3feaaeacd25bd0af3a533a81d93df463d41dbcf84c57091809e5554f5`.
- The candidate patch digest and the packet's pinned proof/control hashes
  match the frozen manifest. Its two input proof/review pairs are unchanged
  at their recorded SHA-256 values and each input review has the stated
  conditional G44 scope.

I checked the cited statements of GGV17 Theorem 2.6 and Proposition 8.2
against the pinned PDF, then followed the edge, shear, endpoint, and
reciprocal-coordinate calculations in the candidate. I also ran a separate
sparse-monomial oracle in `independent_oracle.py`. It implements the
quadratic field as reduced rational coefficient pairs and computes the
bivariate bracket by sparse differentiation and multiplication, rather
than using the author's checker or its recurrence implementation.

## Edge and successor reduction

The lower-root shear has the stated \((-1,4)\)-weight effect: its correction
has smaller weight, it preserves the Laurent bracket, and under the pinned
reciprocal map it is the polynomial shear that yields the displayed ordinary
top forms. The GGV17 entrance has \(a>b>0\), coprime degrees \(2,3\),
positive face values, and a nonzero constant bracket.

For an aligned next endpoint, the inequalities give
\(0\le b'<8\), \(4b'-a'<11\), and \(D=21b'-8a'>0\). The divisibility
condition leaves exactly \((5,2)\) and \((13,5)\); the diagonal is
forbidden by Theorem 2.6(4). The extra \((-3,0)\) endpoint is correctly
separated from that census. At its direction \((-1,3)\), Theorem 2.6 and
the \(L(1)\) condition force the auxiliary endpoints to be \((1,1)\) and
\((-2,0)\). The eigenvector equation forces the face to be a power of
\((X^3Y-c_0)\); the paired face has the same root and multiplicity ratio.
The translation \(Y\mapsto Y+c_0X^{-3}\) preserves the relevant earlier
forms and moves this case to the already excluded aligned endpoint range.

One line in the secondary successor argument compresses the two endpoint
assignments. The finite check is: for either \(A=(5,2)\) or \(A=(13,5)\),
the endpoints are \((-1,0)\) and \((2,1)\). Assigning \((2,1)\) to
\(P\) and \((-1,0)\) to \(Q\) makes both edge normals exactly
\((-3,8)\), contradicting strict succession. The reverse assignment gives
distinct normals from the two normalized starts, contradicting that both
polynomials have the common next direction required by Proposition 8.2(2).
Thus neither assignment is possible. This supplies the small omitted
case split; it does not change the claimed conclusion.

The remaining next edge has endpoints \((2,1)\), \((-1,0)\) in the
claimed order. Mapping \(X^aY^b\mapsto x^{3b-a}y^b\) sends weight
\((-3,8)\) to \((3,-1)\). The two total-degree and weight bounds imply
\(i\le6\) and \(i\le9\), with equality columns \(y^{16}\) and
\(y^{24}\). The lattice points on the two faces give exactly
\(xy\,a(xy^3)\) and \(x\,b(xy^3)\), of respective univariate degrees
5 and 8 with nonzero constant terms. Their bracket has weight 3, the same as
\(-\kappa x\), so the displayed face equation follows by direct
differentiation.

## Exact quadratic-field control

The sparse oracle verifies every coefficient of \([P,Q]+x\) is zero in
\(\mathbb Q[r]/(h)\). The discriminant of \(h\) is negative and
\(h(0)\ne0\), so this is a quadratic number field and \(r\ne0\).
The support has total degrees \(22,33\), x-degrees \(6,9\), and the
highest total-degree components are the single monomials
\(r x^6y^{16}\) and \(b_8x^9y^{24}\). The oracle rejects both the wrong
bracket sign and the mutation \(Q\mapsto Q+x\). Since for nonzero
\(\alpha\) the prescribed forms \(c y^{16}(y+\alpha x)^6\) and
\(d y^{24}(y+\alpha x)^9\) have respectively seven and ten nonzero
monomials, these one-term top forms explicitly do not have the G44 shape.

## Audit card

**FIRST BAD BRIDGE:** none. The only compressed step is the harmless two-case
endpoint check described above; both cases are incompatible with the
successor hypotheses.

**CONDITIONAL SCOPE:** assuming the reviewed d=22 common-chart contract and
the two pinned original-frame/polynomial-consumer results, the stated
column-and-face presentation and exact face-only control follow.

**NON-CLAIMS:** no full G44 exclusion, no actual-source admission for
arbitrary row-8c data, and no unrestricted Jacobian-conjecture conclusion.
