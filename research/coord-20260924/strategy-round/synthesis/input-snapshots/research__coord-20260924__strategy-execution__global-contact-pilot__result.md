# Global marked-contact pilot: R4 anchor and S12 admission

**Mode / result:** DISCOVER; outcome (b). The ruled-surface intersection
identity and the normalized three-branch contact inequality are valid under
explicit birationality and completeness hypotheses. The reviewed R4
four-double exclusion is an actual-source instance. S12's rational fork
does not yet supply the required joint marked model; its elliptic fork cannot
admit one.

## Conditional intersection lemma

Let `T=P1_u x P1_t`, and let `H_i,H_j` be distinct irreducible curves whose
normalizations are parametrized birationally by

    z |-> (U_i(z),h_i(z)),    z |-> (U_j(z),h_j(z)),

where `U_i,U_j` are polynomials of degrees `r_i,r_j>0` and `h_i,h_j` are
rational maps of degrees `d_i,d_j`. Let `F_u,F_t` be fibres of the two
projections. Then

    H_i . F_u = r_i,   H_i . F_t = d_i,
    H_i . H_j = r_i d_j + r_j d_i,

since `F_u^2=F_t^2=0`, `F_u.F_t=1`, and `[H_i]=d_i[F_u]+r_i[F_t]`.

Blow up every common point over finite `u`, including all infinitely-near
centres, and let `m_{i,p}` be the strict-transform multiplicity at centre
`p`. In the total-transform exceptional basis,

    [H_i^str] = pi^*[H_i] - sum_p m_{i,p}[E_p].

Thus

    H_i^str . H_j^str
       = r_i d_j + r_j d_i - sum_p m_{i,p} m_{j,p}.

If the strict transforms have no remaining intersection over finite `u`,
the left side is exactly the sum of their local intersection numbers over
`u=infinity`, denoted `I_infinity_ij`, giving the proposed formula. Equivalently,
Noether's blow-up formula says the complete finite intersection sum is
`sum_p m_{i,p}m_{j,p}`. A finite common point or infinitely-near contact left
out of the centres contributes a positive residual term and invalidates that
identification. The curves must be distinct and the normalizations birational
onto their images; if a parametrization has generic degree `k_i>1`, its image
projection degrees are `r_i/k_i,d_i/k_i`, not `r_i,d_i`.

## Local contacts and the three-branch inequality

At a common point over `u=infinity`, set `x=1/u` and take a local transverse
coordinate `y` at the common `t`-value (`y=t-t_0`, or `y=1/t` at `t=infinity`).
Write `e_i=I_q(H_i,{x=0})` and `e_j=I_q(H_j,{x=0})` for the local boundary
ramification indices; these need not equal the global projection degrees if
the curves have multiple points over infinity. Suppose the two branches have
primitive parameters

    x=s^(e_i), y=a_i s^(delta_i)+higher terms;
    x=q^(e_j), y=a_j q^(delta_j)+higher terms,

with nonzero leading coefficients. Their slopes relative to the boundary
`x=0` are `delta_i/e_i` and `delta_j/e_j`. If these slopes differ, every
Puiseux-root difference has the smaller of the two orders, with no leading
cancellation. Evaluating the Weierstrass equation of one branch on the other
therefore gives

    I_q(H_i,H_j) = min(e_i delta_j, e_j delta_i),
    I_q(H_i,H_j)/(e_i e_j) = min(delta_i/e_i, delta_j/e_j).

When each curve has exactly one point over infinity, `e_i=r_i` and
`e_j=r_j`. Thus for `r_i=r_j=4` and unequal `delta_i,delta_j`, this is
`4 min(delta_i,delta_j)`, the exact local formula used in the R4 four-double
proof. Equal slopes can cancel at leading order; only a lower bound follows
without coefficient data.

For three distinct local branches `C_i,C_j,C_k`, use the **same** smooth
reference branch `ell` and define

    c_ij = I(C_i,C_j)/(I(C_i,ell) I(C_j,ell)).

Then `c_ij >= min(c_ik,c_jk)`. For a valuation proof, choose coordinates
`ell={x=0}` and write each branch as a Weierstrass polynomial in `y`, of
degree `n_i=I(C_i,ell)`. After a common ramified substitution `x=alpha(s)`,
factor them into root series `a_a(s), b_b(s), c_c(s)`. The valuation
`ord_s(a-b)` is ultrametric. Its finite-list consequence says that, for two
root lists `(a_a),(b_b)` and one root `c_c`, either some `b_b` satisfies
`ord(a_a-c_c) <= ord(a_a-b_b)` for every `a_a`, or some `a_a` satisfies
`ord(b_b-c_c) <= ord(a_a-b_b)` for every `b_b`; otherwise alternating the
strict reverse inequalities choose `p(j)` with
`ord(a_{p(j)}-c_c)>ord(a_{p(j)}-b_j)` for each `j`, and `s(i)` with
`ord(b_{s(i)}-c_c)>ord(a_i-b_{s(i)})` for each `i`. Choose `j0` maximizing
`ord(a_{p(j)}-b_j)`, then the ultrametric gives
`ord(a_{p(j0)}-b_{j0}) < ord(a_{p(j0)}-c_c) =
ord(a_{p(j0)}-b_{s(p(j0))}) < ord(b_{s(p(j0))}-c_c) =
ord(a_{p(s(p(j0)))}-b_{s(p(j0))})`, a larger selected pair. Also,
normalization gives
`ord_s f(alpha(s),gamma_c(s)) = I(C_i,C_k) ord_s(alpha)/n_k`, and the
corresponding formula for `beta_b` uses `I(C_i,C_j)/n_j`. Summing in the
first case therefore gives
`I(C_i,C_k)/n_k <= I(C_i,C_j)/n_j`; summing in the second gives
`I(C_j,C_k)/n_k <= I(C_i,C_j)/n_i`. Dividing by the remaining denominator
proves the inequality. This is a direct valuation reconstruction of the
logarithmic-distance definition and theorem in [García Barroso–Płoski,
Theorem 2.2, pp. 9–11](https://arxiv.org/pdf/1208.0913v1). The denominator is
intersection with the chosen `ell`; replace it by branch multiplicity only
when `ell` is transverse to that branch. In the ruled application,
`ell={u=infinity}` and `I(H_i,ell)=r_i` when there is one branch over infinity.

In particular, if `H_i,H_j` and a labelled section `P_k` all meet at the
same point of `u=infinity`, then

    I_infinity(H_i,H_j) >= min(r_j I_infinity(H_i,P_k),
                               r_i I_infinity(H_j,P_k)).

This is a compatibility lower bound. It does not replace leading-coefficient
computations in the equal-slope case.

## R4 positive anchor

The exact R4 carrier is one original `(u,v)` Keller source with the same mate
and full normalizer `Z`; its two actual missing primes are disjoint:
`u|E=w^4, v|E=w^6` and `u|E'=U(z), deg U=4`. In the four-double passport the
reviewed three-mark stabilization contracts four distinct actual terminal
curves to `T=A1_u x P1_t`. The generic-fibre isomorphism preserves both
degree-four residue fields, so their image curves `H,H'` are birationally
parametrized; their projection degrees are `(deg_u,deg_t)=(4,d)` and `(4,e)`
(equation bidegrees `(d,4)` and `(e,4)`). Every finite
intersection comes from one of the four recorded centres; at a centre with
`E.C=k`, `E'.C=n`, its image intersection is exactly `kn`. Each prime has
one point over `u=infinity`, and the proof tracks their complete local orders
and leading coefficients. Hence

    I_infinity(H,H') = 4(d+e) - sum_centres k n.

The R4 proof uses the exact local slope formula where orders differ and
explicit leading-coefficient equations where they agree; the global ledger
then rejects the remaining four-double scalar rows. This is a genuine
instance of the two-curve marked-contact mechanism, not a consequence of
target-branch maps alone. It does not by itself prove the other passports;
the separate fresh composition review checks all six on the same source,
labels, mate, and normalizer.

## S12 transfer test

S12 retains the same actual support `D union D'` and primes `E(3,2),E'(2,1)`,
but `deg(u|E)=4` and `deg(u|E')=5`. Its reviewed source fork is `(g,k)=(0,4)`
or `(1,2)`. On the rational branch it constructs a four-marked conic model,
five actual nodes, and a cross-ratio `lambda(u)` that is constant or has
degree at most two. This gives a rational generic fibre and so permits a
generic `t` in the function field; it does **not** exhibit a global
source-admissible birational model with the contact data needed above. The
packet explicitly stops before a birational three-mark product retaining all
four marks. On the elliptic branch the generic fibre has genus one, so no
birational ruled model over `u` can exist.

The missing rational-branch adapter must supply one common `t` with
`C(Z)=C(u,t)` and a birational surface map over `u` to a ruled model, then
resolve and list every finite and infinitely-near centre. It must show that
the maps from **both actual** `E,E'` to their image curves are birational
(equivalently `C(E)=C(U_E,h_E)` and `C(E')=C(U_E',h_E')`), preserve all four
polar labels and every infinity point, and account for every finite contact
of the strict transforms. It must also give the contact orders of those
same marked sections at infinity. A rational P1-valued map without field
generation, or separate finite maps of the two target branches, proves none
of these joint facts. Until this adapter is built, S12 supplies no values
for the complete `m_{i,p}` ledger and no source-admissible joint-contact
contradiction. Its elliptic fork is outside the lemma's carrier.

## Frozen sources, first gap, and scope

- Current checkout at intake: `de4c2a107186eeec260021c83740fa3a409a2290`.
- R4 anchor: `research/coord-20260924/r4-four-double/proof.md` SHA-256
  `f7dfd1d27ad46f647dba1606209863a847383023574e98dc9f5339b264277692`;
  review SHA-256 `c9f972decab3b76e16f00eb53a86849a47fa8ed72cc05ba0b4db7c8f61ad6c7b`;
  frozen base `c06ec320ddceb6a1fda3d56d0889cf1467cd7fab`, patch digest
  `e302a6b05e75133dec68a3879ff59c52223949bd5a5249282e83058294af405c`.
  Its 25 proof/dependency hashes pass. The exact six-passport composition
  review is `r4-carrier-closure/review-luna-low.md` (SHA-256
  `cf1a84886486b7535c78f19a60a6ef8c27050c98ecab407b3bd92e261d583972`);
  all ten proof/review hashes it lists pass.
- S12: `research/coord-20260924/r4-r5-coverage/proof.md` SHA-256
  `d7e14fd700f3387cf66d9796106a050fecde51fa06594f78e0b1c062d33a698f`;
  review SHA-256 `35aefc72084b94dfa827e06d5e22fc6b029595fc2744f65764c589d5ac406d51`;
  dependency map SHA-256
  `0c0af46bcac96608865c6d105512f4fc976a09a35228c89c4aad202fc6b3d28f`.
  Frozen base `22ab5f66124dcb48d133a94acf256a33e9284522`, patch digest
  `b91e398f23abc011000d531303990a4d3074acd28a7af3f2516765cdec25fbe6`;
  all 23 file/dependency hashes and the reconstructed patch digest pass.
- Source contract: `docs/agent/mathematical-contract.md`, §Source or carrier
  transfer. The S12 review is `INDEPENDENT-PASS-WITH-SCOPE`; it imports only
  the listed unchanged actual-source dependencies and explicitly claims no
  r=5 exclusion or realization.

**First gap:** construct the single source-derived birational ruled model
and its complete labelled contact/infinity adapter on S12's rational fork.

**Non-claims:** no S12 source realization or contradiction; no application
to its elliptic fork; no formula from nonbirational branch maps; no new R4
passport exclusion; no JC2 conclusion.

**Next action:** on the rational `(g,k)=(0,4)` fork, construct the common
function-field generator and resolve its map while tracking both actual
primes, all four marks, and every finite/infinite contact. Stop if the first
generic map has degree greater than one on the source or either prime.
