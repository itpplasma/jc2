# Keller filter on transitive rho of degree <= MAXMU for a LOC-annotated ZvK presentation.
# K0 both meridians nontrivial; K1 every node orbit is cyclic under exactly one local meridian;
# K2 on every cusp orbit the nontrivial cycles of one local meridian have equal length m_O (excess |O|-m_O);
# K3 budget supp(a)+supp(b)+sum excess <= mu-1. T1 (report): torsion in H_1 of the point stabiliser.
Supp := g -> Length(MovedPoints(g));
Filt := function(fn, maxmu)
  local iso, Hs, L, U, hom, mu, im, a, b, ok1, ok2, ex, l, g, h, O, orbs, cyc, lens, cnt, surv, gens, tor, lr;
  Read(fn); gens:=GeneratorsOfGroup(G); iso:=IsomorphismSimplifiedFpGroup(G); Hs:=Range(iso);
  L := LowIndexSubgroupsFpGroup(Hs, maxmu);
  cnt := [0,0,0,0,0,0]; surv := [];
  for U in L do
    mu := Index(Hs,U); if mu = 1 then continue; fi;
    hom := FactorCosetAction(Hs,U); im := List(gens, x->Image(hom,Image(iso,x)));
    a := im[strandC[1]]; b := im[strandD[1]]; cnt[1] := cnt[1]+1;
    lr := true;  # local relation sanity check
    for l in LOC do
      g := MappedWord(l[2],GeneratorsOfGroup(F),im); h := MappedWord(l[3],GeneratorsOfGroup(F),im);
      if l[1]=1 and g<>h then lr:=false; fi;
      if l[1]=2 and g*h<>h*g then lr:=false; fi;
      if l[1]=3 and g*h*g<>h*g*h then lr:=false; fi;
    od;
    if not lr then Print("LOCAL RELATION FAILS ", fn, "\n"); fi;
    if a = () or b = () then continue; fi; cnt[2] := cnt[2]+1;
    ok1 := true; ok2 := true; ex := 0;
    for l in LOC do
      g := MappedWord(l[2],GeneratorsOfGroup(F),im); h := MappedWord(l[3],GeneratorsOfGroup(F),im);
      orbs := Filtered(Orbits(Group(g,h),[1..mu]), o->Length(o)>1);
      for O in orbs do
        if l[1]=2 and l[4]<>l[5] then
          if not ((ForAll(O,p->p^g=p) and Length(Cycles(h,O))=1) or (ForAll(O,p->p^h=p) and Length(Cycles(g,O))=1)) then ok1:=false; fi;
        elif l[1]=3 then
          lens := Set(Filtered(List(Cycles(g,O),Length), k->k>1));
          if Length(lens)<>1 then ok2:=false; else ex := ex + Length(O) - lens[1]; fi;
        fi;
      od;
    od;
    if not ok1 then continue; fi; cnt[3] := cnt[3]+1;
    if not ok2 then continue; fi; cnt[4] := cnt[4]+1;
    if Supp(a)+Supp(b)+ex > mu-1 then Print("  K2-pass K3-fail mu=",mu," a=",CycleLengths(a,[1..mu])," b=",CycleLengths(b,[1..mu])," excess>=",ex," |G|=",Size(Group(im)),"\n"); continue; fi; cnt[5] := cnt[5]+1;
    tor := Filtered(AbelianInvariants(U), k->k<>0);
    if tor = [] then cnt[6] := cnt[6]+1; fi;
    Add(surv, [mu, CycleLengths(a,[1..mu]), CycleLengths(b,[1..mu]), ex, tor, Size(Group(im))]);
  od;
  Print(fn, " maxmu ", maxmu, " counts [all, K0, K1, K2, K3, T1-torsionfree] ", cnt, "\n");
  for l in surv do Print("  survivor ", l, "\n"); od;
end;
