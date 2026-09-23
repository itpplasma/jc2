# Marked end descent at arbitrary characteristic depth

23 September 2026. ChatGPT connector contribution. **AUTHOR-PROOF: independent
mathematical and source-interface review required.** No repository status is
promoted. Read base: `1a5f2e1be86ea01ae17d5fbd68f51a48a1358064`.

Target: the explicitly open deeper-end recognition step in
`research/coord-20260922/w7r3-r6a-cap-si-scope-audit/proof.md`, first gap (iii),
and `review-opus/review.md`, scope and first-gap paragraphs. The predecessor
retains the first characteristic term and assumes its exponent is coprime to
the initial gcd. This packet retains the entire finite characteristic chain.
It does NOT turn a simpler companion knot into a new Keller counterexample.

## 1. Exact statement

Let an actual primitive analytic end in the target have coordinates

    Q=u^(-N),       P=u^(-M) A(u),
    0<M<N,         A(u)=sum_{k>=0} a_k u^k,       a_0 != 0.

Here A is convergent near zero, u is a normalization uniformizer, and the
map is one-to-one on a sufficiently small punctured neighborhood. This is
the existing end chart, not a new parametrization of the whole affine curve.
Set d_0=gcd(M,N). If d_{i-1}>1, define

    j_i=min{k : a_k != 0 and d_{i-1} does not divide k},
    d_i=gcd(d_{i-1},j_i).

**Theorem E.**

(E1) This recursion terminates at d_g=1, with strictly increasing j_i and
     g <= floor(log_2 d_0). If d_0=1, g=0.
(E2) Put A_*=a_0+sum_i a_{j_i}u^{j_i}. There is an ambient isotopy of a
     sufficiently large target boundary S^3 carrying the actual thin end
     tube to the A_* tube, preserving Q and the literal labelled transverse
     coordinate eta. Its restriction is

         Phi_s(T_0(u,eta)) = T_s(u,eta),
         T_s=(u^(-M)(A_s(u)+eta),u^(-N)),
         A_s=(1-s)A+s A_*.

(E3) The end admits the following marked iterated-cabling description.
     Start with K_0=T(M/d_0,N/d_0) and its analytic-parallel framing
     beta_0=MN/d_0^2. At stage i set

         p_i=d_{i-1}/d_i,       t_i=j_i/d_i,
         a_i=p_i beta_{i-1}-t_i,
         beta_i=p_i a_i+t_i.

     Then K_i is a (p_i,a_i)-cable of K_{i-1}, in the convention
     [K_i]=p_i ell_{i-1}+a_i m_{i-1}, where ell is the preferred
     zero-linking longitude and m the positive meridian. Its analytic
     parallel is h_eta,i=ell_i+beta_i m_i. The final K_g is the actual end,
     with its eta marking transported by (E2).
(E4) On the final inner cable boundary (when g>=1), the positive cable
     fibre is

         h_g=h_eta,g-j_g m_g = ell_g+p_g a_g m_g.

All slopes are signed. No positivity of the a_i or assertion that every
intermediate torus is an essential JSJ torus is required. Cases with an
unknotted companion or redundant tori are included as cabling presentations.
The knot/cabling part is classical Puiseux topology; the purpose here is to
supply the repository's exact Q/eta framing and the all-depth source handoff.

## 2. The well-founded part: no infinite characteristic chain

If d>1 divides M,N and every exponent in the support of A, both P and Q
are functions of u^d. The displayed map then identifies u and zeta u for
zeta in mu_d, contrary to primitivity of the normalization end.

Thus, whenever d_{i-1}>1, the set defining j_i is nonempty. Each d_i is a
proper positive divisor of d_{i-1}; in particular d_i<=d_{i-1}/2. All
exponents below j_i were divisible by d_{i-1}, and j_i is divisible by d_i.
They cannot supply the next first nondivisible exponent, so j_{i+1}>j_i.
The strict divisor chain therefore ends at 1 in the stated number of steps.

This termination is not a finite-jet guess. It uses the actual primitive
end. A numerical or symbolic truncation whose gcd is still >1 cannot certify
that all characteristic terms have been found.

## 3. Uniform separation throughout the deformation

Equality of Q forces u'=zeta u with zeta^N=1. Compare the dimensionless
P-centres by

    Delta_zeta,s(u)=A_s(u)-zeta^(-M) A_s(zeta u).

If zeta is not in mu_{d_0}, its first nonzero coefficient is the fixed
constant a_0(1-zeta^(-M)). Otherwise there is a unique first i such that
zeta belongs to mu_{d_{i-1}} but not mu_{d_i}. Every exponent below j_i
cancels, whereas the j_i coefficient is the fixed nonzero number

    a_{j_i}(1-zeta^{j_i}).

It stays nonzero for every s. Consequently

    Delta_zeta,s(u)=c_zeta u^{k_zeta}+O(u^{k_zeta+1}),

where k_zeta=0 or j_i and c_zeta!=0 is independent of s. Convergence of A
and compactness of s in [0,1] make the remainder estimate uniform. There
are finitely many zeta. With J=j_g (J=0 when g=0), one can therefore choose
c>0 and epsilon_0>0 such that, for every nonidentity zeta, every s, and
|u|=epsilon<epsilon_0,

    |Delta_zeta,s(u)| >= c epsilon^J.

Choose an outer eta radius delta_+ < c epsilon^J/4 and an inner radius
less than delta_+/3. Distinct moving root disks are disjoint: equality of
P would imply |Delta_zeta,s| <= |eta|+|eta'| < c epsilon^J/2.
The derivative determinant of T_s is nonzero (up to sign it is
N u^(-M-N-1)), so these are embedded thin solid tori, not just embedded cores.

On each moving root disk prescribe

    dQ/ds=0,
    dP/ds=chi(|eta|)u^(-M)(A_*(u)-A(u)),

where chi=1 on the inner disk and vanishes before the outer edge. The disks
are disjoint, so these formulas agree globally on their union and extend
by zero. They are expressed in the MOVING disk coordinates. Their speed
need not be smaller than the tube radius. ODE uniqueness on the inner disks
is exactly Phi_s(T_0(u,eta))=T_s(u,eta).

For epsilon small, M<N puts all these disks in the interior of the
|Q|=epsilon^(-N) face of the boundary of a large polydisk. The field is
tangent to that face and vanishes near its edge; rounding the polydisk
corners gives the ambient S^3 isotopy. One may extend it to a small radial
collar. Both the base loop and the positive eta-meridian are carried
literally, not merely up to an unspecified Dehn twist. This proves (E2).

## 4. Recursive cabling with the actual framing

At stage i the truncated core is normalized using v=u^{d_i}:

    Q_i=v^(-N/d_i),
    P_i=v^(-M/d_i)(a_0+sum_{l<=i} a_{j_l}v^{j_l/d_i}).

For the preceding core put w=v^{p_i}. Its thin tube has coordinates
(w,xi), and the next core is

    w=v^{p_i},       xi=a_{j_i}v^{t_i}.

These coordinates are embedded: the preceding normalized core has gcd one
in its own exponents. The next displacement is of strictly higher order
than the preceding characteristic displacement. Since there are finitely
many stages, choose nested tube radii between consecutive asymptotic scales.
Thus all cores and all their cable spaces exist simultaneously. They are
constructed at the A_* endpoint; pull them back by Phi_1^{-1} for the
original end. The intermediate cores need not be global polynomial curves.

Orient each core by v clockwise, corresponding to the positive large-circle
orientation in its affine normalization parameter. Orient each transverse
meridian by xi counterclockwise. The effective circle action on this tube is

    (w,xi) -> (exp(-i p_i theta)w, exp(-i t_i theta)xi).

Effectiveness follows from gcd(p_i,t_i)=1. The core xi=0 has multiplicity
p_i, and the new cable is a free orbit. Relative to the ANALYTIC parallel of
the companion its class is

    p_i h_eta,i-1 - t_i m_i-1.

Substituting h_eta,i-1=ell_i-1+beta_i-1 m_i-1 yields the stated a_i. The
usual cable-torus parallel of a (p,a) cable links it p*a times. On the new
inner boundary the same circle action carries the displacement eta_i
through -t_i meridian turns while the parameter v makes one positive knot
turn. Hence

    h_i=h_eta,i-t_i m_i=ell_i+p_i a_i m_i.

Therefore beta_i=p_i a_i+t_i. At the initial monomial torus end, the
constant-eta parallel is the torus framing beta_0=(M/d_0)(N/d_0). Induction
proves (E3). At the last stage d_g=1, t_g=j_g, proving (E4).

An equivalent useful formula is

    beta_i = [MN-sum_{l<=i}(d_{l-1}-d_l)j_l]/d_i^2.

It follows from beta_i=p_i^2 beta_i-1-(p_i-1)t_i. The direct conjugate
product checks in check_descent.py and four independent implicit-resultant
checks recover the same formula without using this recursion.

## 5. A formerly excluded depth-two example

Take the polynomial parametrization

    P(t)=t^8+t^6+t^5,       Q(t)=t^12.

The support gives d_0=4, j_1=2, d_1=2, j_2=3, d_2=1. The first-term-only
truncation has gcd 2 and identifies t and -t. It is NOT an allowable end
isotopy. The all-characteristic model retains both terms and gives

    K_0=T(2,3), beta_0=6;
    K_1=C_(2,11)(K_0), beta_1=23;
    K_2=C_(2,43)(K_1), beta_2=89.

At the final marked boundary h_2=h_eta-3m=ell+86m. The preferred coefficient
43 is not -3: forgetting the analytic-parallel correction loses 46 meridian
turns at that stage. This is why an unmarked "iterated cable" theorem was
not the required source adapter.

This is a test curve, not an asserted nonproper curve of a Keller map.
Examples with chains 8->4->2->1 and 16->8->4->2->1 are checked as well.

## 6. Scope, predecessor and literature

The predecessor's proof of its two-pair Lemma A' is recovered by g=1.
Its first-gap condition gcd(m',j)>1 is handled by g>=2 rather than by
fusing branches or pretending that the first truncation is primitive.

Theorem E supplies a marked END description. It does not prove a global
central fibre for an iterated knot group, does not supply SP1 or SP3, and
does not prove that a cover, a resolution, or a companion carries an A^2
Keller source. It does not identify a general iterated cable with a single
Seifert manifold. No residual source class is excluded by E alone.

Classical precedent: Walter D. Neumann, *Topology of hypersurface
singularities*, section 1, especially PDF pp.2-4 and the framing discussion
on p.4: https://www.math.columbia.edu/department/neumann/preprints/kaehler1.pdf .
The text was read, including the formula converting analytic/Puiseux data
to preferred cabling data; p.4 was inspected as a rendered page. This is
background attribution, not an import of its local positive-exponent signs
into the present infinity convention. Sections 3-4 above derive those signs.
No historical novelty claim is made for characteristic-gcd or cable theory.
