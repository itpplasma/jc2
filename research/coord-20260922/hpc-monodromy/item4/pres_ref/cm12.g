# c=-12 reference (bm3-r6a-c-minus12-census/gap_cF_logged.g, sample (1/2,-3,-33/4), IPWS census):
# expected class counts by index 1..9 = [1,1,1,1,2,2,1,1,1]; the index-9 class is normal, image C9.
F := FreeGroup(3);; x1:=F.1;; x2:=F.2;; x3:=F.3;;
rels := [ x1*x3^-1*x1^-1*x3^-1*x1*x3, x3^-1*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2,
  (x2^-1*x1^-1)^2*x2^-1*(x1*x2)^2*x1,
  x1*x2^2*x3^-1*x2^-2*x1^-1*x3^-1*x2^-1*x1^2*x2*x1*x2^-1*x1^-2*x2*x3 ];;
G := F/rels;; strandC := [1,2,3];; strandD := [];; LOC := [];;
