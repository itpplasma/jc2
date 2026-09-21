# Mixed cyclic/braid generating cores: a conditional Euler theorem

21 September 2026. Scratch abstraction; fresh independent review required.
No repository edit, union-geometry classification, or JC2 promotion.

## 1. Purpose and frozen scope

This note extends only the abstract generating-core/Euler mechanism of
C/149--150. It consumes the ordinary coprime single-component result
C/122--128 solely to identify which ordinary components have cyclic versus
graph-dual complements. It assumes, rather than constructs:

- actual component cores inside the complement of the whole union;
- joint generation by those cores, with one common basepoint frame;
- actual marked intrinsic and mutual cusp/node paths;
- full retained-set transport through the relevant peripheral subgroups; and
- the C/31/C/126 finite-normalization, full-SNC, and source-Euler interfaces.

Other work owns nonordinary mutual contacts and different-shape graph-dual
transport. Nothing below supplies those geometric inputs.

## 2. Exact abstract hypotheses

Let `D=D_1 union ... union D_h` be a reduced union of rational affine curves,
each with normalization `A1`. Assume all intrinsic singularities are ordinary
nodes or ordinary cusps, all mutual intersections are transverse ordinary
nodes at smooth component points, and there are no triple points or intrinsic
singularities lying on another component.

Let

    G=pi_1(C^2 minus D)

act transitively on the actual sheet set `Omega`, `|Omega|=mu>1`, of a
hypothetical connected finite-normalization source. Assume genuine based
subgroups `H_i subset G` jointly generate `G`. For every component all branch
meridians, retained sets, and connector paths below are the actual ones in a
single common frame, up to the one simultaneous conjugation allowed by marked
pair transport.

Each core is of one of the following two kinds.

### Braid core

`H_i` is a marked graph-dual braid core `B_(n_i)`, with an Artin chain of
length `rho_i=n_i-1>=2`. Assume the literal cusp/node local counts and the
full half-twist-centralizer retained transport used by C/149--150. If
`rho_i>=3`, assume an intrinsic node supplies one actual standard disjoint
pair, up to simultaneous core conjugacy. For `rho_i=2`, retain the actual
single cusp pair and its intersection count; no intrinsic node exists or is
assumed.

### Cyclic core

`H_i=<m_i>` is cyclic and contains the component meridian `m_i`. Assume:

1. `D_i` has at least one intrinsic ordinary node `q_i`;
2. the two actual marked local branch meridians `u_i^+,u_i^-` at `q_i` lie in
   `H_i` and are each conjugate **inside `H_i`** to `m_i` (orientation is the
   positive meridian orientation, so no inverse ambiguity occurs);
3. their actual retained sets are transported from one generic retained set
   `R_i` by those same core conjugators;
4. a retained sheet is fixed by the corresponding local meridian, as in the
   C/31/C/126 retained-prime interface; and
5. every other intrinsic branch's positive meridian and retained path also
   lie in this marked cyclic core and are conjugate there to `m_i`; and
6. the ordinary intrinsic source-Euler ledger and all actual cusp/node local
   intersection counts apply.

Merely knowing that the single-component complement is abstractly `Z`, or
that the two local meridians are conjugate somewhere in `G`, is insufficient.
The conjugators and retained paths must live in the supplied cyclic core.

At every mutual node between `D_i,D_j`, assume the C/126 common-frame identity

    R_(i,q) union R_(j,q)=Omega                         (L)

and the actual intersection formula for the retained fibre count. These are
set-level hypotheses, not cardinality substitutes.

## 3. Cyclic node lemma

Under the cyclic-core hypotheses,

    R_i=Omega,   H_i acts trivially on Omega,   E_i=mu. (C)

Indeed a cyclic group is abelian, so conjugacy inside `H_i` gives

    u_i^+=m_i=u_i^-.

The retained transports therefore give the same set on the two branches:

    R_(u_i^+)=R_i=R_(u_i^-).

Applying (L) at this intrinsic node yields `R_i union R_i=Omega`, hence
`R_i=Omega`. Every retained sheet is fixed by its local meridian, so `m_i`
fixes all of `Omega`; therefore the entire cyclic core acts trivially.

For completeness, let `c_i,v_i` denote the numbers of intrinsic cusps and
nodes and put `beta_i=c_i+2v_i`. The ordinary rational-component contribution
has the C/31 form

    E_i=mu*v_i+(1-beta_i)d_i
        +sum_(q intrinsic) n_q.                        (1)

Since every actual branch retained set is `Omega`, `d_i=mu` and every cusp
or node retained intersection has size `mu`. Substitution gives

    E_i=mu*v_i+(1-c_i-2v_i)mu+(c_i+v_i)mu=mu.

This proof uses an intrinsic node essentially. A cyclic group and an abstract
meridian conjugacy alone do not force `R_i=Omega`.

## 4. Braid-core contribution, including the conditional `B_3` edge

For a braid core choose retained sets `R_(i,a)`, `1<=a<=rho_i`, and put

    s_i(x)=#{a:x notin R_(i,a)},
    T_i=intersection_a R_(i,a),
    Q(s)=(s-1)(s-2)/2.

C/149--150 give the intrinsic identity

    E_i=sum_(x in Omega) Q(s_i(x)).                    (2)

For `rho_i>=3`, the actual intrinsic node and full-centralizer transport give
disjoint missing sets for nonadjacent Artin generators. Hence `s_i(x)<=2`,
so (2) gives

    E_i=|T_i|,   T_i subset Fix(H_i).                  (3)

For `rho_i=2`, one has `s_i(x)<=2` tautologically. The same ledger (2) uses
the one adjacent cusp intersection and again gives (3), without a node.
Thus the abstract Euler argument admits a marked `B_3` core, conditional on
the literal cusp marking, peripheral retained transport, and local count.
C/149's reviewed geometric construction begins at `B_n`, `n>=4`; it does
not itself construct this `B_3` core inside a union.

## 5. Mixed-core Euler theorem

Define

    F_i=T_i       for a braid core,
    F_i=Omega     for a cyclic core.

Sections 3--4 give in both cases

    E_i=|F_i|,   F_i subset Fix(H_i).                  (4)

The union Euler bookkeeping of C/149--150 is insensitive to the core type.
For each mutual node `q` its correction is

    A_q=mu-d_i-d_j+n_q
       =|Omega minus (R_(i,q) union R_(j,q))|=0        (5)

by the actual common-frame identity (L). Therefore

    chi(X)=-mu*(h-1)+sum_i |F_i|.                      (6)

If some sheet lay in every `F_i`, it would be fixed by every jointly
generating `H_i`, hence by `G`. Transitivity and `mu>1` forbid this. Each
sheet consequently belongs to at most `h-1` of the sets `F_i`, and

    sum_i |F_i|<=mu*(h-1),   so   chi(X)<=0.            (7)

In particular such marked mixed cores cannot occur for a plane Keller source
`X=C^2`, whose Euler characteristic is `1`. If every core is cyclic, joint
generation already makes the action of `G` trivial; (7) records the same
contradiction in the common Euler format.

This theorem is conditional on actual marked core generation and actual
source retained data. It does not infer either from the list of abstract
single-component complement groups.

## 6. Which ordinary coprime cyclic components have an intrinsic node?

Let an irreducible ordinary polynomial curve have coprime degrees

    2<=r<s,

with `c` ordinary cusps and otherwise ordinary nodes. C/122--128 give cyclic
complement outside the graph-dual cell `(s,c)=(r+1,r-1)`. Its affine delta
budget and cusp bound are

    delta=(r-1)(s-1)/2,   0<=c<=r-1,

so its intrinsic node count is

    v=delta-c >= (r-1)(s-3)/2.                         (8)

If `s>=4`, the right side is positive except that its displayed real lower
bound need not be integral; directly, equality `v=0` would require

    (r-1)(s-1)/2=c<=r-1,

hence `s<=3`. Therefore the only node-free possibility is

    (r,s,c)=(2,3,1).                                   (9)

This is exactly the cuspidal cubic graph-dual cell, whose complement core is
`B_3`, not cyclic. Consequently every ordinary coprime **nongraph** component
covered by the cyclic conclusion of C/122--128 has an intrinsic node and is
eligible for the cyclic node lemma—provided the exact cyclic-core markings
of Section 2 are supplied inside the whole union.

The single-component exclusion of the cuspidal cubic in C/127--128 does not
remove it when it is merely one component of a union. Such a component must
be handled as a separately constructed marked `B_3` core (Section 4), or by
another union argument. This note neither constructs that core nor excludes
unions containing it.

## 7. Boundary and next check

MODE / RESULT: DISCOVER; conditional mixed cyclic/braid generating-core Euler
theorem, plus the exact intrinsic-node arithmetic for coprime ordinary cells.

CLAIM AND SCOPE: actual jointly generating marked cores with C/31/C/126
retained transport; ordinary intrinsic and mutual singularities only.

EVIDENCE: cyclic node identity (C), braid identities (2)--(3), common union
ledger (5)--(7), and arithmetic (8)--(9).

FIRST GAP: geometric construction/transport of these exact cyclic cores and
of the `B_3` edge inside a given union. Abstract cyclicity of a component
complement does not fill this gap.

SURVIVING CONDITIONAL SUFFIX: once the stated marked cores jointly generate,
the actual-source Euler characteristic is nonpositive, regardless of mixed
relations between cores.

NON-CLAIMS: no different-shape transport, no nonordinary mutual contact, no
arbitrary union exclusion, no source-action factorization, and no Keller
counterexample or unrestricted JC2 conclusion.

NEXT DISTINCT ACTION: fresh audit of the cyclic same-core marking and the
`B_3` ledger edge; geometry work must independently produce those markings.
