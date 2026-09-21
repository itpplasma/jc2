# ACQ-no-stalling: free-group models (GAP).
# F_3 = pi_1(disk minus {j0,j1,j2}), generators g0,g1,g2 = standard meridians.
# s1 = meridian along arc e_1 (j0 -> j1): take s1 = g1.
# s2 = meridian along arc e_2 (j0 -> j2): take s2 = g2.
# STAR CONTROL (R1-nofold s4): a_2 = T^{-1}(e_2), T the twist about a curve
# enclosing j1,j2; the meridian along a_2 is delta^-1 s2 delta, delta = s1 s2.
# H = < g0, s1, delta^-1 s2 delta > must be PROPER (disconnected overlap):
# the theorem's NS-fibre hypothesis fails.  POSITIVE CONTROL: disjoint arcs
# give < g0, s1, s2 > = F_3 (connected overlap, van Kampen).
# PURE-BRAID CONTROL (braid-growth): the disk U about arc e_1 has stem-based
# group F_U = <g0,g1>; a full twist w of j1 around j2 (pure braid, same
# labels {0,1}) sends it to w^-1 F_U w with w = g1 g2 (up to convention);
# the subgroup changes, so labels do not determine the based subgroup.
F := FreeGroup("g0","g1","g2");;
g0 := F.1;; g1 := F.2;; g2 := F.3;;
s1 := g1;; s2 := g2;; delta := s1*s2;;
Hstar := Subgroup(F, [g0, s1, delta^-1*s2*delta]);;
Hgood := Subgroup(F, [g0, s1, s2]);;
Print("star H index in F3: ", Index(F, Hstar), "\n");
Print("star H rank (free): ", RankOfFreeGroup(Hstar), "\n");
Print("disjoint-arc H index in F3: ", Index(F, Hgood), "\n");
# S3 image: g0 -> (), g1 -> (1,2), g2 -> (2,3)
S3 := SymmetricGroup(3);;
hom := GroupHomomorphismByImages(F, S3, [g0,g1,g2], [(), (1,2), (2,3)]);;
Print("star H image in S3: ", Size(Image(hom, Hstar)), " (proper iff < 6)\n");
Print("disjoint-arc H image in S3: ", Size(Image(hom, Hgood)), "\n");
# other handedness T(e_2): meridian s1 s2 s1^-1 generates (control in s4)
Hother := Subgroup(F, [g0, s1, s1*s2*s1^-1]);;
Print("other handedness index: ", Index(F, Hother), "\n");
# pure-braid conjugation
FU := Subgroup(F, [g0, g1]);;
w := g1*g2;;
FUw := Subgroup(F, [w^-1*g0*w, w^-1*g1*w]);;
Print("F_U = w^-1 F_U w ? ", FU = FUw, "\n");
Print("<F_U, g2> index: ", Index(F, Subgroup(F,[g0,g1,g2])), "\n");
Print("<w^-1 F_U w, g2> index: ", Index(F, Subgroup(F,[w^-1*g0*w, w^-1*g1*w, g2])), "\n");
# NS-frame at fibre level: if the tube/stem discrepancy h lies in the
# acquired group H (here H=<g0,g1> and K=<g1,g2>), <H, h^-1 K h> = <H,K>.
H := Subgroup(F,[g0,g1]);; K := Subgroup(F,[g1,g2]);;
h := g0*g1^-1;;
Print("h in H: ", h in H, "; <H,h^-1Kh> index: ",
      Index(F, Subgroup(F, [g0,g1,h^-1*g1*h,h^-1*g2*h])), "\n");
h2 := g2*g0;;  # not in H; lemma is sufficient, not necessary
Print("h2 in H: ", h2 in H, "; <H,h2^-1Kh2> index: ",
      Index(F, Subgroup(F, [g0,g1,h2^-1*g1*h2,h2^-1*g2*h2])), "\n");
# mutation where NS-frame fails and generation is lost: H=<g0,g1>, K=<g2>,
# h3 = g2*g0*g2^-1 (a loop through the not-yet-acquired puncture j2)
K3 := Subgroup(F,[g2]);; h3 := g2*g0*g2^-1;;
Print("h3 in H: ", h3 in H, "; <H,K3> index: ", Index(F, Subgroup(F,[g0,g1,g2])),
      "; <H,h3^-1 K3 h3> index: ", Index(F, Subgroup(F,[g0,g1,h3^-1*g2*h3])), "\n");
QUIT;
