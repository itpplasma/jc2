x := (1,2,3,4,5);
y := (1,2)(3,4,5);
Print("ord x=", Order(x), " ord y=", Order(y), "\n");
Print("x^5=", x^5, " y^6=", y^6, "\n");
S := Group(x,y);
Print("|S|=", Size(S), " abelian? ", IsAbelian(S), "\n");
Print("commute xy=yx? ", x*y=y*x, "\n");
QUIT;
