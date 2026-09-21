# gap_checks.g -- GAP stage of the R1-k38-full-factorisation pipeline.
# CoreChecks / Check52 / MakeCocycle / Wd / Split are the R1-nofold reviewer's functions, copied verbatim from
# check_review_tube_model_fable.py (blob e352bebd) with two parametrizations (test-word list, file name print);
# DirectWords, Fingerprint and NormalClosureQuotients are new.  Data files are in the c295_data.g format.

n := 0;; rels := [];; braid_perm := [];; braid_conj := [];; pieces := [];;   # globals bound by Read(file)
Wd := function(F, tz) return AssocWordByLetterRep(FamilyObj(One(F)), tz); end;;
Split := function(F, w) local L, i, j; L := LetterRepAssocWord(w); i := 1; j := Length(L);
  while i < j and L[i] = -L[j] do i := i+1; j := j-1; od;
  if i <> j or L[i] < 0 then return fail; fi; return [L[i], Wd(F, L{[1..i-1]})]; end;;
MakeCocycle := function(F) return function(word, j) local c, jj, e, i, k; c := One(F); jj := j;
    for e in word do i := AbsInt(e);
      if e > 0 then c := c*Wd(F, braid_conj[i][jj]); jj := braid_perm[i][jj];
      else k := Position(braid_perm[i], jj); c := c*Wd(F, braid_conj[i][k])^-1; jj := k; fi; od;
    return [jj, c]; end; end;;
CoreChecks := function(file, words)   # reviewer's c295 model checks (blob e352bebd), test words parametrized
  local F, gF, G, hom, nb, act, ok, i, j, s, pc, Xs, inv, cont, Cocycle, ActWord, InvActWord, Lidx, acts, InCyc, w, tw, y, bad, k, Xb, z, fib, alg, same, incl, triv, other, v, mother, c;
  Read(file); F := FreeGroup(n); gF := GeneratorsOfGroup(F); G := F / List(rels, r -> Wd(F, r));
  hom := GroupHomomorphismByImages(F, G, gF, GeneratorsOfGroup(G)); nb := Length(braid_perm);
  act := List([1..nb], i -> GroupHomomorphismByImages(F, F, gF, List([1..n], j -> gF[j]*Wd(F, rels[(i-1)*n+j]))));
  ok := true;
  for i in [1..nb] do for j in [1..n] do s := Split(F, Image(act[i], gF[j]));
    if s[1] <> braid_perm[i][j] or s[2] <> Wd(F, braid_conj[i][j]) then ok := false; fi; od; od;
  Print("[core] perm/conj fields agree with Artin action reconstructed from rels: ", ok, "\n");
  for pc in pieces do Xs := Subgroup(F, List(pc.X, w -> Wd(F, w)));
    inv := ForAll(GeneratorsOfGroup(Xs), x -> Image(act[pc.braid], x) in Xs);
    cont := ForAll([1..Length(pc.S)], k -> gF[pc.S[k]] in Subgroup(F, List(pc.X, w -> Wd(F, pc.v[k])^-1*Wd(F, w)*Wd(F, pc.v[k]))));
    Print("[core] piece braid ", pc.braid, " (m,exp)=", [pc.m, pc.expsum], " S=", pc.S, " X beta-invariant ", inv, " g_j in v^-1Xv ", cont, "\n"); od;
  Cocycle := MakeCocycle(F);
  ActWord := function(w, word) local e, i; for e in word do i := AbsInt(e);
    if e > 0 then w := Image(act[i], w); else w := PreImagesRepresentative(act[i], w); fi; od; return w; end;
  InvActWord := function(w, word) local e, i; for e in Reversed(word) do i := AbsInt(e);
    if e > 0 then w := PreImagesRepresentative(act[i], w); else w := Image(act[i], w); fi; od; return w; end;
  Lidx := LowIndexSubgroupsFpGroup(G, 8); acts := List(Filtered(Lidx, U -> Index(G, U) > 1), U -> FactorCosetAction(G, U));
  InCyc := function(a, g) return ForAll(acts, r -> Image(r, Image(hom, a)) in Group(Image(r, Image(hom, g)))); end;
  ok := true;
  for w in words do for j in [1..n] do
    tw := Cocycle(w, j); s := Split(F, ActWord(gF[j], w));
    if tw[1] <> s[1] or not InCyc(tw[2]^-1*s[2], gF[tw[1]]) then ok := false; fi; od; od;
  Print("[core] packet cocycle = true F_n cocycle mod right g_j' powers in all ", Length(acts), " quotients (", Length(words), " words x ", n, " sheets): ", ok, "\n");
  bad := Filtered(pieces, pc -> not (pc.m = 2 and pc.expsum = 2)); ok := true;
  for i in [1..Length(bad)] do for w in words do pc := bad[i]; tw := Cocycle(w, 1); k := Position(pc.S, tw[1]);
    if k = fail then continue; fi;
    Xb := List(pc.X, xw -> InvActWord(Wd(F, xw), w)); z := fail;
    for y in Xb do s := Split(F, y); if s <> fail and s[1] = 1 then z := s[2]; fi; od;
    if z = fail then ok := false; continue; fi;
    fib := List(Xb, y -> z^-1*y*z); alg := List(pc.X, xw -> tw[2]*Wd(F, pc.v[k])^-1*Wd(F, xw)*Wd(F, pc.v[k])*tw[2]^-1);
    same := ForAll(acts, r -> Group(List(fib, u -> Image(r, Image(hom, u)))) = Group(List(alg, u -> Image(r, Image(hom, u)))));
    if not same then ok := false; fi; od; od;
  Print("[core] fibre-level transported disk group (unique conjugate of X.beta^-1 containing g_1) = c K^(j') c^-1 in all quotients: ", ok, "\n");
  ok := true;
  for i in [1..nb] do for j in [1..n] do if braid_perm[i][j] = j then
    incl := ForAny(pieces, pc -> pc.braid = i and j in pc.S); triv := InCyc(Wd(F, braid_conj[i][j]), gF[j]);
    if incl = triv then ok := false; fi; fi; od; od;
  Print("[core] fixed sheet: cocycle trivial mod g_j in G  <=>  sheet outside every local disk of that fibre: ", ok, "\n");
  ok := true;
  for pc in Filtered(pieces, pc -> pc.m = 2 and pc.expsum = 2) do for k in [1,2] do j := pc.S[k]; other := 3-k; v := Wd(F, pc.v[k]);
    mother := v^-1*Wd(F, pc.X[other])*v; c := Wd(F, braid_conj[pc.braid][j]);
    if not (InCyc(c^-1*mother, gF[j]) or InCyc(c*mother, gF[j])) then ok := false; fi; od; od;
  Print("[core] node loop on a node sheet: cocycle = other node meridian (mod g_j) in all quotients: ", ok, "\n");
end;;

Check52 := function(file, j0, limit, doquot)   # 5.2 tube system built from the frozen data
  local F, gF, G, hom, bad, Cocycle, paths, entry, done, pos, pc, jp, word, k, r, x, i, tw, gens, tab, idx, cl, comps, star, Lidx, acts, mer, prev, cs, z, v, K, rr, imgK, img, imgprev, ok, found, name;
  Read(file); F := FreeGroup(n); gF := GeneratorsOfGroup(F); G := F / List(rels, r -> Wd(F, r));
  hom := GroupHomomorphismByImages(F, G, gF, GeneratorsOfGroup(G)); bad := Filtered(pieces, pc -> not (pc.m = 2 and pc.expsum = 2));
  Cocycle := MakeCocycle(F); paths := []; entry := []; done := [];
  repeat
    pos := First([1..Length(bad)], i -> not i in done and ForAny(bad[i].S, s -> IsBound(entry[s]) or s = j0));
    if pos = fail then break; fi; pc := bad[pos]; Add(done, pos);
    jp := First(pc.S, s -> s = j0 or IsBound(entry[s])); if jp = j0 then word := []; else word := entry[jp]; fi; paths[pos] := word;
    for k in pc.S do if k <> jp and not IsBound(entry[k]) and k <> j0 then
      r := 0; x := jp; repeat r := r + 1; x := braid_perm[pc.braid][x]; until x = k or r > n;
      if x = k then entry[k] := Concatenation(word, List([1..r], q -> pc.braid)); fi; fi; od;
  until false;
  cl := List([1..Length(bad)], i -> Filtered([1..n], j -> Cocycle(paths[i], j)[1] in bad[i].S)); comps := List(cl, c -> Difference(c, [j0]));
  star := ForAll(cl, c -> j0 in c) and Sum(List(comps, Length)) = n - 1 and Length(Union(comps)) = n - 1;
  gens := [];
  for i in [1..Length(bad)] do tw := Cocycle(paths[i], j0); k := Position(bad[i].S, tw[1]);
    Append(gens, List(bad[i].X, xw -> tw[2]*Wd(F, bad[i].v[k])^-1*Wd(F, xw)*Wd(F, bad[i].v[k])*tw[2]^-1)); od;
  tab := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(G), RelatorsOfFpGroup(G), List(gens, w -> UnderlyingElement(Image(hom, w))) : max := limit, silent := true);
  if tab = fail then idx := "limit"; else idx := IndexCosetTab(tab); fi;
  name := file;
  Print("[5.2] ", name, " j0=", j0, " words ", paths, " clusters ", cl, " star ", star, " index in G ", idx, "\n");
  if doquot then
    Lidx := LowIndexSubgroupsFpGroup(G, 6); acts := List(Filtered(Lidx, U -> Index(G, U) > 1), U -> FactorCosetAction(G, U));
    mer := []; mer[j0] := gF[j0]; prev := [];
    for i in done do pc := bad[i]; jp := First(pc.S, s -> IsBound(mer[s])); k := Position(pc.S, jp); v := Wd(F, pc.v[k]);
      cs := LetterRepAssocWord(mer[jp]); z := Wd(F, cs{[1..(Length(cs)-1)/2]}); K := List(pc.X, xw -> (z*v^-1)*Wd(F, xw)*(z*v^-1)^-1);
      for x in K do cs := LetterRepAssocWord(x); rr := cs[(Length(cs)+1)/2]; if not IsBound(mer[rr]) then mer[rr] := x; fi; od;
      tw := Cocycle(paths[i], j0); pos := Position(pc.S, tw[1]);
      imgK := List(pc.X, xw -> tw[2]*Wd(F, pc.v[pos])^-1*Wd(F, xw)*Wd(F, pc.v[pos])*tw[2]^-1); ok := true;
      for rr in acts do img := Group(List(K, w -> Image(rr, Image(hom, w)))); imgprev := Group(Concatenation([()], List(prev, w -> Image(rr, Image(hom, w)))));
        found := ForAny(Elements(imgprev), y -> Group(List(imgK, w -> Image(rr, Image(hom, w)))) = img^y); if not found then ok := false; fi; od;
      Print("[5.2] telescoping: piece braid ", pc.braid, " K_t(tube) = x X_t^ch x^-1, x in previous chain group, in all ", Length(acts), " quotients: ", ok, "\n");
      Append(prev, K); od;
  fi;
end;;

DirectWords := function(file, j0, limit)   # (1.1) with trivial base loops: K_t = v_{j0}^-1 X_t v_{j0} for every bad piece with j0 in S_t
  local F, gF, G, hom, bad, gens, pc, k, tab, idx, names;
  Read(file); F := FreeGroup(n); gF := GeneratorsOfGroup(F); G := F / List(rels, r -> Wd(F, r));
  hom := GroupHomomorphismByImages(F, G, gF, GeneratorsOfGroup(G)); bad := Filtered(pieces, pc -> not (pc.m = 2 and pc.expsum = 2));
  gens := []; names := [];
  for pc in bad do k := Position(pc.S, j0);
    if k = fail then Print("[direct] ", file, " j0=", j0, ": sheet not in cluster of bad piece braid ", pc.braid, " S=", pc.S, " -> no trivial-base-loop word\n"); return fail; fi;
    Append(gens, List(pc.X, xw -> Wd(F, pc.v[k])^-1*Wd(F, xw)*Wd(F, pc.v[k]))); Add(names, [pc.braid, pc.expsum, pc.S]); od;
  Print("[direct] ", file, " j0=", j0, " bad pieces (braid,expsum,S) ", names, " words ", List(gens, LetterRepAssocWord), "\n");
  Print("[direct] every word contains g_j0 as a member of its local group: ", ForAll([1..Length(bad)], i -> gF[j0] in Subgroup(F, gens{[2*i-1, 2*i]})), "\n");
  tab := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(G), RelatorsOfFpGroup(G), List(gens, w -> UnderlyingElement(Image(hom, w))) : max := limit, silent := true);
  if tab = fail then idx := "limit"; else idx := IndexCosetTab(tab); fi;
  Print("[direct] index of <K_t : t bad> in G (coset limit ", limit, "): ", idx, "\n");
  return idx;
end;;
LowIndexProfile := function(file, maxidx)
  local F, G, L, prof, i;
  Read(file); F := FreeGroup(n); G := F / List(rels, r -> Wd(F, r));
  L := LowIndexSubgroupsFpGroup(G, maxidx);
  prof := List([1..maxidx], i -> Number(L, U -> Index(G, U) = i));
  Print("[lowindex] ", file, " gens ", n, " rels ", Length(rels), " AbelianInvariants ", AbelianInvariants(G), " low-index counts (conjugacy classes, index 1..", maxidx, "): ", prof, "\n");
  return prof;
end;;
NormalClosureQuotients := function(fileA, fileB, maxidx)   # evidence only: relators of B trivial in every quotient of A of index <= maxidx and vice versa
  local dat, F, GA, GB, LA, LB, actsA, actsB, okAB, okBA;
  Read(fileA); dat := [n, rels]; Read(fileB); F := FreeGroup(n);
  GA := F / List(dat[2], r -> Wd(F, r)); GB := F / List(rels, r -> Wd(F, r));
  LA := LowIndexSubgroupsFpGroup(GA, maxidx); actsA := List(LA, U -> FactorCosetAction(GA, U));
  LB := LowIndexSubgroupsFpGroup(GB, maxidx); actsB := List(LB, U -> FactorCosetAction(GB, U));
  okAB := ForAll(actsA, a -> ForAll(rels, r -> IsOne(Image(a, ElementOfFpGroup(FamilyObj(One(GA)), Wd(F, r))))));
  okBA := ForAll(actsB, b -> ForAll(dat[2], r -> IsOne(Image(b, ElementOfFpGroup(FamilyObj(One(GB)), Wd(F, r))))));
  Print("[closure-evidence] ", fileB, " relators trivial in all ", Length(actsA), " quotients (index<=", maxidx, ") of ", fileA, ": ", okAB, "; converse: ", okBA, "\n");
end;;
BadOnlyChain := function(file, j0, limit, maxidx)   # 5.2 chain system restricted to the bad pieces (expsum >= 3), fold pieces (expsum 1) excluded; negative control
  local F, gF, G, hom, bad, Cocycle, paths, entry, done, pos, pc, jp, word, k, r, x, i, tw, gens, tab, idx, cl, Lidx, acts, imgs, trans, proper;
  Read(file); F := FreeGroup(n); gF := GeneratorsOfGroup(F); G := F / List(rels, r -> Wd(F, r));
  hom := GroupHomomorphismByImages(F, G, gF, GeneratorsOfGroup(G)); bad := Filtered(pieces, pc -> pc.expsum >= 3);
  Cocycle := MakeCocycle(F); paths := []; entry := []; done := [];
  repeat
    pos := First([1..Length(bad)], i -> not i in done and ForAny(bad[i].S, s -> IsBound(entry[s]) or s = j0));
    if pos = fail then break; fi; pc := bad[pos]; Add(done, pos);
    jp := First(pc.S, s -> s = j0 or IsBound(entry[s])); if jp = j0 then word := []; else word := entry[jp]; fi; paths[pos] := word;
    for k in pc.S do if k <> jp and not IsBound(entry[k]) and k <> j0 then
      r := 0; x := jp; repeat r := r + 1; x := braid_perm[pc.braid][x]; until x = k or r > n;
      if x = k then entry[k] := Concatenation(word, List([1..r], q -> pc.braid)); fi; fi; od;
  until false;
  if Length(done) < Length(bad) then Print("[badonly] ", file, " j0=", j0, ": only ", Length(done), " of ", Length(bad), " bad pieces reachable through bad clusters\n"); fi;
  if Length(done) = 0 then return fail; fi;
  cl := List(done, i -> Filtered([1..n], j -> Cocycle(paths[i], j)[1] in bad[i].S));
  gens := [];
  for i in done do tw := Cocycle(paths[i], j0); k := Position(bad[i].S, tw[1]);
    Append(gens, List(bad[i].X, xw -> tw[2]*Wd(F, bad[i].v[k])^-1*Wd(F, xw)*Wd(F, bad[i].v[k])*tw[2]^-1)); od;
  tab := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(G), RelatorsOfFpGroup(G), List(gens, w -> UnderlyingElement(Image(hom, w))) : max := limit, silent := true);
  if tab = fail then idx := "limit"; else idx := IndexCosetTab(tab); fi;
  Lidx := LowIndexSubgroupsFpGroup(G, maxidx); acts := List(Filtered(Lidx, U -> Index(G, U) > 1), U -> FactorCosetAction(G, U));
  trans := List(acts, a -> IsTransitive(Group(Concatenation([()], List(gens, w -> Image(a, Image(hom, w))))), [1..NrMovedPoints(Image(a))]));
  proper := Positions(trans, false);
  Print("[badonly] ", file, " j0=", j0, " bad pieces (braid,expsum) ", List(bad, pc -> [pc.braid, pc.expsum]), " words ", paths, " clusters ", cl, " index in G (limit ", limit, "): ", idx,
        "; intransitive in ", Length(proper), " of ", Length(acts), " transitive actions of index <= ", maxidx, " (degrees ", List(proper, i -> NrMovedPoints(Image(acts[i]))), ")\n");
end;;
