# R9-03 theorem: boundary sectors terminate in the positive-contact lane

Status: **AUTHOR PROOF on this worker branch**, not promoted to `PROVED HERE`.

This note composes the preceding worker lemmas into one all-normal marked transition theorem. It rederives the required termination rather than promoting the unreviewed R7 all-normal extension. The earlier false finite-support sentence is retracted and repaired in `r9-03-failed-finite-support-and-repair-20260915.md`.

## 1. State and invariant

A positive-defect state consists of the SAME complete marked pair in the reviewed H9 formal Laurent state class, an exposed common vertex

```
(mW,mE), (nW,nE),
E,W>=1,
1<m<n, gcd(m,n)=1,
```

and a nonzero leading source

```
J(F,G)=c(delta)t^p+lower spectral rows,
c(0)!=0, p>=0,
Z=(p+1)E-W>0.                                  (1)
```

Spectral exponents are integral and bounded above; lower spectral degree may be unbounded after exact root recentering. Coefficients are rational/formal functions regular at the selected coefficient root. Every negative Laurent mode is retained.

The state also carries the exact composite pullback to the original H6 chart, every original polynomial-image/rectangle/face mark, the deck action without quotient, and the original U1 opposite-end record `E_-`.

Put

```
L=m+n,
B0=L W-p-1.                                     (2)
```

At the initial H6 spectral vertex the top common-power rows have zero bracket. Every nonzero bracket contribution therefore uses at least one row at spectral exponent at most one below its top; differentiation lowers the total exponent by one. Since the exact source has exponent `p`,

```
p <= LW-2,
B0 >= 1.                                        (3)
```

For the complete boundary process use the lexicographic integer complexity

```
C=(b, E W),
```

where `b=1` only before a nonpositive-defect selected root has been replaced by the positive root of `r9-03-root-defect-switch-20260915.md`, and `b=0` thereafter. The root switch strictly decreases the first entry. Every later nonterminal move strictly decreases `EW`.

## 2. Exact contact slope

For a positive-defect state with `B0>0`, define

```
w_c=(L E-1)/B0.                                  (4)
```

Because `L>=5` and `E>=1`, `w_c>0`. Direct calculation gives

```
W w_c-E = Z/B0 >0.                               (5)
```

For a positive rational slope `w=b/a`, `a,b>0`, put

```
D=bW-aE,
T=(p+1)b-a.
```

Then

```
(LD-T)/a = B0(w-w_c).                           (6)
```

At `w=w_c`, equation (5) gives `D>0`; `r9-03-slope-boundary-gate-20260915.md` then gives `T>0`. Thus `w_c` is an admissible positive source-contact slope. No condition `b>a` is used.

## 3. Local finiteness above w_c

A nonzero lower spectral row `j<W` has coefficient valuation `eta_j>=0` at the selected root. Its candidate tie slope with `(W,E)` is at most

```
(E-eta_j)/(W-j) <= E/(W-j).                     (7)
```

Consequently a row that can tie at a slope at least `w_c>0` must satisfy

```
j >= W-E/w_c.                                   (8)
```

Only finitely many integer spectral indices lie in this bounded interval below `W`. The same estimate applies after multiplication by `m` or `n`. Hence, although exact recenterings can create infinite lower Laurent tails, **only finitely many rows can create a break at or above `w_c`**. A first such break is therefore attained whenever one exists.

At the initial state the common vertex is exposed for all sufficiently large positive slopes: the top spectral row is unique in spectral degree and the chosen root gives its minimum nonzero coefficient order. After a slide the newly selected endpoint is exposed immediately on the other side of the crossed face. After a nonzero-root lift the new top spectral row has coefficient with selected root order `r`, while all lower spectral rows have strictly smaller spectral exponent, so again an exposing interval exists.

## 4. A first event must occur at or above the contact slope

Decrease the slope through the current exposing interval toward `w_c`. Suppose no break occurred at or above `w_c`. At `w_c` the two leading faces would consist only of

```
alpha delta^(mE)t^(mW),
beta  delta^(nE)t^(nW).
```

Their bracket is zero. A bracket monomial formed from two terms of face weights `A1,A2` has weight `A1+A2+a-b`. Every pair involving a term strictly below one of these singleton faces therefore has weight strictly below

```
L D+a-b.
```

At `w_c`, equation (6) says `LD=T=(p+1)b-a`, hence

```
L D+a-b = p b.                                  (9)
```

The source has a nonzero top weight term `c(0)t^p` of weight `pb`; all positive-order terms of `c(delta)` have lower weight. Thus no term could produce the nonzero source weight `pb`, contradiction.

Therefore an attained first event `w_*>=w_c` exists.

### Contact event

If `w_*=w_c`, let `H,K` be the **complete tied faces**. Terms below these faces cannot contribute at weight `pb`. Hence the weight-`pb` component of the full Jacobian identity is exactly

```
J(H,K)=C t^p,   C=c(0)!=0.                     (10)
```

Moreover `D,T>0` and `LD=T`. This is a genuine entered source contact.

### Strict event

If `w_*>w_c`, then

```
Delta=LD-T>0.                                   (11)
```

The complete face bracket lies strictly above the source weight and must vanish:

```
J(H,K)=0.                                       (12)
```

Under the angular parameterization `delta=tau^-a`, `t=tau^b v`, write

```
H=tau^(mD) h_m(v),
K=tau^(nD) k_n(v).
```

Equation (12) gives

```
m h_m k_n' - n h_m' k_n=0,
(k_n^m/h_m^n)'=0.                               (13)
```

Thus `k_n^m=lambda h_m^n`. Unique factorization in `C[v]` and `gcd(m,n)=1` give

```
h_m=lambda_1 q(v)^m,
k_n=lambda_2 q(v)^n.                            (14)
```

The old exposed vertex is an endpoint of the first face, so the corresponding extreme exponent in (14) is divisible by `m` and `n`; the `mu_a` character of the face forces all exponents of `q` into one residue class modulo `a`. Hence

```
q(v)=v^l psi(v^a),
Q=delta^k t^l psi(delta^b t^a),                 (15)
```

where `k=(bl-D)/a` is integral. Extreme terms of `q^m` show `k,l>=0`; since every monomial of the positive-weight face `Q` satisfies `-ak+bl=D>0`, actually `l>=1`. The first event is nontrivial, so `R=deg psi>=1`. Thus

```
H=lambda Q^m,
K=mu Q^n,
W=l+aR,
E=k+bR,
D=bl-ak.                                        (16)
```

This supplies the common-power form used by `r9-03-all-normal-next-choice-20260915.md` without a primitive-effective-root assumption.

## 5. Strict decrease for the lower-vertex successor

If the complete-source next-choice theorem supplies

```
Z0=(p+1)k-l>0,
```

select the lower exposed common vertex `(l,k)`. Since `l>=1`, positivity of `Z0` gives `k>=1`. Since `R>=1`,

```
k<E,
l<W,
k l < E W.                                    (17)
```

The source and coordinates are unchanged.

The new state has `B0_new>0`. Indeed

```
Delta
 = L(bl-ak)-((p+1)b-a)
 = b(Ll-p-1)-a(Lk-1)>0.                        (18)
```

Since `Lk-1>0`, this forces `Ll-p-1>0`. The old crossed edge has strict positive gap in the new state, so the lower endpoint has a nonempty exposing interval on its side.

## 6. Strict decrease for the nonzero-root successor

Otherwise the next-choice theorem supplies a nonzero root `gamma` of

```
h(v)=v^l psi(v^a)
```

of its actual multiplicity `r`, with

```
T r-D>0.                                        (19)
```

Use the exact local pullback

```
delta=tau^(-a),
t=tau^b(gamma+delta_new).                       (20)
```

Its coordinate determinant is a nonzero scalar times `tau^(b-a-1)`. The top source transforms to

```
const * c(tau^-a) tau^(T-1)(gamma+delta_new)^p,
```

so the leading spectral source coefficient has nonzero constant term `const*c(0)*gamma^p`. The new state is

```
(W',E',p')=(D,r,T-1),
Z'=Tr-D>0.                                       (21)
```

Negative Laurent powers give regular rational/formal powers of `(gamma+delta_new)^-1`; they are retained and introduce no coefficient pole because `gamma!=0`.

Every nonzero root multiplicity of `v^l psi(v^a)` is at most `R`, so

```
r<=R<=E/b,
D=bW-aE<bW.
```

Therefore

```
E'W'=rD
 <= (E/b)(bW-aE)
 < EW.                                           (22)
```

The new source-order budget is exactly

```
L W'-p'-1 = L D-T = Delta>0.                   (23)
```

Thus all induction hypotheses are retained.

## 7. Termination

After the one-time `Z<=0` root switch, every noncontact event strictly decreases the positive integer `EW` by (17) or (22). No cycle and no infinite chain are possible. Sections 3--4 supply an attained next event at every nonterminal state despite the retained infinite lower Laurent tails. Therefore after finitely many exact marked transitions the process reaches the contact (10).

A crude bound is fewer than the post-switch value of `EW` strict transitions.

No finite label table, rational Groebner campaign, or discarded Laurent tail is used.

## 8. Equality and exceptional sectors

### Z=0 and Z<0

No equation is divided by `Z`. `r9-03-root-defect-switch-20260915.md` selects a nonzero positive-defect root of the same original top polynomial. No local negative exponent is called a global pole.

### theta=1

Primitivity gives `a=b=1`. Then `D=W-E>0`; positive defect forces `p>=1`, hence `T=p>=1`. All tied terms are kept. Contact is decided by `Delta=0`; otherwise the strict complete-source theorem applies.

### theta<1

`D>0` and `Z>0` force `T>0`, so the same proof applies. No endpoint reversal or reciprocal-slope statement occurs.

### zero rows

A zero coefficient has infinite valuation and contributes no actual face term. It is never divided by or replaced generically. Nonzero lower rows may form an infinite tail, but (8) gives the required local finiteness above the positive contact threshold.

### nonprimitive effective roots

The source equation is written directly for the repeated polynomial `Q`. No `Q=B^g` extraction, cyclic averaging or deck quotient is used. Every repeated root enters with its actual multiplicity `r`, so neither fibre multiplicity nor source character is lost.

## 9. Exact marking and opposite endpoint

At every stage the current complete pair is the exact formal/rational pullback

```
F_current=F_H6 o Phi,
G_current=G_H6 o Phi.                           (24)
```

A slide changes only the selected exposed vertex. A root lift (20) is injective on the rational function field; negative powers are kept as regular local rational/formal coefficients, not truncated. Original polynomial-image, rectangle, face and deck marks are transported by the same `Phi`; no local regularity statement is substituted for polynomial descent.

The source is transformed by the exact coordinate determinant and remains nonzero. The U1 opposite-end record `E_-` stays attached as the transported original equations; it is never reassigned to an auxiliary source solution.

The explicit audit `r9-03-opposite-end-audit-20260915.md` shows that actual inversion `s=t^-1` sends the source exponent to `-p-2` and the old positive face weight to a mixed-sign weight. Thus the proof deliberately does not invoke endpoint reversal.

## 10. Composition with the entered positive-contact lane

The terminal object is exactly a complete marked source contact

```
D>0,
T>0,
LD=T,
J(H,K)=C t^p, C!=0,                             (25)
```

with the exact composite pullback (24), all original marks, all zero and repeated-root strata, the unquotiented deck action and the original endpoint record.

This is the **domain** specified by the parallel branch `worker/r9-02-h9-contact-20260915`, whose current packet `r9/02-h9-contact/packet-001-open-anchor-20260915.md` is itself honestly OPEN. R9-03 therefore claims the required exact composition into the positive-contact lane, not an exclusion that R9-02 has not yet proved.

The boundary sectors themselves are not renamed hypotheses: every `Z<=0`, slope `<=1`, equality, zero-row and nonprimitive boundary state undergoes a finite exact transition into (25).

## 11. Reviewed external input actually used

The only load-bearing source-extraction input is the complete source-face theorem in `r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md`, Theorem 1. The active proof graph registers it in node `direct-h9-source-face-theorem-and-cone-bound` as `PROVED-HERE-scoped-independent-review`, with independent Opus reviews of the source-face existence and its polynomial/radical formulation. Its active boundary explicitly leaves **universal H9 OPEN**; the finite boundary continuation constructed here is therefore new work rather than an imported H9 conclusion.

H6's exact marked Laurent atlas is registered as `direct-h6-marked-laurent-atlas`, and U1's finite marked normal form as `direct-u1-marked-laurent-normal-form`, both scoped independent-review nodes. Their open adapted-collapse claims are not used.

## Persistence decision

**FOLLOW THROUGH to final adversarial audit and delivery.** The false finite-support inference is repaired. Remaining task: recheck the common-power lift, source-order budgets, exact marker preservation and terminal interface against the checker and repository controls, then publish the delivery packet and integration proposal.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
