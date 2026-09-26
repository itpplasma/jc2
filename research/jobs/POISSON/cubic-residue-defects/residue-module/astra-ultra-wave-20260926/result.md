# Joint cubic residue module and a finite-prefix obstruction

AUTHOR RESULT, independent Luna review required; no promotion.
Consumer: POISSON_CANDIDATE_ADMISSION.
Capsule: POISSON/cubic-residue-defects/residue-module.
Base: fee96b67c543684cac7a329bba8dca8c3d714fb7.
Exact input and output hashes are in `freeze.json`.

## Claim and scope

For the literal section 4B family, every native bracket-one mate induces
one polynomial Jacobian equation whose initial data modulo C[F] has rank
two. Its complete coefficient recursion has an exact two-dimensional
obstruction quotient at every order, including repeated critical roots.
However, no finite homogeneous prefix kills either residue class at all
degrees: explicit arbitrarily high polynomial jets survive every fixed
prefix. This is a genuine local narrowing and a scoped no-go for a finite
prefix support-bound argument, not a family-wide exclusion or admission.

The coefficient field is C. Write A=w-v and T=w(w-1). The source is
B2=C[q,w,r]/(q²r-T), embedded in C[q,q^-1,w], with {q,w}=q².
F=H/q²+q³A³+q²A²B+qAC+E, H=lambda*w³(w-1), lambda!=0,
B=aw+b, deg C<=2, deg E<=3, and v*C(0)!=0.
No rational change below is asserted to be a native automorphism.

## 1. Reconstructed positive-row divisibility

Put S=F^(1/3), with leading term qA in C(w)((q^-1)).
The leading homogeneous bracket equation for weight j is
3A³g_j'-3jA²g_j=0, hence g_j=c A^j. The source first enters
at j=-4. Successively subtracting c_j S^j therefore reconstructs
all coefficients of any mate through j=-3 as one joint expansion.
At j=-4 a particular coefficient is 1/(6A²); negative homogeneous
powers must not be discarded when studying cancellation below zero.

Set Y=qA and K=HA². Then
F=Y³+B Y²+C Y+E+K/Y².
For any integer i>=0, the coefficient of Y^j in S^i, j>=0,
is polynomial in B,C,E,K. Consequently the coefficient of q^j
is divisible by A^j. The descending homogeneous reconstruction shows
that every actual mate has A^j|g_j for every j>=0.
This uses no bound on its highest weight and preserves H/q².

Now use y=qA and z=1/q, so w=v+yz. Every finite mate becomes
a polynomial Ghat(y,z): positive q rows use the divisibility just proved,
and negative q rows are polynomial powers of z. Conversely, polynomiality
in this chart alone does not imply native membership: the original
negative rows must still satisfy T^ceil(-j/2)|g_j.

The exact chain rule gives {y,z}=1/z. Hence a native bracket-one mate
satisfies J_(y,z)(Fhat,Ghat)=z.

## 2. Literal chart coefficients and the joint normal form

Use Taylor coefficients at v: c_i=C^(i)(v)/i!, e_i=E^(i)(v)/i!,
h_i=H^(i)(v)/i!, and beta=B(v). Then Fhat=sum_(k=0)^6 f_k(y)z^k,
where

    p=f_0=y³+beta*y²+c_0*y+e_0,
    f_1=a*y³+c_1*y²+e_1*y,
    f_2=c_2*y³+e_2*y²+h_0,
    f_3=e_3*y³+h_1*y,
    f_4=h_2*y², f_5=h_3*y³, f_6=lambda*y⁴.

Here h_0=lambda*v³(v-1), h_1=lambda*v²(4v-3),
h_2=3lambda*v(2v-1), h_3=lambda*(4v-1). In particular v=1 is
retained, not divided out.

Division by the monic cubic gives the unique decomposition

    C[y]=C[p] direct-sum y*C[p] direct-sum y²*C[p].

Subtracting a polynomial in Fhat subtracts its polynomial in p from
Ghat(y,0). Thus the simultaneous initial residue datum is uniquely
y*P_1(p)+y²*P_2(p), a free C[t]-module of rank two, with t acting by p.
Both components belong to the same mate and the same recursion. Their
leading degrees are respectively 1 and 2 modulo three. This is a chart
initial-data normal form; it does not assert existence of its extension.

## 3. Exact obstruction tower

Write Ghat=sum_(n>=0) gamma_n(y)z^n. Equating the coefficient of z^n
in J(Fhat,Ghat)=z gives, for every n>=0,

    (n+1)p' gamma_(n+1)
      = delta_(n,1)
        + sum_(k=1)^min(6,n+1)
          [k f_k gamma'_(n+1-k)
           -(n+1-k)f'_k gamma_(n+1-k)].                 (*)

The exact obstruction at each step is the numerator class in
Q=C[y]/(p'). This quotient has dimension two over C, also when p'
has a double root: the nilpotent condition must then be retained.
When the class vanishes, the next polynomial coefficient is unique.
Thus (*) is necessary and sufficient for a formal polynomial-coefficient
solution Ghat in C[y][[z]]. Finite termination and native membership
remain additional conditions. Q is finite-dimensional at each step;
the tower is not claimed to stabilize after finitely many steps.

For example p' gamma_1=f_1 gamma'_0 and
2p' gamma_2=1+2f_2 gamma'_0+f_1 gamma'_1-f'_1 gamma_1.
On the stratum gcd(p',f_1)=1, write gamma'_0=p' V. These become
gamma_1=f_1 V and [1+f_1² V']=0 in Q. Applying this simplification
when gcd(p',f_1)!=1 would lose exceptional strata and is forbidden.

## 4. Uniform countermechanism to finite-prefix support bounds

Fix any N>=1. Choose an integer M>=2N-1, and choose R in C[y] with
R'=(p')^M. Let D=(1/p')d/dy, acting on C(y). Inductively,

    D^k R belongs to (p')^(M-(2k-1)) C[y], 1<=k<=N.

Indeed the first step is (p')^(M-1); differentiating a polynomial
multiple of (p')^e and dividing by p' lowers e by at most two.
Every displayed exponent is nonnegative, so these are polynomials.

In C(y)[[z]], the equation p(Y)=Fhat(y,z), Y(y,0)=y, has a unique
formal solution because p' is invertible in C(y). Formal Taylor
expansion in Fhat-p gives

    R(Y)=sum_(k>=0) D^k R * (Fhat-p)^k/k!.

This expression commutes with Fhat. Its truncation at k=N is an
actual polynomial K_N(y,z), agrees with R(Y) modulo z^(N+1), and
therefore satisfies J(Fhat,K_N)=0 modulo z^N. Thus its initial datum
R passes every homogeneous obstruction row n=0,...,N-1.

The degree of R is 2M+1. Take arbitrarily large M congruent to 0 or
2 modulo three. These produce degrees 1 or 2 modulo three, respectively,
so R is nonzero modulo C[p] in both cases. This construction works with
the literal six chart coefficients, including the H pole term; it does
not specialize the family to its excluded constant-coefficient corner.

Consequently every finite homogeneous obstruction prefix has nonzero
initial classes of arbitrarily high degree in both residue types. If an
inhomogeneous finite jet exists, adding these homogeneous jets preserves
its source through the same prefix. This defeats a degree bound inferred
only from finitely many local rows. It does not construct a full mate,
and does not show that every inhomogeneous prefix is solvable.

## Evidence, failures, and handoff

The proof above is universal algebra, with no empirical cutoff. `check.py`
checks an independent exact specialization lambda=1,v=2,B=w+1,C=w²+1,
E=w³-w by directly differentiating the resulting polynomials, rather than
rechecking their construction recurrence. It tests N=1,2,3,4 and both
residue degrees, and includes positive, negative, and sign-mutated controls.
The synthetic positive control Fhat=y³+z²,Ghat=-y/2 is only an oracle
control, not an admitted original-family parameter.

Two attempted shortcuts fail precisely: (1) treating rank-two initial
data as a finite obstruction test confuses module rank with tower length;
(2) repairing that shortcut by inspecting an arbitrary but fixed deeper
jet is defeated uniformly by the R'=(p')^M construction. The surviving
conditional suffix is the exact all-order recursion (*).

FIRST GAP: prove that no rank-two initial datum satisfies the full
inhomogeneous tower with both finite z-support and native negative-row
divisibility, or supply one that does. Nothing here closes that gap.
NEXT DISTINCT TEST: couple (*) to the native endpoint conditions at w=0,1
or use a global generic-fiber obstruction. Another finite homogeneous
prefix has no exclusion value without a new uniform theorem.
NON-CLAIMS: no full-family no-go, critical-free classification, polynomial
decoder mate, unrestricted JC2 conclusion, or project promotion.
