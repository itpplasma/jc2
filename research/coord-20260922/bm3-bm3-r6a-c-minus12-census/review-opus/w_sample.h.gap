F:=FreeGroup(3);; x1:=F.1;; x2:=F.2;; x3:=F.3;;
ok:=true;; if LetterRepAssocWord(x1*x3^-1*x1^-1*x3^-1*x1*x3)<>[1, -3, -1, -3, 1, 3] then ok:=false; fi;
if LetterRepAssocWord(x3^-1*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2)<>[-3, -2, 1, 2, 3, -2, -1, 2] then ok:=false; fi;
if LetterRepAssocWord((x2^-1*x1^-1)^2*x2^-1*(x1*x2)^2*x1)<>[-2, -1, -2, -1, -2, 1, 2, 1, 2, 1] then ok:=false; fi;
if LetterRepAssocWord(x1*x2^2*x3^-1*x2^-2*x1^-1*x3^-1*x2^-1*x1^2*x2*x1*x2^-1*x1^-2*x2*x3)<>[1, 2, 2, -3, -2, -2, -1, -3, -2, 1, 1, 2, 1, -2, -1, -1, 2, 3] then ok:=false; fi;
Print("parse-agrees-with-GAP ", ok, "\n"); QUIT;
