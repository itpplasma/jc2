F:=FreeGroup("a","b");;
Q := F/[F.1^2,F.2^3,(F.1*F.2)^7];
Print(Size(Q),"\n");
QUIT;
