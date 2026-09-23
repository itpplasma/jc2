# GAP audit: does the raw first/last cusp pair from Sage's q-image frame
# generate the full action?  A failure is only a frame-transport control;
# the reviewed marked theorem may use a different frame.
Read("/home/ert/proj/jc2/research/coord-20260922/existential-generation/scan.g");
for TAG in ["qn1","qn2","qn3","qn4","qn5"] do
  Read(Concatenation(TAG,".g"));
  iso := IsomorphismSimplifiedFpGroup(G);;
  G2 := Range(iso);;
  gimg := List(GeneratorsOfGroup(G), x -> Image(iso, x));;
  subs := LowIndexSubgroupsFpGroup(G2, 7);;
  img := function(w, perms) return MappedWord(w, GeneratorsOfGroup(F), perms); end;;
  # Odd positive half-twist powers are the endpoint cusps for these qn tests.
  cusp_ids := Filtered([1..Length(EVTS)], i ->
    Length(EVTS[i][2]) > 1 and Length(EVTS[i][2]) mod 2 = 1);
  Print(TAG," cusp event ids: ",cusp_ids,"\n");
  found := false;;
  for H0 in subs do
    mu := Index(G2,H0);;
    if mu = 1 then continue; fi;
    hom := FactorCosetAction(G2,H0);;
    perms := List(gimg, x -> Image(hom,x));;
    cusp_gens := [];;
    for i in cusp_ids do
      Append(cusp_gens,List(EVTS[i][3],w -> img(w,perms)));
    od;
    orb := Orbits(Group(cusp_gens),[1..mu]);;
    if Length(orb) > 1 then
      Print("  mu=",mu," cusp-orbits=",List(orb,Length),"\n");
      found := true;; break;
    fi;
  od;
  if not found then Print("  no low-index raw-frame failure through 7\n"); fi;
od;
QUIT;
