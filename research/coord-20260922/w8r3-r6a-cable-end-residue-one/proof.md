# R6(a') SP3 at two-pair cable ends: Theorem R's step 1 has no joint-fibre replacement

- CLAIM: (F) At a two-pair end K=C_(m',a)(T(r,s)), gcd(m',j)=1, f_i equals the orbit length of <rho(h')> on the meridian cycles of M_i. (J) For any actual plane Keller pair with irreducible C, any central element of rho(G) that lies in rho(P_K) is trivial. In particular <rho(h)> ∩ <rho(h')> = 1. (W) These consequences do not force f=1. An exact transitive action of the C_(2,3)(T(2,3)) end group (the C/280 level j=9) has image A_8, trivial centre, rho(h)=id, a non-central rho(h') and f=2, e=3.
- STATUS: F and J AUTHOR-PROOF. W EXACT-COMPUTATION-SCOPED: Python, with a GAP cross-check on a second code path. The replacement asked for, "step 1 with h and h' used jointly forces f=1", is REFUTED at end level. SP3 at cable ends stays OPEN.
- BASE: bb12a918 (main, dirty tree). This task wrote only this directory.
- DEPENDS-ON: Theorem R s.1-2 and its review (IPWS). Lemma A' and the cable-slope identity h_C=ell_1 m_1^(m'a) (w7r3, IPWS). The literal amalgam conventions of nine-sheet-control.md (2.1)-(2.2) (IPWS node). C/31 Euler stratification. C/201-202.
- END-ONLY vs PLANE: F and W are end-only. J uses the plane: surjectivity of the end exterior and the Euler identity (1). Budget (B) is not used anywhere.
- CONTROL all-r (coprime (2,2r-1), f=r): J fails at its line J.3, identity (1), because chi(A^1 x G_m)=0. Its pull-back to the cable end (W.2, the 9 "collapse" actions) has rho(h') central and nontrivial, so J kills it in any plane setting.
- CONTROL C*xC: J.3, since chi(source)=0 and (1) reads 0=0. Here r=1 and f=1, so this control does not discriminate.
- CONTROL C3 (docs/control-normalization.md): J.1 fails. There is no plane-curve end exterior surjecting onto the complement group, and no JSJ amalgam.
- CONTROL Briancon: no mate, so no finite cover and no rho. J.1 does not start.
- CONTROL Henon: mu=1, so Omega is a point, there are no missing primes and F and J are vacuous.
- CONTROL RK (unconventional/ideas.md s.3): the source is not A^2, so J.3's input chi(X)=1 fails.
- CONTROL Danielewski A^2 -> Y_(ell+1): the target is not A^2, so J.1 (Zariski-van Kampen in the target plane) and the end K are not available.
- CONTROL nine-sheet (C_20260922_SI_NINE_SHEET_END_ACTION_CONTROL): rho(h0)=rho(h')=id and f=1, both built in by the choice h=1 (s.3). The end action does not force f=1 there. The witness in W shows that end data allow f=2.
- FIRST GAP: a producer that makes rho(h') commute with rho(G_T), or that rules out W-type actions. Any such producer must use more of the plane than the centre, for example the full complement group of the actual curve (next step, s.5).

## 1. Setting and the lattice of the two fibres

E(K) = E(T(r,s)) ∪_{∂V} CS, where CS=V\N(K) is the cable space, so pi_1 E(K) = G_T *_{Z^2} G_cab. In (ell_0,m_0) on ∂V the
torus fibre is h=ell_0+rs m_0. The cable fibre is h'=m' ell_0+a m_0 with a=m'rs-j (Lemma A', w7r3 s.3). Then
det((1,rs),(m',a)) = a-m'rs = -j, so [Z^2:<h,h'>]=j and h'=h^(m') m_0^(-j).
The frozen nine-sheet end has h=(12,1) and h'=(23,4) in (m_0,ell_0), which gives index 25 = j = 48-23 (receipt).
gcd(m',j)=1 makes h' primitive. Each fibre is central only in its own factor: Z(G_T)=<h> and Z(G_cab)=<h'>.

## 2. Lemma F (end-only): f_i is the <rho(h')>-orbit length on the M_i meridian cycles

K is a regular fibre of CS. So h' is freely homotopic in CS to h_C=ell_1 m_1^(m'a) on ∂N(K) (w7r3 s.3; BB (2.2)). h' is
central in G_cab, so conjugating inside G_cab does not change it, and with base paths chosen in CS we get rho(h')=rho(h_C) exactly.
Theorem R s.2 does not depend on the end type. It uses only that psi_i: M_i^nu=A^1 -> C^nu=A^1 is a polynomial of degree f_i, together with
normality, and it shows that rho(ell_1) permutes the f_i meridian cycles of M_i as one f_i-cycle. rho(m_1) fixes every one of its own cycles,
so rho(h_C) acts on those cycles as an f_i-cycle. Hence f_i=1 iff rho(h') preserves one (equivalently every) M_i meridian cycle. QED.

## 3. Lemma J (plane): central peripheral elements are trivial, for every end type

J.1 Surjectivity. The Zariski-van Kampen proof in the Theorem R review s.1 works for any C. A generic monic projection has
vertical lines L_c (|c| large) outside B_R, and C^2\(B_R ∪ C) retracts onto S^3_R\K. The end type is never used.
So pi_1 E(K) -> G is onto for cable ends as well, and rho(G) = <rho(G_T), rho(G_cab)> is transitive. Step 1 does need this surjectivity:
without it, neither transitivity nor centrality in rho(G) follows.
J.2 Let z be in Z(rho(G)) ∩ rho(P_K). Because z is central, every <z>-orbit has the same length o, so o | mu. Because z is peripheral,
it preserves the retained set R, since the retained/missing split is a local system on ∂N(K). Being central, it therefore preserves every transported set rho(g)R and every
set counted by n_p (the characterization "fixed by H_p and retained on every local branch", Theorem R review s.1(iii)).
J.3 C/31 gives 1 = mu chi(A^2\C) + d chi(C^o) + sum_p n_p for irreducible C of any end type. Every term is divisible by o, so o=1. QED.
Corollary J'. An element of <rho(h)> ∩ <rho(h')> commutes with rho(G_T) and with rho(G_cab), and it is peripheral since h' lies in P_K. So it is 1.
Corollary J''. If [rho(h'),rho(G_T)]=1, then rho(h') is central and peripheral, so rho(h')=id, and by F every f_i=1.

## 4. Where step 1 fails; witness W

The failing line is Theorem R line 47: "The exterior inclusion is onto G. Therefore z=rho(h) is central in rho(G)." At a cable
end the only candidates are h (central in G_T but not peripheral to K) and h' (peripheral but central only in G_cab). Using them jointly
gives exactly J', which is a statement about an intersection and says nothing about rho(h') itself.
W.1 Construction. The pattern T(2,3)=<a,b|aba=bab> acts on 8 points with rho(a)=(0 1 2)(3 4 5), which is the all-r r=2 type. The code
enumerates all b of type 1^2 3^2 and keeps the transitive ones with rho((aba)^2) of type 2^4, which gives 18. Cable side for C_(2,3)(T(2,3)), with section (u,v)=(2,1):
q=aba, t=b, h'=q^2, and outer gluing m_0=(qt)^2 h'^-1, ell_0=(qt)^-3 h'^2. The companion side <X,Y|X^2=Y^3>, m_0=Y^-1 X,
ell_0=X^2 m_0^-6 was searched over all X in S_8 with Y=X m_0^-1.
W.2 Result (receipt.txt). There are 12 glued amalgam actions, all transitive and all with rho(h0)=id. In 10 of them rho(h') is central and
nontrivial, so they are killed by J. The other 2 have image of order 20160 (A_8), trivial centre and a non-central rho(h'). J and J' hold in all 12.
In every case rho(t) has type 1^2 3^2 and <t,ell_1> has orbits {1,5} and {2,8,6,4,7,3}. The missing orbit has e=3 and f=2, and the two
retained sheets form one degree-2 retained component.
W.3 Cross-check. gap_crosscheck.g rebuilds the amalgam as a finitely presented group from the six relators. Its abelianization is [0], as for a knot
group. GroupHomomorphismByImages accepts the witness, which confirms the relations, and GAP independently recomputes order 20160, trivial
centre, transitivity, rho(h') non-central, rho(h0)=() and the (e,f)=(3,2) orbit.
W.4 Scope. W is END-ONLY. It is not shown to factor through pi_1(A^2\C) for any actual curve with this end, it carries no finite
Euler data, and the chirality convention follows nine-sheet (2.1)-(2.2). The mirror end is not separately certified.
So W refutes only the implication "end group + J (all centrality consequences of the plane) => f=1". It does not refute SP3.

## 5. The answer to the checkpoint, and what remains of R6(a')

(1) Replacement for step 1: Lemma J together with Corollaries J' and J''. The plane enters exactly as in Theorem R: C/201-202 for the open
plane interface, and C/31 (1) with chi(A^2)=1. (B) does not enter. The joint lemma does not prove f=1, because of W.
(2) Nine-sheet: rho(h)=rho(h')=id and f=1, but both are inputs of that control (h=1 was chosen), not consequences of the end.
The (4,6)/(4,10) end covers of registry l.169 (SI-bridge-B 02-result s.4) were enumerated with rho(mu) equal to one e-cycle, so
f=1 is built into those covers. Their permutations are not stored on disk (receipt.txt of that packet stores only counts), so they were not recomputed here.
(3) SP3 producer: conditional only. SP3 holds at a two-pair end whenever rho(h') commutes with rho(G_T) (J''). What remains of
R6(a') is an actual-curve input that forces [rho(h'),rho(G_T)]=1 or rules out W-type actions.
Next decisive test: compute pi_1(A^2\C) for the C/280 curve p=t^4+t, q=t^6+(3/2)t^3 (level j=9, the same end as W) by Zariski-van Kampen,
and decide whether either A_8 witness factors through it. If one does, check the Euler/budget data of that cover.
