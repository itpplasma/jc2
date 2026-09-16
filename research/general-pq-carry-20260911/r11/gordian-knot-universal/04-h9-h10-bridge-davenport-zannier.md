# R11-04: the terminal contact IS the Davenport-Zannier extremal stratum; the H9-H10 bridge; and why angular exclusion is refuted

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.

Inputs: `01`-`03` of this lane; the terminal interface (T) of `03` section 3
(quoted from R10-03/R10-07/R10-08); and, for section 3 only, the statement of
R9-05 note `22` Theorem 1, quoted verbatim and used as a comparison, not as a
premise.

## 1. The contact condition is exactly Mason-Stothers equality

**Theorem 1.1 (Davenport-Zannier characterisation).** Let `1<m<n` be coprime,
`E>=1`, and let `h,k in C[z]` with `deg h=mE`, `deg k=nE`. Put
```
W := n h' k - m h k',   K := mn-m-n,
c_infty := (lead k)^m/(lead h)^n,   C := k^m - c_infty h^n.
```
Assume `h,k` coprime (equivalently `k^m` and `h^n` coprime). Then
```
W in C^*    <=>    deg C = E K+1    <=>    deg C <= E K+1.            (1)
```
Moreover, when these hold, `h`, `k` and `C` are all squarefree, and the triple
`(A,B,C)=(k^m, c_infty h^n, k^m-c_infty h^n)` attains EQUALITY in the
Mason-Stothers (polynomial abc) theorem:
```
max(deg A,deg B,deg C)=mnE = deg rad(ABC)-1 = (nE+mE+(EK+1))-1.       (2)
```

*Proof.* Differentiating `k^m/h^n=c_infty+C/h^n` two ways gives the exact
identity
```
-k^{m-1} W = C' h - n C h'.                                           (3)
```
Indeed `d/dz(k^m h^{-n}) = k^{m-1}h^{-n-1}(m k' h - n k h') = -k^{m-1}W h^{-n-1}`
and `d/dz(C h^{-n}) = (C'h-nCh')h^{-n-1}`.

(=>) Suppose `W in C^*`. Since `h,k` are coprime, so are `k^m` and `h^n`, hence
`C != 0` (else `k^m=c_infty h^n`, contradicting coprimality with `m,n>1`). Let
`d:=deg C`; as `deg k^m=deg(c_infty h^n)=mnE` with equal leading coefficients,
`d<=mnE-1`. The right side of (3) has degree `d+mE-1` with leading coefficient
`(lead C)(lead h)(d-nmE)`, nonzero because `d<mnE` implies `d-nmE != 0`. The
left side has degree `(m-1)nE`. Hence `d+mE-1=(m-1)nE`, i.e.
`d=mnE-nE-mE+1=EK+1`.

(<=) Suppose `deg C<=EK+1`. Then in (3) the right side has degree
`<= EK+1+mE-1=(m-1)nE`, while the left side has degree
`(m-1)nE+deg W`. Hence `deg W<=0`, i.e. `W` is constant. If `W=0` then
`k^m/h^n` is constant, so `C=0` and `deg C` is not `<=EK+1` in the intended
sense; excluding that degenerate case, `W in C^*`, and then the forward
direction upgrades `<=` to `=`.

Squarefreeness of `h,k` is `03` Theorem 3.3.2. Squarefreeness of `C`: by `03`
Theorem 3.3.3 the finite fibre of `phi=k^m/h^n` over `c_infty` consists of
`EK+1` unramified points, i.e. `C` has `EK+1` distinct simple roots, and
`deg C=EK+1`. Then `rad(A)=k` (degree `nE`), `rad(B)=h` (degree `mE`),
`rad(C)=C` (degree `EK+1`), and `A,B,C` are pairwise coprime, so
`deg rad(ABC)=nE+mE+EK+1=mnE+1`, which is (2). QED

**Corollary 1.2.** The terminal positive-contact condition
`D(n h'k-m h k')=-H kappa != 0` of (T) is EXACTLY the statement that the
angular pair `(h,k)` is an extremal (Davenport-Zannier) pair for the polynomial
abc theorem at the parameters `(m,n,E)`. No other interpretation of that
equation is needed; in particular it is not an accidental normalization.

## 2. The H9-H10 bridge

R9-05 note `22` Theorem 1 states, for the H10 equality branch with
`Y(X)=Q(X)^{n/m}`, first nonzero tail index `n+ell`, `1<=ell<=m-1`, and the
principal pair `(f,g)` of degrees `(m,n)`:
```
W(z)=m f g'-n f' g,    deg W = m-ell-1,                               (4)
```
and it records: *"the longest possible gap `ell=m-1` is exactly the
constant-Wronskian Davenport-Zannier case"*, with excess
`deg Delta=K+d+1`, `d=deg W`.

**Theorem 2.1 (bridge).** For `E=1` the H9 terminal contact Wronskian and the
H10 equality-order Wronskian are the SAME polynomial up to sign:
```
n h' k - m h k' = -( m h k' - n h' k ) = -W(z)|_{f=h, g=k}.           (5)
```
Consequently:

1. the H9 terminal positive contact holds **iff** the H10 equality-order source
   degree is `d=deg W=0`, i.e. **iff** the gap is maximal, `ell=m-1`;
2. the H9 terminal angular data is therefore not merely *similar to* but
   *literally equal to* the `d=0` extremal stratum of the H10 near-DZ
   classification;
3. for general `E>=1` the same computation identifies the H9 contact with the
   `E`-fold generalisation `deg h=mE`, `deg k=nE`, `deg W=0`.

*Proof.* Substitute `f=h` (degree `m`), `g=k` (degree `n`) into (4) and compare
with `W` of Theorem 1.1: `m f g'-n f' g = m h k'-n h' k`. Part 1 is then
Theorem 1.1 together with (4): `deg W=0` iff `W` is a nonzero constant iff
`ell=m-1`. QED

This answers the mission's section-6 question in the affirmative but in the
*negative direction*: H9's terminal obstruction and H10's last equality-order
obstruction are the same object, so they cannot be played off against each
other at the angular level. Whatever excludes one excludes the other, and
conversely.

## 3. NEGATIVE RESULT: angular exclusion cannot close H9 or H10

**Theorem 3.1 (refutation of the angular route).** Constant-Wronskian angular
pairs exist. Explicit witnesses, verified exactly:
```
(m,n,E)=(2,3,1): h=z^2+a,                        k=z^3+(3a/2)z,      W=-3a^2
(m,n,E)=(3,5,1): h=z^3+3^(2/3) z+1,
                 k=z^5+(5*3^(2/3)/3)z^3+(5/3)z^2+(5*3^(1/3)/3)z+(10*3^(2/3)/9),
                 W=35*3^(1/3)/3
(m,n,E)=(2,5,1), (3,4,1), (2,7,1), (2,3,2): further witnesses in the checker.
```
Each is coprime, squarefree in both members, has `deg(k^m-c h^n)=EK+1`
squarefree, and realises the Belyi passport of `03` Theorem 3.3.3.

Therefore **no proof of H9 (or of the H10 equality branch) can proceed by
showing that the terminal angular data does not exist.** The `(3,5,1)` witness
also shows why a rational-coefficient search is misleading: its coefficients
generate `Q(3^{1/3})`, so a bounded integer grid finds nothing (this is exactly
what happened in the recorded prediction failure of `03` section 5).

This is consistent with, and independently confirms, R9-05 note `22` section
`144`: *"The constant-source case `d=0` already has nonempty
Davenport-Zannier families for every order."*

**Consequence for the programme.** The exclusion must come from the data BELOW
the angular leading rows: the complete source/descent marks, the inverse
binomial equations, the opposite endpoint, and global polynomial descent. Every
route that consumes only `(h,k)`, the passport, the Wronskian, or the Belyi
combinatorics is now closed by explicit witness.

## 4. Where the two arrows actually live: a place-separation theorem

Keep the notation of `03`. Let `C_p={P=p}` be a generic fibre of `P` (smooth,
since `dP != 0` everywhere by Keller), and let `B_fin(Q)` be its finite-value
ramification budget, so that `Diff(P,Q)=Omega_{N_K/K[Q]}` has
`length = B_fin(Q)` (R10-05 note `14`, quoted).

**Theorem 4.1 (place separation).** Let `E` be a divisor at infinity of the
resolution `Y`.

1. If `E` is dicritical with `D_E>=1` and the leading forms of `P` and `Q`
   along `E` have no common zero (automatic at a terminal contact, by `03`
   Theorem 3.3.1), then every place of `C_p` lying over `E` is a POLE of `Q`.
   Such places contribute to `r_infty`, never to `B_fin(Q)`.
2. If `min(ord_E P, ord_E Q) >= 0`, then `P|_E` and `Q|_E` are rational
   functions on `E` regular at its generic point, and the places of `C_p` over
   `E` are FINITE-VALUE places of `Q`. These are exactly the places that carry
   `Diff(P,Q)`.
3. Consequently
```
   Diff(P,Q)=0
     <=> no divisor at infinity has min(ord_E P, ord_E Q)>=0
     <=> every dicritical at infinity has D_E>=1
     <=> Phi is an isomorphism.                                       (6)
```

*Proof.* 1. `ord_E P=-m D_E<0`, so `P|_E=infinity` at the generic point of `E`;
`C_p` meets `E` only at the finitely many points where the leading coefficient
of `P` along `E` vanishes, and there the leading coefficient of `Q` does not
vanish by hypothesis, so `Q -> infinity`. 2. `P,Q` have no pole along `E`, so
they restrict to rational functions on `E`, and at a general point of
`C_p cap E` both take finite values; the value of `Q` there is finite, and the
ramification index of `Q|_{C_p}` at that place is its contribution to `B_fin`.
3. The first equivalence is 1+2. The second: `min(ord_E P,ord_E Q)>=0` with `E`
dicritical means `D_E<=0`, and `D_E<0` is excluded by `03` Lemma 1.3; a
non-dicritical `E` with both orders `>=0` maps into `C^2` too and is covered by
Corollary 2.2 of `03`. The third is `03` Corollary 2.2. QED

**Reading.** H9's terminal positive contacts (`D_E>=1`) and H10's residual
source (`D_E=0`) sit at DISJOINT places of the boundary. Section 2 shows their
*angular data* is the same extremal DZ object; Theorem 4.1 shows their
*geometric support* is complementary. The single universal criterion that
subsumes both is
```
   for every divisor E at infinity:   min(ord_E P, ord_E Q) < 0.      (7)
```
Neither H9 nor H10 alone is (7); together they are the corner machine's
decomposition of (7).

## 5. The basin theorem

Let `psi_s` denote the local holomorphic flow of `V` and
`sigma_s(p,q)=(e^{ms}p,e^{ns}q)` the target flow; `Phi o psi_s=sigma_s o Phi`.
Keep the normalisation `(0,0) in W` of `01` Lemma 3.2, so `Phi` is a finite
etale covering of degree `mu` over a ball `W_0` around `(0,0)`, and `#Z=mu`.

**Theorem 5.1.** For `zeta in Z` put
```
B_zeta := { xi in C^2 : psi_s(xi) exists for all s<=0 and psi_s(xi)->zeta }.
```
Let `G:=union_zeta B_zeta`. Then:

1. `G = disjoint union of the B_zeta`, each `B_zeta` open, connected,
   backward-flow-invariant, containing `zeta`;
2. `Phi` is INJECTIVE on each `B_zeta`;
3. `C^2 \ G` has Lebesgue measure zero; in fact `Phi(C^2 \ G)` is contained in
   the real-3-dimensional set `Sigma:={sigma_s(w): s>=0, w in S_Phi}`;
4. `G=C^2` iff `mu=1` iff `Phi` is an isomorphism iff the four inverse
   identities hold.

*Proof.* 1. If `psi_s(xi)` exists for all `s<=0` then `Phi(psi_s xi)=sigma_s
Phi(xi) -> (0,0)`, so for `s` small enough `psi_s(xi) in Phi^{-1}(W_0)`, which
is a disjoint union of `mu` sheets each mapped isomorphically onto `W_0`; the
path stays in one sheet, hence converges to that sheet's point of `Z`. This
gives the disjoint decomposition and the limit. Openness and invariance are
standard for a holomorphic flow with an attracting (for `s->-infty`) fixed
point; connectedness because `B_zeta` is the increasing union of the connected
sets `psi_{-s}^{-1}(U_loc) cap B_zeta`.
2. Let `xi_1,xi_2 in B_zeta` with `Phi(xi_1)=Phi(xi_2)`. For `s` small enough
both `psi_s(xi_i)` lie in the sheet of `Phi^{-1}(W_0)` through `zeta`, on which
`Phi` is injective, and `Phi(psi_s xi_1)=sigma_s Phi(xi_1)=sigma_s
Phi(xi_2)=Phi(psi_s xi_2)`; hence `psi_s xi_1=psi_s xi_2` and, `psi_s` being
injective, `xi_1=xi_2`.
3. If `xi notin G`, the backward flow escapes at some finite `s_0<0`: then
`Phi(psi_s xi) -> sigma_{s_0}(Phi xi)` while `psi_s(xi) -> infinity`, so
`sigma_{s_0}(Phi xi) in S_Phi`, i.e. `Phi(xi) in sigma_{-s_0}(S_Phi) subset
Sigma`. `S_Phi` is contained in the union of the images in `C^2` of the finitely
many divisors at infinity under the extended morphism, hence is a finite union
of points and irreducible curves, of real dimension `<=2`; so `Sigma` is a
countable union of images of `(real dim <=2) x [0,infty)`, of real dimension
`<=3`, hence Lebesgue-null in `C^2 = R^4`. `Phi` is a local diffeomorphism, so
`Phi^{-1}(Sigma) supset C^2 \ G` is null.
4. If `G=C^2` then, `C^2` being connected and the `B_zeta` open, disjoint and
nonempty, there is exactly one, so `mu=#Z=1` and `Phi` is injective on `C^2` by
2. Then `mu=1` gives `C(x,y)=C(P,Q)`, so `Phi` is birational and etale, hence an
open immersion onto `C^2 \ F` with `F` Zariski-closed. `F` cannot be a curve
(its equation would be a nonconstant unit on `C^2 \ F cong C^2`), and `F` cannot
be a nonempty finite set (`C^2` minus finitely many points is not affine, while
`C^2` is). So `F=empty` and `Phi` is an isomorphism, which is the four
identities (`02` Theorem 2.2). The converse is immediate: an isomorphism has
`S_Phi=empty`, so nothing escapes. QED

**Remark 5.2.** Theorem 5.1 is a *dynamical* restatement of the target: every
Keller pair has `mu` disjoint domains `B_zeta`, each carrying an injective
branch of `Phi^{-1}`, and JC2 says there is only one and it is everything. It is
exactly as hard as JC2; its value here is that it converts H9/H10's boundary
bookkeeping into a single statement about escape of the Euler flow, and it
explains Theorem 4.1: escape happens only at places with `min(ord_E P,
ord_E Q)>=0`, never at a positive contact (there the flow needs infinite time,
since `ord_E(u)` decays like `e^{-s/D}`).

## First gap

The file proves no H9/H10/JC2 statement. Its first gap for the mission is:
no mechanism yet forces `C^2 \ G` to be empty, equivalently forbids a divisor at
infinity with `min(ord_E P, ord_E Q)>=0`.

## Controls

- `P=x,Q=y`: `mu=1`, `Z={(0,0)}`, `B_zeta=C^2`, `S_Phi=empty`; Theorem 5.1.4 is
  consistent.
- `P=x,Q=y+x^2`: automorphism, same.
- `(2,3,1)` DZ witness with `a=0`: `W=0`, `h,k` not squarefree, `k^m=c h^n`, so
  `C=0` and Theorem 1.1's hypotheses fail exactly where they should.
- Abhyankar `C=x^2y(y+1)^3, D=xy(y+1)`: `J` not a unit; (T) is unavailable; the
  DZ characterisation does not apply and no contradiction is produced.
- R9-02 descended non-Keller control: same.

## Checker

`check_r11_dz_bridge.py`: verifies Theorem 1.1 in both directions on explicit
witnesses and on random coprime pairs (including the exact `(3,5,1)` algebraic
witness), verifies identity (3), verifies the Mason-Stothers equality (2), and
verifies that the degenerate parameter breaks all three conditions
simultaneously.
