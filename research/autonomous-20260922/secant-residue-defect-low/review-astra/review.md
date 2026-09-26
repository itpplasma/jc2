# Independent secant residue audit

Reviewer: fresh Astra Low `audit_secant_residue_defect_low`, 2026-09-22.

VERDICT: PASS

REVIEWED SCOPE: Generic saturation equality and length defect 544 for the
explicit sheared surface control; the actual Keller source-area sign and
weight on the unramified secant locus; the local 1/h residue formula;
characteristic-zero nonvanishing of its removed-support sum at m=b=1;
and pairwise vanishing for the control's own P²/h weight.

FIRST BAD BRIDGE: none within this scope.

## Frozen packet

Exact base: `c7307765403ec04acf50539f8a392af6524b4509`.
The reproducible packet is `frozen.patch`, SHA256
`f75414cc5787286502bd4bcfc5385e5c31ef914e17dcdae8c0b66ac13834bbaa`.
`freeze.json` records every source digest. The candidate checkpoint SHA256 is
`9718bbeb6271636b9f72b384dcc6393ec0d3bbf0e1aa4b25e9c8cfbb8db8c7ee`;
the executable is `225a3f63afefec2d6a0e089eeb9d741be6010c88068ecb80b9cbf85f7cf2b6af`.
The patch includes full file contents, including the exact preexisting
sheared-map proof and scoped review; its base need not equal the author's
older source-read revision. No authority status is changed by this audit.

## Reconstruction

The exceptional source fibres in the prior reviewed proof imply that the
full distinct-collision relation over P=0 has dimension at most one.
Its secant-line image therefore misses the generic line in the two-dimensional
parameter space. Roots in the three P=0 classes have degrees 4,10,10;
the first two share v=0 and the last has v=-4/27. Generic simple roots give
14·13+10·9=272 ordered pairs. The modular oracle below independently
certifies a specialization with all simplicity and W-separation guards,
so these open conditions are nonempty even without a transversality appeal.

Finiteness can be justified directly without a stronger all-line theorem:
the full map has finite fibres, so its off-diagonal fibre product has
dimension at most two. Sending a pair with unequal X coordinates to its
unique nonvertical line has generic fibres of dimension at most zero
(or empty if not dominant). On P≠0 the two-output and full-output schemes
agree. On P=0 there are only finitely many line roots. Thus the generic
I-algebra is finite. This supplies the precise generic finiteness used here;
local injectivity alone should not be read as an unexplained assertion
about arbitrary parametrized curves.

At every removed pair, u=P(z),q=P(w) are regular coordinates and h is a
unit. In the surface relation the derivative with respect to v is
2v0+4/27≠0. Modulo u-q, the second defining function has leading term
u²(W(a_i)-W(a_j))/(2v0+4/27), a nonzero coefficient. The local algebra
has length two, and D_W is a unit. Away from P=0, P²D_W lies in I, so
I and J agree. Decomposing the finite Artinian algebra into its local
factors proves J=I:P^infinity, including scheme structure, and the length
loss 544. The Jacobian residue equals this local complete-intersection
length in characteristic zero; it is not a vanishing theorem.

For the Keller sign, write A=P_line'(z), B=P_line'(w), C=Q_line'(z),
D=Q_line'(w). On the collision locus the z,w derivative matrix is
[[A,-B],[C,-D]]/h. Applying its inverse to the m,b derivative vectors,
and taking z_m-z z_b (the coefficient of dz wedge (z dm+db)), gives
(P_y(w)D-BQ_y(w))/(h J0)=-kappa/(h J0).
The formula is valid precisely where J0≠0. It extends as a rational-form
identity, not as an assertion that every collision fibre is unramified.
For the control kappa is replaced by P(w)². Signs and endpoint orientation
therefore match the candidate.

Under the ordered coordinate changes (z,w)→(u,q)→(u-q,q), the Jacobian
factor is z_i'(u)z_j'(q), with positive sign. Multiplying both denominator
functions by h multiplies the numerator by h², so the numerator 1/h
becomes h. Eliminating u-q leaves exactly
(z_i(u)-z_j(u))z_i'(u)z_j'(u)/(v_i(u)-v_j(u)) du.
Its numerator has coefficients A0,A1, and its denominator has coefficients
(c_i-c_j)u²+(e_i-e_j)u³. Expanding the inverse denominator proves formula
(13), including its minus sign. Interchanging i,j negates both h and the
v difference, so the residues agree. Multiplication by u² leaves a regular
form; the true control weight has zero contribution at each pair.

## Independent behavioral oracle and modular lift

`oracle.py` constructs inverse branches by iterative coefficient cancellation
in the original polynomial P, without the author's derivative formulas for
alpha,beta,c,e. It substitutes those series into original v, forms and divides
the resulting Laurent series, and reads the coefficient of u^-1 directly.
The run exited 0; `oracle.log` records 272 order-two denominators, group
sums 68 and 51, and total 18 in GF(101). It checks pairwise zero for the true
P² weight. As a deliberately changed-weight control, the symmetric weight 1
produces opposite pair residues and cancels. These checks test behavior,
not agreement of repository text with a patch.

The modular result legitimately certifies rational nonvanishing here.
The root polynomials have degree-preserving unit leading coefficients at
101. Their distinct roots lift over an unramified extension of Z_101.
All P' and W-difference denominators, along with 2,3,27 and d, are units
by the checked guards; h is a unit as well. Thus every summand is integral
in that extension, and reduction commutes with the finite sum. Permuting
roots within each rational root polynomial leaves the sum unchanged, so
its characteristic-zero value lies in Q (and in Z_101). A zero rational
value would reduce to zero, contrary to 18. This proves nonvanishing at
m=b=1 and hence nonidentity of the generic rational sum. It does not infer
any universal identity from finitely many samples.

REPLACEMENT ARGUMENT: none needed; the explicit dimension argument above
makes the generic finiteness justification independent of all-line bounds.

CONDITIONAL SUFFIX THAT SURVIVES: The Keller rational source-area identity
is an actual-source calculation, but a universal global vanishing or degree
constraint on its residue remains an additional unproved producer.

UNNECESSARY DEPENDENCIES: No collision-boundary author's checkpoint,
all-line collision theorem, large elimination, or exact rational numerator
is needed for the reviewed claim. Only the explicit map, finite fibres,
and the displayed polynomial surface identity are used.

NON-CLAIMS: No global Keller residue vanishing, Euler-Jacobi degree bound,
source integrality, plane Keller counterexample, or inverse identities.
Saturation is generic in m,b; it is not asserted to commute with special
fibres containing genuine P=0 full collisions. The nonzero transplanted
1/h correction cannot be identified with the control's source-area defect.

REOPENING CONDITION: Changed defining map, residue convention, numerator,
or universal source application requires a fresh scoped audit.
