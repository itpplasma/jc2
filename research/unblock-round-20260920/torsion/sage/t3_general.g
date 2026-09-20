# T3 Seifert test for covers of B_k (dual-of-graph curve of type (k-1,k), link at infinity T(k-1,k)).
# y = s1 s2 ... s(k-1) (y^k = Delta^2), x = y s1 (x^(k-1) = Delta^2), sigma = s1 = y^-1 x, fibre h = x^(k-1), rs = (k-1)k.
SizeScreen([4000,24]);; Read(Concatenation("G_", name, ".g"));; k := Length(GeneratorsOfGroup(G)) + 1;; rs := (k-1)*k;;
subs := LowIndexSubgroupsFpGroup(G, mumax);; nfix := 0;; ns3 := 0;;
for H in subs do mu := Index(G, H); if mu < 2 then continue; fi;
  act := FactorCosetAction(G, H); gens := List(GeneratorsOfGroup(G), g -> Image(act, g)); pa := gens[1];
  if Number([1..mu], s -> s^pa = s) = 0 then continue; fi; nfix := nfix + 1;
  Om := [1..mu]; y := Product(gens); x := y*pa; D2 := y^k; N := Order(D2); base := Orbits(Group(D2), Om); D := Length(base);
  ind := function(g) return PermList(List(base, o -> Position(base, First(base, b -> o[1]^g in b)))); end;
  xb := ind(x); yb := ind(y); sb := ind(pa);
  nr := Length(Orbits(Group(xb), [1..D])); ns := Length(Orbits(Group(yb), [1..D])); tb := Length(Orbits(Group(sb), [1..D]));
  genus := (2 - (nr + ns - D + tb))/2; exc := [];
  for o in Orbits(Group(xb), [1..D]) do if Length(o) < k-1 then Add(exc, (k-1)/Length(o)); fi; od;
  for o in Orbits(Group(yb), [1..D]) do if Length(o) < k then Add(exc, k/Length(o)); fi; od;
  lam := D2 * pa^-rs; missexc := [];
  for o in Orbits(Group(pa, lam), Om) do if o[1]^pa = o[1] then continue; fi;
    cf := Order(RestrictedPerm(D2, o)); cl := Order(RestrictedPerm(lam, o)); ordr := cf*cl*rs/Length(o); if ordr <> 1 then Add(missexc, ordr); fi; od;
  allexc := Concatenation(exc, missexc); ok := (genus = 0) and (Length(allexc) <= 2) and (Length(allexc) < 2 or Gcd(allexc[1], allexc[2]) = 1);
  if ok then ns3 := ns3 + 1; fi;
  Print(name, " mu=", mu, " N=", N, " genus=", genus, " exc=", allexc, " S3-compatible=", ok, "\n");
od; Print(name, " index<=", mumax, ": ", nfix, " covers with a fixed sheet; T3 compatible with S3: ", ns3, "\n");
