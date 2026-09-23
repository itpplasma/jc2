# Transitive actions of B_3=<x0,x1|x1x0x1=x0x1x0> of degree 2..9 (conjugacy classes of
# subgroups of index n). At c=0 both x0,x1 are local meridians of the cusp, so the local
# group is the whole image; a sheet over the cusp needs a common fixed point.
F:=FreeGroup("x0","x1");; x0:=F.1;; x1:=F.2;;
G:=F/[x1*x0*x1*(x0*x1*x0)^-1];;
L:=LowIndexSubgroupsFpGroup(G,9);;
cnt:=List([1..9],i->0);; fix:=List([1..9],i->0);; cyc:=[];;
for H in L do
  n:=Index(G,H); cnt[n]:=cnt[n]+1;
  hom:=FactorCosetAction(G,H); a:=Image(hom,G.1); b:=Image(hom,G.2);
  if n>=2 and ForAny([1..n],i->i^a=i and i^b=i) then fix[n]:=fix[n]+1; fi;
  if n=9 then Add(cyc,CycleLengths(a,[1..9])); fi;
od;
Print("classes by index 1..9: ",cnt,"\n");
Print("index>=2 classes with a common fixed point of <x0,x1>: ",fix,"\n");
Print("mu=9 meridian cycle types (sorted, multiplicity): ",Collected(List(cyc,c->SortedList(c))),"\n");
QUIT;
