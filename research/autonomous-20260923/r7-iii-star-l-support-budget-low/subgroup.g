F:=FreeGroup("a","b");;a:=F.1;;b:=F.2;;G:=F/[a*b*a*b^-1*a^-1*b^-1];;a:=G.1;;b:=G.2;;
U:=Subgroup(G,[b,a*b^-1*a*b*a^-1]);;
Print("INDEX ",Index(G,U),"\n");QUIT;
