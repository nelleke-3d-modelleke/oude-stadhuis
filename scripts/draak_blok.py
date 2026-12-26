"""Vervangt na buurt.py de blokjes van Hotel De Draak (3DBAG) in lokaal/buurt.npz door de hoofdvormen uit ons eigen model hotel-de-draak:
gevels met vensters, lijsten, balkon, portiek en daken. Zonder kleur, draak, letters, vlaggen of sierwerk: het blijft een grijs buurpand.
Gebruik: python3 draak_blok.py [map van hotel-de-draak]"""
import json,math,os,re,sys,numpy as np
R=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1] if len(sys.argv)>1 else R+'/../../hotel-de-draak'
Z=np.load(S+'/renders/scene.npz'); K=json.load(open(S+'/scripts/lokaal/plek.json')); B=json.load(open(R+'/lokaal/buurt_3dbag.json')); Q=dict(np.load(R+'/lokaal/buurt.npz')); META=json.loads(str(Z['meta']))
NIET=re.compile(r'Vlag|[Nn]aam|spots|guirlandes|deurgrepen|bordjes|loodstrip|Loodstrip|stiften|tanden|tong|spits op|lamp|vergulde|verguld|regenpijp|Hemelwater|roeden|naden|felsen|- (witbak|zij|kerk|panr|lei)\d$'); MAX=6000      # losse stenen, pannen en versiering niet
H=math.radians(11.98); c,s=math.cos(H),math.sin(H); dx,dy=K['O'][0]-78568.6,K['O'][1]-390093.6; dz=K['N']-8.6      # naar de assen van lokaal/lok.py
T,k,L_=[],[],[]
for i,m in enumerate(META):
    f=Z['f%d'%i]; n_=len(f)*len(Z['m%d'%i]); L_.append((n_,m[0],m[1]))
    if m[0].startswith(('Stoep','Bestrating')) or NIET.search(m[0]) or n_>MAX: continue
    for M in Z['m%d'%i]:
        p=(Z['v%d'%i].astype(float)@M[:3,:3].T+M[:3,3])/1000; x,y=p[:,0]+dx,p[:,1]+dy; t=np.c_[x*c+y*s,-x*s+y*c,p[:,2]+dz][f]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); L=np.linalg.norm(n,axis=1); g=L>1e-7; t,n,L=t[g],n[g],L[g]
        T.append(t); k.append(np.where(n[:,2]/L>.96,2,1) if re.search(r'dakvlak|dakleer|kap$| dak$',m[0]) else np.zeros(len(t),int))
if '--lijst' in sys.argv: [print(*l) for l in sorted(L_)[::-1]]; sys.exit()
T=np.concatenate(T).astype(np.float32); k=np.concatenate(k); ids=[n for n,o in enumerate(B) if any(p in o['id'] for p in K['panden'])]; h=~np.isin(Q['i'],ids); assert len(ids)==2 and (~h).any(),'al vervangen? draai eerst buurt.py'
np.savez_compressed(R+'/lokaal/buurt.npz',t=np.concatenate([Q['t'][h],T]),k=np.concatenate([Q['k'][h],k]).astype(np.uint8),i=np.concatenate([Q['i'][h],np.full(len(T),ids[0])]).astype(np.uint16)); print('De Draak:',(~h).sum(),'driehoeken eruit,',len(T),'erin; van',T.min((0,1)).round(1),'tot',T.max((0,1)).round(1))
