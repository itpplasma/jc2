# Worker 7: independent trace/duality reconstruction and compact attempt

Date: 2026-10-02. Verdict: PASS for the exact thresholds below; BLOCK for
the new whole-plane compact-support producer. No terminal promotion.

## Frozen scope

Base: d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa, verified by git rev-parse.
Author inputs verified independently with shasum -a 256:

- worker3.md: 52c3b48a37d174c4b5482332a6e8772352803c42595901e8d4c78851179028d2
- worker5.md: d31659d8b05820750b2dfe02bd5a79f1995179fb010084e6a0b721e5273891c9
- worker6.md: d5af03a29d04ad17fa064d175d63336bf4bf464fafe69aed76705552c62f59b6

The freeze records tracked patch fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825.
Current git diff HEAD --binary hash at review was
2c1daf885274705616ca5f1a723996227ab966d6da77bd7b0f12ff50136982af.
The controller confirms shared state changed outside these mathematical
inputs. This review covers the matching self-contained author files and
immutable base, not the later shared patch.

I reconstructed the trace pairing and duality shift before reading these
artifacts. The statements below do not rely on agreement between authors.

## 1. Generic differential Hom: PASS

Write R=C[P,Q], S=C[x,y], K=Frac(R), L=Frac(S), mu=[L:K], D=D_R,
and M=S/R. The actual inverse-Jacobian derivations are denoted delta_i.

First K tensor_R S=L: this is a finitely generated algebraic K-algebra
inside the finite extension L, hence a finite-dimensional domain over K,
so a field containing x,y and therefore all of L.

For every K-linear phi:L->K, separability and the nondegenerate trace
pairing give a unique a in L with phi(s)=Tr(a s). Characteristic-zero
derivation extension commutes with trace. Differential linearity then says

    0=delta_i(phi(s))-phi(delta_i(s))=Tr(delta_i(a) s)

for all s in L. Nondegeneracy gives delta_i(a)=0. Since the inverse
Jacobian matrix is invertible in L, partial_x(a)=partial_y(a)=0. A rational
function in C(x,y) with both derivatives zero belongs to C. Conversely
every constant multiple of trace is differential. Thus

    Hom_(D_K)(L,K)=C Tr_(L/K).

Every nonzero D-linear S->R remains nonzero after localization: a nonzero
image in the torsion-free R cannot become zero. Hence it is c Tr for
nonzero c in C. Its value at 1 is c mu, so rescaling gives a retraction.

## 2. Trace finiteness and height-one dichotomy: PASS

If Tr(S) is in R, then for each s all power traces Tr(s^j), 1<=j<=mu,
lie in R. Newton identities give the coefficients of the characteristic
polynomial of multiplication by s in R; this monic polynomial annihilates
s. Thus x,y are integral and S is finite over R. Conversely trace of an
integral element is integral over normal R and belongs to K, hence to R.
No regular trace on S was assumed in this argument.

For V=Tr(S), differential stability and Tr(1)=mu give R subset V subset K.
At p=(g), V_p is stable under localized coordinate derivatives. At least
one delta(g) is a unit in R_p: irreducibility in char zero prevents g from
dividing both nonzero partial derivatives. If v_p(h)=-m<0, write h=u g^-m
with u a unit of R_p. Then

    delta(h)=g^(-m-1)(g delta(u)-m u delta(g)),

and the bracket is a unit. Iteration and multiplication by units supply
arbitrarily high inverse powers of g. Since K=union_N g^-N R_p,

    V_p=R_p or V_p=K.

A single common denominator for all V forbids the second alternative at
every prime dividing it; elsewhere V is already regular. It therefore
implies trace regularity and finiteness. The second alternative remains
unexcluded by the supplied full-plane hypotheses.

## 3. Dual torsion-free threshold and arrows: PASS

In a nonfinite case trace regularity fails. The differential image
V=Tr(S) is a holonomic quotient of S and contains R. The nonzero quotient
B=V/R is R-torsion because it lies in K/R. The actual composite

    S -> V -> B

is a surjection, so exact contravariant holonomic duality gives a nonzero
injection D(B)->D(S), in this direction. Duality preserves support, so
D(B) is supported on a proper target subset. Localizing it to K kills
every section; thus it is R-torsion. Therefore D(S) has nonzero R-torsion.

Conversely finiteness makes the Keller map finite etale. Finite etale
pushforward of a connection and its dual are locally free over R, so
D(S) is R-torsion-free. One need not first use the inverse conclusion
for this converse. Hence dual R-torsion-freeness is equivalent to
finiteness for this actual source. It has not been proved independently.

## 4. Ext and compact-support shift: PASS, with explicit category

Use unshifted analytic de Rham F_N=DR(N), and normalized de Rham F_N[2].
Regular-holonomic algebraic/analytic comparison, including behavior at
infinity, is required. The worker6 source adapter supplies regularity of
the actual algebraic direct image S from arbitrary algebraic f; M is
then regular as a quotient. This review checks the formal consequence,
not Saito's theorem proof or all regularity foundations independently.

The solution complex is

    Sol(N)=RHom_D(N,O)=VerdierDual(F_N)[-4].

Indeed O has unshifted DR=C and solutions C; VerdierDual(C)=C[4] on
the real four-manifold C^2. Equivalently normalized DR uses the shift 2
on both objects, and its duality produces the same shift 4 above.
Global Verdier duality consequently gives

    Ext_D^k(N,R)=H_c^(4-k)(A2,F_N)^*.

On algebraic affine A2, module Ext agrees with the hypercohomology of
sheaf RHom: a resolution by finite free D-modules has Hom terms finite
free O-modules, acyclic for higher algebraic sheaf cohomology. The
regular comparison then identifies these algebraic global groups with
the analytic solutions used in the displayed formula. This comparison
must not be applied indiscriminately to irregular connections at infinity.

For a nonfinite source Hom_D(S,R)=0, whereas Hom_D(R,R)=C. Applying
Hom_D(-,R) to 0->R->S->M->0 injects C into Ext_D^1(M,R), with 1 sent
to the source extension class. Thus

    H_c^3(A2,F_M) != 0,     H_c^4(A2,F_S)=0.

Ordinary global F_M is acyclic. These two assertions concern different
support functors and are consistent. A finite source has M=0, so the
nonzero compact degree-three group is itself an exact nonfinite threshold
in this stipulated Keller setting, not an independent contradiction.

## 5. New full-plane compact-support attempt: first exact failure

Let f:X=A2->T=A2 be the actual etale affine map. Its D-direct image is S.
Since f is etale, Sol(O_X)=C_X and DR(O_X)=C_X. Duality gives the exact
two different carriers

    F_S=Rf_* C_X,       Sol(S)=Rf_! C_X.

Set A_sh=Rf_! C_X. Quasi-finiteness makes this a degree-zero sheaf: its
stalks are compact cohomology of finite fibers. It need not be a local
system at the omitted boundary. No surjectivity onto every target point
is assumed here.

The full source provides

    R Gamma_c(T,A_sh)=R Gamma_c(X,C_X)=C[-4].

There is a natural trace A_sh->C_T. On compact degree-four cohomology it
is an isomorphism: integration of the pushforward with proper supports
equals integration on X, using the complex orientation. This is the
f_! trace, not an illegitimately extended field trace on the O-algebra S.
Dualizing the source extension gives the triangle

    Sol(M) -> A_sh -> C_T -> Sol(M)[1].

Thus the actually available new compact calculation is

    R Gamma_c(T,Sol(M))=0.

It is the Verdier-dual form of ordinary R Gamma(T,F_M)=0, so supplies
no new compact vanishing for F_M itself.

The attempted replacement is specifically

    R Gamma_c(T,Rf_* C_X) = R Gamma_c(X,C_X).

It is unsupported without properness or an independent star/shriek
comparison. Ordinary source contractibility and compact source cohomology
control f_* ordinarily and f_! compactly; neither crosses these functors.
The nonfinite case would in fact have H_c^4(F_S)=0, while the right-hand
side has H_c^4=C, so this replacement already asserts a false consequence
under the hypothetical case it is supposed to rule out.

One can see the obstruction also in ordinary solutions: on a connected X,
a global section of f_! C_X is a locally constant function whose support
is proper over T. A nonzero such function has support all X, so it exists
only when f is proper. Hence in the nonproper case H^0(T,A_sh)=0, and the
triangle injects C=H^0(T,C_T) into H^1(T,Sol(M)). This is exactly the
Ext^1 / H_c^3 obstruction, reconstructed from the actual full source.

RESULT: PASS for trace dichotomy, differential Hom uniqueness, retraction,
dual-torsion and Ext compact thresholds at the stated scope. BLOCK at a
source-produced star/shriek comparison, self-duality, or global regular
trace. Polynomial source topology alone returns the dual of the already
known ordinary identity and does not supply the desired comparison.

## 6. Conditional balanced defect and novelty correction

The controller reports that worker4's free boundary class-group and
canonical calculation already occur in docs/finite-boundary-carrier.md
section 6, Theorem K. Classify that result as reconstruction, not novelty;
this review does not alter the frozen author4 artifact.

There is a further exact conditional accounting statement. Invoke affine
Artin compact-support vanishing for the perverse object F_M[2], and
equality of compact and ordinary Euler characteristics for a complex
algebraic constructible complex. These two additional theorem premises
have not received a primary-source theorem audit in this worker task.
Their source adapters are respectively: regular-holonomic M gives a
perverse F_M[2] on affine A2; algebraic f and the source construction give
algebraic constructibility of F_M.

Artin gives H_c^j(F_M)=0 for j<2. The independently checked Ext duality
gives vanishing for j>4, since negative module Ext is zero. In a
nonfinite case Hom_D(M,R)=0: compose any such map with the surjection
S->M, and use Hom_D(S,R)=0. Therefore H_c^4(F_M)=0. Ordinary F_M is
acyclic, so the stated Euler equality gives chi_c(F_M)=0. Consequently

    dim H_c^2(F_M) = dim H_c^3(F_M) >= 1.

Equivalently dim Ext_D^2(M,R)=dim Ext_D^1(M,R)>=1. This balances a
hypothetical boundary defect; it supplies no compact vanishing producer
and no contradiction. It is conditional evidence until the two extra
theorem premises are independently audited at the desired project level.
