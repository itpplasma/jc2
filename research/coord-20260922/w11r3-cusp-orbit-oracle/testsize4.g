F:=FreeGroup("a","b");;
Q := F/[F.1^2,F.2^3,(F.1*F.2)^7];
ct := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(Q), RelatorsOfFpGroup(Q), [] : max := 5000);
Print("ct=",ct,"\n");
QUIT;
