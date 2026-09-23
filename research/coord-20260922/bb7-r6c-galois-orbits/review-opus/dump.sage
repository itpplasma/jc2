import pickle,sys
pts,cof=load(sys.argv[1]); pickle.dump((pts,cof),open(sys.argv[2],'wb'))
