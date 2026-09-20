# V-S11-B0-bezout-replication — adversarial verification of P-S11-B0-bezout

Verifier: adversarial verifier (Opus 5), 20 September 2026. Lens: **replication
and scope**. Repository read-only at HEAD `a86fc93f` (the packet cites
`3c51e09a`; both contain everything quoted below).

**VERDICT: CONFIRMED-WITH-SCOPE.**
Every lemma, theorem, script and number in the packet replicates. The
mathematics is correct. What fails is the packet's **novelty section (§8) and
its three "what is new" claims**: all three are already in the repository, two
of them in files that existed at the exact commit the packet says it read. The
scope repair is a full novelty retraction; no mathematical statement changes.

## 1. First bad step

**§8, third and second bullets (and the task header's "Claimed novelty" items
1-3).** The first false statement in the packet is:

> "I did not find a repository node stating the flatness of `pi` explicitly; if
> there is none, that half-page is the reusable piece."

There is one, and it is a named theorem:

- `docs/proof.md` §4, **Theorem 4**: "A is finite locally free over R, of rank
  mu." Proof: "A normal Noetherian scheme of dimension at most two is
  Cohen-Macaulay (Stacks 033P, Lemma 28.12.7) ... Miracle flatness (Stacks 00R4)
  applies at every q. Hence A is flat over R. Finiteness makes it finite locally
  free, with rank [L:K]=mu."  This is the packet's Theorem 1(i) with a cleaner
  argument (miracle flatness instead of Auslander-Buchsbaum) and Stacks
  citations. `docs/proof.md` §3 also contains the Zariski/ZMT open-immersion
  step the packet imports from the framework.
- `docs/uniform-small-support-monodromy.md`, **Theorem PF (every closed target
  point)**: `#F^(-1)(v)=mu-sum_D m_D r_D(v)-B_v`, proved by "In a finite flat
  degree-mu fiber the sum of all local lengths is mu. Points in the original
  source have length one." That is the packet's Theorem 1 (T1) *at every closed
  point*, with the escape term `E_0(v)` already decomposed into
  `sum_D m_D r_D(v)+B_v`.

Neither file is in `docs/route-ledger.md` or `docs/proof-graph.yaml`, which are
the only two files the packet grepped (§8, keywords `bezout|infinity|
equilibrium|geometric degree`). The packet never grepped `research/` or
`docs/*.md`. This is a search-scope error, not a mathematical one.

Two further novelty claims fail the same way; see §4 below.

## 2. Replication log (all commands run by me, in this scratchpad)

    python3 -c "import sympy; print(sympy.__version__)"   ->  1.14.0

    python3 P-S11-B0-bezout-identities.py > VREP/rerun-identities.out
    python3 P-S11-B0-bezout-infinity.py   > VREP/rerun-infinity.out
    python3 P-S11-B0-bezout-topform.py    > VREP/rerun-topform.out
    diff P-S11-B0-bezout-<name>.out VREP/rerun-<name>.out    (all three)

Result, verbatim from my shell:

    identities exit=0 ; identities IDENTICAL
    infinity   exit=0 ; infinity   IDENTICAL
    topform    exit=0 ; topform    IDENTICAL

I also checked the packet's quoted excerpts line by line against the `.out`
files. They agree, with two cosmetic liberties: the packet prints
`X(P)-rP = -2*(x+y)**3` where the script prints the expanded
`-2*x**3-6*x**2*y-6*x*y**2-2*y**3` (same polynomial), and it says the infinity
output is "115 lines" where the file has 116.

## 3. Independent check by a different method

Script `V-S11-independent.py`, outputs `V-S11-independent.out` (61 lines) and
`V-S11-independent-C.out`. Three genuinely different methods:

**(A) `I_inf` by resultant elimination** instead of the packet's grevlex
Groebner basis plus nilpotent part of the multiplication-by-`z` operator. I
choose a linear change putting `[1:0:0]` on *neither* projective curve (checked
by `Ftop(1,0)!=0`, `Gtop(1,0)!=0`), homogenize, form `R(y,z)=Res_x(F_h,G_h)`,
check `deg R = d_F d_G`, and read `I_inf = ord_z R`. Verbatim results:

    shear M=3, t=(0,0) and (1/2,3): raw 3, I_inf=2 ->1 ; eig 3, I_inf=2 ->1
    auto r,s=2,3, t=(0,0) and (2,-1/3): raw 8, I_inf=7 ->1 ; eig 20, I=19 ->1
    auto resonant (1,2): t=0  eig d_F d_G=2, I_inf=1 ->1 ;
                         t=(2,-1/3) eig 6, I_inf=5 ->1 ; raw 8, I_inf=7 ->1
    F_2 t=(0,0),(0,5): raw 3, I_inf=2 ->1 ;  t=(1,1),(3/7,2): raw 3, I=1 ->2

Every single `I_inf` agrees with the packet's, including the resonant
degree collapse `(d_F,d_G) = (1,2)` at `t=0` versus `(2,3)` at generic `t`,
which the packet flags as its "warning found by the resonant line". I also
checked (T3a) directly: `d_F d_G - ab + I_inf(raw) = I_inf(eig)` MATCHES on
every Keller line and MISMATCHES on three of the four `F_2` lines — exactly the
required positive/negative pattern, since (T3a) is derived from Lemma C and
Lemma C consumes `J = const`.

**(B) `N` = number of DISTINCT points**, not colength: degree of the squarefree
part of the characteristic polynomial of multiplication by a generic linear form
on `C[x,y]/(P-a,Q-b)`, maximized over six forms. `Ndistinct` equals `colength` on
all twelve target points tested, confirming the reducedness the packet asserts
and that its use of `dim_C C[x,y]/(P-a,Q-b)` as `N` is legitimate there.

**(C) Identity (4) by explicit cofactor certificate** under a LEX order, then
verified by plain expansion — instead of the packet's two-way Groebner
membership test. Verbatim (`V-S11-independent-C.out`):

    shear M=2 r,s=2,3   S = x**3/3 - 3*x*y     detHess-5Sxy = 6, cofactors 0, rem 0
    shear M=3 r,s=2,3   S = 3*x**4/4 - 3*x*y   detHess-5Sxy = 6, cofactors 0, rem 0
    shear M=5 r,s=2,3   S = 7*x**6/6 - 3*x*y   detHess-5Sxy = 6, cofactors 0, rem 0
    auto r,s=2,3   cofactors: (4*(x**2+2*x*y**2+y**4-3*y))*P + 0*Q , rem 0
    auto r,s=1,1   cofactors: (4*(x**2+2*x*y**2+y**4-y))*P   + 0*Q , rem 0
    auto r,s=1,2   detHess-3Sxy = 2, cofactors 0, rem 0
    mutation on auto r,s=2,3:  D-5 in (P,Q)? False ; D-6? True ; D-7? False

The `auto r,s=2,3` cofactor is `4(P^2-3y)P = 4P^3-12yP`, which is exactly the
by-hand certificate the packet states in §3.1. Confirmed independently.

**(D) Hand computation, smallest case.** For `P=x, Q=y+x^M`, `r=2,s=3`:
`A = 2x`, `B = 3y+(3-2M)x^M`, so `S_x=-B=(2M-3)x^M-3y`, `S_y=A-5x=-3x`,
`S=((2M-3)/(M+1))x^{M+1}-3xy`. Homogenizing, the only common infinity point of
`F=(2M-3)x^M-3y` and `G=2x` is `[0:1:0]`; in the chart `y=1` the local algebra
is `C[u,z]/(2u,(2M-3)u^M-3z^{M-1}) = C[z]/(z^{M-1})`, so `I_inf = M-1` and
`M*1-(M-1)=1=N`. This matches the packet's §6 hand formula and the scripts.

**Proof audit.** I re-derived Lemma A (`A_x+B_y=(r+s)J`, `X(P)=rPJ`), Lemma B
(`d omega = (A_x+B_y-(r+s))dx^dy`), Lemma C (`det M = rs J`), Lemma D
(`dF·DX + X(dF) = diag(r,s)dF`, `X(f) in (A,B)=(P,Q)` so `X(dF) = 0 mod (P,Q)`,
`DX=[[r+s+S_xy,S_yy],[-S_xx,-S_xy]]`, `det DX = det Hess S-(r+s)S_xy`),
Lemma E (top parts `r c2 kb - s c1... = c1c2(r kb - s ka)h^{ka+kb-1}(h_x,h_y)`,
with `d=deg h=gcd(a,b)` forced by `p^{b/g} = c q^{a/g}`), Theorem 1 (i)-(v),
Theorem 2 (coprimality from `h | J`, transversality from etale) and Theorem 3
(equal ideals give equal local colengths, hence the same reduced `N(t)` points
and the same Bezout deficiency). **No bad step found in sections 2-7.**
One wording slip only: §7(ii) "the two curves meet the line at infinity only at
the zeros of `h`" is true for their *common* infinity points (Euler's relation
`x h_x + y h_y = d h` forces common zeros of `h_x,h_y` into `V(h)`), but each
curve separately also meets `z=0` at the zeros of `h_x` resp. `h_y`.

## 4. Novelty note — all three "new" items are already in the repository

1. **"Lemma A: the eigenpair is not a hypothesis" — NOT NEW.**
   `research/frontier-parallel-20260920/B0/08-canonical-potential-primitive-element.md`,
   lines 10-26: "Let P,Q in B=C[x,y] satisfy J(P,Q)=1 ... Let r,s be positive
   integers, C=r+s, and let the actual polynomial S satisfy dS=rP dQ-sQ dP-C x dy.
   **Existence of S is elementary polynomial exactness**, as in note 07. Set
   X=(rP Q_y-sQ P_y)partial_x-(rP Q_x-sQ P_x)partial_y ... **Then X(P)=rP,
   X(Q)=sQ**." Same field, same potential, same conclusion, for an arbitrary
   Keller pair. Also `B0/15` line 11 ("**For a Keller pair**, `XP=rP`, `XQ=sQ`"),
   `B0/07`, `B0/17`, and `B0/25` §3, which constructs the field from an
   arbitrary recentered pair with no eigenpair hypothesis. The packet's sentence
   "B0/16-B0/21 read as if an eigenpair were a special sector" is true only of
   the *phrasing* of B0/20 and B0/22; the repository's own B0/08 and B0/25 do not
   treat it as a hypothesis.

2. **"Corollary D' deletes a branch of the stated gap" — NOT NEW.**
   `B0/25` §3, equations (7)-(8): "**At every one of these mu actual
   equilibria**, charpoly(DX)=(t-r)(t-s), equivalently
   det Hess(S)-(r+s)S_xy-rs in (S_x,S_y+(r+s)x)." Combined with `B0/20` §1 (2)
   `(A,B)=(P,Q)`, that *is* Corollary D'. Moreover `B0/25` §6 has already
   replaced `B0/22` §4's "force a finite equilibrium violating (4)" by a
   different target ("finite intersection length different from mu"), i.e. the
   branch the packet deletes had already been dropped in the repository at the
   commit the packet cites.

3. **"Theorem 1 with the flatness argument, at EVERY target point" — NOT NEW.**
   `docs/proof.md` Theorem 4 and `docs/uniform-small-support-monodromy.md`
   Theorem PF; see §1 above. Theorem PF is strictly finer than (T1). The only
   residual generality gain is that (T1)'s `E_0(t)` is a raw length sum needing
   no disjointness/bijective-normalization hypothesis, whereas PF's
   decomposition `sum_D m_D r_D(v)+B_v` does. That gain should be stated as
   "(T1) is PF without PF's boundary hypotheses", not as a new theorem.

4. **(T2a)/(T3a) — NOT NEW either.** `B0/25` §6 already carries
   `I_infinity(S)=M_S-mu` (11) and `I_infinity(P,Q)=M_PQ-mu` (12), and already
   observes "Any source-faithful relation between the two infinity intersection
   terms now has a common known finite part mu." (T3a) is (11) minus (12). The
   packet honestly rates (T2a)'s novelty as "most likely negative"; it is
   negative, and against the repository, not only against the literature.

5. **Literature.** Nothing in `docs/literature.md` /
   `docs/literature-statements.yaml` contradicts the packet and nothing was
   consumed from them; the packet's "verify at theorem level" flag on Chau is
   appropriate and I did not clear it.

6. **No refuted or unreviewed claim is consumed as established.** The packet
   re-proves `B0/20`/`B0/22`'s identities itself rather than importing them,
   which is the right call since `B0/22` is marked "AUTHOR-PROOF; fresh Luna
   review required" — a status the packet does not record and should. Its one
   use of the scoped `(E2)` (framework §1: only "if the E_j are disjoint smooth
   affine lines and the h_i have normalization A^1") is stated without those
   hypotheses, but it is **not load-bearing**: `N >= 1` at generic points of
   `S_F` follows from the packet's own two-line unit argument (`T \ F(X)`
   contains no curve, hence is finite).

## 5. Two headline overstatements to fix (body already discloses both)

- Headline 1: "they fail on every non-Keller control" — identity (1) in the form
  `(A,B)=(P,Q)` **holds** for `F_2=(x,xy^2+y)` (packet §3.2 says so).
- Headline 2: "It fails on the non-Keller controls, as it must" — (T3) **passes**
  at `F_2, t=(0,0)` and `(x,y^2), t=(1,4)` (§6.1/§6.2 say so); it fails at 3 of 6
  non-Keller targets. "as it must" is also wrong in direction: (T3) is simply not
  implied without `J=const`, so a pass is not a contradiction.

## 6. Scope repair (exact)

Keep §§1-7 and §§9-11 unchanged. Rewrite §0 items 1-2 with the two corrections
of §5 above. Replace §8 by: "(T1)/(T2a)/(T3a), Lemma A and Corollary D' are
**independent re-derivations, with exact verification, of `docs/proof.md`
Theorem 4, `docs/uniform-small-support-monodromy.md` Theorem PF, `B0/08`,
`B0/20` §1-2 and `B0/25` §3, §6. Nothing in this packet is new mathematics.**"
Restate §9's "first unsupported step" against the **live** gap, `B0/25` §6, not
the superseded `B0/22` §4. With that, the packet is a valuable *verification*
artifact — the first exact machine verification of the B0 identities with
positive, negative and mutation controls, and the first record that the
eigenfield Bezout count is a reparametrization of the raw one — and should be
filed as such.

## 7. Files

- this note; `V-S11-independent.py`, `V-S11-independent.out` (61 lines),
  `V-S11-independent-C.out`; `VREP/rerun-{identities,infinity,topform}.out`.
- Nothing in `/home/ert/proj/jc2` was written, edited or committed.
