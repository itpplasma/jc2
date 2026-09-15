# R8-7: starting-corner selection without GGV Proposition 6.1

Hypotheses: K has characteristic zero; P,Q belong to L_1=K[x,x^(-1),y]; [P,Q]=kappa in K^*; their positive x-degrees have ratio m/n, with positive coprime integers m,n>1; and the lowest-y endpoint of the rightmost face of P lies strictly above the diagonal x=y. These are the standard-pair conditions needed in this note. No assumption of a bounded corner table, degree-gcd minimality, alpha=1, nonzero internal coefficients, or polynomiality in x is made. Status: **AUTHOR PROOF**, independent review pending. Base main 5d318ba7f4a2e9122596464bc1573449ae78a9a3.

Inputs proved on this worker: r8-assembly-r2-common-power-20260916.md (native common powers) and r8-assembly-r2-eigenform-20260916.md (E1--E2). These are author proofs, not independently passed premises. We do not use GGV 6.1 as a premise.

## Theorem S1: synchronized right-boundary sweep

For every real t in [0,1], let a(t)=max_(i,j in Supp P)(i-t*j), and similarly b(t) for Q. Then a(t),b(t)>0 and

    a(t)/b(t)=m/n.

For every rational t in [0,1], the initial forms commute and are common powers with exponents m,n in L_1. Whenever one has an edge, so does the other; their endpoints divided by m,n agree.

### Proof

The two weight functions are continuous piecewise-affine functions with finitely many rational breakpoints. At t=0 both are positive with the given ratio. At any t where both are positive, every monomial of either initial form has positive integral x-exponent: i-t*j>0 and j>=0 imply i>=1. Thus both initial forms are in the ideal (x) of K[x,y]. Their Jacobian is again divisible by x.

The general degree bound for [P,Q]=kappa gives

    a(t)+b(t) >= 1-t.

If equality holds while both degrees are positive, the leading bracket would have to be kappa. This is impossible by its divisibility by x. Hence a(t)+b(t)>1-t, and the initial forms commute.

At a rational breakpoint where the degree ratio is m/n, the native common-power lemma gives A=lambda R^m and B=mu R^n. The extrema of the y-exponents of A,B are therefore in ratio m/n, as are their x-exponents. The right-hand slopes of a,b at the breakpoint are minus the respective smallest y-exponents on these faces. They too have ratio m/n. Thus both functions leave the breakpoint with the same ratio; in particular an edge cannot appear in just one component.

This propagates the ratio along the finite list of breakpoints until a degree could first cease to be positive. Such a first point t0<1 is impossible: continuity and the ratio would make both degrees zero, whereas their sum must be at least 1-t0>0. Therefore the ratio and positivity hold on [0,1). At t=1 the limits are nonnegative and still proportional. If they were both zero, the two initial forms would be polynomials in xy, because i-j=0 and j>=0. Their bracket is zero, whereas degree zero is now exactly the required leading Jacobian degree. This contradicts kappa!=0. Both limits are therefore positive. The same leading-bracket and common-power argument applies at t=1. QED.

The proof uses native integral x-exponents. It does not assert S1 for arbitrary L_l with l>1: positive fractional x-exponents would invalidate the divisibility-by-x argument. Ramified charts below are obtained only AFTER selecting this native starting corner.

## Theorem S2: unique crossing face and all nine needed 6.1 assertions

There is a unique face in the sweep, at a primitive direction (rho,-q) with 0<q<rho, whose highest-y endpoint lies above the diagonal and whose lowest-y endpoint lies to its right. Write its common-power factor R and endpoints as

    ell(P)=lambda R^m, ell(Q)=mu R^n,
    A0=(u,v)=en(R), A0'=(r,s)=st(R).

Then

    0<=s<r<u<v,
    W=rho*u-q*v=rho*r-q*s>0.

The face is of GGV type II.b, and is the unique regular corner of that type. It satisfies the outputs used from GGV Proposition 6.1: negative second normal component; both weights positive; their ratio m/n; commuting faces; an edge for both components; eigenform endpoint positively proportional to A0; both terminal endpoints above the diagonal; ratio m/n at all intervening directions up to (1,0); and

    u+v <= (en_(1,0)(P)_x+en_(1,0)(P)_y)/m.

### Proof: existence and uniqueness

Immediately after t=0 the winning vertex of P is the lowest-y endpoint of its rightmost face, which is above the diagonal by hypothesis. At t=1 every winning point has i-j=a(1)>0 by S1. As t increases, a winning point can change only by moving from the high-y endpoint to the low-y endpoint of a supporting edge. For a breakpoint 0<t<1, this displacement satisfies Delta i=t*Delta j, Delta j<0. Hence Delta(i-j)=(t-1)*Delta j>0. The diagonal difference strictly increases along these successive edges.

No intermediate endpoint can lie on the diagonal: E1 applies because the weight is positive and rho-q>0. Thus exactly one edge crosses from negative diagonal difference to positive diagonal difference. It is not the t=0 face (whose low endpoint is already above the diagonal) and occurs before t=1. Its rational slope is q/rho with coprime 0<q<rho. S1 gives common powers, integral endpoints of R and synchronization of the two components. The crossing inequalities and the positive slope give 0<=s<r<u<v and W>0.

For rho>0, q>0, native integrality implies

    R=x^r y^s p(w),       w=x^q y^rho,
    p(0)!=0, deg p=L>=1,
    (u,v)=(r,s)+L*(q,rho).

In the binary coordinate z=x^(q/rho)y, the nonzero roots of p(z^rho) occur in full rho-element orbits. Since rho>=2, the binary face has at least two distinct roots. With commuting faces and positive diagonal difference at the low endpoint, this is exactly type II.b. A different II.b face would be a second crossing, which the strict monotonicity excludes.

### Proof: eigenform and the remaining output assertions

E1 supplies the polynomial eigenform for the face of P; rescale it by m to get E with [E,R]=R and weight rho-q. Every possible nonnegative integral exponent of E solves

    rho*i-q*j=rho-q,

hence is (i,j)=(1+q*k,1+rho*k) with k>=0. (The next negative integer k makes j<0.) The low endpoint of E cannot be parallel to (r,s), since all these possible exponents lie on or above the diagonal and r>s. By E1 it is (1,1).

E cannot be a monomial. If E=c*x*y, the equality [E,R]=R would make j-i identical on all monomials of R; it is not identical along a nontrivial edge of slope q/rho<1. Thus en(E)!=(1,1), and E1 implies en(E)=eta*(u,v), where

    eta=(rho-q)/W>0.

The scalar changes for the auxiliary normalized by [F,ell(P)]=ell(P), but its endpoint is unchanged. All the positive-weight, proportionality and simultaneous-edge assertions are S1. Finally, in this part of the right Newton boundary both x and y coordinates decrease as t increases. Summing those decreases from the rightmost endpoint proves the stated total-coordinate bound. QED.

## Consequence: the structural R2 arrow is self-contained at its actual native scope

Starting with an actual standard pair in L_1, S2 produces its starting triple, common-power face, exact native binary factorization, and the multiplicity theorem E2. It is unnecessary to import GGV Proposition 6.1 for this arrow. This does not purport to reprove every assertion about arbitrary ramified (m,n)-pairs in GGV Sections 5--7.

The stronger corner-envelope filters (u+v>=16; gcd(u,v)>2; the complete successor divisibility conditions; and the exceptional (4,12) classification for u+v<=20) are NOT conclusions of S1--S2. They must either be proved separately or omitted when using a larger necessary atlas. Calling those optional filters proved from S2 would be incorrect.
