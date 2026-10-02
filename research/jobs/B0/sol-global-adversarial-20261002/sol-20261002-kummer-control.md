# Acyclic multiplicative finite-monodromy control

Non-Keller scope control, not a JC2 counterexample. Exact over C. Base commit d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa; full tracked HEAD patch SHA256 fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825 (captured earlier during this investigation).

For n>1 set R=C[u,v], A=R[u^-1], B=C[z,z^-1,v] with u=z^n. The finite etale A-algebra B has basis 1,z,...,z^(n-1). The commuting lifted derivations are

    D_u=z^(1-n)/n * partial_z, D_v=partial_v.

The differential quotient M=B/A is the direct sum of M_i=A z^i, 1<=i<n. In coefficient coordinates its u-connection is partial_u+i/(nu); its v-connection is partial_v. Its monodromy is the nontrivial nth-root character exp(-2*pi*i*i/n), with sign dependent on horizontal-section convention.

Each u de Rham complex is acyclic: multiplication by u identifies its differential with T_i=u partial_u+i/n, and T_i(u^k)=(k+i/n)u^k is invertible on all Laurent monomials for k in Z. Tensoring with the v de Rham complex preserves acyclicity. Thus H^j_dR(M)=0 for every j, even though M has rank n-1 and nontrivial finite monodromy. M is R-torsion-free; it is a localization of a regular rank-one connection on each summand and hence holonomic.

This control retains an actual multiplicative finite etale algebra on the punctured base; it is stronger than a bare anonymous connection. It does not retain the actual Keller whole-source quotient. In fact B intersection C(u,v)=A, not R, and B/R has nonzero R-torsion: u*(u^-1 mod R)=0. The source carrier Spec B has z=0 deleted and is not A2. Therefore it defeats acyclicity plus torsion-freeness plus finite monodromy plus punctured-base multiplicative closure as a route to zero rank, while leaving the actual-source saturation B intersection K=R untouched.

A proof using the actual saturation, polynomial whole-plane extension, and all lifted derivations may survive. These exact extra rows cannot be dropped or inferred from this control. Fresh independent review remains required before promotion of the scoped falsifier.
