"""lokale assen: x langs de voorgevel aan de Grote Markt (oost), y naar achter (noord); oorsprong = westhoek voorgevel (De Olifant)"""
import numpy as np,json,math,os
P=os.path.dirname(os.path.abspath(__file__)); a,b,e,h=json.load(open(P+'/bbox.json')); D=np.load(P+'/dsm.npy'); T=np.load(P+'/dtm.npy')
HOEK=math.radians(11.98); O=(78568.6,390093.6); c,s=math.cos(HOEK),math.sin(HOEK)
def rd(x,y): return O[0]+x*c-y*s,O[1]+x*s+y*c
def lok(X,Y): X=np.asarray(X)-O[0]; Y=np.asarray(Y)-O[1]; return X*c+Y*s,-X*s+Y*c
def _v(A,x,y):
    X,Y=rd(np.asarray(x,float),np.asarray(y,float)); i=np.clip(((h-Y)*2).astype(int),0,A.shape[0]-1); j=np.clip(((X-a)*2).astype(int),0,A.shape[1]-1); return A[i,j]
def H(x,y): return _v(D,x,y)
def HT(x,y): return _v(T,x,y)
