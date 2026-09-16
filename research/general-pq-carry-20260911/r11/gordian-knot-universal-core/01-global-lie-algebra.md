# Global Keller-frame Lie algebra and terminal key rigidity

2026-09-16. **R11 AUTHOR DERIVATION; independent review pending.**
No H9, H10, or JC2 promotion is claimed. The terminal-key statements below are conditional on the exact R10-07 terminal positive-contact interface, which remains at its recorded evidence status.

Decision: **FOLLOW THROUGH** on Route A, while extracting a Route-B global normal form.

## 1. Global Keller frame

Let

\[
P,Q\in\mathbf C[x,y],\qquad J(P,Q)=\kappa\in\mathbf C^*,
\]

and define

\[
\partial_P=-J(Q,-)/\kappa,
\qquad
\partial_Q=J(P,-)/\kappa.
\]

Explicitly,

\[
\partial_P={Q_y\over\kappa}\partial_x-{Q_x\over\kappa}\partial_y,
\qquad
\partial_Q=-{P_y\over\kappa}\partial_x+{P_x\over\kappa}\partial_y.
\]

Then, by direct substitution,

\[
\partial_P(P)=1,\quad \partial_P(Q)=0,
\qquad
\partial_Q(P)=0,\quad \partial_Q(Q)=1.                 \tag{1}
\]

The Hamiltonian commutator identity gives

\[
[\partial_P,\partial_Q]=0,                               \tag{2}
\]

because the Hamiltonian bracket of `P,Q` is the scalar `kappa`. This does not use a polynomial inverse.

For fixed coprime positive weights `m<n`, define

\[
V=mP\partial_P+nQ\partial_Q.                             \tag{3}
\]

Then

\[
V(P)=mP,\qquad V(Q)=nQ,                                  \tag{4}
\]

and (1)--(2) imply the exact semidirect Lie relations

\[
[V,\partial_P]=-m\partial_P,
\qquad
[V,\partial_Q]=-n\partial_Q.                             \tag{5}
\]

Writing

\[
A={mP Q_x-nQ P_x\over\kappa},
\qquad
B={mP Q_y-nQ P_y\over\kappa},                            \tag{6}
\]

one has

\[
V=B\partial_x-A\partial_y.                               \tag{7}
\]

A direct divergence calculation, or the potential construction below, gives

\[
\operatorname{div}V=B_x-A_y=m+n.                         \tag{8}
\]

Equations (1)--(8) will be replayed by a small exact checker. They are elementary identities but fix all signs needed downstream.

## 2. Terminal key differential system

Assume now the exact R10-07 terminal positive-contact interface. Thus for

\[
c=H/D>0
\]

there is an ORIGINAL source polynomial `K in C[x,y]` with

\[
A=c(y+K),\qquad K\ne0,\qquad \deg_xK\ge1,                \tag{9}
\]

and, in the terminal radial chart, `K` lies strictly below the `y=t^{-H}` row.
Since `V(y)=-A`, (9) is equivalent to the global homological equation

\[
(V+c)y=-cK.                                               \tag{10}
\]

Commuting `partial_P` and `partial_Q` through (10) using (5) gives

\[
(V+c+m)\partial_P y=-c\partial_P K,
\qquad
(V+c+n)\partial_Q y=-c\partial_Q K.                      \tag{11}
\]

Since

\[
\partial_Py=-Q_x/\kappa,
\qquad
\partial_Qy=P_x/\kappa,
\]

we obtain the explicit key differential identities

\[
\boxed{\displaystyle
\partial_P K={1\over c\kappa}(V+c+m)Q_x,}                \tag{12}
\]

\[
\boxed{\displaystyle
\partial_Q K=-{1\over c\kappa}(V+c+n)P_x.}               \tag{13}
\]

Consequently

\[
\boxed{\displaystyle
V(K)={mP\over c\kappa}(V+c+m)Q_x
     -{nQ\over c\kappa}(V+c+n)P_x.}                      \tag{14}
\]

Equation (14) is an exact formula, not a claimed closed eigen-equation for `K`. In particular nothing here asserts that `K` itself is a `V`-eigenpolynomial.

## 3. Polynomial Hamiltonian potential normal form

The global one-form used independently in R9-05 note 19 can be reconstructed directly:

\[
\omega=nQ\,dP-mP\,dQ,
\qquad
d\omega=-(m+n)\kappa\,dx\wedge dy.
\]

Hence

\[
\omega+(m+n)\kappa x\,dy=dS                              \tag{15}
\]

for a polynomial `S`, unique modulo a scalar. Its derivatives are

\[
S_x=nQ P_x-mP Q_x=-\kappa A,                             \tag{16}
\]

\[
S_y=nQ P_y-mP Q_y+(m+n)\kappa x
   =-\kappa B+(m+n)\kappa x.                             \tag{17}
\]

At terminal contact define

\[
\Phi=-S/(\kappa c).
\]

Using (9), (16)--(17) become

\[
\boxed{\Phi_x=y+K,}                                      \tag{18}
\]

\[
\boxed{B=(m+n)x+c\Phi_y.}                                \tag{19}
\]

Therefore the weighted Euler lift has the exact polynomial normal form

\[
\boxed{\displaystyle
V=(m+n)x\partial_x
  +c\bigl(\Phi_y\partial_x-\Phi_x\partial_y\bigr).}      \tag{20}
\]

Thus `V` is a linear `x`-Euler field plus a polynomial Hamiltonian vector field. This is only a normal form; completeness/local finiteness is NOT inferred.

## 4. New leading-x rigidity lemma

Put

\[
d=\deg_xK\ge1,\qquad
K=k_d(y)x^d+\text{lower powers of }x,
\qquad k_d\ne0.                                          \tag{21}
\]

By (18),

\[
\Phi={k_d(y)\over d+1}x^{d+1}+\text{lower powers of }x
      +\text{a polynomial in }y.                         \tag{22}
\]

Let `F` be ANY nonzero polynomial eigenfunction of `V`,

\[
V(F)=\lambda F,
\qquad
F=f_p(y)x^p+\text{lower powers of }x,
\qquad p>0.                                               \tag{23}
\]

The linear Euler part of (20) has `x`-degree at most `p`. Since `d>=1`, the coefficient of `x^{p+d}` in `V(F)` comes only from the Hamiltonian part. Using (22), that coefficient is

\[
c\left({p\over d+1}k_d'f_p-k_df_p'\right).
\]

The right side `lambda F` has no `x^{p+d}` term. Hence

\[
\boxed{\displaystyle
(d+1)k_d f_p'=p k_d' f_p.}                                \tag{24}
\]

This is the first new R11 rigidity statement. It is independent of the formal radial correction and uses only the ORIGINAL polynomial key.

## 5. Apply (24) simultaneously to P and Q

For the prepared H6 source rectangles write

\[
p=\deg_xP=mU,\qquad q=\deg_xQ=nU,                       \tag{25}
\]

and denote the leading-`x` coefficient polynomials by

\[
P=f(y)x^{mU}+\cdots,
\qquad
Q=g(y)x^{nU}+\cdots.                                     \tag{26}
\]

The nonzero top corner gives

\[
\deg f=mV,\qquad \deg g=nV.                              \tag{27}
\]

The coefficient of `x^{(m+n)U-1}` in `J(P,Q)=kappa` must vanish. It is

\[
U\bigl(m f g'-n f'g\bigr),
\]

so

\[
m f g'-n f'g=0.                                         \tag{28}
\]

Because `gcd(m,n)=1`, unique factorization in `C[y]` yields a polynomial `R_x(y)` of degree `V` and nonzero scalars `alpha,beta` such that

\[
\boxed{f=\alpha R_x^m,\qquad g=\beta R_x^n.}             \tag{29}
\]

Applying (24) to `F=P` and using (29) gives

\[
(d+1){R_x'\over R_x}=U{k_d'\over k_d}.                   \tag{30}
\]

The same equation follows from `F=Q`. Therefore

\[
\boxed{\displaystyle
R_x^{d+1}=\gamma k_d^U}                                   \tag{31}
\]

for some `gamma in C^*`.

Let

\[
g_0=\gcd(U,d+1),\qquad
U=g_0u_0,\qquad d+1=g_0e_0,
\qquad \gcd(u_0,e_0)=1.
\]

Valuations at every irreducible factor of (31) give

\[
\operatorname{ord}_aR_x=u_0 r_a,
\qquad
\operatorname{ord}_a k_d=e_0 r_a.                       \tag{32}
\]

Equivalently there is a polynomial `H_x` and nonzero scalars such that

\[
R_x=\alpha_0 H_x^{U/g_0},
\qquad
k_d=\beta_0 H_x^{(d+1)/g_0}.                             \tag{33}
\]

In particular

\[
\boxed{\displaystyle
{U\over g_0}\mid V,\qquad
\deg k_d={(d+1)V\over U}.}                               \tag{34}
\]

These divisibility and multiplicity constraints hold for every terminal key satisfying the stated interface; they are not finite-case extrapolations.

## 6. Combine with strict radial order

Write the terminal radial chart as

\[
X=A_0(t)+z t^{R_t},\qquad Y=t^{-H},                       \tag{35}
\]

with

\[
R_t-H=(m+n)D>0.                                          \tag{36}
\]

R10-07 supplies

\[
\max\deg_t K(X,Y)<-H.                                    \tag{37}
\]

Let

\[
\nu=\operatorname{ord}_{y=0}k_d(y).                     \tag{38}
\]

Because `d=deg_xK`, the coefficient of `z^d` in `K(X,Y)` receives no contribution from lower powers of `x`; it is exactly

\[
k_d(t^{-H})t^{R_t d}.                                    \tag{39}
\]

Its maximal `t` exponent is `R_t d-H nu`. Equation (37) therefore forces

\[
\boxed{\displaystyle
\nu>{R_t d\over H}+1,
\qquad
\nu\ge \left\lfloor {R_t d\over H}\right\rfloor+2.}    \tag{40}
\]

Taking the `y=0` valuation in (31) gives

\[
(d+1)\operatorname{ord}_0R_x=U\nu.                       \tag{41}
\]

Since `ord_0 R_x<=deg R_x=V`, every terminal positive contact must satisfy the strict numerical inequality

\[
\boxed{\displaystyle
{(d+1)V\over U}>{R_t d\over H}+1.}                        \tag{42}
\]

Using (36) and `c=H/D`,

\[
{R_t\over H}=1+{m+n\over c},
\]

so equivalently

\[
\boxed{\displaystyle
(d+1)\left({V\over U}-1\right)
   >{d(m+n)\over c}.}                                    \tag{43}
\]

### Immediate partial exclusion

Because the right side of (43) is positive,

\[
V\le U                                                     \tag{44}
\]

is incompatible with a terminal positive contact satisfying this interface.
This is a genuine all-degree partial H9 exclusion sector, but no assertion is made here that the prepared universal H6 orientation always has `V<=U`.

## 7. What remains before this can close H9

The new identities reduce Route A to a concrete arithmetic/root problem. A universal contradiction would follow from any independently proved H6/H9 bound contradicting (32), (40), or (43), for example:

1. a universal upper bound on `ord_0 R_x` from the strict successor/root data;
2. a primitive-corner condition forcing `U/gcd(U,d+1)` not to divide `V`;
3. a terminal slope inequality giving the reverse of (43);
4. a legal key descent that replaces `(U,V)` by the smaller common factor `H_x` in (33) with a strictly decreasing integer measure.

None of these is inserted without proof. The next task is to compare (32)--(43) against the literal H6 successor/root arithmetic and the independently reviewed radial adapters.

## 8. Frozen checker predictions

Before executing any computation, the exact checker must verify on several independent polynomial Keller automorphisms:

1. (1)--(5), including all commutator signs;
2. (6)--(8);
3. after defining `K=A/c-y` for an arbitrary nonzero scalar `c`, the identities `V(y)=-c(y+K)` and `(V+c)y=-cK`;
4. (12)--(14);
5. the potential identities (18)--(20).

A separate symbolic polynomial fixture will verify the coefficient extraction behind (24), without treating finite samples as proof of the universal identity.

A FAIL means a sign/algebra error in this note and forces correction before consumption. A PASS is only regression evidence for the written derivation.

## 9. Persistence decision

**FOLLOW THROUGH.** The global Lie system and leading-`x` key relation have produced a new finite arithmetic obstruction (31)--(43). Next compare it to exact H6 successor/root constraints and then test whether the common factor `H_x` defines a strictly smaller legal state. In parallel, use the potential `Phi` to ask whether the final H10 moment `I_1` is its terminal residue/trace shadow.
