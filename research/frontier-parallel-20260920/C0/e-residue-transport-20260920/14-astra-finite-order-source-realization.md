# E/C0 author memo: finite-order source realization is automatic, bounded enlargement is not

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.**
No CAS, review or proof promotion is claimed. The target is the exact gap left
by packets 11--13: whether the bounded flat-residue module can be enlarged by
the fact that its correction is a polynomial differential operator on the
original source.

## 1. Three mechanisms

### Source-jet interpolation

Let `B=C[x,y]`, `J(P,Q)=1`, `k=C(P)`, `R=k tensor_{C[P]} B`, and let the
geometrically integral generic P-fibre have `D_q=partial` with `partial Q=1`.
If `M` is finite free over `C[P]` with basis `f_i` and
`A:M -> B` is `C[P]`-linear, then for one nonzero `h(P)` there are polynomials
`b_0,...,b_{d_P E}` such that

    h(P) A(f) = sum_j b_j D_q^j(f),  f in M,

where `E=max deg(f_i)`. The jet matrix `(D_q^j f_i)` has rank equal to the
module rank on every geometric generic-fibre point: otherwise a nonzero
linear combination of degree at most `E` would have intersection multiplicity
greater than `d_P E`. Maximal minors therefore generate the unit ideal over
`R`; clearing the finitely many base denominators gives the formula.

This is a genuine source-polynomial interpolation lemma, but it imposes no
boundary bounds on the resulting differential operator.

### Complete-boundary scalar budget

For a target-only operator `L=sum_{j=0}^N a_j(q)D_q^j` preserving the entire
formal coefficient lattice at every finite omission and q-pole, the local root
count gives, with `e_alpha` the largest omitted ramification over value alpha
and `m_max` the largest q-pole order,

    sum_alpha ceil(N*(1-1/e_alpha)) <= N + floor(N/m_max).

At `q-alpha=z^e`, the lowest-shift indicial polynomial has at most `N` roots;
at infinity the pole budget gives `m_max*mu_infty <= N`. This rules out such a
positive-order scalar operator for the quartic `n=2` control (eight distinct
values, e=2, m_max=3), but it does not constrain a module connection or the
finite-dimensional bounded space alone.

### Commutator extraction

If `T=h(P)D_0-D_q A` with finite-order `A`, then

    [T,q] = -A - D_q[A,q],
    ad_q^j(T) = -j ad_q^(j-1)(A) - D_q ad_q^j(A).

For order `N`, `ad_q^(N+1)(T)=-(N+1)! b_N` is multiplication. The identities do
not imply boundedness after applying them to `q^j f`: finite multiplication
escape says those iterates can leave the bounded domain.

## 2. Consequence for the maximal flat module

For packet 12's identity

    h0 D0(f) = T0(f) + Dq A0(f),  f in M*,

interpolation produces, after one more base multiplier, a polynomial
differential operator agreeing with `T0` on `M*`. It can also be prescribed on
an extra residue vector `f_*` outside `K_flat` after enlarging the finite
module. Therefore polynomial differential realization alone cannot force that
vector into the bounded corrected domain; the obstruction remains in its pole
bounds or in the residue functional.

## 3. Same-source localized control

Use the quartic localized source

    q=w^4+s w, E=s+4w^3, t=s+q^2,
    B*=C[s,w,E^(-1)]=C[x,x^(-1),y].

It has `dt wedge dq=dx wedge dy`. Put `f0=D_q x`, `b=D_0 x`. Both lie in the
finite bounded spaces and `rho(f0)=0`; on the rank-one module `C[t] f0`,

    D0(f)=T0(f)+Dq(A0(f)),

holds to all orders. On the same curve `f_*=q w^3/E^3` lies in the finite
space but has a nonzero weighted residue at `a^5=1/6`, so no nonzero base
multiplier gives a bounded step for it. This is not a polynomial A2 Keller
counterexample: `B*` is localized and `t` contains `x^(-1)`.

## 4. Exact remaining gap

The source interpolation and commutator identities do not prove boundary
control. The first unsupported implication is

    polynomial differential realization on M*
    => boundary-controlled commutators enlarge the bounded domain beyond K_flat.

Exceptional sectors (constant residue, both-polar, intersections, no regular
direction, discriminant collisions and infinity) remain outside this memo's
generic-fibre scope. Finite Luna checks: jet-matrix rank and order bound,
scalar root budget with e=1/coincident values, commutator identities, and the
quartic f0/b/f_* replay.

**Verdict: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.**

