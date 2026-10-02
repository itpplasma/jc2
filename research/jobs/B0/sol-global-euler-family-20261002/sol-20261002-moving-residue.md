# Moving-center residues: exact scalar limit and trace narrowing

Result: exact all-center connection identities and a scoped no-go for
scalar residue differentiation. No joint infinity sign, marked conductor
allocation, or JC2 conclusion is produced. Independent Luna review pending.

## Frozen inputs and quantified carrier

Base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Controller-supplied initial patch SHA256:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
This supplied digest is recorded as provenance, not independently recreated.
Read-input SHA256:

- mathematical-contract.md:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- research/coord-20260926/proof-paths/b0-path.md:
  `ada024153c083463da4f872b92d5260276696044be732a094e3334f4a3f097ae`.
- weighted-euler-globalization-20261002/result.md:
  `3c4535b370b39bb371d4a110cdd995cf90ec137369e1a572e5d140eac16f3928`.
- residue-cross/campaign-20261002/luna-review.md:
  `6f0e4a8f175626506e4cac888ae2a62c9946727e21a2d881795ed6cfd7159fe1`.

Use ONE arbitrary actual P,Q in S=C[x,y], J(P,Q)=kappa!=0,
R=C[P,Q], K=Frac(R), L=Frac(S), mu=[L:K]. Set

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(-P_y partial_x+P_x partial_y)/kappa,
    E_ab=r(P-a)D_P+s(Q-b)D_Q.

Weights are arbitrary positive coprime integers r,s. Centers belong to the
actual finite-etale target open U. All statements about corner residues
are conditional on the complete compactification hypotheses of the cited
residue review; they do not assert that one corner presentation works for
every center or weight. No literature, hosts, clusters, commits, pushes,
or shared authoritative state were used or changed.

## 1. Flat transport exists on the affine family

The invertible Jacobian gives D_P(P)=1, D_P(Q)=0, D_Q(P)=0,
D_Q(Q)=1, and [D_P,D_Q]=0. Direct differentiation gives
div D_P=div D_Q=0 and div E_ab=r+s. Moreover

    [D_P,E_ab]=r D_P,       partial_a E_ab=-r D_P,
    [D_Q,E_ab]=s D_Q,       partial_b E_ab=-s D_Q.

Consequently the derivations on S[a,b]

    nabla_a=partial_a+D_P, nabla_b=partial_b+D_Q

commute with one another and with E_ab (E_ab acts only on S). They also
annihilate P-a and Q-b. This is an exact flat transport system on the
affine family; it uses both full polynomial outputs and no selected jets.

It gives formal local transport around every finite fiber point. It does
not give complete algebraic flows, local finiteness of E_ab, or regular
transport at every infinity point. D_P and D_Q can have poles in reciprocal
charts, even though their affine coefficients are polynomial.

## 2. The scalar derivative hierarchy does not allocate corners

At each finite E_ab zero, DE_ab is conjugate to diag(r,s). The Grothendieck
residue with numerator 1 is therefore 1/(rs). The complete finite sum is
mu/(rs). Constant-divergence numerators give only scalar multiples:

    sum_fin Res((div E_ab)^j dx dy/(E_ab(x)E_ab(y)))
      = mu*(r+s)^j/(rs),                  j>=0.

Thus the trace and trace-squared local characteristic numerators in this
affine convention do not supply an independent finite invariant. This
statement is about these scalar affine numerators, not all projective
characteristic-class formulas with their own boundary corrections.

On any parameter domain where the same complete two-corner residue
presentation is valid and its local terms vary holomorphically, write

    R_x(a,b)+R_y(a,b)=-mu/(rs).

For i+j>0 this implies exactly

    partial_a^i partial_b^j(R_x+R_y)=0.

These equations are derivatives of the total identity. As a functional
system they leave R_x=F and R_y=-mu/(rs)-F for arbitrary holomorphic F.
This is a scoped algebraic no-go for obtaining allocation from the scalar
sum and its derivatives alone. It does not assert that arbitrary F is
realizable by actual Keller sources, or dismiss individual-residue
equations derived from the complete source.

One cannot silently fix the old Hamiltonian rectangle during center
variation. In the convention E=X_H+(r+s)x partial_x, X_H=H_y partial_x-
H_x partial_y, the exact identity is

    H_ab=H_00-(r a/kappa)Q+(s b/kappa)P+constant.

The added terms can change the highest rectangle and both corner ideals.
Any claim of individual-center invariance requires regular transport of
the complete corner data, or an explicit accounting of its failure.

## 3. Trace moments expose a concrete global extension obligation

For h in L define T_h=Tr_(L/K)(h). On U, for h in S,

    T_h(a,b)=sum_(p in F^-1(a,b)) h(p),
    partial_a T_h=T_(D_P h), partial_b T_h=T_(D_Q h).

Proof: over a sufficiently small simply connected neighborhood in U,
the mu inverse branches exist; differentiating h on each branch gives
D_P h or D_Q h. Summing proves the identities there and therefore as
rational identities in K. They use the same source, degree, and sheets.

The finite h-weighted Grothendieck sum is T_h(a,b)/(rs). A global residue
formula for such a numerator must retain every additional boundary term
introduced by its poles; the two-corner formula for numerator 1 cannot
automatically be reused for unbounded h.

There is an exact finite trace consumer. If

    T_(x^j), T_(y^j) belong to R,       1<=j<=mu,

then x and y are integral over R. Indeed the mu K-conjugates of x have
power sums T_(x^j); Newton identities in characteristic zero make every
elementary symmetric coefficient lie in R. Their monic degree-mu
characteristic polynomial annihilates x. The same applies to y. Hence
S=R[x,y] is finite over R. The actual Keller map is then finite etale;
as a complex covering of the simply connected affine plane its degree
is one, and the existing mu-one inverse consumer applies.

This is a conditional consumer, not a producer of trace regularity.
It identifies a precise possible all-center gain: polynomial extension
of these complete trace moments across the actual nonproper locus.
Conversely, finite S/R implies those moments lie in R, since traces of
integral elements are integral and R is integrally closed. Thus this
finite trace-extension condition is equivalent to finiteness in this
source setting; it cannot be imported as a harmless cohomological premise.

## 4. Named falsifiers and the first unsupported bridge

Exact inverse control: P=x,Q=y gives
E_ab=r(x-a)partial_x+s(y-b)partial_y, one finite residue 1/(rs), and
T_(x^j)=P^j, T_(y^j)=Q^j. It validates the connection signs and the trace
consumer. It is not a strict m,n>=2 rectangle control.

Uniform Laurent control from the frozen globalization input:

    P=1+x^-n, Q=-x^(n+1)y/n, n>=2, J=1,
    x^n=(P-1)^-1, [L:K]=n.

The conjugates x->zeta*x give exactly

    T_(x^j)=0 for 1<=j<n,
    T_(x^n)=n/(P-1).

For y=-nQ*x^(-n-1), the same conjugations also give
T_(y^j)=0 for 1<=j<n. Therefore every prescribed fixed initial moment
cutoff is passed by choosing n larger than that cutoff, while the nth
x moment has a genuine target pole. This is exact in characteristic zero;
no finite search, genericity, or extrapolation is involved. The failed
original-plane extension row remains nu_(x=0)(P)=-n. The control is not
a polynomial Keller counterexample and is not spliced into one.

First unsupported bridge: the affine flat connection and the complete
scalar residue sum do not establish regular transport of both infinity
corner functionals, nor extension of the full trace moments across the
nonproper target locus. Producing either from separate polynomiality of
P,Q requires new mathematics. The Laurent pole identifies the exact
source hypothesis a repair must use; finite prefix vanishing is inadequate.

Gain: an exact all-center commuting connection and a finite, source-global
trace-extension obligation. Surviving suffix: complete trace extension
=> S finite over R => finite etale degree one => all polynomial inverse
identities. No corner sign or marked B0 conductor implication is asserted.
