# GAP oracle: transitive actions (mu<=N) of the marked presentation, OB filters,
# source Euler budget s1+s2<=mu-1. Reads bm_*.g (F, rels, curve, loc).
Read(INFILE);
x := GeneratorsOfGroup(F);
W := t -> Product(List(t, k -> x[AbsInt(k)]^SignInt(k)), One(F));
G := F / List(rels, W);
subs := LowIndexSubgroupsFpGroup(G, NMAX);
disj := function(ps) local i,j; for i in [1..Length(ps)] do for j in [i+1..Length(ps)] do
  if Intersection(MovedPoints(ps[i]), MovedPoints(ps[j])) <> [] then return false; fi; od; od; return true; end;
res := List([1..NMAX], m -> [0,0,0,0,0,0]);  # all, bothactive, OBnode(free), OBtriple, OBall, OBall+budget
surv := [];
for H in subs do
  m := Index(G, H);
  hom := FactorCosetAction(G, H);
  im := List([1..Length(x)], k -> Image(hom, GeneratorsOfGroup(G)[k]));
  ev := t -> MappedWord(W(t), x, im);
  s := List([1..Length(x)], k -> NrMovedPoints(im[k]));
  s1 := Maximum(List(Filtered([1..Length(x)], k -> curve[k] = 0), k -> s[k]));
  s2 := Maximum(List(Filtered([1..Length(x)], k -> curve[k] = 1), k -> s[k]));
  obs := List(loc, L -> [L[2], L[3], disj(List(L[4], ev))]);
  obnode := ForAll(Filtered(obs, o -> Length(o[2]) = 2 and o[2][1] = o[2][2] and Length(Set(o[1])) = 1 and Length(o[1]) = 2), o -> o[3]);
  obtrip := ForAll(Filtered(obs, o -> Length(o[2]) >= 3), o -> o[3]);
  oball := ForAll(Filtered(obs, o -> not (Length(o[1]) = 1)), o -> o[3]);
  r := res[m]; r[1] := r[1]+1;
  if s1 > 0 and s2 > 0 then r[2] := r[2]+1; fi;
  if obnode then r[3] := r[3]+1; fi;
  if obtrip then r[4] := r[4]+1; fi;
  if oball then r[5] := r[5]+1; Add(surv, [m, s1, s2, im]);
    if s1 + s2 <= m-1 then r[6] := r[6]+1; fi; fi;
od;
Print("mu : [all, both-active, OB-free-nodes, OB-multibranch, OB-all, OB-all+budget]\n");
for m in [1..NMAX] do Print(m, " : ", res[m], "\n"); od;
Print("OB-all survivors [mu,s1,s2,images]:\n");
for v in surv do if v[1] > 1 then Print(v, "  group size ", Size(Group(v[4])), "\n"); fi; od;
QUIT;
