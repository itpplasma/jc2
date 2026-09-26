# Review: w10r3 edge mu=10 meridian enumeration (L4, L7, L5), fresh independent reviewer

| Card | |
|---|---|
| Verdict | INDEPENDENT-PASS-WITH-SCOPE (as EXACT-COMPUTATION-SCOPED). |
| Claim reviewed | For each of L4, L7 and L5, taking the given 3-generator ZvK presentations, there is no transitive rho: pi_1(C^2 - L) -> S_10 whose meridians have cycle type 5+1^5. |
| Base / frozen inputs | HEAD 35209b2a (author base 6796cc43). sha256 prefixes: proof.md f14ca8b21374, search_L4.g 26210e4c4b8f, search_L7.g 2f3250f456bf, search_L5.g 6ccfe3d3f64f, reps_L4_g2.g 74776bede14d, pres_L4.g 8c725aa314ec, pres_L7.g 49fb9f1248c3, pres_L5.g f68f8e76a589. |
| Oracle | review-opus/oracle.py: Python/numpy with no GAP. Relators are parsed directly from the pres files rather than hand-copied. g2 and g3 each run over the FULL 6048-element class, with no centralizer-orbit reduction. Log: oracle.log. |
| Result | 0 transitive solutions for L4, L7 and L5. The only raw non-transitive solutions are g2=g3=g1 (L4, L7) and 31 intransitive ones (L5). The result is the same with a second choice of g1 (L7, L5). |
| Counts reproduced | 66 orbit sizes sum to 6048. L4 relator1 on reps x class gives 33066; weighted by orbit size this is 3030048 = 6048*501, consistent. L7: 9 reps (108 class elements). L5: 5 reps (28), 405 (g2,g3) survivors. |
| Scope | Only these three presentations and only meridian type 5+1^5 in degree 10. Correctness of the ZvK presentations is inherited (Sage fundamental_group, simplified=False). The cycle type 5+1^5 and cell membership are inherited from w10r1 s.2 and AD1 (AP, unreviewed). |
| Not reviewed / not claimed | That the (3,5) mu=10 cell holds exactly {L4,L5,L7,L8,L9} (r1 census plus Lemma T: AP+ECS, "Reviews: none"). The tuple (1,13,6,2,3,5,15,30). Any uniform (R2) bound. |
| Controls | None reaches the claim (s.4): a control would need an L4/L5/L7 curve carrying an edge rho at mu=10. |
| First gap | Close the (3,5) mu=10 cell. This needs a review of r1's 9-class census and the claim that each non-Z class is a single curve up to Aut(C^2), plus L8/L9 at the edge type. |

## 1. Reconstruction of the decisive step

Suppose a solution exists. Irreducibility makes all ZvK generators conjugate meridians, so every rho(g_i)
lies in the class of 5+1^5 in S_10 (class size C(10,5)*4! = 6048; my own enumerator
produces the same count). Conjugating the whole representation lets us fix rho(g1). Every triple is then
covered by (g2,g3) in class x class, and my oracle scans that product exhaustively. It does not need the
author's orbit reduction. The author's reduction is also correct. Conjugation by z in C(g1) = <g1> x S_5
(order 600) fixes g1 and preserves the class and every relator. So an orbit representative for g2 together
with the full class for g3 is complete. My weighted count (orbit size x count per representative = 6048*501 for L4
relator1) is consistent with this.

## 2. Transcription check

- search_L4.g w1,w2,w3 match pres_L4.g relext rows 1-3 letter by letter (checked by hand).
- search_L7.g copies the extrep arrays into `ev`. In the rel2 filter, x2 is passed in the x3 slot,
  which is harmless because rel2 involves only generators 1 and 2.
- search_L5.g and calib_L5_mu6.g transcribe pres_L5.g rels[2..8]; rels[1] and rels[9] freely
  reduce to 1. The g1,g2-only relators a12 and b12 both say [g1,g2]=1. My parser reads pres_L5.g
  directly, gives relator lengths [0,10,12,12,24,12,4,4,0], and reproduces the 5 and 405 counts.
- GAP's multiplication convention is the right action. My oracle composes as i^(pq) = (i^p)^q,
  so the conventions agree. The calibration below would not have matched otherwise.

## 3. Calibration of my oracle against records on disk

- L5, n=6, 3-cycle: 18 transitive solutions, all of image order 360. This matches registry l.54 (IPWS)
  and the author's calibration.
- L5, n=5 and n=6, 5-cycle: image order 60. L7, n=5, 3-cycle: order 60. L4, n<=6, every
  single-cycle type: only abelian (order 5) or no solutions. All of these match the independent
  LowIndexSubgroups runs r1-edge-polynomial/m6_L{4,5,7}.txt (index <= 6, per m6_NOTE.txt).
- As a geometric sanity check, the relator shapes fit the singularity census with sum 2delta = 8.
  L4 has a (2,7) braid relator (A6) plus a node commutator. L5 has A4 (5-letter braid), A2 (aba=bab)
  and a node commutator, matching the review-opus/r3 singularity list. L7 has a tacnode (2,4) relator.

## 4. Applicability and controls

This is a finite group-theoretic computation on three explicit plane curves. The plane and the mate enter
only upstream. rho is the monodromy of a degree-mu Keller map over A^2 - S_F, with S_F one
of these curves. pi_1(C^2 - S_F) is a plane-curve (ZvK) group. The meridian type 5+1^5 is w10r1's
edge datum hM=1, f=1. Each control breaks upstream:
- Briancon: it has no mate, hence no Keller F and no rho. It fails before the search.
- C*xC: S_F is smooth, so no (3,5) singular polynomial curve occurs.
- C3 control: there is no plane curve and no ZvK group.
- Henon: mu=1.
- RK factory: its target curve is not L4/L5/L7 with an edge rho at mu=10. Its failure line is w10r1 (R1),
  which is not this computation.
- B_4 edge covers: degrees 4/8/12, (3,4)-type. They are outside the tuple.
No control produces a false positive or a false negative for the reviewed statement. The statement is
negative (no homomorphisms), so it could only be wrong through a spurious relator in an inherited
presentation. The calibrations in s.3 cover pres_L5 (IPWS match) and pres_L7 (A5 match). pres_L4 is
matched only at the trivial level (no nonabelian images at index <= 6). This residual inherited risk
sits in the Sage ZvK export, not in the reviewed search.

## 5. Minor defects (non-blocking)

- The card cites "proof of completeness in s.3". The argument is in s.1.
- s.6 lists "{L4,L7,L8,L9,L5,L7}" (L7 repeated). The intended list is the five non-Z classes {L4,L5,L7,L8,L9}.
- s.1 describes the centralizer as "Z_5 wr ...". It is <g1> x Sym({6..10}), order 600.
- The phrase "nonabelian" is never tested. It is implied, because a transitive group generated by
  5-cycles with fixed points is not regular and hence not abelian.
