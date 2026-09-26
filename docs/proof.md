# Original plane Keller maps: exact suffix and finite normalization

8 September 2026. PROVED HERE means a complete author argument below, not independent review or a historical novelty claim. The standard results reconstructed here are not advertised as new solutions. Original unrestricted JC2 remains OPEN in this repository.

Write F=(P,Q), det JF=kappa in C*, R=C[P,Q] subset S=C[x,y], K=Frac(R), L=Frac(S). The identification R=C[r,s] will be proved, not assumed. Let A be the integral closure of R in L. The generic field degree mu is not max(deg P,deg Q).

The main additional arguments are in finite-boundary-carrier.md and plane-boundary-and-fibers.md. They construct one finite carrier for the entire actual boundary and count its local defects. They do not prove that carrier vanishes.

## 1. Algebraic independence, etaleness, and the degree

**Theorem 1.** P,Q are algebraically independent; R to S is etale and flat; L/K is finite separable.

Suppose H(P,Q)=0 is a nonzero relation of least total degree. It cannot be constant. Differentiating in x,y and multiplying by the inverse Jacobian gives H_r(P,Q)=H_s(P,Q)=0. Any nonzero partial derivative would be a relation of smaller degree. In characteristic zero both partial derivatives vanish only for a constant polynomial. This is a contradiction.

There is the literal presentation

    S = C[r,s,X,Y]/(P(X,Y)-r,Q(X,Y)-s).

The determinant of the two equation derivatives with respect to X,Y is the unit kappa. The Jacobian criterion for this relative presentation makes Spec S to Spec R etale, in particular flat, locally of finite presentation, and quasi-finite. It is separated since it is affine. Both fields have transcendence degree two. L=K(x,y) is therefore a finitely generated algebraic extension, hence finite; characteristic zero makes it separable. Put mu=[L:K]. No properness or birationality has entered.

## 2. Exact polynomial descent and ALL FOUR inverse equations

**Theorem 2.** S intersect K=R. If mu=1, the four identities of target.md hold with actual polynomials g1,g2 in C[r,s].

Let f/g belong to S, with nonzero coprime f,g in the UFD R. Multiplication by g is injective on R/fR. By flatness it is injective on S/fS. The equation g(f/g)=f implies that f/g belongs to fS. Write f/g=fu and cancel f to obtain gu=1 in S. The only units of S are nonzero scalars. Since R embeds in S, g was already a nonzero scalar in R. The zero numerator case is immediate. This proves the intersection identity without assuming faithful flatness or finiteness of S over R.

If mu=1 then L=K. Thus x,y belong to S intersect K=R. Choose g1,g2 with

    g1(P(x,y),Q(x,y))=x,
    g2(P(x,y),Q(x,y))=y.

Substitution into P(g1(r,s),g2(r,s))-r and Q(g1(r,s),g2(r,s))-s gives zero in S. The substitution R to S is injective by Theorem 1. Therefore, separately,

    P(g1(r,s),g2(r,s))=r,
    Q(g1(r,s),g2(r,s))=s.

These are all four polynomial identities, not merely a formal inverse or one composition. This is a complete consumer of mu=1, not a proof of that premise.

If affine changes are later used, write F'=T o F o U with U(x)=Mx+a, T(y)=Ny+b, M,N invertible constant matrices. From an inverse G of F obtain G'=U^{-1} o G o T^{-1}; conversely G=T^{-1} o G' o U^{-1} is NOT the correct transport. The correct converse is G=U o G' o T. Substitution verifies both compositions in each direction. To normalize F(0)=0 and JF(0)=I without a source change, take T(y)=JF(0)^{-1}(y-F(0)). The present proof needs no such normalization.

## 3. Finiteness of the ACTUAL normalization

**Theorem 3.** A is a finite R-algebra, A subset S, and Frac(A)=L.

Choose a K-basis e_i of L consisting of elements integral over R. Such a basis is obtained from any field basis by multiplying its elements by sufficiently large nonzero scalar denominators from R in their monic algebraic equations. The trace pairing on the finite separable extension L/K is nondegenerate. Let e_i^vee be its dual basis.

For a in A, each a e_i is integral over R. Its field trace is integral over R, being a sum of conjugates, and belongs to K. Normality of R therefore gives Tr(a e_i) in R. Consequently

    A subset sum_i R e_i^vee.

The right side is finite free over the Noetherian ring R. The submodule A is finite, proving finiteness without assuming S finite. Since A contains the basis e_i, its fraction field is L. Any element of A is integral over S by the same monic equation over R; normality of S puts that element in S.

Set X=Spec A, Y=Spec R and U=Spec S. The inclusion A subset S defines j:U to X. It is finite type, separated, quasi-finite (its fibers are subsets of the finite fibers of F), and birational. Zariski's main theorem factors this map as an open immersion followed by a finite map. Taking the closure of U in the finite factor gives a finite birational map to the normal integral X; such a map is an isomorphism. Thus j itself is an OPEN IMMERSION. The original F equals pi o j, where pi:X to Y is the actual finite normalization map.

The input here is the quasi-finite separated form of Zariski's main theorem, Stacks 082K, together with finite birational descent to a normal scheme. X need not be smooth.

## 4. The plane-specific flat finite carrier and an explicit etale open

**Theorem 4.** A is finite locally free over R, of rank mu.

A normal Noetherian scheme of dimension at most two is Cohen-Macaulay (Stacks 033P, Lemma 28.12.7). For q in Spec A over p in Spec R, the residue extension is finite. The affine dimension formula gives

    ht(q)=2-trdeg_C kappa(q)=2-trdeg_C kappa(p)=ht(p).

The finite local fiber has dimension zero. The local map R_p to A_q therefore has regular source, Cohen-Macaulay target, and

    dim A_q = dim R_p + dim(A_q/p A_q).

Miracle flatness (Stacks 00R4) applies at every q. Hence A is flat over R. Finiteness makes it finite locally free, with rank [L:K]=mu. No global Quillen-Suslin basis is needed.

Here is a concrete construction of a nonempty finite-etale open for the ORIGINAL map. Write x=a1/b1, y=a2/b2 with ai,bi in A, bi nonzero. The norms N(bi) belong to R and are nonzero. Cayley-Hamilton for multiplication by bi puts bi^{-1} in A[1/N(bi)]. Let d be any nonzero element of the trace discriminant ideal, which is nonzero because the generic trace pairing is nonsingular. Set

    h=N(b1) N(b2) d in R, h!=0.

Then S_h=A_h: one inclusion follows from A subset S and the other from the two displayed expressions for x,y. The trace discriminant is a unit after this localization. The finite locally free discriminant criterion (Stacks 0BJF) makes A_h finite etale over R_h of rank mu. Thus every geometric fiber over D(h) consists of exactly mu distinct points. This establishes the generic-fiber interpretation with an actual chosen open, not a conflation of polynomial degree and fiber degree.

## 5. Boundary, branch, and nonproper values are different objects

Put Z=X minus j(U), with its reduced structure. It is closed. In the plane it is either empty or a finite union of curves with no isolated point components.

Indeed, around an alleged isolated boundary component choose a principal affine neighborhood V in X avoiding all curve components of the boundary. V intersect U is also affine, being a principal open in the affine U. Normal Hartogs extension across the remaining codimension-two subset gives Gamma(V intersect U,O)=Gamma(V,O). An open immersion between affine schemes inducing this isomorphism is an isomorphism, a contradiction. This proves purity of the actual boundary; it does not assume normal crossings.

The target image pi(Z) is closed because pi is finite. It is precisely the nonproper-value locus of F. Outside it the original map equals the finite map on the entire preimage. Conversely, at a complex point z of Z choose points of U tending to z in X. Their target images tend to pi(z), while their source coordinates cannot have a bounded subsequence: otherwise that subsequence would converge to a point of U with the same limit z under the open immersion. Thus F is not proper near pi(z). The same argument applies on any proposed proper target neighborhood.

The branch locus of pi is the support of its trace discriminant. It is contained in pi(Z), since the original map is etale on U. Equality is NOT assumed: removed unramified sheets must also be tracked. The module in finite-boundary-carrier.md does so.

## 6. Trace compatibility and the conditional no-poles consumer

Define the lifted coordinate derivations on S and L by

    D1=(Q_y partial_x-Q_x partial_y)/kappa,
    D2=(-P_y partial_x+P_x partial_y)/kappa.

They restrict to partial_r,partial_s on R. Their commutator kills P,Q; an S-derivation killing P,Q is zero by the invertible Jacobian. They therefore commute. A derivation of K has a unique extension to the finite separable field L, as follows by differentiating minimal polynomials. These are those extensions.

**Theorem 6, CONDITIONAL consumer.** If D1(A) subset A and D2(A) subset A, then mu=1 and all four original polynomial inverse identities hold.

First, for a field derivation delta of K with extension to L,

    delta Tr(a)=Tr(delta a).

In a K-basis, differentiate the multiplication matrix of a. If C is the matrix of the basis derivatives, the multiplication matrix of delta a differs from the entrywise derivative of that of a by a commutator with C. The trace of that commutator is zero. This proves the identity, including with products ab.

On a localization where A has basis e_1,...,e_mu, write delta e_j=sum_i C_ij e_i. Under the preservation hypothesis C has entries in the localized R. The trace Gram matrix T satisfies

    delta T = C^t T + T C,
    delta(det T)=2 tr(C) det T.

The second identity is first checked where T is invertible and then follows everywhere by polynomial determinant differentiation. Changes of basis multiply det T by a square unit, so its determinant ideal is preserved by delta. Applying both coordinate derivations makes the global discriminant ideal a differential-stable nonzero ideal of C[r,s]. Such an ideal contains a polynomial of least degree; its nonzero partial derivatives would have smaller degree. It consequently contains a nonzero constant and is the unit ideal.

Stacks 0BJF now gives a finite-etale map pi over ALL of C^2. Its analytification is a proper local biholomorphism, hence a finite covering. The source X is connected because A is a domain. The topological space C^2 is simply connected, so this connected covering has one sheet. Thus mu=1; Theorem 2 gives all four identities. Simple connectedness is used only AFTER the finite covering has been constructed.

The hypothesis that D_i preserve A has NOT been proved. They preserve S, but these are different assertions. The smooth, free normalization in control-normalization.md gives an exact failure of the analogous inference in dimension three. Trace on A is polynomial; trace on every element of S has not been asserted. The trace-zero summand of A has rank mu-1 and is not a boundary torsion module.

## 7. Exact dimension and review boundaries

The rational-intersection argument, finite normalization, trace compatibility and finite-etale consumer are dimension-independent with their stated hypotheses. Automatic Cohen-Macaulayness of the normalization and resulting local freeness use dimension two. However the actual three-variable negative control has a smooth and free normalization too. Thus this dimension gate does not by itself force degree one.

All arguments in this file are reconstructed standard inputs or conditional consumers. The unresolved universal producer remains removal of the actual normalization poles or another proof of mu=1. Neither source audit nor exact finite checks are independent mathematical review.
