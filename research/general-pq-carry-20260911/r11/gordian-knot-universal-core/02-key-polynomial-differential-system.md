# Terminal key arithmetic from the H6 strict successor

2026-09-16. **R11 AUTHOR DERIVATION; independent review pending.**
This note consumes the exact H6 normalized source-rectangle hypotheses and the terminal-key identities derived in R11 note 01. It gives new necessary conditions for a terminal positive contact; it does not yet exclude every H9 stratum.

Decision: **FOLLOW THROUGH**.

## 1. Frozen H6 notation

Use the normalized H6 source representative

\[
T=(U,V),\qquad 0<U<V,
\qquad d_T=\gcd(U,V)>2,
\]

\[
\alpha=U/d_T,\qquad \beta=V/d_T,
\qquad \gcd(\alpha,\beta)=1,
\]

and coprime target weights `1<m<n`. Thus

\[
\operatorname{top}(P)=x^{mU}y^{mV},
\qquad
\operatorname{top}(Q)=x^{nU}y^{nV},
\]

up to the normalized nonzero scalars, and the support rectangles are
`[0,mU]x[0,mV]` and `[0,nU]x[0,nV]`.

The audited H6 strict successor gives for every support monomial `(i,j)` of `P`

\[
j-i\le m(V-U),                                           \tag{1}
\]

with equality only at `(mU,mV)`, and analogously

\[
j-i\le n(V-U)                                           \tag{2}
\]

with equality only at `(nU,nV)` for `Q`.

At a terminal positive contact let the original polynomial key be

\[
K=k_d(y)x^d+\cdots,\qquad d=\deg_xK\ge1.                 \tag{3}
\]

R11 note 01 proved

\[
R_x^{d+1}=\gamma k_d^U,                                  \tag{4}
\]

where `R_x` is the common primitive highest-`x` coefficient factor,

\[
[x^{mU}]P=aR_x^m,\qquad [x^{nU}]Q=bR_x^n,
\qquad \deg R_x=V.                                       \tag{5}
\]

## 2. First universal arithmetic consequence: alpha divides d+1

Put

\[
g_0=\gcd(U,d+1).
\]

R11 note 01 already gives

\[
{U\over g_0}\mid V.                                     \tag{6}
\]

But `U/g_0` divides `U` as well, hence it divides `gcd(U,V)=d_T`. Therefore

\[
{U\over g_0}\mid d_T.
\]

Writing `U=alpha*d_T`, this is equivalent to

\[
\alpha\mid g_0.
\]

Since `g_0|d+1`, every terminal positive contact must satisfy

\[
\boxed{\alpha\mid d+1.}                                 \tag{7}
\]

Thus there is an integer `ell>=1` with

\[
\boxed{d=\alpha\ell-1.}                                 \tag{8}
\]

This conclusion is universal at the stated H6+terminal-key interface. It is not a finite-case observation.

## 3. The pure-right-edge sector

The independently audited horizontal-corner theorem states at exactly the present normalized source hypotheses:

\[
\alpha>1\quad\hbox{or}\quad g_{\rm active}>1
\]

implies

\[
[x^{mU}]P=y^{mV},\qquad [x^{nU}]Q=y^{nV}                 \tag{9}
\]

up to the already normalized scalar convention. Hence in this sector we may take

\[
R_x=y^V                                                   \tag{10}
\]

up to a nonzero scalar.

Substituting (8) and (10) into (4), and using unique factorization, gives the exact top-key coefficient

\[
\boxed{k_d(y)=\eta y^{\beta\ell},\qquad \eta\in\mathbf C^*.} \tag{11}
\]

Indeed

\[
\deg k_d={(d+1)V\over U}
       ={\alpha\ell\,\beta d_T\over \alpha d_T}
       =\beta\ell.                                       \tag{12}
\]

Thus the terminal key has a completely rigid highest-`x` coefficient on every `alpha>1` or active-gcd `>1` source stratum.

The only H6 source-edge sector not covered by (11) is the explicitly retained exceptional sector

\[
\alpha=1,\qquad g_{\rm active}=1,                        \tag{13}
\]

for which the horizontal theorem deliberately does not force the highest-`x` coefficient to be a pure power.

## 4. Strict-successor support bound for the whole key

Define defects for source monomials by

\[
\delta_P=m(V-U)-(j_1-i_1)\ge0,
\qquad
\delta_Q=n(V-U)-(j_2-i_2)\ge0.                           \tag{14}
\]

They are integers. Equality `delta_P=0` occurs only at the top monomial of `P`; equality `delta_Q=0` only at the top monomial of `Q`.

A product contribution to either `P Q_x` or `Q P_x` has exponent `(i,j)=(i_1+i_2-1,j_1+j_2)` and therefore

\[
j-i=(m+n)(V-U)+1-(\delta_P+\delta_Q).                   \tag{15}
\]

The unique `delta_P=delta_Q=0` top-top contribution cancels identically in

\[
mP Q_x-nQ P_x,                                          \tag{16}
\]

because its coefficient is `mnU-mnU=0`. Every remaining contribution has `delta_P+delta_Q>=1`. Hence the exact polynomial

\[
A={mP Q_x-nQ P_x\over\kappa}
\]

satisfies

\[
\boxed{j-i\le(m+n)(V-U)\quad\hbox{for every monomial of }A.} \tag{17}
\]

Since the terminal key is `K=A/c-y` and `(m+n)(V-U)>=1`, the same bound holds for every monomial of `K`:

\[
\boxed{j-i\le(m+n)(V-U)\quad\hbox{on }\operatorname{supp}K.} \tag{18}
\]

Applying (18) to the top-`x` coefficient and using (12) yields

\[
{(d+1)V\over U}-d\le(m+n)(V-U),                          \tag{19}
\]

or equivalently

\[
\boxed{d(V-U)+V\le(m+n)U(V-U).}                         \tag{20}
\]

This is a finite upper bound on the possible `x` degree of any terminal key for fixed H6 source data.

## 5. Combine strict successor with the terminal radial order

In the terminal radial chart

\[
X=A_0(t)+z t^{R_t},\qquad Y=t^{-H},
\qquad R_t-H=(m+n)D,
\]

R10-07 gives

\[
\max\deg_t K(X,Y)<-H.                                    \tag{21}
\]

R11 note 01 extracted from the `z^d` coefficient

\[
\nu:=\operatorname{ord}_{y=0}k_d
   >{R_t d\over H}+1.                                    \tag{22}
\]

In the pure-right-edge sector (11), `nu=beta*ell`, so with `d=alpha*ell-1`,

\[
\boxed{\beta\ell>{R_t\over H}(\alpha\ell-1)+1.}         \tag{23}
\]

Equivalently, since `R_t/H=1+(m+n)/c` with `c=H/D`,

\[
\boxed{c\ell(\beta-\alpha)>(\alpha\ell-1)(m+n).}        \tag{24}
\]

The support bound (19) becomes

\[
\boxed{\ell(\beta-\alpha)+\alpha
       \le (m+n)\alpha d_T(\beta-\alpha).}               \tag{25}
\]

Equations (7), (11), (23), and (25) are simultaneous exact necessary conditions on every terminal positive contact in the pure-right-edge sector.

## 6. Why this is not yet H9 closure

Neither H6 nor the reviewed radial-routing theorem presently supplies an audited universal inequality on the terminal ratio `c=H/D` that contradicts (24) for every `ell`. Therefore it would be invalid to turn (23) into a universal exclusion by a guessed slope bound.

Likewise, (11) alone does not prove that `K` defines a legal smaller H9 state: the lower `x` coefficients still carry the full source-incidence and descent information, and no legal state map has yet been constructed.

The exact remaining Route-A targets are now:

1. extract a terminal bound on `c` from the radial contact/root equations and test it against (24);
2. use the pure top coefficient (11) plus the lower-key differential system to prove a strict state descent;
3. handle the exceptional `alpha=1, g_active=1` sector separately rather than silently importing (11).

## 7. Current decision

**FOLLOW THROUGH.** The key-polynomial route has produced a universal divisibility theorem and a rigid pure-right-edge normal form, but not yet terminal exclusion. In parallel the R11 Euler-potential residue identity is being tested against the final H10 `I_1` source equation; if that pairing fails to force `K=0`, the route will pivot to the stable-lattice/different construction rather than claim closure.
