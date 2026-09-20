F := FreeGroup(3);;
rels := [];;
for i in [1..2] do Add(rels, F.(i)*F.(i+1)*F.(i)*(F.(i+1)*F.(i)*F.(i+1))^-1); od;
for i in [1..3] do for j in [i+2..3] do Add(rels, Comm(F.(i), F.(j))); od; od;
G := F/rels;;
