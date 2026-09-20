# B4 *_Z B4 amalgamated over the central full twist (abc)^4 = (def)^4
F := FreeGroup(6);; br := function(x,y) return x*y*x*(y*x*y)^-1; end;;
rels := [ br(F.1,F.2), br(F.2,F.3), Comm(F.1,F.3), br(F.4,F.5), br(F.5,F.6), Comm(F.4,F.6), (F.1*F.2*F.3)^4*((F.4*F.5*F.6)^4)^-1 ];;
G := F/rels;;
