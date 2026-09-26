# Export witness covers as permutation images of the 8 original generators a0,a1,a2,t,b0,b1,b2,u.
Read("group.g");
iso0 := IsomorphismSimplifiedFpGroup(G);; G0 := Image(iso0);;
M1:=Image(iso0,m1);; P1h:=Image(iso0,h1);; M2:=Image(iso0,m2);; P2h:=Image(iso0,h2);;
S1 := P1h^-1*M1^4;; S2 := P2h^-1*M2^4;;
PrintTo("witness_perms.txt", "");
good := function(act, n)
  local pm,ps,ph,O,trip,anyM;
  for trip in [[M1,S1,P1h],[M2,S2,P2h]] do
    pm:=Image(act,trip[1]); ps:=Image(act,trip[2]); ph:=Image(act,trip[3]); anyM:=false;
    for O in Orbits(Group(pm,ph),[1..n]) do
      if O[1]^pm=O[1] then continue; fi;
      if O[1]^ps=O[1] then anyM:=true; else return false; fi;
    od;
    if not anyM then return false; fi;
  od; return true; end;;
L := Filtered(LowIndexSubgroupsFpGroup(G0, 5), H -> Index(G0,H)=5);; k:=0;;
for H in L do
  act := FactorCosetAction(G0, H);;
  if good(act,5) then k:=k+1; AppendTo("witness_perms.txt", "A 5\n");
    for i in [1..8] do AppendTo("witness_perms.txt", ListPerm(Image(act, Image(iso0,G.(i))), 5), "\n"); od; fi;
od;
Print("degree-5 closures exported: ", k, "\n");
Q := G/[m2, sig1];; Print("|Q| = ", Size(Q), "\n");
reg := RegularActionHomomorphism(Q);;
AppendTo("witness_perms.txt", "B 48\n");
for i in [1..8] do AppendTo("witness_perms.txt", ListPerm(Image(reg, Q.(i)), 48), "\n"); od;
Print("ord(h1) in Q = ", Order(Image(reg, Q.4^3)), ", ord(m1) = ", Order(Image(reg, Q.1)), ", ord(h2) = ", Order(Image(reg, Q.8^3)), ", ord(l_y) = ", Order(Image(reg, Q.3*Q.2*Q.1)), "\n");
QUIT;
