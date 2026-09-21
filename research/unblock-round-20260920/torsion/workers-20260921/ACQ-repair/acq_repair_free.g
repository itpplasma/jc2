# ACQ-repair: free-group controls (GAP).  Each block names the numbered
# hypothesis of the repaired Theorem A (02-result.md) that the control breaks.
# F_n = pi_1(fibre disk minus n punctures); g_i = standard based meridians.

# --- M3: R1-clean-chain dirty basis (A1, Hurwitz move 2 twice, j_0 = 1). ---
# The six chain generators reported in R1-clean-chain/02-result.md section 1.
# Lemma 5's conclusion pi_1(L\Pi) = <F_j> FAILS for these transported local
# disk groups, so no disk system with these images satisfies H2-H5.
F4 := FreeGroup("g1","g2","g3","g4");;
g1 := F4.1;; g2 := F4.2;; g3 := F4.3;; g4 := F4.4;;
dirty := [ g1*g2*g3*g4*g3^-1*g2^-1*g1^-1,
           g1*g2*g3*g4^-1*g3^-1*g2^-1*g1*g2*g3*g4*g3^-1*g2^-1*g1^-1,
           g1,
           g3*g4^-1*g3^-1*g2*g3*g4*g3^-1,
           g3*g4^-1*g3^-1*g2*g3*g4*g3^-1,
           g3*g4^-1*g3*g4*g3^-1 ];;
Hd := Subgroup(F4, dirty);;
Print("M3 dirty basis: rank ", RankOfFreeGroup(Hd), ", index in F4: ", Index(F4, Hd), "\n");
clean := [ g1, g2, g3, g4 ];;
Print("M3 clean basis: index in F4: ", Index(F4, Subgroup(F4, clean)), "\n");

# --- M2: R1-nofold s4 star (disconnected overlap, H4 fails) vs disjoint arcs.
F := FreeGroup("g0","g1","g2");;
g0 := F.1;; g1 := F.2;; g2 := F.3;;
s1 := g1;; s2 := g2;; delta := s1*s2;;
Hstar := Subgroup(F, [g0, s1, delta^-1*s2*delta]);;
Hgood := Subgroup(F, [g0, s1, s2]);;
Print("M2 star (H4 fails): index in F3: ", Index(F, Hstar), ", rank ", RankOfFreeGroup(Hstar), "\n");
Print("M2 disjoint arcs (H4 holds): index in F3: ", Index(F, Hgood), "\n");

# --- M10: pure-braid / label continuation (W5): F_U != w^-1 F_U w. ---
FU := Subgroup(F, [g0, g1]);;
w := g1*g2;;
FUw := Subgroup(F, [w^-1*g0*w, w^-1*g1*w]);;
Print("M10 pure braid: F_U = w^-1 F_U w ? ", FU = FUw, "\n");

# --- L4/H8: NS-frame lemma at fibre level, and its mutation W7. ---
H := Subgroup(F,[g0,g1]);; K := Subgroup(F,[g1,g2]);;
h := g0*g1^-1;;
Print("L4 h in H: ", h in H, "; <H,h^-1Kh> index: ",
      Index(F, Subgroup(F, [g0,g1,h^-1*g1*h,h^-1*g2*h])), "\n");
K3 := Subgroup(F,[g2]);; h3 := g2*g0*g2^-1;;
Print("W7 (H8 fails) h3 in H: ", h3 in H, "; <H,K3> index: ", Index(F, Subgroup(F,[g0,g1,g2])),
      "; <H,h3^-1 K3 h3> index: ", Index(F, Subgroup(F,[g0,g1,h3^-1*g2*h3])), "\n");

# --- M5: (AC') stem condition.  tau-part a in H (acquired bundle), stem part
# b through the unacquired puncture: h = a*b is NOT in N(K)H and the
# rewhiskered core loses generation.  Review objection 4 as a control.
a := g1;; b := g2*g0*g2^-1;; h5 := a*b;;
Print("M5 AC' stem: a in H: ", a in H, "; b in H: ", b in H, "; h=a*b in H: ", h5 in H,
      "; <H,h^-1 K3 h> index: ", Index(F, Subgroup(F,[g0,g1,h5^-1*g2*h5])), "\n");
# positive control: both parts in the acquired group => no loss
h6 := g1*g0;;
Print("M5 positive: h6 in H: ", h6 in H, "; <H,h6^-1 K3 h6> index: ",
      Index(F, Subgroup(F,[g0,g1,h6^-1*g2*h6])), "\n");

# --- M4: (CC-bundle) containment U_j subset Delta_{x_*}.  If the own bundle
# fibre carries only punctures {0,1} but the chain disk U_j carries {0,1,2},
# F_j = <g0,g1,g2> is not inside the transported local image <g0,g1>: H7 fails.
Kloc := Subgroup(F, [g0, g1]);;
Fj := Subgroup(F, [g0, g1, g2]);;
Print("M4 CC containment: F_j <= K^loc-conjugate ? ", IsSubgroup(Kloc, Fj), "\n");
QUIT;
