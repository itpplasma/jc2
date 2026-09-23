# rho census at 27e0^2=-2 (x-projection): D5 point (C2 cusp + C1 smooth branch), [TA] orbit filter there,
# (*) at both transverse nodes, budget mu-1 >= s1 + |supp cusp-point group| ... (hint only)
Read(FILE);
W := t -> AssocWordByLetterRep(FamilyObj(F.1), t);
G := F / List(rels, W); gg := GeneratorsOfGroup(G);
Ev := t -> MappedWord(W(t), GeneratorsOfGroup(F), gg);
d5 := First(loc, l -> Length(l[2]) = 7);
nodes := Filtered(loc, l -> Length(l[2]) = 2);
Run := function() local L, H, n, hom, r, U, s1, s2, ok, cnt, surv;
 cnt := [0,0,0,0]; surv := [];
 L := LowIndexSubgroupsFpGroup(G, N);
 for H in L do n := Index(G, H); if n < 2 then continue; fi;
  hom := FactorCosetAction(G, H); r := w -> Image(hom, w); cnt[1] := cnt[1]+1;
  U := List(d5[4], t -> r(Ev(t)));
  s1 := Length(MovedPoints(U[Position(d5[3],0)])); s2 := Length(MovedPoints(U[Position(d5[3],1)]));
  if s1 = 0 or s2 = 0 then continue; fi; cnt[2] := cnt[2]+1;
  ok := ForAll(Orbits(Group(Concatenation(U,[()])), [1..n]), O ->
     not (ForAny(O, p -> p^U[Position(d5[3],0)] <> p) and
          ForAny([1..3], i -> d5[3][i] = 1 and ForAny(O, p -> p^U[i] <> p))));
  if not ok then continue; fi; cnt[3] := cnt[3]+1;
  ok := ForAll(nodes, l -> Intersection(MovedPoints(r(Ev(l[4][1]))), MovedPoints(r(Ev(l[4][2])))) = []);
  if not ok then continue; fi; cnt[4] := cnt[4]+1; Add(surv, [n, List(gg, r)]);
 od;
 Print(FILE, " N=", N, " [all, both-ramified, D5-orbit filter, +(*) nodes] = ", cnt, "\n");
 for H in surv do Print(H, "\n"); od;
end;
Run();
QUIT;
