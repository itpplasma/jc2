# All-index corank-one residue rigidity and its sharp rank-zero boundary

23 September 2026. ChatGPT connector session. **AUTHOR-PROOF; independent
review required.** Read base `e0a0211c7253999c5506388e1dae6072dd1a9013`.
Additive result; no existing node, proof or review is modified.

## Scope and relation to prior work

Target: the finite map of the ACTUAL source normalization, not its abstract
boundary data. The theorem is pointwise, so it applies on irreducible or
reducible target support and at arbitrary infinity, provided its smoothness
and unique-local-ramification hypotheses hold at the point in question.

`docs/simple-ramification-and-replicated-budget.md` (9 September) already
proves the index-two residue-one theorem and gives an index-three,
residue-two countermodel. They are NOT new here. The addition is the explicit
all-index corank-one theorem, its same-image replication/type-compatibility
consequence, and an all-residue-degree family showing why rank zero cannot
be silently discarded. No claim of literature priority is made.

## 1. Local theorem

Let F:(Y,p)->(A^2,F(p)) be a finite complex analytic map germ, with Y smooth.
Assume its entire ramification divisor near p is

    (e-1)M,             e>=2,

where M is a smooth reduced curve, and assume rank(dF_p)=1. Let B be the
individual analytic image branch of M. Then the induced map

    M -> normalization(B)

is unramified at p. If B is singular of multiplicity k>=2, it has a single
Puiseux pair

    (k, k(e-1)+1),                                      (10)

and the local finite degree is

    d_p=k(e-1)+1.                                       (11)

If B is smooth, the germ is a transverse cyclic fold: local degree e and
unramified restriction to B. In all cases, setting k=mult(B),

    d_p-e=(k-1)(e-1).                                   (12)

These are statements about an individual branch, not the multiplicity or
analytic type of a multibranch target germ as a whole.

### Proof

Choose source and target analytic coordinates using rank one so that

    F(s,t)=(s,G(s,t)).

Subtract G(s,0) from the second target coordinate. This is an invertible
analytic target change and leaves the Jacobian unchanged. Now G(s,0)=0.

If ds restricted to M is nonzero, M is a graph t=eta(s). Its image is a
smooth graph with first coordinate s, so the residue map is unramified.
After translating t, `G_t=t^(e-1)*unit`; the order of G(0,t) is e, proving
the local-degree assertion in this case.

Otherwise ds vanishes on the tangent of M. Smoothness writes M as
`s=h(t)` with h(0)=h'(0)=0. This h cannot be identically zero: then
`G_t=s^(e-1)*unit` and G(0,t)=0, contradicting finiteness. Write

    h(t)=c t^k+O(t^(k+1)),       k>=2, c!=0,
    G_t(s,t)=(s-h(t))^(e-1) A(s,t),       A(0,0)=A0!=0.   (13)

The exact primitive is

    G(s,t)=integral_0^t (s-h(v))^(e-1) A(s,v) dv.         (14)

For a fixed t, put s=h(t) in (14) and substitute v=t w. The first
nonzero coefficient is

    G(h(t),t)=A0 c^(e-1) C_(k,e) t^(k(e-1)+1)
               + O(t^(k(e-1)+2)),
    C_(k,e)=integral_0^1 (1-w^k)^(e-1)dw > 0.            (15)

This positivity only proves that a rational numerical constant is nonzero;
no order or real structure is assumed on the original complex coefficients.
One can equivalently expand it as
`sum_(j=0)^(e-1) (-1)^j binom(e-1,j)/(kj+1)`.

The two image-coordinate orders are k and k(e-1)+1, whose gcd is one. If
the map to the normalization had local degree r, r would divide BOTH
orders. Hence r=1. After an analytic change of the smooth source-curve
parameter the first coordinate is t^k; (15) supplies the first exponent
not divisible by k, namely k(e-1)+1. Its gcd with k is already one, so
there are no subsequent characteristic pairs. This proves (10).

The source fibre over the origin is cut out by s=G(0,t)=0. Formula (13)
gives ord_t G(0,t)=k(e-1)+1. Its length is the local finite degree (a
finite map between smooth surfaces is flat locally, or use this
one-variable quotient directly). This proves (11)-(12). QED.

## 2. Global residue-degree gate

Let pi:Y->A^2 be a finite map, and let M=A^1 be a smooth boundary component
with normal index e>=2. Assume Y is smooth along M and that no other
ramification component meets M. Suppose its image D has normalization A^1,
as for an actual Keller nonproper component. The map to the normalization
is a finite polynomial map

    psi:A^1 -> A^1,          deg psi=f.

Finiteness of psi follows by normalizing D, or directly because M is finite
over D and its lift to the intermediate normalization is finite.

By section 1, every point where psi ramifies has rank(d pi)=0. Thus

    Ram(psi) is supported on {p in M : rank(d pi_p)=0},
    sum_(p in M) (r_p-1)=f-1.                           (16)

The second equality is simply the degree of the polynomial derivative in
characteristic zero. In particular:

    [rank(d pi_p)=1 for every p in M]  ==>  f=1.         (17)

This excludes the smooth everywhere-corank-one part of R4. It does not
exclude R4 with rank-zero points. For e=2 the simple Jacobian has order one
and therefore rank zero is impossible; (17) recovers, rather than improves,
the old SR residue-one result. A singular surface or singular boundary
curve requires a separate adapter and is not covered by this proof.

## 3. Replication and compatibility for several missing primes

Assume a collection of such everywhere-corank-one missing components M_j
maps onto the SAME irreducible target curve D. By (17) each map to D^nu=A^1
is an isomorphism. It therefore encounters every individual branch of D
once, even at self-intersections. Put

    tau(D)=sum_(t in D^nu) (mult_t(D)-1).

At each selected branch, (12) gives the local correction. Hence component j
contributes precisely

    sum_p (d_p-e_j)=(e_j-1) tau(D).                      (18)

For any intrinsically singular branch of multiplicity k, its characteristic
pair must be (k,k(e_j-1)+1). Its analytic/topological branch type is fixed.
Consequently all these e_j agree whenever tau(D)>0. This conclusion needs
actual isomorphisms to D^nu, not just equal generic meridian cycle lengths.

Conversely, if D has two singular branches whose characteristic pairs do
not admit the SAME integer e in (10), NO component above D can satisfy
rank(d pi)=1 everywhere. For example, an A_4 branch (2,5) needs e=3,
whereas an A_6 branch (2,7) needs e=4. An everywhere-corank-one component
cannot meet both. A purported source must contain a rank-zero point (or
fail one of the stated smoothness/separation hypotheses).

These exclusions apply across the one-prime, two-prime, multiprime and
special-infinity sectors, but only to the explicitly stated corank-one
subclasses. They do not declare R1, R2, R3, R4 or R6 empty.

The old source budget can consume (18) on these exact components; on other
components their actual correction terms must be kept. This is the
all-index corank-one analogue of SR section 5, not a new Euler identity.

## 4. Sharpness: unbounded residue degree on smooth finite models

For each integer r>=2 set ell=2r-1 and define polynomials on A^2_(a,b)

    U=ab,
    V=sum_(j=0)^r c_j a^j b^(ell(r-j)),
    c_j=(-1)^(r-j) binom(r,j)/(ell(r-j)-j).               (19)

Every denominator is nonzero: its vanishing would require j=r-1/2.
With the convention J(U,V)=U_a V_b-U_b V_a,

    J(U,V)=b V_b-a V_a=(a-b^ell)^r.                      (20)

The sole reduced critical curve M={a=b^ell} is a smooth affine line, and its
normal index is e=r+1. The differential has rank zero at the origin.

Both a and b are integral over C[U,V]. Explicit equations are

    sum_j c_j U^j b^((ell+1)(r-j)) - V b^r=0,
    sum_j c_j U^(ell(r-j)) a^((ell+1)j) - V a^(ell*r)=0. (21)

Their leading coefficients c_0 and c_r are nonzero constants, so they may
be made monic. Thus the polynomial map (U,V) is finite.

Along M,

    U=b^(2r),           V=C_r b^(r(2r-1)),
    C_r=sum_j c_j=-2^r (r-1)!/(2r-1)!! !=0.             (22)

For the last identity, put i=r-j and use the partial-fraction identity
`sum_i (-1)^i binom(r,i)/(z+i)=r!/[z(z+1)...(z+r)]`
at z=-1/2, multiplying by 1/(2r). This proves the displayed formula
for C_r, including its nonvanishing, for every r.

The image is a branch parametrized primitively by
`(tau^2,C_r tau^(2r-1))`, and tau=b^r. Therefore the residue degree is r,
with ramification r at the origin. It is unbounded despite a smooth source
and a single smooth ramification component.

The fibre at the origin has length

    I_0(ab,V)=I_0(a,V)+I_0(b,V)
              =r ell+r=2r^2.                           (23)

This is also the global generic degree: the weights wt(a)=ell, wt(b)=1
make U,V weighted homogeneous, their only common zero is the origin, and
finite flatness over the regular target gives the degree there. The local
correction relative to e times residue ramification is
`2r^2-r(r+1)=r(r-1)`.

For r=2, set a=-x-y^3, b=y. Then (U,V)=(-H_2,-H_1/2) for
`H=(x^2-(4/3)y^6,xy+y^4)`, the degree-eight control already in SR
section 7. Thus that case is exactly the old example, not a new case. Formula (19)
extends that control to all r; it does not turn it into an original-plane
Keller source. Removing M gives A^1 x G_m, not A^2. Hence these maps do not
satisfy the original source-Euler budget, and are NOT counterexamples to JC2.

## 5. Necessary hypothesis mutation

To see why UNIQUE local ramification is essential, take

    F(s,t)=(s,t^(2r)+s t^r),         r>=2.

The differential has rank one at the origin, and the smooth critical
component M={s=-2t^r} maps by t -> (-2t^r,-t^(2r)), with residue
ramification r. There is ALSO the critical component t=0, of multiplicity
r-1. It meets M at the origin. This violates exactly the single-component
hypothesis of (13); it is not a counterexample to the theorem.

## Evidence boundary

`check_constraints.py` verifies formulas over QQ, including a hand-written
Fraction polynomial Jacobian engine and independent SymPy differentiation,
Groebner fibre lengths, nonconstant-unit corank-one examples, and the
hypothesis mutation. It passed 226 exact assertions in this session.
The uniform statements rest on the proofs above, not on those finite tests.
No independent mathematical reviewer or formal kernel is claimed.
