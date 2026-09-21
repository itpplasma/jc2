# Fresh proof audit: mixed cyclic/braid generating cores

VERDICT: PASS (scoped conditional on the packet's literal actual-source and
marked-transport interfaces; no geometric construction is certified).

## Freeze and reviewed scope

Candidate: `/tmp/sol-cyclic-braid-generating-cores.md`, SHA-256
`25f73495f0f6c682576b1c69b3909d27e46425c31fa7a707a952efc9928cecf9`.
Frozen research main: `8a48468812d8970644e7a02b0c38d1be6f6e7fe7`.
The relevant source blobs at that commit are:

- C149/C150 abstract braid-core Euler proof/review:
  `daad0905582586f590d69b57b9d28e606cc7713e` /
  `24885f486a49eecd148d7f8e0e497c108af36f6d`;
- C126 actual local retained-label interface:
  `ee7313cd1d7a4da094d91d0278128519ec0edad7`;
- C122/C123 directional coprime-member repair/review:
  `1b68d4abd6fbe0f9695fd0862ff766668c1bc395` /
  `4d050985b3406f362d3637e4bd129f101a6fea00`;
- C127/C128 ordinary coprime classification/review:
  `06a99611bf367749ebbc973887e247c3bf6c8a9b` /
  `b27e6b5031343b4830e462cf0b328288f90585b2`.

Scope is only the conditional mixed-core Euler theorem, the actual same-core
retained transports, the conditional B3 edge, and coprime ordinary node
arithmetic.  No separated-translate construction, arbitrary union geometry,
nonordinary contact, product decomposition, or JC2 conclusion is imported.

## First bridge and exact source reading

The cyclic-node paragraph invokes the set identity

    R_(u+) union R_(u-) = Omega

at an intrinsic node, while the local Section 2 display explicitly restates
that identity only for mutual nodes.  The stated global C31/C126 full-SNC
interface is sufficient: C126 proves the identity for the actual branches at
any ordinary target point, hence also for the two branches of an intrinsic
ordinary node.  The candidate should retain one sentence making this
intrinsic-node use explicit.  This is a scope clarification, not a new
hypothesis; without the C126 intrinsic-node instance the cyclic conclusion
would not follow.

Likewise, “conjugate inside the cyclic core” is sufficient only in the
actual-transport sense already required by the packet.  If

    u^epsilon = g_epsilon m_i g_epsilon^{-1},
    R_(u^epsilon) = rho(g_epsilon) R_i,

with `g_epsilon in H_i=<m_i>` the very branch-path conjugators, then `H_i` is
abelian, so `u^epsilon=m_i`.  Since `R_i` is the retained set for `m_i`, it
lies in `Fix(rho(m_i))`; every power `g_epsilon` therefore fixes `R_i`
pointwise.  Thus both actual local sets equal `R_i`.  This is not inferred
from abstract group conjugacy: the displayed retained-set transport and the
common frame are essential and are explicitly assumed in the candidate.

With those two sentences retained, there is no unsupported bridge in the
cyclic lemma.

## Cyclic core

At the intrinsic node, C126 gives `R_(u+) union R_(u-)=Omega`; the preceding
actual-transport calculation gives both sets equal to `R_i`.  Hence
`R_i=Omega`.  Every retained sheet is fixed by the local meridian, so
`m_i`, and therefore the whole cyclic core, acts trivially on the source
sheets.  The ordinary source-Euler ledger then has

    E_i = mu*v_i + (1-c_i-2*v_i)*mu + (c_i+v_i)*mu = mu,

because all intrinsic branch retained sets are transported within the now
trivial cyclic core and equal `Omega`.  This uses the assumed actual local
counts; it does not claim that an abstract complement group `Z` supplies
these labels.

## Braid cores, including B3

For `rho_i=n_i-1>=3`, C149/C150 applies exactly under the candidate's
full half-twist-centralizer transport and actual intrinsic disjoint-node
pair.  The actual node gives missing-set disjointness for nonadjacent Artin
generators after simultaneous core conjugation.  Consequently
`s_i(x)<=2`, and C149's pointwise ledger gives

    E_i = sum_x (s_i(x)-1)(s_i(x)-2)/2 = |T_i|,
    T_i=intersection_a R_(i,a) subset Fix(H_i).

The set transport here is the actual peripheral transport, not an arbitrary
choice of group conjugators; this is exactly the C150 review condition.

For `rho_i=2`, the candidate does not cite the n>=4 C149 geometry as if it
covered B3.  It assumes instead an actual marked cusp pair, its adjacent
retained intersection, and the local source count.  Since `c_i=1`, `v_i=0`,
and `beta_i=1`, C31's ledger is just

    E_i=n_q=|R_(i,1) intersect R_(i,2)|=|T_i|.

Equivalently `s_i(x)<=2` is tautological and the same `Q(s)` identity has
`Q(0)=1`, `Q(1)=Q(2)=0`.  Thus the B3 suffix is mathematically valid under
the stated actual cusp/transport assumptions, but remains conditional: no
B3 core or geometry is constructed here.

## Mixed union Euler argument

For every mutual ordinary node, the candidate assumes the actual common-frame
C126 identity and the actual local count

    n_q=|R_(i,q) intersect R_(j,q)|.

Therefore its correction is exactly

    A_q=mu-d_i-d_j+n_q
       =|Omega minus (R_(i,q) union R_(j,q))|=0.

The C31 source-Euler ledger consequently reduces to

    chi(X)=-mu*(h-1)+sum_i |F_i|,

where `F_i=T_i` for braid cores and `F_i=Omega` for cyclic cores.  A sheet in
all `F_i` is fixed by every jointly generating `H_i`, hence by `G`; transitive
degree `mu>1` forbids it.  Every sheet lies in at most `h-1` sets, so

    sum_i |F_i| <= mu*(h-1),  chi(X)<=0.

This contradicts `chi(C2)=1` for an actual plane Keller source satisfying the
assumed finite-normalization/full-SNC/source-Euler interfaces.  No core
commutation, source-action factorization, C4, or mixed-kernel classification
is used.

## Coprime ordinary node arithmetic

For coprime `2<=r<s`, the reviewed C122--128 ordinary cell has

    delta=(r-1)(s-1)/2,  v=delta-c,  0<=c<=r-1.

If `s>=4`, then
`v >= (r-1)(s-3)/2 > 0`.  If `v=0`, the inequality
`delta=c<=r-1` forces `s<=3`; since `s>r>=2`, this is exactly
`(r,s,c)=(2,3,1)`.  That sole node-free cell is the cuspidal cubic
graph-dual cell, whose complement is B3 rather than cyclic.  Thus every
ordinary coprime nongraph component covered by the cyclic C122--128 result
has an intrinsic node and can invoke the cyclic lemma, provided the explicit
actual core/path assumptions are supplied.

The arithmetic does not construct those cores and does not silently use the
single-component complement group as a subgroup of the whole-union group.

## Conditional suffix and reopening

Under the candidate's actual common-frame core hypotheses, plus the explicit
intrinsic-node reading of C126 and the displayed same-core retained transport,
the mixed cyclic/braid Euler contradiction is PASS for `mu>1`, including the
conditional B3 ledger.  The only reopening conditions are loss of actual
branch-path transport, replacement of C126's set identity by cardinality
alone, absence of joint generation, failure of the finite-normalization/
full-SNC source interface, or an attempt to promote the B3 case geometrically
without a separate construction.

No repository files were edited.
