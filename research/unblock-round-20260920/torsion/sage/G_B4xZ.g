F := FreeGroup(4);;
rels := [ F.1*F.2*F.1*(F.2*F.1*F.2)^-1, F.2*F.3*F.2*(F.3*F.2*F.3)^-1, Comm(F.1,F.3), Comm(F.1,F.4), Comm(F.2,F.4), Comm(F.3,F.4) ];;
G := F/rels;;
