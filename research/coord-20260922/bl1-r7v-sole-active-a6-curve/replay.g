# bl1 GAP replay of the survivor count (independent rep search on the Sage relators).
Read(Concatenation("survivor_rels_", SURV, ".g"));
L := AsList(ConjugacyClass(SymmetricGroup(6),(1,2,3)));;
ev := function(w,T) local r,l; r:=(); for l in w do if l>0 then r:=r*T[l]; else r:=r*T[-l]^-1; fi; od; return r; end;;
cnt := 0;; imgs := [];;
for a in L do for b in L do for c in L do
  if ForAll(rels, w -> ev(w,[a,b,c])=()) and IsTransitive(Group(a,b,c),[1..6]) then
    cnt := cnt+1; AddSet(imgs, Size(Group(a,b,c))); fi;
od; od; od;
Print("SURV ", SURV, " reps ", cnt, " image orders ", imgs, "\n");
QUIT;
