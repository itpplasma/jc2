# Independent joint-algebra core review

PASS scalar equivalence, prescribed-node and complete individual-zero-divisor narrowing, and exact rational-character countercontrol. No multiple-common-zero falsifier or uniqueness theorem is supplied. The general closed-rational-form partial-fraction statement is not needed for this independent proof.

Frozen author sol-20261002-joint-algebra.md SHA256 17da93fcc2dc88ad03695c035bd716c0a7cb7ec69357efa7bd3619d8039cd70c. Base 1c31b4fefc97e258b4545d3ac71fca91ccdaab61; full tracked HEAD patch SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855. Author input manifest records its untracked inputs. This review independently reconstructs algebra from the literal fields and full joint hypotheses.

For commuting A,B with div1, their determinant D satisfies A(D)=B(D)=D. Evaluating i_(A-B)vol and dD on A,B gives D in both cases, proving A-B=H_D. Conversely div A1 and A(D)=D imply B=A-H_D has div1, determinantD and commutes with A, by [A,H_D]=H_(A D)-(div A)H_D.

At a common prescribed node, C=A+B has radial identity derivative. Formal nonresonant linearization makes C=u partial_u+v partial_v. Commuting A,B then have only linear monomials and are the specified complementary projections. The constant-divergence condition fixes the local volume density constant. Consequently D has two transverse simple branches and A,B each vanish on one of them.

If an A-zero were isolated, the commuting B flow would preserve that isolated point, so B also vanishes there; the preceding local form contradicts isolatedness. Thus all A-zeros form divisors. Writing A=f A0 with coefficient gcd f gives 1=f div A0+A0(f); along f=0 this forces df nonzero and A0 nonzero, so f is reduced, all its components smooth and disjoint. Off f any zero of A0 would be isolated, already excluded. The same holds for B. Their common zeros are transverse intersections of their actual zero divisors, and all remaining determinant factors must stay in the source record.

Independently expand the exact countercontrol with D=xy:

    A=(x-x^2y,xy^2), B=(-x^2y,y+xy^2).

Each divergence is1; A(D)=B(D)=D; A-B=(x,-y)=H_D. Direct determinant expansion gives D. Their individual zero loci are x=0 and y=0, with only common origin and the required derivatives. Their exact dual forms are dlogx+dD and dlogy-dD, so the extra exact term survives whole-plane polynomial extension.

For rational simultaneous eigenfunction R with weights(a,b), C=A-B=x partial_x-y partial_y becomes x partial_x in field coordinates(x,D). Rational C-eigenfunctions are x^n h(D), n=a-b in Z. The B-eigenvalue equation gives h'/h=n+b/D. At infinity a rational logarithmic derivative is O(1/D), forcing n=0; its finite divisors then force h=constant D^b with b integer. Therefore every rational character has a=b, a rank-one lattice. No rational joint torus coordinate system of any independent character basis exists, despite the whole-plane commuting div1 pair and correct common node.

Generic positive linear combinations have only the origin: off the axes their coefficient equations r-(r+s)D=0 and s+(r+s)D=0 cannot simultaneously hold. This is explicitly not a rationally-integrable single-field control. Entire coordinates X=x exp(D),Y=y exp(-D) conjugate the pair analytically; no rationality of those coordinates is claimed.

Thus the first invalid source-reconstruction bridge is joint div1 plus node data implies polynomial or rational joint eigenoutputs. Actual polynomial character data remains stronger, and the separately reviewed source-admission equivalence reconstructs precisely a Keller pair when it is supplied.
