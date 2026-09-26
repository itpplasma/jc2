# All finite power rows as an injective linear membership problem

26 September 2026. **AUTHOR-LEVEL — genuine uniform narrowing; independent
review required.** Consumer W16_INTEGRALITY; no profile is excluded here.
Frozen base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The second-layer membership question is dominated by the reviewed two-cubic
joint lift and square aligned controls. The reviewed reversed-endpoint identity
also supplies no independent row. The different implication proved here is a
**converse** to finite Wronskian compression, followed by an exact constant-rank
criterion incorporating every membership/power row and the actual endpoint.
It replaces the freely coupled Q/G tails by a unique possible Q for each P.

## 1. Scope and exact equivalence

Keep the unchanged marked source and chart
`I=C[s,t] intersect C[u,c]`, `u=1/s`, `c=s+s^3*t`.
Let `h,k>=2` be coprime, `d>=1`, `p=dh>=3`, `q=dk`,
`L=hk-h-k`, `w=dL+2`, `D=p+q-2=dhk-w`. Fix nonzero
`alpha,beta`, a nonzero polynomial `r(s)` with `deg r<=3d`, and

```
P,Q in I, deg_t P=p, deg_t Q=q,
[t^p]P=A0=alpha*r^h, [t^q]Q=B0=beta*r^k,
lambda=beta^h/alpha^k, W=Q^h-lambda*P^k.
U_P(Q)=h*P*Q_t-k*P_t*Q, K_P(Q)=P_s*Q_t-P_t*Q_s.
```

All source-relevant residual degrees in this capsule have p>=3. No chart
admission or change of source is asserted. Then

```
deg_t W <= w   <=>   deg_t U_P(Q) <= 1.                 (1)
```

In particular (1) includes **all** zero power rows before D and constructs
every remaining G coefficient from the same polynomial W. It is not a jet
condition. Writing `u1=[t]U_P(Q)` and `G0=[t^w]W`,

```
B0^(h-1)*u1 = -D*A0*G0.                               (2)
```

Thus exact degree w is equivalent to `u1!=0` as a polynomial.

Proof: put `A=z^p P(s,1/z)`, `B=z^q Q(s,1/z)`, and
`N=h*A*B_z-k*B*A_z`. Since `hq=kp`,
`U_P(Q)=-t^D*N(s,1/t)`. In `C(s)[[z]]`, A and B are units and

```
(B^h/A^k)'/(B^h/A^k)=N/(A*B),
(B^h/A^k)(0)=lambda.
```

Consequently `ord_z N>=D-1` iff `B^h/A^k-lambda=O(z^D)`:
integration in characteristic zero gives the converse as well as necessity.
This is exactly (1). Comparing the first coefficient gives
`[z^(D-1)]N=D*A0*G0/B0^(h-1)`, proving (2). The argument takes place in
the fraction field only to prove a polynomial identity; it does not invert
or discard any individual s-fibre in the final system.

## 2. All Jacobian rows reduce to two bottom coefficients

On (1), the identity `J(P,W)=h*Q^(h-1)*K_P(Q)` gives

```
deg_t K_P(Q) <= p+w-1-q*(h-1)=1.                        (3)
```

If W or J(P,W) vanishes, domain cancellation gives the same assertion.
For `P=sum a_j t^j`, `Q=sum b_j t^j`, define the actual source endpoint rows

```
C0=a0'*b1-a1*b0',
C1=2*a0'*b2+a1'*b1-a1*b1'-2*a2*b0'.
```

The **entire** constant-Jacobian condition is therefore equivalent to
`C1=0`, `C0=kappa in C*`, once (1) holds. This proves sufficiency; no later
Jacobian row is independently missing. The reversed W endpoint then equals
`h*b0^(h-1)*C0`, including `b0=0`, when it loses information. We impose C0
itself and never cancel b0. All later array J rows follow from the same W.
Without the complete power support (1), two endpoint rows are insufficient.

## 3. Literal membership and an exact full-column-rank theorem

Let `I_N={F in I: deg_t F<=N}`. A basis is indexed by
`0<=j<=N, 0<=ell<=3j`. Write `ell=3a+b`, `0<=b<=2`, and set

```
E_(j,ell)=c^a*s^b*t^(j-a).
```

When a=j, necessarily b=0; otherwise `s^b*t` is one of the generators.
Each basis element has t-leading coefficient `s^ell`. For F in I_N, the
top literal membership row bounds its leading coefficient by degree 3N.
Subtract the corresponding E terms and descend in t-degree. The degree-zero
intersection is C. This proves spanning and independence, using the reviewed
intersection argument without imposing separate, false bounds on bottom rows.
In particular `dim I_N=(N+1)(3N+2)/2`.

For fixed P and fixed B0, form its canonical membership lift
`Qlead=sum_ell [s^ell]B0 * E_(q,ell)`. Every possible Q is exactly

```
Q=Qlead+sum_(j<q,ell<=3j) x_(j,ell)*E_(j,ell),
n=number of x variables=q*(3q-1)/2.                    (4)
```

Thus all literal H rows, including the bottom ones, are imposed identically.
The linear map

```
T_P: I_(q-1) -> C[s,t], F |-> [t-degree >=2] U_P(F)
```

has rank **exactly n at every permitted P**, not merely at generic P.
Indeed if nonzero F has t-degree j<=q-1 and leading coefficient f_j,
the top term of U_P(F) is
`h*(j-q)*A0*f_j*t^(p+j-1)`. Its coefficient is nonzero in C[s], and
`p+j-1>=2`. It cannot disappear under the projection. This proves
injectivity even when r has multiple roots or P is a proper power.

Hence at most one Q with this B0 can pass all power and membership rows for
each fixed P. Its bottom b0,b1,b2 are determined by the same global solve;
they are not independent endpoint parameters. A p=2 counterexample is
`U_(t^2)(1)=-k*2t`, so p>=3 is essential and is explicitly retained.

## 4. Exact rank criterion, strictness and specialization

For any fixed nonzero polynomial S from a survivor profile, allow its scalar
G0 coefficient to vary: `G0=gamma*r^L*S`. Introduce scalars tau,kappa.
Substitute (4) into this **affine linear** system in `v=(x,tau,kappa)`:

```
[t-degree >=2] U_P(Q)=0,
[t]U_P(Q)-tau*S=0,
C1=0,
C0-kappa=0.                                          (5)
```

All displayed equations are polynomial identities in s; expand every
coefficient. Equation (2) gives
`gamma=-beta^(h-1)*tau/(D*alpha)`. Thus with `tau*kappa!=0`, (5) is
necessary and sufficient for a full strict R/J/H array with this leading
profile and nonzero Jacobian. Fixed gamma or prescribed Q coefficients can
be appended as exact linear rows for this fixed P.

Write (5) as `M(P)v=b(P)`, with `m=n+2` columns. Its rank is **m on every
allowed parameter specialization**: its homogeneous high-U rows first force
x=0; the S row then forces tau=0; the C0 row forces kappa=0. Neither a
root of A0 in s, a vanishing b0, a repeated r-root, nor a proper-power P
causes a rank drop. A0 or S becoming the zero polynomial exits the stated
scope; these boundary strata must not be confused with their having roots.

For each m-row minor Delta of M, on the patch Delta!=0 use Cramer's rule.
Let N_tau,N_kappa be the corresponding numerator determinants. Exact
parameter feasibility is the union, over **all** such patches, of

```
all (m+1)-minors of [M|b] vanish,
Delta*N_tau*N_kappa*Hprofile != 0.                    (6)
```

Here Hprofile is precisely the product of the nonzero scalar/profile
conditions already assumed, including distinct-root differences when that
profile requires them. No generic pivot excludes its zero locus: another
patch covers it because rank M=m. All matrices have finite size by the basis
theorem; the source coefficient of t^j has degree at most N+2j for F in I_N.
Indeed a t^j term in E_(i,ell) has s-exponent ell+2j-2i<=i+2j.
Thus coefficient expansion uses a proved bound, not a guessed truncation.

For ideal calculations retain the open condition in (6). Equivalently adjoin
`e*Delta*N_tau*N_kappa*Hprofile-1=0`, or use saturation followed by that
open restriction. Saturation alone describes a closure and must not be
reported as the exact set at excluded specializations. Root-polynomial
factors in s are not saturated away. This retains all exceptional parameter
strata and both actual endpoint possibilities.

## 5. Evidence, remaining gap and transfer

`verify.py` is a bounded exact oracle (SymPy over Q; completed in under two
seconds). Its controls are independent direct polynomial expansions and
literal chart substitution:

- For `X=s^3*t^2`, `P=X^2+theta`, `Q=X^3+(3/2)*theta*X`, theta=0,1,2,
  it checks full power/membership identities and rank 51 for T_P. It obtains
  `W=-(3/4)*theta^2*X^2-theta^3`, `U=6*theta^2*s^3*t`, and J=0.
  These controls fail kappa!=0; theta=0 also fails strictness, despite having
  the same matrix rank. The d=2 controls have no residual source consumer.
- All 70 basis elements of I_6 pass the literal chart substitution.
- Mutating that Q to Q+1 preserves membership and J but fails both the full
  power-support and high-U tests.
- `P=t^4+s`, `Q=t^6+(3/2)*s*t^2` (outside I) has exact power support but
  J=3st: its bottom constant row passes while C1 detects failure.
- `P=t^4`, `Q=s*t^6` belong to I and have U=0 but J=-4t^9. They violate
  the constant leading-ratio hypothesis; this deliberately mutated control
  shows why that hypothesis cannot be dropped from (1)--(3).
- The p=2 rank failure is checked explicitly. No finite check proves the
  all-degree assertions; Sections 1--4 give their proofs.

**First gap:** no proof that every permitted P in a surviving profile fails
(6), and no permitted P passing (6) with tau*kappa!=0. In particular, full
column rank says uniqueness, not nonexistence. There is no new universal
vanishing of kappa, no full nonzero-J pair, and no W16/JC2 promotion.

**Surviving conditional suffix:** every previously valid same-array R/J/H
consequence remains valid. A solution of (5) on its stated open set
reconstructs the entire original finite system, including G, all membership
rows, and both endpoint identities. The reviewed J2 primitive and root-order
tests remain necessary consequences and useful prescreens; they are not
discarded or treated as sufficient.

**Strongest next discriminator:** on a fixed residual leading profile, write P
in the finite membership basis with its exact A0 and already necessary A1
constraints. Test the augmented compatibility minors in (6), with the stated
nonzero conditions, or prove an identity forcing their unique kappa numerator
to vanish. A rank check of M itself cannot do this: its rank is already
proved constant. A single generic pivot computation cannot exclude the
other patches.

**Why the next action changes:** no further independent G-tail/J-tail solver
is needed after complete power support. Use the linear all-support Q solve
and the two actual source endpoint rows, then attack compatibility as P varies.
This crosses the two-cubic, square-resonant, [3,1], and other selected q=1
delta-one profiles without transporting root-specific exclusions. It does
not apply unchanged to q_chart>1 or assert chart entrance.

Reviewed dependencies and controls are frozen by exact path/hash in
`freeze.json`: the strict full system; the reviewed [3,1] Wronskian
compression (necessity only); the intersection construction; the endpoint
dependency; and the newest two-cubic/square continuations. The new converse,
rank theorem and exact feasibility criterion remain AUTHOR-LEVEL.
