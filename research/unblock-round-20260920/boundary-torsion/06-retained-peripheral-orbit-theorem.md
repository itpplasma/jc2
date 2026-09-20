# Retained peripheral orbits count the actual source components

20 September 2026. **AUTHOR-PROOF; independent review pending.**

This closes the abstract component-count part of condition C3 for an actual
polynomial Keller source. It does **not** supply a passport-only algorithm for
the peripheral subgroups, and it does not prove the unrestricted C1--C5
impossibility theorem.

## 1. Setup

Let

    F=(P,Q): X=A^2_C -> T=A^2_C

be a polynomial Keller map and let

    D=S_F = union_i h_i

be its complete reduced nonproper divisor. Put

    Sigma=F^(-1)(D),   U=X\Sigma,   V=T\D.

Then

    p=F|_U:U -> V

is a connected finite etale cover of degree mu with monodromy

    rho: G=pi_1(V,t_0) -> S(Omega),   |Omega|=mu.

Fix one irreducible component h_i of D.

Choose a finite subset B_i of h_i containing

1. every singular point of D lying on h_i;
2. every intersection of h_i with another component;
3. every value where a source component above h_i fails to be finite over
   h_i.

Put h_i^o=h_i\B_i. Enlarge B_i if necessary so h_i^o is smooth and every
irreducible component C of Sigma dominating h_i restricts to a finite etale
map

    C^o := C cap F^(-1)(h_i^o) -> h_i^o.

Such a finite set exists: every such C->h_i is a dominant quasi-finite
morphism of affine curves (no source curve is contracted by a Keller map), so
it is finite over a nonempty target open; ambient etaleness makes the
restriction etale over the smooth target open.

Let P_i be the boundary circle bundle of a sufficiently small tubular
neighborhood of h_i^o in T, contained in V. Write

    Gamma_i = image(pi_1(P_i) -> G).

Choose a nearby base point and identify its fibre with Omega.

A sheet in Omega is called **retained over h_i** if radial transport toward a
generic point of h_i^o converges to a point of Sigma. Let R_i subset Omega be
the retained subset. Missing sheets are the complement.

## 2. Peripheral retention

**Lemma 2.1.** R_i is Gamma_i-invariant, and the normal meridian m_i of
h_i acts trivially on R_i.

**Proof.** At every retained point x in Sigma over h_i^o the map F is a local
analytic isomorphism. In a product neighborhood with h_i given by one normal
coordinate z=0, the target meridian z=epsilon exp(it) lifts to the corresponding
source meridian and closes on the same local sheet. Hence rho(m_i) fixes every
retained sheet.

Transport along any path in h_i^o lifts inside the corresponding finite-etale
source curve C^o and therefore sends a retained sheet to a retained sheet.
The boundary circle-bundle group is generated locally by such horizontal
transport together with the normal meridian, so R_i is Gamma_i-invariant.
QED.

The statement uses only the actual retained source points. An unramified
missing sheet may also be fixed by rho(m_i); it is not thereby put in R_i.

## 3. Orbit theorem

Let c_i be the number of irreducible components of Sigma that dominate h_i.

**Theorem C3-peripheral.**

    c_i = #(Gamma_i-orbits contained in R_i).              (C3P)

Consequently, if c is the total number of irreducible components of Sigma,

    c = sum_i #(Gamma_i-orbits contained in R_i).          (C3)

Since H=pi_1(U) has

    H^ab = H_1(A^2\Sigma;Z) = Z^c,

this gives the abstract component-count form of condition C3 directly from the
same source-labelled peripheral monodromy.

### Proof

Over h_i^o the union of retained source points is

    Sigma_i^o = F^(-1)(h_i^o) subset Sigma.

By construction it is a finite etale cover of h_i^o. Its connected components
are exactly the sets C^o as C ranges over the irreducible components of Sigma
dominating h_i:

- each irreducible affine curve C remains connected after removal of finitely
  many points;
- different irreducible components can meet only over the removed finite set,
  because h_i^o is smooth and F is a local analytic isomorphism there.

Hence c_i is the number of connected components of the cover
Sigma_i^o -> h_i^o.

Now compare its monodromy with rho on R_i. A small normal circle about h_i^o
lifts with degree one at every retained point by Lemma 2.1, so the meridian
acts trivially. Horizontal transport in P_i is exactly the transport of the
finite etale cover Sigma_i^o -> h_i^o under the same local product
trivializations. Therefore the action of Gamma_i on R_i factors through the
monodromy of Sigma_i^o -> h_i^o, and has exactly the same orbits.

Connected components of a covering are the orbits of its monodromy action.
Thus the number of Gamma_i-orbits in R_i is c_i. Summing over i proves C3.
QED.

## 4. Independence of auxiliary choices

Changing the tubular radius, base point, paths, or local trivialization
conjugates Gamma_i and relabels Omega; the orbit count is unchanged.

Enlarging B_i removes finitely many additional points from h_i^o and their
preimages from every C^o. Irreducible complex curves remain connected after
removing finitely many points, so the component count is unchanged. The
peripheral group changes by adding puncture loops, but its retained action has
the same connected-cover orbits. Thus C3P is intrinsic.

No identification of a loop around a node with a particular *other-component*
meridian is needed for the theorem itself.

## 5. What remains open

The theorem closes the **abstract C3 source formula**. It does not make C3 a
function of the coarse passport

    (mu, m_i, d_i, (e_j,f_j), m'_i)

alone.

To compute Gamma_i from a target presentation one still needs a source-faithful
peripheral model: Zariski--van Kampen / plumbing relations at every finite
singularity and at infinity, with the actual inclusion

    pi_1(P_i) -> pi_1(A^2\D)

and retained labels transported into rho.

Thus the previous warning survives in a sharper form:

    cycle types alone do not determine C3;

but the missing mathematics is now only the explicit **target-to-peripheral
presentation adapter**, not the component-count theorem.

Together with the independently reviewed plane-boundary theorem PB,

    H_1(partial N;Z)=Z^(2c-chi(Sigma)),

the source-side topological conditions are complete once the target peripheral
cover and chi(Sigma) are computed. The unrestricted statement that every
nontrivial admissible peripheral cover violates those conditions remains open.

## 6. Relation to existing reviewed sectors

- In the quasi-homogeneous/link-exterior case, Gamma_i is the ordinary
  peripheral subgroup and C3P reduces to the retained peripheral-orbit count
  already used there.
- In the abelian-complement case, C3P is not needed: retained fixed meridians
  already force trivial monodromy.
- In the reviewed cyclic-braid and meridional-link sectors, the marked link
  model supplies Gamma_i explicitly, so C3P is immediately computable.
- For general singular and multi-component nonproper divisors, the theorem
  removes the conceptual C3 gap but not the van Kampen/plumbing computation.

No B0, C0, E, D0, period, or construction route is altered by this packet.
