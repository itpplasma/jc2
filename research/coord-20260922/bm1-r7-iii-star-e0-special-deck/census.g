# rho census with Keller local filters. usage: set FILE, N then Read("census.g")
Read(FILE);
W := t -> AssocWordByLetterRep(FamilyObj(F.1), t);
G := F / List(rels, t -> W(t));
gg := GeneratorsOfGroup(G);
Ev := t -> MappedWord(W(t), GeneratorsOfGroup(F), gg);
Typ := function(l) local S; S := Set(l[2]);
  if Length(S) = 2 then return "T"; fi;
  if Length(l[2]) = 1 then return "V"; fi;
  if Length(l[2]) = 2 then return "N"; fi;
  if Length(l[2]) = 3 then return "C"; fi; return "?"; end;
trip := First(loc, l -> Typ(l) = "T");
nodes := Filtered(loc, l -> Typ(l) = "N");
cusp := First(loc, l -> Typ(l) = "C");
m1 := Ev(trip[4][Position(trip[3], 0)]);   # a C1 meridian
m2 := Ev(trip[4][Position(trip[3], 1)]);   # a C2 meridian
Supp := g -> MovedPoints(g);
cnt := [0,0,0,0,0,0]; surv := [];
Run := function()
 local n, H, hom, r, s1, s2, T, ok, C, L;
 L := LowIndexSubgroupsFpGroup(G, N);
 for H in L do
  n := Index(G, H);
  if n >= 2 then
   hom := FactorCosetAction(G, H); r := w -> Image(hom, w);
   cnt[1] := cnt[1] + 1;
   s1 := Length(Supp(r(m1))); s2 := Length(Supp(r(m2)));
   if s1 = 0 or s2 = 0 then continue; fi;
   cnt[2] := cnt[2] + 1;
   # (*3) at the triple point: each orbit of the local group moved by at most one branch meridian
   T := List(trip[4], t -> r(Ev(t)));
   ok := ForAll(Orbits(Group(Concatenation(T,[()])), [1..n]), O ->
          Number(T, g -> ForAny(O, p -> p^g <> p)) <= 1);
   if not ok then continue; fi;
   cnt[3] := cnt[3] + 1;
   # (*) at every transverse node
   ok := ForAll(nodes, l -> Intersection(Supp(r(Ev(l[4][1]))), Supp(r(Ev(l[4][2])))) = []);
   if not ok then continue; fi;
   cnt[4] := cnt[4] + 1;
   # budget: mu-1 >= s1 + |supp cusp group| and mu-1 >= |supp node group|, and s1+s2 <= mu-1
   C := Group(List(cusp[4], t -> r(Ev(t))));
   ok := s1 + s2 <= n-1 and s1 + Length(MovedPoints(C)) <= n-1 and
         ForAll(nodes, l -> Length(MovedPoints(Group(r(Ev(l[4][1])), r(Ev(l[4][2]))))) <= n-1);
   if not ok then continue; fi;
   cnt[5] := cnt[5] + 1;
   Add(surv, [n, List(gg, r), s1, s2]);
  fi;
 od;
end;
Run();
Print(FILE, " N=", N, " [all, both-ramified, (*3), +(*)node, +budget] = ", cnt{[1..5]}, "\n");
for s in surv do Print(s, "\n"); od;
QUIT;
