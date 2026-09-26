# Reviewer GAP check on the reviewer's own words (own_*.g): index of the local subgroup at P0,
# local-relation sanity (node commute, tangency equal) in all transitive quotients <= NMAX,
# low-index profile, and OB census.
Read(INFILE);
x := GeneratorsOfGroup(F);
W := t -> Product(List(t, k -> x[AbsInt(k)]^SignInt(k)), One(F));
G := F / List(rels, W); g := GeneratorsOfGroup(G);
Wg := t -> MappedWord(W(t), x, g);
P0 := First(loc, L -> L[3]);
Print("P0 curves ", P0[1], " index <local loops at P0> = ", Index(G, Subgroup(G, List(P0[2], Wg))), "\n");
Print("abelianization ", AbelianInvariants(G), "\n");
subs := LowIndexSubgroupsFpGroup(G, NMAX);
prof := List([1..NMAX], m -> Number(subs, H -> Index(G, H) = m));
Print("low-index profile ", prof, "\n");
disj := function(ps) local i,j; for i in [1..Length(ps)] do for j in [i+1..Length(ps)] do
  if Intersection(MovedPoints(ps[i]), MovedPoints(ps[j])) <> [] then return false; fi; od; od; return true; end;
bad := 0; cnt := List([1..NMAX], m -> [0,0,0,0]);
for H in subs do
  m := Index(G, H); hom := FactorCosetAction(G, H);
  im := List(g, a -> Image(hom, a)); ev := t -> MappedWord(W(t), x, im);
  for L in loc do
    ps := List(L[2], ev);
    if Length(ps) = 2 and L[1][1] = L[1][2] then
      # tangency (equal) or node (commute): both must commute; record
      if Comm(ps[1], ps[2]) <> () then bad := bad + 1; fi;
    fi;
  od;
  obP0 := disj(List(P0[2], ev));
  obnode := disj(List(loc[NODE][2], ev));
  for T in TANG do if ev(loc[T][2][1]) <> ev(loc[T][2][2]) then bad := bad + 1; fi; od;
  c := cnt[m]; c[1] := c[1] + 1; if obP0 then c[2] := c[2] + 1; fi; if obnode then c[3] := c[3] + 1; fi;
  if obP0 and obnode then c[4] := c[4] + 1; fi;
od;
Print("local-relation failures (node commute, tangency equal) in quotients: ", bad, "\n");
Print("per mu [all, OB at P0, OB at the free node loc[NODE], both]:\n");
for m in [1..NMAX] do Print(m, " : ", cnt[m], "\n"); od;
QUIT;
