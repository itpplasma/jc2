name := NAME_PLACEHOLDER;;
Read(Concatenation("pres_", name, ".g"));;
ff := f / relators;;
m0 := GeneratorsOfGroup(ff)[1];;
nt := NrTransitiveGroups(10);;
Print(name, " ngens=", ngens, " nt=", nt, "\n");
sidx := 0;; aidx := 0;;
for i in [1..nt] do
  G := TransitiveGroup(10,i);;
  if Size(G) = 3628800 then sidx := i; fi;
  if Size(G) = 1814400 then aidx := i; fi;
od;
rest := Filtered([1..nt], i -> i<>sidx and i<>aidx);;
seq := Concatenation(rest, [sidx,aidx]);;
found := [];;
for i in seq do
  G := TransitiveGroup(10,i);;
  t := Runtime();;
  quo := GQuotients(ff, G);;
  dt := Runtime()-t;;
  Print("i=",i," |G|=",Size(G)," #quot=",Length(quo)," time=",dt,"ms\n");
  for phi in quo do
    mg := Image(phi, m0);;
    nmoved := NrMovedPoints(mg);;
    cs := CycleStructurePerm(mg);;
    if nmoved = 5 then
      Add(found, [i, Size(G), cs]);
      Print("  EDGE CANDIDATE i=",i," moved=",nmoved," cyc=",cs,"\n");
    fi;
  od;
od;
Print("DONE ", name, " found=", Length(found), "\n");
Print(found, "\n");
QUIT;
