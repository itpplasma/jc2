# R9-09: a first all-Q, all-shift B8 compatibility

Status: AUTHOR PROOF, unreviewed. This is a necessary identity for every actual B8 completion, not the terminal all-label theorem. Base main 2eee20e8262c66033c8242ba76061f175d71436d. All existing notes, dashboards and gates remain unchanged.

## 1. Scope and normalization

Take B=8,a=2,c=5,e=1,P=5,K=3,L=8,Q>=1 with 5 not dividing Q. Set R=8Q+5, E=7Q+5, D=9Q+5, m=3Q+2,n=8Q+5. Keep the entire actual face and every untied coefficient in the envelope of note 02. By independent invertible target scalings normalize the central face coefficients [r^2 v]F and [r^5]G to 1, so chi=-5. The top face coefficients need only stay nonzero, not equal one. Target translations remove the constants of F and G. Put eta=[r]F(r,0), sigma=S, tau=T.

**Theorem 11.1.** Every such full completion, for every profile root and every T, satisfies

    eta*S^2 - (373589/923362)*S*T^2 = 0.                 (11.1)

No division by eta, S, T or a free kernel coefficient is made. In particular this treats T=0 and T!=0 in the same polynomial identity. The theorem excludes neither stratum by itself.

## 2. Independent kernel and reconstruction facts needed here

For a bounded homogeneous tangent (f,g), the polynomial form f*dG0-g*dF0 is closed and has a polynomial homogeneous primitive H, chosen modulo its constant. Solving for the tangent gives ({F0,H}/(chi*r^6),{G0,H}/(chi*r^6)). Existence of H follows by integrating one coefficient and using closedness; it does not divide by its Euler weight.

If H has positive highest v degree, its highest monomial r^j v^h must have h=8j: otherwise the top monomial of its bracket with F0 violates the full upper-v bound. Its primitive weight is then 5j, so its coefficient deficit is divisible by 5. If H has v degree zero it is r^p; the upper-r bound gives p<=6, while the nonzero central term r^2 v of F0 makes divisibility by r^6 equivalent to p>=5. The p=5 weight is 15Q+10, divisible by 5. The p=6 weight is E, and its normalized tangent is (F0_v/r,G0_v/r). Thus the ONLY possible non-5-divisible bounded kernel weight is E, with its one parameter eta. All other kernel parameters have positive weights divisible by 5. This argument includes tied middle zeros and uses only the nonzero top and central coefficients.

At each deficit w, all coefficient equations are L_w c_w plus the full polynomial forcing from earlier deficits. Choose independent constant rows of L_w and solve only their constant pivot columns; retain every complementary equation. This finite triangular elimination reconstructs every coefficient as a weighted polynomial in all kernel inputs and S,T, modulo the retained residual ideal. Its proof is successive elimination of y minus a polynomial independent of y. No completion parameter is inverted. Thus the preceding kernel statement implies the full coefficient grading by eta of weight E, S of weight D, T of weight R, and ALL remaining inputs p of weights in 5Z_{>0}. Rank choices are made over the field of each actual profile; no generic-profile pivot is asserted to cover a rank-drop stratum.

## 3. The entire early p-prefix and its bounded transports

Let w_g=10Q+5. No monomial involving eta,S,T has a positive weight divisible by 5 at most w_g: a single one has nonzero residue modulo 5, and any product of two has weight at least 2E>w_g. Consequently the full equations through this p-prefix are source-free and involve only the p inputs, with all their residual equations retained.

Every F coefficient in the p-prefix has r degree at least two, except possibly [r v^3]F at weight w_g. That exception is zero: in the source-free original r^5 v^2 row its coefficient is multiplied by -15, while the possible G coefficient U=[r^4 v^2]G cancels between the two Jacobian products. No other term has the required degrees. Every G coefficient in the prefix has r degree at least four. The coefficient functions can therefore be acted on by

    X_eta=r^(-1)*partial_v,
    X_T=(48/47)*(partial_r-v/(8r)*partial_v),
    X_S=(24/23)*v*(partial_r-v/(8r)*partial_v).

These actions are bounded polynomial pairs on this prefix. For X_S the only possible extra upper-v violation would come from v^(8d-1); its deficit has form Rk-Q. Divisibility by 5 forces k=2 modulo 5, so its least positive such weight is 15Q+10>w_g. The top face is killed by the radial derivative in X_S and X_T. All lower-r exponents remain nonnegative. The exact vector-field Jacobian identity of note 05 proves that these are the eta tangent and the two first source transports of the whole p-prefix, modulo its full residual equations.

At the relevant transported weights there is no bounded homogeneous kernel, by section 2. Therefore these transports determine the corresponding coefficient polynomials of every completion, not merely one radial ansatz. In particular, retaining the entire, arbitrary polynomial U in the p inputs, they give

    [r^3 v]G has eta contribution 2*eta*U,
    [r^3 v^2]G has T contribution (180/47)*T*U.

The possible eta*p contribution to [v^2]F and T*p contribution to [v^3]F vanish because [r v^3]F in the p-prefix is zero. No value of U, and no constituent p parameter, is set to zero.

## 4. Complete central coefficients needed by the row

The weight equations now leave precisely the following terms. The source-only second jets are obtained by expanding the exact radial lift from note 06; they are bounded because the central F degree is two. Their non-5-divisible blocks have zero kernel. The eta*S mixed jet is determined by the bounded formula, for either face coordinate H,

    ((H_S)_v)/r + 2*(v*H_v-8r*H_r)/(13*r^2),

where H_S is its first S source lift. It follows by differentiating the exact Hamiltonian with primitive proportional to r^6+(96/13)*S*r^5*v against the source measure chi*(r+S*v)^6. The formula kills the otherwise forbidden top term; each remaining face monomial has r degree at least two. Its central coefficients are 480/299 in F and -280/299 in G. There is no division by a middle face coefficient.

With F=sum F_h(r)v^h, G=sum G_h(r)v^h, the required coefficients are

    F_0 = eta*r,
    F_1 = r^2+(90/47)*T*r+(480/299)*eta*S+(25275/28717)*T^2,
    F_2 = (45/23)*S*r+(38025/20539)*S*T,
    [1]F_3=(19125/19573)*S^2,

    [r^5]G_0=1,
    [r^4]G_0=(240/47)*T,
    [r^3]G_0=-(280/299)*eta*S+(301400/28717)*T^2,
    [r^5]G_1=0,
    [r^4]G_1=(120/23)*S,
    [r^3]G_1=(443400/20539)*S*T+2*eta*U,
    [r^5]G_2=0,
    [r^4]G_2=U,
    [r^3]G_2=(217500/19573)*S^2+(180/47)*T*U.

All lower, unspecified G coefficients are kept. Their contribution to the chosen row is either zero by degree or cancels identically. Also [r^2]F_2=[r]F_3=[r^2]F_3=0 by the same positive-weight semigroup, not by an imposed sparsity ansatz. To verify completeness, enumerate eta^i S^j T^k with iE+jD+kR at most 18Q+10 and require the remaining weight to be in 5Z_{>=0}; only i+j+k<=2 can occur. A zero remaining weight gives the pure terms above; the only nonzero remainders used here are w_g. This is a finite symbolic congruence argument valid for every Q, not interpolation from Q=1.

## 5. The original row and exact cancellation

Differentiate before any elimination:

    [v]J=2F_0'G_2+F_1'G_1-F_1G_1'-2F_2G_0'.

In its r^3 coefficient the unspecified [r^2]G_1 cancels. Every other unspecified coefficient has the wrong degree. The coefficient of eta*T*U is exactly

    2*(180/47)-4*(90/47)=0.

After substituting section 4 and subtracting the source -5*(r+S*v+T)^6, direct rational arithmetic gives

    [r^3 v](J+5*(r+S*v+T)^6)
      =-(72600/254449)*eta*S^2+(1448700/12549329)*S*T^2.

Its two coefficients have ratio -373589/923362. This proves (11.1). Every elimination above used fixed nonzero rational constants or constant profile pivots with their complementary equations retained, so the displayed polynomial is an element of the exact reconstructed residual ideal, not merely a generic pointwise consequence.

## 6. Repair, prediction and continuing step

The quadratic residues of note 10 are valid necessary identities, but not automatically independent constraints. In particular after the preceding lower rows are used, its second residue is an original low Jacobian row again. It must not be counted twice or used to claim a dimension drop. The present proof instead determines its formerly free central coefficients by the complete kernel-weight argument and bounded transports.

PREDICTION BEFORE THE NEXT COMPUTATION: the three source blocks of deficits 26Q+15,27Q+15,28Q+15 can be tested by adjoining respectively r^(-1)v^3, r^(-1)v^4, r^(-1)v^5 to the F block. Their enlarged kernels should vanish: a polynomial primitive has either 5-divisible weight or a pure-r exponent, and none of these three deficits permits one. Their full projected sources should involve only the effective p-polynomials of weights 5Q and 20Q+10, together with eta,S,T. The weight-w_g transports should contribute no forbidden F pole. The task is to prove those statements with ALL previous brackets retained and to compute the resulting three coefficients, not to copy the fixed-Q certificate.

FALSIFIER: a missed p-monomial, a top-bound failure of a proposed transport, or a compensator in the enlarged kernel cancels a claimed obstruction. Such a failure requires a committed repair. No all-shift completion theorem follows from (11.1) alone, and even a complete B8 theorem would not finish the all-label mission.

PERSISTENCE DECISION: FOLLOW THROUGH with the three full projected pole blocks and an independent exact checker. Retain every prior compatibility and both eta=0 and T=0; then continue toward arbitrary B rather than declaring this fixed-label identity terminal success.
