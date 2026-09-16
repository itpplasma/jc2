# R15 chat-only recovery

Date: 2026-09-16. Status: provenance recovery only. These notes preserve substantive results reported in R15 chats that could not publish their local commits at the time. They are not promoted by being copied to `main`; AUTHOR-PROOF / NEGATIVE-CONTROL / CONDITIONAL scope remains exactly as reported.

## P1 unpushed local packet

The P1 chat reported four local commits that could not reach GitHub because shell Git could not resolve GitHub and connector writes were unavailable at that moment:

- `691a1b4`
- `5db7d6e`
- `10ff1c5`
- `5113daa`

These commits are not remote Git objects, so this file records their mathematical content rather than inventing hashes or parentage.

### Restricted source-module theorem / non-finite-generation control

For `R=C[x,y]`,

    P=x f(x^a y),
    D=J(P,-),
    M=R/D(R),

the chat reported the decomposition

    M ~= C[P]^d + (C[P,P^-1]/C[P])^d

(at the exact restricted family/scope used in that packet). It also reported

    D H(x^a y)=P^a,
    P^a[1]=0,
    P^r[1]!=0 for r<a.

The nonvanishing was reduced to the polynomial ODE

    f v' + (a-r) f' v = f^r,

with the terminal case

    f u' + a f' u = 1,

which has no polynomial solution at the stated scope. The intended use was a negative control against automatic finite generation/coherence, not an unrestricted JC2 proof.

### Explicit same-target-value puncture selectors

For

    a=2,
    f=(t+1)(t+2)(t+3),
    H=(t+1)^2(t+3)^2/4,

the chat reported

    e1=(t+1)^2(t+4)/4,
    e2=1-e1,
    Gi=4 x^2 e_i(x^2 y) (x^2 y+2)^2.

On the generic fibre, `Gi=e_i/q`, and the two selectors have separate principal parts

    R(G1)=(q^-1,0),
    R(G2)=(0,q^-1),

with residues `(2,0)` and `(0,2)`. Thus distinct punctures over the same target value can be selected individually; an aggregate trace is not a substitute.

Higher selected integral-character terms were reported as

    G_{i,n}=(-1)^(n-1) D^(n-1) Gi/(n-1)!,  n>=1.

Fractional-character terms created by ramified differentiation were retained rather than discarded.

For the local coefficient functionals the reported recurrence was

    ell_{v,1}(delta H)=0,
    ell_{v,n}(delta H)=-(n-1) ell_{v,n-1}(H),  n>=2.

Consequently unrestricted derivative columns have no independent higher-jet cokernel beyond the individual residue. Higher principal parts can still matter after restriction to the actual global polynomial/native image; they are not new local cohomology classes by themselves.

The packet did not produce the missing opposite-endpoint/global-image contradiction. Its four-inverse assembly remained conditional on `C(x,y)=C(P,Q)`.

## HC2 earlier unpushed run

A separate HC2 chat reported six local commits ending at

    5c81f0cd8195534df35258e2339fcf9dad38b76a

which could not be pushed at that time. It found no bracket-one pair and reported:

- all-degree fixed-`q` and fixed-`r` dual recurrences;
- compatible polynomial lifts to every finite `q`-adic depth;
- a complete low shared-support Pluecker obstruction with scalar `-12(n+2)/(n-1)^2`;
- no terminal mixed pair.

Those mathematical results are superseded/preserved by the later pushed HC2 packet at `5f3e63293b7c8fababd4f3609978ca9780dfba6b`, so they are not duplicated as a second theorem packet here.

## C0 and other temporary push failures

An early R15-C0 chat could not write its review because of the same access failure. Its substantive reviews were later represented on `worker/r15-c0-terminal-duel-20260916` and are merged from that branch. R14-C0's sparse-source arbitrary-`Q` theorem is likewise already preserved in the pushed R14-C0 packet.

R15-U2 is not chat-only: its complete pushed packet at `efbfa6a35cfcada3629817412096a1e3c01ae0cd` is merged separately and remains AUTHOR-PROOF pending independent review.
