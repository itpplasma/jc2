F := FreeGroup(3);; x0:=F.1;; x2:=F.2;; x3:=F.3;;
rels := [ x0^-1*x3*x0*x3^-1,
  x3*x2^-1*x3^-1*x2^-1*x0^-1*x2*x0*x2*x3*x2*x3^-1*x2^-1,
  (x0*x2*x3)^2*x2*(x3^-1*x2^-1)^2*x0^-1*x3^-1*x2^-1,
  x0^-1*x2*x3*x2*x3^-1*x2^-1*x0*x2*x3*x2*x0^-1*x2^-1*x3^-1*x2^-1 ];;
G := F/rels;;
for i in [1..NrTransitiveGroups(9)] do
  T := TransitiveGroup(9,i);
  q := GQuotients(G, T);
  if Length(q) > 0 then Print("T(9,",i,") size ",Size(T)," epis(up to Aut): ",Length(q),"\n"); fi; Print("  checked ",i," t=",Runtime(),"\n");
od;
Print("done ", Runtime(), "ms\n");
QUIT;
