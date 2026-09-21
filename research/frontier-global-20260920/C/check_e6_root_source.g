Read("/home/ert/proj/jc2/research/unblock-round-20260920/torsion/sage/G_e6_cusp45_full.g");;
a:=F.1;; b:=F.2;; c:=F.3;; d:=F.4;; P:=a*b*c;; h:=P^-1*a*P;;
expected:=[
 d^-1*h*d*h*d^-1*h^-1,
 d^-1*P^-1*b*P*d*P^-1*b^-1*P,
 d^-1*P^-1*c*P*d*P^-1*c^-1*P,
 c*P*b^-1*P^-1,
 P*a*P^-1*b^-1
];;
if rels<>expected then Error("Original relator decomposition failed"); fi;
Print("Original five GAP relators match the stated free-word decomposition.\n");

# Independent permutation evaluation of the exact negative control.
u:=(1,2,3);; v:=(1,2,4,5);;
aa:=u*v^-1;; bb:=v*aa*v^-1;; cc:=v^2*aa*v^-2;; dd:=();;
images:=[aa,bb,cc,dd];;
values:=List(rels,w->MappedWord(w,[a,b,c,d],images));;
if values[2]<>One(aa) or values[3]<>One(aa) or
   values[4]<>One(aa) or values[5]<>One(aa) or values[1]=One(aa) then
  Error("Negative control does not isolate the last braid relation");
fi;
if aa*cc=cc*aa then Error("Negative control has accidental ac commutation"); fi;
Print("Independent GAP negative control: source relators 2--5 hold; 1 fails; ac!=ca.\n");
QUIT;
