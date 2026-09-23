for presfile in ["pres_L5_x.g","pres_L7_x.g","pres_L8_x.g"] do
  Read(presfile);;
  rels := RelatorsOfFpGroup(G);;
  Print("### ", presfile, "\n");
  for r in rels do
    Print(ExtRepOfObj(r), "\n");
  od;
od;
QUIT;
