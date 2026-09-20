F := FreeGroup(6);;
rels := [];;
for i in [1..5] do Add(rels, F.(i)*F.(i+1)*F.(i)*(F.(i+1)*F.(i)*F.(i+1))^-1); od;
for i in [1..6] do for j in [i+2..6] do Add(rels, Comm(F.(i), F.(j))); od; od;
G := F/rels;;
