F:=FreeGroup(3);; x0:=F.1;; x3:=F.2;; x4:=F.3;;
ok:=true;; if LetterRepAssocWord(x0*x4*x0^-1*x4^-1*x0^-1*x4)<>[1, 3, -1, -3, -1, 3] then ok:=false; fi;
if LetterRepAssocWord((x4*x3)^2*(x4^-1*x3^-1)^2*x4^-1*x3)<>[3, 2, 3, 2, -3, -2, -3, -2, -3, 2] then ok:=false; fi;
if LetterRepAssocWord(x3*x4*x3^-1*x4^-1*x3^-1*x0^-1*x3*x4*x3*x4^-1*x3^-1*x0)<>[2, 3, -2, -3, -2, -1, 2, 3, 2, -3, -2, 1] then ok:=false; fi;
if LetterRepAssocWord(x4*x0*x4^-1*x3*x4*x3^-1*x4*x0^-1*x4^-1*x3*x4^-1*x3^-1)<>[3, 1, -3, 2, 3, -2, 3, -1, -3, 2, -3, -2] then ok:=false; fi;
Print("parse-agrees-with-GAP ", ok, "\n"); QUIT;
