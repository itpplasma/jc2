# E continuation: exact infinity defect and a complete bounded trace-zero control

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty unresolved. No CAS, gate, Lean or
independent review is asserted. The calculations are written all-degree
proofs. Previous checkpoint: note 02, commit
`4d6682e6a179b7c6af2260e4013c3e6d2970b127`.
Dependency refresh: `6b7dc851bab5fe3ced339f2329a7387fad7e3f91`.
The arriving scoped review of note 01 and the finite-multiplication escape
note/review were read. Neither changes the inputs used here.

## 1. Source, complete spaces and the changed mechanism

Use the actual generic curve C/k, k=C(t), full affine boundary S and
q from notes 01--02, with g>=2. Let

    E=sum_(p at infinity)m_p*p,
    Z=sum_(finite omitted b)e_b*b,
    Kq=div(dq)=Z-E-S,
    Fcal=L(2*Kq+S)=L(2*Z-2*E-S),
    Acal=L(Kq+Z).

At finite b both Fcal and Acal have lower bound 1-2e_b. At every q-pole p,

    f in Fcal: v_p(f)>=2m_p+1,
    a in Acal: v_p(a)>=m_p+1.

Every other point is retained and regular. Before splitting, divisor
and residue degrees are weighted. These are the COMPLETE spaces, not
polynomials in q alone.

Let c(t,q) be the degree-less-than-Delta representative of the finite-value
velocity, for the complete squarefree omitted-value polynomial Delta.
The previous packet constructs on the actual source the finite-boundary
connection

    Vc=D0+c*Dq, nabla_c=Vc+c_q,
    nabla_c(f)=D0(f)+Dq(c*f).                            (1.1)

This removes the finite-boundary lifting issue. We now test the remaining
infinity claim rather than infer it from finite stability. There are two
separate obstructions: the complete infinity defect of (1.1), and its
scalar projection to the distinguished E functional. They must not be
identified. Section 6 gives a complete all-degree control separating them.

## 2. An unnormalized Hamiltonian cannot preserve any finite k-space

**Lemma H.** Let L/k be a function field with k=C(t), q transcendental
over k, and let T be any C-linear operator on L with

    T(t*f)-t*T(f)=u(t,q)*f

for a nonconstant-in-q u in k[q]. No nonzero finite-dimensional k-subspace
W of L is T-stable.

Proof. If T(W) subset W, tW subset W makes uW subset W. Multiplication by
u is then a k-linear endomorphism of finite-dimensional W. Its characteristic
polynomial gives p(u)*f=0 for every f in W, with p in k[X] monic and
nonzero. A nonzero f and the field property imply p(u)=0. But a nonconstant
polynomial in the transcendental q is transcendental over k. Contradiction.

For the original nonproper Hamiltonian H=Delta_q*D0-Delta_t*Dq,
[H,t]=Delta_q. Thus if deg_q Delta>=2 it cannot preserve any nonzero finite
k-space, including Fcal. Adding an arbitrary zeroth-order multiplication
term to H, or multiplying H by a nonzero base scalar, does not repair this
commutator obstruction. A finite Mcal over R is NOT a finite k-space.

This exact no-go is the reason to use the normalized delta-lift Vc from
note 02. Its commutator with t is 1. It was constructed from the FULL
logarithmic derivation module, not by an illegal division of H on B.

## 3. Sharp local infinity formula for the normalized density connection

Suppose r=deg_q c>=2 and let C_r in k* be its leading coefficient. At a
split pole write

    q=v*z^(-m)+..., f=f_l*z^l+..., v*f_l!=0.

Since D0(q)=0, D0(z) has order at least one. Thus D0(f) has order at
least l. On the other hand

    Dq(c*f)=d(c*f)/dq.

If l!=r*m, its exact first term is

    C_r*v^(r-1)*(r-l/m)*f_l*z^(l-m*(r-1)).              (3.1)

The exponent is below l, so D0(f) cannot cancel it. If l=r*m the displayed
coefficient vanishes and later terms must be retained; this is a genuine
resonance, not permission to use a generic leading-term argument.

In particular nabla_c(Fcal) has at worst m*(r-1) extra orders at pole p.
It defines a FINITE infinity-defect map

    beta_c:Fcal -> direct_sum_p
       z_p^(2m_p+1-m_p*(r-1))*K[[z_p]] /
       z_p^(2m_p+1)*K[[z_p]],                            (3.2)

by taking all coefficients below the Fcal bound. It is k-linear before
splitting: nabla_c(b*f)=delta(b)*f+b*nabla_c(f), and the first term has
zero image in (3.2). This is not a claim that nabla_c itself is k-linear.
The map descends with every conjugate and residue degree.

**Theorem IF.** For the complete Fcal of a genus-at-least-two curve,

    nabla_c(Fcal) subset Fcal  iff  deg_q c<=1.          (3.3)

The zero polynomial is included on the right.

Proof of sufficiency. If deg c<=1, Vc is regular and logarithmic at all
q-poles. It was already logarithmic at every finite omitted point, and
c_q is a base scalar. Hence it preserves every defining valuation bound
of Fcal, at retained points and at all boundary points.

Proof of necessity uses the WHOLE RR space. Over a splitting field set
D_F=2*Kq+S. Its degree is 4g-4+s, s=deg S>=1. For a split pole p,

    deg(D_F-2p)=4g-6+s>2g-2.

Curve duality therefore gives H1(O(D_F-2p))=0. The first two local
coefficients of a global section of O(D_F) at p can consequently be
prescribed arbitrarily, while all other pole bounds remain in force.
This is a completeness/jet-surjectivity argument, not a guessed basis.

Choose f of exact order l=2m+1 at p. Formula (3.1) violates its bound,
except when r=(2m+1)/m. For integers r>=2,m>=1 that exception is exactly
(r,m)=(3,1). In that case prescribe first coefficient zero and the second
nonzero: f has order l=4, and (3.1) has nonzero coefficient 3-4 and order
2<3. Thus beta_c is nonzero in every case. Its k-linearity and base-change
compatibility show that a witness exists over k, not only after splitting.
This proves (3.3).

For an actual Keller source, Fcal is contained in the original generic
affine ring because dq is its coframe. A nonzero base multiplier converts
any such witness into an ORIGINAL polynomial f0. Since beta_c(s*f)=s*beta_c(f),
the defect survives this clearing. Thus the theorem supplies source
polynomial witnesses to failure of raw normalized stability; it does not
claim that such failure is itself a contradiction to polynomiality.

## 4. The scalar E obstruction is an exact projection of beta_c

Write rho_b(f)=Res_b(f*dq), with all residue-field traces inserted before
summing over closed points. The original distinguished functional is

    Lambda(f)=sum_b Tr(delta(alpha_b)*rho_b(f)).         (4.1)

Because Vc preserves every finite omitted point and every finite pole
bound, residues of nabla_c(f)*dq are delta(rho_b(f)). Moreover q-alpha_b
has order e_b, so multiplication by q replaces its residue by alpha_b
times that residue. The global residue theorem for q*f*dq gives

    sum_b Tr(alpha_b*rho_b(f))=0.

Differentiate it with the extended delta. Thus the finite residue sum of
q*nabla_c(f)*dq is -Lambda(f). Applying the global residue theorem again
gives the precise infinity formula

    Lambda(f)=sum_(p at infinity) Tr Res_p(q*nabla_c(f)*dq)
             =-sum_(p at infinity) Tr Res_p(c*f*dq).     (4.2)

The second equality follows from (1.1), regularity of q*D0(f)*dq at
infinity, and Res(q*d(c*f))=-Res(c*f*dq).

An element satisfying the Fcal infinity bound contributes zero to the
first residue in (4.2): its order after multiplication by q and dq is at
least zero. Therefore (4.2) factors through beta_c. But that scalar
projection can have a large kernel. Nonzero beta_c(f) does NOT by itself
prove Lambda(f)!=0 or failure of a bounded D0 correction for that f.

This distinction is relevant to the source task. The required bounded
step is D0(f)=g+Dq(a), g in Fcal,a in Acal. Equation (1.1) supplies the
formal choice a=-c*f, but it need not obey the Acal infinity bounds. A
legitimate different correction must preserve the COMPLETE finite
principal parts and repair infinity; finite stability alone does not
produce it. The next section exhibits both possibilities exactly.

## 5. A full all-odd-degree source-space decomposition

For odd n>=5 let k=C(t),

    F(q)=q^n+q+t, C: y^2=F(q), U=C minus {y=0,infinity}.

F is generically squarefree, g=(n-1)/2, every finite omitted point has
e=2, and the unique infinity point has m=2. This is the localized
non-Keller control, not the whole polynomial plane. The full Fcal bounds
are finite v>=-3 and infinity v>=5.

Let jmax=(3n-5)/2. The COMPLETE space is the direct sum

    Fcal_plus = {A(q)/F(q): deg A<=n-3},
    Fcal_minus= {A(q)/y^3: deg A<=jmax}.                 (5.1)

Proof. Decompose by the involution y->-y. An invariant function is rational
in q. Finite order >=-3 on C permits at most a simple pole at each root of
F in q, giving A/F with A polynomial. Its infinity order is 2n-2deg A,
so >=5 gives deg A<=n-3. An anti-invariant function is y times a rational
function of q; the same bound permits a denominator F^2, giving A/y^3.
Its infinity order is 3n-2deg A, giving deg A<=jmax. There are no other
finite poles. This proves exhaustion, not just inclusion of basis elements.
The two dimensions add to

    (n-2)+(3n-3)/2=(5n-7)/2=3g-3+(n+1),

in agreement with RR for the COMPLETE boundary of n+1 geometric points.

The source-field trace to k(q) vanishes on the entire minus part and is
2A/F on the plus part. Every individual residue of f*dq on the minus
part is also zero: at y=0, q has an even local expansion in y, and
A(q)*dq/y^3 has only even powers of y multiplying dy, so there is no
y^(-1) term. Thus all minus functions satisfy Lambda(f)=0.

## 6. Explicit bounded corrections persist on the entire trace-zero part

Let c=-1/F' mod F, choose any A(q) of degree <=jmax, and put

    B(q)=rem(-c*A,F), deg B<n,
    C_A(q)=delta_t A - B' +(3/2)*(B*F'-A)/F.            (6.1)

The quotient is a polynomial since B*F'=A mod F. With

    f=A/y^3, a=B/y^3, g=C_A/y^3,

there is the exact identity

    D0(f)=g+Dq(a).                                     (6.2)

Indeed D0(y)=1/(2y), Dq(y)=F'/(2y), so direct differentiation gives
D0(f)=(delta A)/y^3-(3/2)A/y^5 and
Dq(a)=B'/y^3-(3/2)B*F'/y^5, which is (6.2).

All bounds are checked. At finite omitted points f,a,g have order >=-3.
At infinity a has order >=3n-2(n-1)=n+2>=3, so a belongs to Acal.
The quotient in (6.1) has degree at most max(n-2,deg A-n), B' has degree
at most n-2, and delta A has degree at most jmax. Hence deg C_A<=jmax
and g belongs to Fcal_minus. The same formula can therefore be iterated
indefinitely with the SAME fixed q-degree bound. Each finite chain has
only finitely many BASE denominators to record. No infinite polynomial
sum or uniform all-chain denominator is asserted.

This is a large, complete bounded transport sector of dimension
(3n-3)/2, on a family whose distinguished E class is nonetheless nonzero.
It is not a whole-Keller-source stability theorem and not the claim that
one flat vector makes the full balanced residue space flat.

For an explicit separation of beta and Lambda take A=q^jmax. Then f has
exact infinity order l=5. The velocity c has degree r=n-1: at the smooth
parameter t=0 its exact representative is

    c(0,q)=-1-(n/(n-1))*q^(n-1).                        (6.3)

It equals -1/F' at q=0 and every other root of F, proving (6.3) without
numerical roots. Its leading coefficient is nonzero, so r=n-1 generically.
Formula (3.1) gives a nonzero infinity term of order 9-2n<5. Thus

    beta_c(q^jmax/y^3)!=0, Lambda(q^jmax/y^3)=0,

yet the bounded correction (6.1)--(6.2) EXISTS and stays in the full
trace-zero sector at every subsequent step. This directly refutes the
shortcut nonzero complete infinity defect => nonzero distinguished class.

## 7. The nonzero class and the positive mandatory control remain visible

For f0=1/(2y^2)=1/(2F), membership in Fcal follows from finite order -2
and infinity order 2n. At a root alpha of F,

    Res_alpha(f0*dq)=1/F'(alpha), delta(alpha)=-1/F'(alpha).

At t=0 the roots are 0 and the n-1 roots of q^(n-1)=-1. Their derivatives
F' are respectively 1 and -(n-1). Therefore

    Lambda(f0)|_(t=0)=-1-(n-1)/(n-1)^2=-n/(n-1)!=0.     (7.1)

The parameter t=0 is smooth for this curve and its branch points, so this
proves a nonzero rational functional over k. It is compatible with the
full trace-zero transport sector above. The complete bounded polarized
system is also obstructed by note 01's separate proof.

For the other mandatory family y^2=q^n+t, c=q/(n*t) is affine. The density
connection preserves the entire Fcal by (3.3), and the compact lift is the
known V=(q/n*partial_q+y/2*partial_y)/t. Its genuine base pole t=0 and the
localized source's nonconstant unit y remain. Generic success is not
exceptional-value extension, and neither family is a Keller counterexample.

## 8. Evidence, consumer, and finite review obligations

Primary RR input: Stacks Project, Algebraic Curves, Lemma 53.5.2,
https://stacks.math.columbia.edu/tag/0B5B . The degree and curve-duality
statement was read in this continuation. Its use is only the two-jet
surjectivity in Section 3 and the dimension check in Section 5.

Independent Luna should check: the commutator no-go including zeroth-order
terms; the leading coefficient and (r,m)=(3,1) resonance; the actual RR
surjectivity rather than a basis guess; k-linearity and descent of beta;
both signs in (4.2); exhaustion of the plus/minus spaces; every denominator
and degree in (6.1); and (7.1) independently from the pole calculation.
No CAS or review receipt is claimed.

The source-global advance in note 02 is real finite-boundary coverage.
The infinity experiment here isolates its exact limit and supplies a new
all-degree corrected control, not a universal vanishing theorem. The first
remaining source step is still a bounded repair on the NONZERO-trace part
of the full source image, or production of the bounded polarized pair in
note 01. The complete negative control proves why solving a large kernel,
normalizing the finite connection, or seeing one bad infinity coefficient
cannot substitute for that step. No E/JC2 completion is claimed.

The concurrent finite-multiplication escape theorem assumes a NONZERO
aggregated residue vector. Section 6 deliberately develops its complementary
zero-residue/source-trace-zero sector and an infinity defect invisible to
that vector. It does not claim to refute the multiplication theorem or use
its finite value algebra as the source normalization.
