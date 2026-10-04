# Global completion test: a proved two-layer inverse, and two audited global bridges

2026-10-04. AUTHOR ARGUMENTS; independent mathematical reconstruction NOT RUN.
Read base: `2677a2a100519a17d92bae41c77fc40dfc3516f5` in `itpplasma/jc2`.
Consumer: `B0_NEW_GLOBAL_INPUT`. No unrestricted JC2 proof or counterexample.

## 0. Disposition

The fourth-order degree-cap calculation is already published at the read base.
It is not repeated as a new result. This packet does three different things:

* Reconstructs the complete two-homogeneous-layer inverse theorem from the
  preceding conversation attachment, including the resonant degree pair.
* Executes the source/target-hyperplane part of the queued mixed-intersection
  test. It gives an exact classical quadratic inequality, not a new marked sign.
* Checks an entire fixed-degree Keller family with a fixed target value: its
  extra inverse branches escape to infinity. This is a THREE-variable control
  and a refinement of the September 9 escape calculation, not a plane example
  or a newly discovered obstruction mechanism.

Only the first item is a positive inverse theorem, and its two-layer hypothesis
is substantive. The other two items do NOT prohibit every geometric or
coefficient-space approach. They specify which proposed implications remain
unsupported. No new layer-count, degree-count, or parameter-jet census is opened.

## 1. A complete inverse theorem for two nonlinear homogeneous layers

Let F be a polynomial plane map over C with constant nonzero Jacobian. Put
b=F(0), L=DF(0), and normalize by the actual affine target isomorphism
Fbar(z)=L^(-1)(F(z)-b). Suppose

    Fbar(z)=z+H_m(z)+H_n(z),       2 <= m < n,

with homogeneous vector fields of the indicated ORDINARY total degrees.
Either nonlinear layer may be absent. Then

    H_m+H_n = v phi(ell),        ell(v)=0,
    Fbar^(-1)=id-H_m-H_n,
    F^(-1)(w)=(id-H_m-H_n)(L^(-1)(w-b)).                 (1)

All maps in (1) are polynomials on the original source and target planes.
This is an author reconstruction, not a historical-priority claim and not a
reduction of arbitrary Keller pairs to this support condition.

### Homogeneous algebra

If nonzero homogeneous binary forms A,B have positive degrees a,b and J(A,B)=0,
Euler's identities give a A dB=b B dA. Thus A^b/B^a has both derivatives zero
in C(x,y), hence is constant. Unique factorization shows:

    A^b=c B^a; equal degrees imply proportionality;
    coprime degrees imply A=c1 ell^a, B=c2 ell^b.

Here ell is linear in the coprime case; its degree follows from the total
degrees, not from an assumption on factors. A homogeneous vector H satisfying
div H=0 and J(H1,H2)=0 is therefore a shear: H=v h with v constant, and
v.grad(h)=0 implies h is a power of a linear form annihilating v.

### Nonresonant case

The equation det D(id+H_m+H_n)=1 separates by degrees

    m-1, n-1, 2m-2, m+n-2, 2n-2.

They are all distinct except for n=2m-1. In the nonresonant case both
self-Jacobians and both divergences vanish. Write the two shears as

    H_m=c ell^m(-ell_y,ell_x), H_n=e k^n(-k_y,k_x).

Their mixed Jacobian is

    mnce (ell_x k_y-ell_y k_x)^2 ell^(m-1) k^(n-1).

Its vanishing in the polynomial domain forces the same direction, unless a
layer is zero. No positivity argument over the complex numbers is used.

### Resonant case n=2m-1

The top equation J(H_n1,H_n2)=0 makes those components proportional. Conjugate
source and target by the same invertible linear map so H_n=(A,0), H_m=(U,V).
The identity linear part is preserved. The exact remaining equations are

    U_x+V_y=0,       A_x+J(U,V)=0,       J(A,V)=0.       (2)

If V is nonzero, coprimality of m and 2m-1 gives
A=a ell^(2m-1), V=b ell^m, ab != 0, ell=alpha x+beta y.
For alpha != 0, divergence gives

    U=-(b beta/alpha) ell^m+c y^m.

The second equation of (2), after canceling alpha ell^(m-1), is

    a(2m-1) ell^(m-1)=bc m^2 y^(m-1).

The nonzero x^(m-1) coefficient on the left is impossible on the right.
For alpha=0 rescale ell=y. Then U=-bmxy^(m-1)+c y^m, but
A_x+J(U,V)=-b^2m^2y^(2m-2) != 0. Thus V=0 was necessary.
Equation (2) now gives U_x=A_x=0. Both layers are the same-direction shear.

Finally ell(z +/- v phi(ell(z)))=ell(z). Consequently H(z +/- H(z))=H(z),
which proves BOTH inverse compositions in (1), including the affine adapter.

### Scope control

The actual polynomial automorphism

    F=(x+y^2, y+(x+y^2)^2),
    F^(-1)=(x-(y-x^2)^2, y-x^2)

has three nonlinear homogeneous degrees 2,3,4 and is not a single shear.
Nothing above removes this third degree from an arbitrary map. This control
is not a counterexample to invertibility. It prevents extending the stated
shear classification beyond its proved hypothesis.

## 2. The mixed-hyperplane test on the actual resolved map

Let F:A2->A2 be the original dominant polynomial plane map, d=max(deg P,deg Q),
and mu its generic field degree. Resolve its projective rational extension by
point blowups p:W->P2_source, so q:W->P2_target is a morphism. Let

    h=p^*[line],       H=q^*[line].

Use TOTAL-TRANSFORM exceptional classes e_i, not the strict-transform basis.
The elementary blowup intersection table and the resolved linear system give

    h^2=1, h.e_i=0, e_i.e_j=-delta_ij,
    H=d h-sum m_i e_i,  m_i>=0,
    h.H=d, H^2=mu, sum m_i^2=d^2-mu.                    (3)

Additional blowups with no base multiplicity simply have m_i=0. H is nef
because it is the pullback of an ample class by a morphism. Formula (3) uses
the actual pair, not an unrelated surface with the same function field.

Take any real divisor class D supported on p-exceptional curves and write
D=sum a_i e_i. Even for EFFECTIVE D its a_i need not be nonnegative: the total
and strict bases differ. Then exactly

    D^2=-sum a_i^2,      H.D=sum m_i a_i,
    (H.D)^2 <= (d^2-mu)(-D^2).                          (4)

Indeed the difference between the right and left sides is

    sum_(i<j) (m_i a_j-m_j a_i)^2.

For d^2>mu, equality holds precisely when (a_i) is proportional to (m_i).
For d^2=mu, all m_i vanish and equality in (4) holds for every D; the
proportionality conclusion must NOT be used in that degenerate case.

Every divisor over the finite target but outside the original affine source
is p-exceptional: the strict source line at infinity maps into target infinity.
The same-source proof of this fact is in `docs/full-normalization-ruling.md`.
Thus (4) applies to any chosen weighted finite-target boundary cycle lifted to
W, while retaining all its components. It does not identify H.D with R_fin.
That identification would require its own exact marking and residue adapter.

### What this does and does not prove

For nonzero effective p-exceptional D, D^2<0; hence D cannot be nef. In fact if
D were nef, every component of its effective presentation would have
nonnegative intersection with D and their weighted sum D^2 would be >=0.
It is therefore invalid to insert an effective marked exceptional cycle into
a positivity theorem as if effectivity implied nefness.

Equation (4) controls one linear intersection by the self-intersection norm.
It supplies neither a bound on -D^2 for the required ramification marking nor
the missing same-centre conductor inequality. The calculation closes the
HYPERPLANE-ONLY subtest, not the whole marked-intersection-pairing job. A
source-specific restriction on the actual marked coefficients or an additional
pairing could change the conclusion; it has not been established here.

The calculation is classical intersection linear algebra. Introducing the word
Hodge does not make it a new JC2 restriction. It is recorded to keep subsequent
work from counting (3)-(4) or assumed nefness as the missing sign theorem.

## 3. Whole polynomial families: a fixed target can lose inverse branches

The following general statement has a short geometric proof. Let f:A^n->A^n
be polynomial etale over C, f(0)=0, Df(0)=I, and let its fibre over 0 have r
points. It is finite and reduced because f is etale. Define the entire family

    f_t(z)=t^(-1)f(tz),      f_0=id.

Let Gamma be its fibre over the FIXED target section 0. Then

    Gamma = A1_t disjoint-union (r-1 copies of Gm_t),    (5)

where the points associated to u in f^(-1)(0)\{0} have coordinates u/t.
This holds scheme-theoretically. The total map (t,z)->(t,f_t(z)) is etale, so
Gamma->A1_t is etale. Its zero section is open and closed (a section of a
separated etale morphism). The complementary affine scheme has empty t=0
fibre, so t is a unit in its coordinate ring. After inverting t, the coordinate
change u=tz identifies it with the product of Gm and the nonzero points of
f^(-1)(0). This proves (5), with no discarded components.

In particular Gamma is proper over A1_t iff r=1. In the nontrivial case,
all quotients of its ring by t^N retain ONLY the zero-section factor. Formal
completions of this fibre do not see the escaping sheets. This does NOT say
that the finite coefficient data of the polynomial map contain no information
about invertibility; those are different objects.

### Archive credit: the mechanism was already proved

The September 9 `ATTEMPT.md`, Section 4, at archive
`4bf6992e6c5577dfd34301ce336bffeda775a045` already proves the stronger full
collision-algebra identity

    K_(f_t) = K_f tensor C[t,t^(-1)].

The companion `DIAGONAL.md` identifies the invisible coefficient-adic factor.
Both were read in full here after the current paths returned 404. The
fixed-target fibre calculation (5) is a concrete specialization/reconstruction,
not a new discovery of homotopy escape, and not grounds for another equivalent
separatedness programme without a new plane-specific premise.

### Exact three-variable source control, at one fixed target value

Start from the repository's ORIGINAL three-variable polynomial map

    h=1+xy,
    a=h^3 z+y^2 h(4+3xy),
    b=y+3x h^2 z+3xy^2(4+3xy),
    c=2x-3x^2 y-x^3 z.                                  (6)

The map and its attribution are inherited from `docs/control-normalization.md`.
We use only identities recomputed here: J(a,b,c)=-2 and the three points
(0,0,-1/4), (1,-3/2,13/2), (-1,3/2,13/2) have image (-1/4,0,0).
Let p=(0,0,-1/4), L=D(a,b,c)(p),

    L=[[0,0,1],[-3/4,1,0],[2,0,0]],
    g(z)=L^(-1)((a,b,c)(z+p)-(a,b,c)(p)),
    T_t(z)=t^(-1)g(tz).

These are actual polynomials; T_0=id, and J_z T_t=1 identically. All source
degrees are <=7 with one cap independent of t. An exact lex Groebner basis of
the entire zero-fibre ideal, ordered z,y,x,t, is

    z-(27/4)t x^2,       y+(3/2)x,       t^2 x^3-x.       (7)

Thus its COMPLETE coordinate ring is

    C[t,x]/(x(tx-1)(tx+1))
       = C[t] x C[t,t^(-1)] x C[t,t^(-1)].              (8)

The three factors are pairwise comaximal; the last two make x=+/-t^(-1).
For t!=0 the whole fixed-target fibre consists of exactly

    (0,0,0),
    (1/t,-3/(2t),27/(4t)),
    (-1/t,3/(2t),27/(4t)).                               (9)

The last two go to the source hyperplane at infinity when t tends to zero.
The proof is the equality of ideals in (7), not three sampled witnesses.
Modulo t^N, t^2 x^2-1 is a unit, so x=y=z=0. All those thickenings therefore
have ring C[t]/(t^N), even though the generic fixed-target fibre has three points.

This is a THREE-variable calibration, not a plane Keller counterexample. It
refutes a dimension-free inference from whole-plane polynomial coefficients,
bounded forward degree, etaleness and an identity special fibre to nonescape.
It does not refute a theorem using a genuinely plane-specific premise. The
same source map and the general escape mechanism were already in the repo.

## 4. Exact stopping point and what an admissible continuation must add

The two-layer theorem proves inversion only at its support hypothesis. No
lawful reduction producing that hypothesis for arbitrary Keller sources is
known in this packet. The order-four result already on main is not replayed as
new progress, and no campaign adding one more layer or jet is proposed.

For the geometric route, the precise absent input is a constraint on the
actual finite-target marked cycle beyond the quadratic totals in (3)-(4).
For the family route, (5) shows that mere forward boundedness and formal
neighbourhoods at the identity do not supply nonescape. The corresponding
universal properness assertion cannot be assumed: at a generic regular target
value r is the field degree, so it contains the original injectivity problem.
The two-dimensional source must contribute an additional argument.

This pass did not prove R_fin<=0, I*T=0, a uniform inverse-degree bound, or a
new unrestricted source exclusion. It integrates the valid positive theorem
and prevents two already-defeated global implications from being silently used
as its missing adapter. The full JC2 target and all accepted statuses remain.

## Evidence and review boundary

- Preceding conversation artifact `jc2_degree_budget_continuation_20261004/result.md`,
  Section 1: source of the two-layer theorem, reconstructed above. It was not
  included in the order-four commit; no priority claim.
- `docs/full-normalization-ruling.md` at the read base: actual source/target
  resolution and the source-exceptional nature of finite-target missing curves.
  The intersection calculation is proved above from the blowup basis; no
  unchecked positivity import is needed.
- `docs/control-normalization.md` at the read base: exact map (6), which is
  recomputed independently in verify.py. Its existing source attribution is
  retained; no historical claim is imported from an unverified web snippet.
- Archive `4bf6992e6c5577dfd34301ce336bffeda775a045`,
  `research/stafford-generalization-20260909/DIAGONAL.md` and `ATTEMPT.md`:
  full texts read, especially DIAGONAL Sections 2 and 5 and ATTEMPT Section 4.
  Do not relabel those mechanisms as new discoveries.
- `verify.py` checks exact determinant identities, both inverse compositions,
  all-coordinate Groebner elimination, pairwise-comaximal factor certificates,
  and the intersection identity. Finite loops are regression controls only.
- Independent mathematical review NOT RUN. The CI receipt reports only checks
  actually executed. CI never certifies the universal mathematics or accepts a
  mathematical gate. No workers or cluster jobs are launched by this packet.
