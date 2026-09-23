F := FreeGroup("s1","s2");
s1 := F.1;; s2 := F.2;;
G := F / [ s1*s2*s1*s2^-1*s1^-1*s2^-1 ];
gens := GeneratorsOfGroup(G);; s1:=gens[1];; s2:=gens[2];;

MAXN := 12;
L := LowIndexSubgroupsFpGroup(G, MAXN);

targets := [[2,1],[4,2],[6,3],[8,4],[7,1],[9,3],[3,1]];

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
    if [e,a] in targets then
      reps := [];
      for c in cyc do
        w := Length(c); p := c[1]; gp := T[p];
        rel := gp * s1^w * gp^-1;
        Add(reps, rel);
      od;
      iso := IsomorphismFpGroup(H);
      Hp := Image(iso);
      relwords := List(reps, r -> Image(iso, r));
      Qfp := Hp / relwords;
      ab := AbelianInvariants(Qfp);
      Print("e=",e," a=",a," n=",n," AbInv=",ab," ... computing size (bounded)\n");
      sz := "TIMEOUT/UNKNOWN";
      cst := TCENUM.CosetTable(Qfp, TrivialSubgroup(Qfp), [] : max := 200000 );
      if cst = fail then
        sz := "did not close under 200000 cosets";
      else
        sz := Length(cst[1]);
      fi;
      Print("   SIZE=",sz,"\n");
    fi;
  fi;
od;
QUIT;
