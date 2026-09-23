# Oracle for Lemma U' and for the tangency bridge (independent of the proof's text).
# (1) B3 x B3: every transitive action with both factors nontrivial has a point moved by a meridian of each factor.
# (2) G_tan (Sage ZvK, tangent pair): count transitive actions where the component normal closures do NOT commute.
F:=FreeGroup("a","b","c","d");; AssignGeneratorVariables(F);;
P:=F/[a*b*a*(b*a*b)^-1, c*d*c*(d*c*d)^-1, Comm(a,c),Comm(a,d),Comm(b,c),Comm(b,d)];;
bad:=0;; tot:=0;;
for H in LowIndexSubgroupsFpGroup(P, 7) do
  hom:=FactorCosetAction(P,H); g:=List(GeneratorsOfGroup(P),x->Image(hom,x));
  if g[1]<>() and g[3]<>() then tot:=tot+1;
    if Intersection(MovedPoints(g[1]),MovedPoints(g[3]))=[] then bad:=bad+1; fi; fi;
od;
Print("B3xB3 index<=7: both-nontrivial actions ",tot,", with disjoint meridian supports ",bad,"\n");
Read("pi1_tangent.gap");
ntot:=0;; ncomm:=0;; nbad:=0;;
for H in LowIndexSubgroupsFpGroup(G, 6) do
  hom:=FactorCosetAction(G,H); g:=List(GeneratorsOfGroup(G),x->Image(hom,x));
  # comp[1] = C1 meridian generators x0,x3 -> g[1],g[4]; comp[2] = C2: x1,x2 -> g[2],g[3]
  H1:=NormalClosure(Image(hom),Group(g[1])); H2:=NormalClosure(Image(hom),Group(g[2]));
  if g[1]<>() and g[2]<>() then ntot:=ntot+1;
    if ForAll(GeneratorsOfGroup(H1),s->ForAll(GeneratorsOfGroup(H2),r->s*r=r*s)) then ncomm:=ncomm+1;
      if Intersection(MovedPoints(g[1]),MovedPoints(g[2]))=[] then nbad:=nbad+1; fi; fi; fi;
od;
Print("G_tan index<=6: both-nontrivial ",ntot,", closures commute ",ncomm,", commuting with disjoint x0,x1 supports ",nbad,"\n");
QUIT;
