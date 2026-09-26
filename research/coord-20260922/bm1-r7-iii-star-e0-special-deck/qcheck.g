# V3: Q_full = G / <<[g0,g1],[g0,h],[g1,h]>> (the local triple group made abelian, as (*3) forces under rho).
# Report its profile and check rho(g0)=rho(g1) in every transitive rho of Q_full up to degree N.
Read(FILE);
W := t -> AssocWordByLetterRep(FamilyObj(F.1), t);
trip := First(loc, l -> Length(Set(l[2])) = 2);
tw := List(trip[4], W);  i0 := Positions(trip[3], 0); ih := Position(trip[3], 1);
g0 := tw[i0[1]];; g1 := tw[i0[2]];; h := tw[ih];;
Qf := F / Concatenation(List(rels, W), [Comm(g0,g1), Comm(g0,h), Comm(g1,h)]);
Q1 := F / Concatenation(List(rels, W), [Comm(g1,h)]);
Q2 := F / Concatenation(List(rels, W), [Comm(g0,h)]);
Chk := function(Q, N) local L, H, hom, gq, bad, prof, n;
  gq := GeneratorsOfGroup(Q); L := LowIndexSubgroupsFpGroup(Q, N); bad := 0;
  prof := List([1..N], n -> Number(L, H -> Index(Q,H)=n));
  for H in L do hom := FactorCosetAction(Q, H);
    if Image(hom, MappedWord(g0, GeneratorsOfGroup(F), gq)) <> Image(hom, MappedWord(g1, GeneratorsOfGroup(F), gq)) then bad := bad+1; fi;
  od; return [prof, bad]; end;
Print(FILE, " Q_full [profile, #rho with rho(g0)<>rho(g1)] to ", N, ": ", Chk(Qf, N), "\n");
Print(FILE, " Q_[g1,h] only: ", Chk(Q1, N), "\n");
Print(FILE, " Q_[g0,h] only: ", Chk(Q2, N), "\n");
QUIT;
