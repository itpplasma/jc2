# Root-kernel transitivity without assuming source factorization

Corollary proposed for the node-support theorem; independent review pending.

Let the actual plane Keller action rho:G->Sym(Omega) be transitive, and
let nu:G->B_n be onto, n>=4. Suppose every positive component meridian
maps either to a standard positive half twist up to conjugacy or to the
identity. Suppose one actual ordinary node has its two branch meridians
mapped simultaneously to disjoint standard half twists. Use the actual
finite-normalization and boundary hypotheses of the node-support theorem.
Then K=ker(nu) acts transitively on Omega.

Proof. Let B be the set of K-orbits. Normality of K makes B a G-block
system, with a transitive action factoring through nu. Disjoint moved
supports descend to any invariant block system: if u moves a block A,
every point of A moves under u. If v has support disjoint from u, it fixes
all of A and hence fixes that block. Thus no block moves under both u,v.
The actual-node separation therefore gives disjoint supports on B.

Choose x in Omega, H=Stab_G(x), and let H_B be the stabilizer of its
K-orbit under B_n. Then nu(H)=H_B. Indeed, if g preserves Kx, choose k
in K with gx=kx; k^(-1)g lies in H and has image nu(g). The reverse
inclusion is immediate. C4 normally generates H by actual retained
meridian lifts. Their images normally generate H_B, and are positive
half twists or identities. Discarding identities leaves normal generation
by ambient half twists. C22 forces the pure braid image transitive on B.

If |B|>1, the node-support argument gives W=0 whereas C61 gives W>=2.
Hence |B|=1, as claimed. This proof does not transfer Euler identities,
retained orbit counts, or arbitrary peripheral labels to block actions.

For an actual root isomorphism K=1 this excludes mu>1 immediately. For a
component root epimorphism of a reducible union, it only proves that its
kernel acts transitively. For several root maps it gives transitivity of
each separate kernel, not their intersection; that distinction is essential.
No mixed-kernel triviality or universal JC2 conclusion is asserted.
