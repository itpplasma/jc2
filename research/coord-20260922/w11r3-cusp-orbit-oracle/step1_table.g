F := FreeGroup("s1","s2");
s1 := F.1;; s2 := F.2;;
G := F / [ s1*s2*s1*s2^-1*s1^-1*s2^-1 ];
gens := GeneratorsOfGroup(G);; s1:=gens[1];; s2:=gens[2];;

MAXN := 12;
L := LowIndexSubgroupsFpGroup(G, MAXN);
Print("total subgroups index<=",MAXN,": ",Length(L),"\n");

IsSingleCycleType := function(cyc, n)
  local nontrivial, tot;
  nontrivial := Filtered(cyc, x -> x<>fail and x>0);
  # cyc from CycleStructurePerm: position k = #cycles of length k+1
  return true;
end;

results := [];
for H in L do
  n := Index(G,H);
  if n < 2 then continue; fi;
  T := RightTransversal(G,H);
  rho := FactorCosetAction(G,H);
  s1p := Image(rho, s1);
  cyc := Cycles(s1p, [1..n]);
  lens := List(cyc, Length);
  nontrivial := Filtered(lens, x -> x>1);
  if Length(nontrivial) = 1 then
    e := nontrivial[1];
    a := n - e;
    # Fox completion
    reps := [];
    for c in cyc do
      w := Length(c);
      p := c[1];
      gp := T[p];
      rel := gp * s1^w * gp^-1;
      if not rel in H then
        Print("WARNING rel not in H, n=",n,"\n");
      fi;
      Add(reps, rel);
    od;
    iso := IsomorphismFpGroup(H);
    Hp := Image(iso);
    relwords := List(reps, r -> Image(iso, r));
    Fgens := FreeGeneratorsOfFpGroup(Hp);
    relsHp := RelatorsOfFpGroup(Hp);
    Qfp := Hp / relwords;
    ab := AbelianInvariants(Qfp);
    Add(results, [e,a,n,ab]);
  fi;
od;

Print("\n=== TABLE (e,a,n,AbelianInvariants) ===\n");
for r in results do
  Print(r,"\n");
od;
QUIT;
