# Independent all-row recurrence cross-check

Evidence: predictions and proof-of-interface packet, not a new H9 closure claim.
Decision: FOLLOW THROUGH by cross-checking the complete source ideal against the newer R10-07 filtration computation. Do not duplicate its prefix as a novel result or weaken the full source ideal to that prefix.

## Exact sibling pins and reconstructed inputs

R10-07 branch tip read: e7d3710a5d0cc75b01df6b1beed809b2741e0ee4.
Read:
- 003-twelve-row-source-family.md, blob d59f9314a45a91b803a34e4e0f15f1c3c9d3f5a0;
- source_row_field.py, blob a7073a809e143a869cc954e78c1ccec7cd6abd63;
- check_source_prefix.py, blob b9b1452afce15bcd7c375580610f744ba5228120.

Its first twelve source rows have a three-parameter normalized family; this is sibling work, not our new result. The native-source basis and bracket have been proved independently in 004; the full recurrence and finite-row principle were proved independently in 012. Our 197-coordinate coefficient construction supplies an independent whole-source comparison, including all original marking equations.

## Interface with the unshifted native basis

Let v=x*y^4-1 and B=x^a*y^b*v^j, with a=0 or b<4. Under the unshifted composite x=t^16+z*t^11,y=t^-4,

    B=z^j*t^(16a-4b-5j)*(1+z*t^-5)^a.

Under the translated composite x=1+t^16+z*t^11,y=t^-4 its highest radial row is the SAME, while all additional terms are strictly lower. Indeed x=t^16*(1+z*t^-5+t^-16) and v=z*t^-5+t^-16. The two coordinate determinants are both -4*t^6.

The COMPLETE constant-Jacobian equations in either chart are equivalent to the same original polynomial equation, by injective pullback and exact source reconstruction. This does not assert equality of their component jets. Therefore the unshifted finite recurrence may be checked against our full original coefficient ideal without erasing the translated source marking.

For this particular rectangle and inequalities, all legal native basis columns are individually source-supported. Each required source functional is either constant or increasing along (1,4), so its maximum on a column is at an endpoint. The full face constraint fixes its specified native column. The native lower-column spaces have dimensions 70 and 127, equal to the independently computed affine variation dimensions in 007. Their columns are linearly independent by 004 and lie in those variation spaces, so they exhaust them. The fixed contact rows supply the same affine translate. This is a fixed-family interface proof, not a claim about every polygon or every mixed adapter.

The three physical kernel parameters of R10-07 have exact values in our original 197-coordinate parametrization:

    A2 = native coefficient (4,3,10) of G = z_196,
    A5 = native coefficient (3,1,9) of G = z_191,
    A6 = native coefficient (3,0,10) of G = z_194.

These equalities were obtained by exact native coefficient extraction from every original x,y coefficient, not by matching labels. A native coefficient (a,b,j) is sum_(r>=j) binom(r,j)*c_(a+r,b+4r) over its finite rectangle.

## Predictions before independent recurrence execution

1. Native column enumeration must give 73 and 131 total columns, including 3 and 4 fixed contact-top columns; the free counts must be 70 and 127.
2. Every accepted new source coefficient must insert ALL later binomial descendants, not only its first row. The complete component-drop bounds are 47 and 64; every source row through drop 111 must remain.
3. Constant-field row operations must retain every zero-row compatibility polynomial. No unknown parameter may be inverted or numerically specialized.
4. Before drop 13, the no-gauge calculation must agree with the sibling prefix after setting only its three explicit target gauges to zero. This experiment will retain the gauge variables rather than silently remove them.
5. Later rank/compatibility counts are not assumed. Any compatibility constraint is retained even when the recurrence proceeds; no reduction modulo an unproved equation is allowed.
6. The constructed source polynomials are checked by the independent normal-basis bracket, not by reusing the contact row matrix. A full positive claim would require the entire original source ideal, not just a successful prefix.
7. No finite-family outcome will be promoted to universal H9 or UniversalCollapse.
