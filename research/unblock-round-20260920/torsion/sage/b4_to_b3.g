# For every subgroup class H of B_4 of index <= mumax containing a half twist: index in B_3 of the image of H under B_4 -> B_3 (s1, s3 -> a; s2 -> b)
SizeScreen([4000, 24]);;
Read("G_B4.g");; B4 := G;;
F3 := FreeGroup(2);; B3 := F3 / [ F3.1*F3.2*F3.1*(F3.2*F3.1*F3.2)^-1 ];;
q := GroupHomomorphismByImages(B4, B3, GeneratorsOfGroup(B4), [B3.1, B3.2, B3.1]);;
subs := LowIndexSubgroupsFpGroup(B4, mumax);;
m := B4.1;; nfull := 0;; nprop := 0;;
for H in subs do
  mu := Index(B4, H); if mu < 2 then continue; fi;
  act := FactorCosetAction(B4, H);; pm := Image(act, m);;
  if ForAll([1..mu], s -> s^pm <> s) then continue; fi;
  Hb := Subgroup(B3, List(GeneratorsOfGroup(H), h -> Image(q, h)));;
  ind := Index(B3, Hb);;
  if ind = 1 then nfull := nfull + 1; else nprop := nprop + 1; fi;
  Print("B4 mu=", mu, " cyc=", CycleStructurePerm(pm), " [B3 : image of H] = ", ind, "\n");
od;
Print("B4 subgroups with a half twist to index ", mumax, ": image proper in B3 for ", nprop, ", image = B3 for ", nfull, "\n");
QUIT;
