# Independent reconstruction: complex completeness forces an inverse

Reconstruction verdict: PASS WITH SCOPE for the conditional implication
below. This proof was reconstructed before reading the worker candidate.
Fresh independent Sol review is delivered here under the explicit campaign
override; promotion remains exclusively with the root controller.

## Freeze and source

Base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Full `git diff --binary HEAD` SHA256, including staged changes:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`;
23444 bytes at reconstruction. Untracked inputs are separately pinned:

- docs/agent/mathematical-contract.md SHA256
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- weighted-euler-globalization-20261002/result.md SHA256
  `3c4535b370b39bb371d4a110cdd995cf90ec137369e1a572e5d140eac16f3928`.
- sol-20261002-moving-residue.md SHA256
  `e572069c02e6cd6530a317c45a9f2a6966c2d1f14ddcec215850cac3af2e7034`.

Let P,Q in C[x,y] satisfy J(P,Q)=kappa!=0. Choose a center (a,b) in
the actual finite-etale target open, and positive integer weights r,s.
Put D_P=(Q_y partial_x-Q_x partial_y)/kappa and
D_Q=(-P_y partial_x+P_x partial_y)/kappa, and

    E=r(P-a)D_P+s(Q-b)D_Q.

No coprimality is needed. COMPLETENESS means the complex-time flow Phi_t
exists on the entire source plane for every t in C and every initial
point. It yields a jointly holomorphic flow C x C^2 -> C^2, with
Phi_(t+u)=Phi_t Phi_u. Real-time completeness or one complete orbit is
insufficient. No hosts, clusters, commits, pushes, or shared edits were used.

## 1. Finite period without assuming field automorphisms

Along the flow,

    P(Phi_t(p))-a=exp(rt)*(P(p)-a),
    Q(Phi_t(p))-b=exp(st)*(Q(p)-b).

Therefore g=Phi_(2 pi i) fixes both P and Q. Choose a nonempty Zariski
open U on which F=(P,Q):X_U -> U is finite etale of degree mu.
The connected manifold X_U is a connected finite covering of U.
The map g restricts to a deck transformation of this covering.

A deck transformation of a connected covering is determined by its value
at one point: lift paths from that point and use uniqueness of lifts.
Thus the deck group injects into the permutations of one mu-point fiber.
Consequently g has finite order m (one may take m=mu!). Hence
Phi_(2 pi i m)=id on X_U, and then on C^2 by holomorphic identity.

This avoids a potential circular bridge: an entire time map fixing P,Q
does not immediately provide an automorphism of C(x,y), because its
coordinate functions have not yet been proved rational. The finite-cover
argument needs no such prior rationality.

Define Psi_lambda=Phi_(m log lambda) for lambda in C*. The finite period
makes this independent of the logarithm, jointly holomorphic, and a
holomorphic C* action. It satisfies

    P(Psi_lambda(p))-a=lambda^(mr)*(P(p)-a),
    Q(Psi_lambda(p))-b=lambda^(ms)*(Q(p)-b).

## 2. One eliminant gives a uniform Laurent bound

Since L=C(x,y) is finite over K=C(P,Q), choose a nonzero eliminant

    H_x(T,U,V)=sum_(j=0)^d A_j(U,V) T^j,
    H_x(x,P,Q)=0, A_d!=0, A_0!=0.

For example clear the denominators of the minimal polynomial of x over K.
Its constant coefficient is nonzero since x is nonzero in L. The base
coefficients and all arithmetic are over C, with polynomial denominators
cleared; no bounded-degree source premise is introduced.

For a fixed initial point p, substitute

    U=a+lambda^(mr)*(P(p)-a),
    V=b+lambda^(ms)*(Q(p)-b).

All resulting coefficients a_j(lambda) are polynomials in lambda with
support in one fixed interval [0,D_x], where one may take

    D_x=max {mr*i+ms*k : U^i V^k occurs in some A_j}.

This bound depends on the single fixed source and weights, not on p.
For p in the dense Zariski open where A_d(P(p),Q(p)) and
A_0(P(p),Q(p)) are nonzero, both a_d and a_0 are nonzero polynomials,
because their value at lambda=1 is nonzero. The orbit coordinate
z(lambda)=x(Psi_lambda(p)) is a single-valued holomorphic root on C*.

First it is meromorphic at both endpoints. Near zero, write
a_d=lambda^ell u(lambda), with 0<=ell<=D_x and u(0)!=0.
The elementary root bound for a monic polynomial after division by a_d
gives |z(lambda)| <= 1+max_(j<d)|a_j/a_d| <= C |lambda|^(-D_x).
Thus lambda^D_x z is bounded and extends holomorphically across zero.
The same root bound at infinity gives |z(lambda)|<=C |lambda|^D_x,
so its pole there also has order at most D_x.

The Newton-slope statement can now be checked without an unproved Puiseux
step. If v=ord_0 z, the least of ord_0(a_j)+j*v is achieved at least
twice. Every nonzero coefficient has order between 0 and D_x. Therefore
v=(ord_0(a_i)-ord_0(a_j))/(j-i), and |v|<=D_x.
At infinity the coefficient orders lie between -D_x and 0, giving the
same bound. Nonzero constant coefficient excludes the identically-zero
root in this dense initial-point set.

It follows that z is a Laurent polynomial supported in [-D_x,D_x].
The identical construction for y gives a uniform bound D_y.
This is the uniformity missing from a bare statement that each orbit is
algebraic over C(lambda); no orbit-dependent degree bound is used.

## 3. Fixed annihilators imply local finiteness

Because lambda=exp(t/m), every Laurent monomial lambda^k has E-eigenrate
k/m along an orbit. Consequently, for every p in the preceding dense open,

    [ product_(k=-D_x)^D_x (E-k/m) x ](p)=0.

The bracketed expression is a polynomial in the original source x,y.
It vanishes on a dense set and hence is identically zero. Likewise

    product_(k=-D_y)^D_y (E-k/m) y=0.

Thus the spans W_x=span{E^j x:j>=0} and W_y=span{E^j y:j>=0} are finite
dimensional and E-invariant. For any fixed polynomial in x,y, the spans
of the finitely many products of members of W_x,W_y needed for its
monomials are finite dimensional and invariant by the Leibniz rule.
Therefore E is locally finite on all S=C[x,y].

The same argument also proves algebraicity of Psi if desired: the
annihilators have distinct roots, so polynomial spectral projections
decompose x,y into finitely many polynomial eigenfunctions of weights k/m.
Their C* orbit coordinates are finite Laurent polynomials in lambda with
polynomial source coefficients. Hence Psi:C* x C^2 -> C^2 is an algebraic
C* action. One need not assume this before deriving local finiteness.

## 4. Positive finite node supplies the inverse suffix

At every point of the center fiber, the completed local ring is
C[[P-a,Q-b]], and E=r(P-a)partial_P+s(Q-b)partial_Q.
If (E-zeta)^N f=0 for a source polynomial f, its Taylor coefficients
obey (ri+sj-zeta)^N f_ij=0. Hence a nonzero generalized eigenvector is
an actual eigenvector with zeta>=0 an integer; zero eigenvectors are
constants. Injectivity into this completion transfers the conclusions
to S. Local finiteness decomposes every f into finitely many such vectors.
Every positive eigenvector vanishes at every E-zero. The constant
component therefore gives the same f-value at all E-zeros. Taking f=x,y
shows that there is at most one zero. The admitted center fiber has mu
points, so mu=1; the existing terminal inverse theorem supplies all four
polynomial inverse identities.

Thus complex completeness of one admitted positive-integer Euler field
implies algebraic C* action, local finiteness, and polynomial inverse.
There is no unsupported bridge in this reconstructed conditional proof.

## 5. Exact finite-time escape at an omitted scaling mark

For this paragraph use the original scaling variable lambda=exp(t), so
E(lambda)=lambda. Basechange the finite target normalization along the
actual scaling curve and normalize its curve components. Retain a
component containing source points. At an omitted mark over
lambda_0 in C*, choose a uniformizer u with

    lambda-lambda_0=c*u^e+O(u^(e+1)), c!=0, e>=1.

Differentiating the actual map gives

    E=[lambda_0/(e*c)]*u^(1-e)*(1+O(u))*partial_u,
    t-t_0=log(lambda/lambda_0)
           =(c/lambda_0)*u^e+O(u^(e+1)).

The time to the omitted mark is finite, including e=1. At least one of
x,y has a pole there: if both were regular, they would define a local
map back to the affine source; its composition with the open immersion
into the target normalization agrees with the identity on the dense
retained open and hence at the mark, making it retained. An analytic
complete source orbit cannot have such a pole at finite complex time.

This calculation is conditional on the actual scaling component and
omitted mark. It does not prove that a prescribed scaling orbit meets
every omitted point, nor infer absence of omission from a regular
saturated foliation or zero logarithmic residue. Those are separate
source-global producer obligations.

## Remaining first gap and controls

The remaining first gap is analytic completeness of the actual E, or a
source theorem excluding all finite-time escapes. Polynomial coefficients,
positive nodes, constant divergence, and polynomial eigenoutputs alone
do not yet prove that premise. Real-time global existence is insufficient.

Inverse control P=x,Q=y has period 2 pi i, m=1 and the stated algebraic
action. The Laurent full-J control P=1+x^-n,
Q=-x^(n+1)y/n has x^n=(P-1)^-1. Along a scaling orbit,
x(t)^n=(exp(rt)*(P_0-a)+a-1)^-1; when the denominator has a finite zero,
the source coordinate has finite-time escape. Its precise failed plane
row remains the pole of P at x=0. It is not a polynomial Keller source.

Surviving suffix: actual complex completeness => finite period and uniform
Laurent orbit bounds => algebraic C* action/LF => mu=1 => inverse. No
completeness producer, joint corner sign, or JC2 closure is claimed.

## Post-reconstruction candidate audit and separate family recovery

Only after the independent proof above was written, the worker candidate
sol-20261002-completeness.md was frozen and read at SHA256
`6c26d55a4d730f5f7e7de289a3a7a2504a658b20125a7fbf148ba462b31aa4ed`.
Verdict: PASS WITH SCOPE. It uses fiber permutations, not an unsupported
field automorphism assertion. Its specialized eliminant bound and
Newton-valuation argument agree with the independent reconstruction.
The exact finite-normalization escape includes e=1 as required.
Its converse also holds: polynomial inverse conjugates weighted target
scaling to the complete source flow. No producer of completeness follows.

The distinct sol-20261002-family-control.md candidate was frozen and
audited at SHA256
`ee3d73c4743d89565df928182912cd578b03c99af221fa2c863204f9640b71f9`.
Verdict: PASS WITH SCOPE for its three-center recovery equivalence, which
starts with arbitrary rational P,Q and arbitrary nonzero rational J.
The following independently checks its new norm bridge, not merely the
already-Keller three-center difference formula.

Three noncollinear centers and fixed r,s!=0 recover polynomial dual fields
D_P,D_Q by inverting the two constant difference equations. Constant
divergences of the three fields recover constant div D_P=c_P and
div D_Q=c_Q by the same invertible coefficient matrix. The rational dual
fields commute: their bracket kills P,Q, which are a separating algebraic
coordinate pair in the finite characteristic-zero extension L/K.

Set delta=det(D_P,D_Q)=1/J, a nonzero polynomial. Since the fields commute,
Lie_(D_P)(D_P wedge D_Q)=0. In the fixed source coordinate area frame this
is exactly D_P(delta)-delta div D_P=0; similarly for D_Q. Thus
D_P(delta)/delta=c_P and D_Q(delta)/delta=c_Q, with the indicated signs.

Extend the target derivation partial_P uniquely to L. It is D_P. For
N=N_(L/K)(delta), separability gives

    partial_P(N)/N=Tr_(L/K)(D_P(delta)/delta)=mu*c_P.

This follows by differentiating the product over K-embeddings; the unique
derivation extension commutes with those embeddings. No integrality or
properness of the source map is required. A nonzero rational function
N in C(Q)(P) has logarithmic derivative tending to zero at P=infinity:
write N=A/B and compare A'/A-B'/B. Therefore c_P=0. The same argument
in C(P)(Q) gives c_Q=0. The two dual fields then kill delta; their
invertible coefficient matrix forces both source partials of delta to
vanish. Hence delta and J are nonzero constants.

Their polynomial coefficients now recover all four partials of P,Q as
polynomials. A rational function with polynomial x and y partials is
polynomial: integrate its x partial polynomially, leaving a rational
function of y whose derivative is polynomial; a one-variable rational
function with polynomial derivative has no finite poles and is polynomial.
Thus this bridge recovers polynomial P,Q and constant nonzero J exactly.
The reverse implication is the direct Keller divergence formula at every
center. This proves the equivalence at its declared rational-source scope.

The projective-chart control P=1/x,Q=y/x checks the necessity of the
constant-divergence row: D_P=-x^2 partial_x-xy partial_y,
D_Q=x partial_y, delta=-x^3, div D_P=-3x, div D_Q=0. The fields commute
and their whole centered family is polynomial, but variable divergence
prevents recovery. This is one actual declared rational source; it is
not combined with the constant-J Laurent control.

Family recovery supplies an exact detector of the original Keller
hypotheses. It does not prove complex completeness, a global translation
action, or polynomial inverse for an arbitrary recovered Keller pair.
Its first remaining gap is the same finite-parameter extension producer.
Both candidate audits provide the campaign's required fresh independent
Sol review. Promotion remains exclusively with the root controller; this
review does not promote any mathematical claim.
