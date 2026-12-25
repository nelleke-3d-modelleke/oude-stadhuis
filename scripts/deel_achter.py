"""Vervolg van bouw_stadhuis.py: poorthuis De Olifant, daken, achterbouw, binnenplaats, oostvleugel, poort en terrein. Wordt daar met exec ingelezen."""
ZB=0.
def vlak(A,B):                                   # als in bekleding.py, met grondpeil ZB (m): binnenplaats ligt 0,7 lager [L]
    dx,dy=B[0]-A[0],B[1]-A[1]; L=math.hypot(dx,dy); n=(dy/L,-dx/L,0); return plaats(n,A[0]*1000,A[1]*1000,ZB*1000),L*1000,n
VENSTER=VENSTER+('W','Q','W3','D','DB'); _venster=venster
def venster(ty,w,h):
    """W = wit schuif/stolpraam, W3 = drielichts, Q = stalen raam, D = witte deuromlijsting met donkere deur, DB = boogpoortje; oorsprong midden onder"""
    if ty in('W','W3','Q'):
        k=3 if ty=='W3' else 2; q=[box(-w/2,w/2,70,190,0,h).cut(box(-w/2+70,w/2-70,60,200,70,h-70))]; r=22 if ty!='Q' else 12; kl='wit' if ty!='Q' else 'ijzer'; zk=h*.42 if ty=='W3' else h*.62
        if h>1000: q.append(box(-w/2,w/2,75,185,zk-40,zk+40))
        q+=[box(-w/2+w*i/k-(38 if ty=='W3' else 24),-w/2+w*i/k+(38 if ty=='W3' else 24),85,180,0,h) for i in range(1,k)]+([box(-w/2,w/2,100,170,zk*i/2-r/2,zk*i/2+r/2) for i in(1,)] if ty!='W3' else [box(-w/2,w/2,120,150,h*i/11-5,h*i/11+5) for i in range(1,11)])
        if ty=='Q': q+=[box(-w/2,w/2,110,160,h*i/6-8,h*i/6+8) for i in range(1,6)]+[box(-w/2+w*i/4-8,-w/2+w*i/4+8,110,160,0,h) for i in(1,3)]
        n=max(5,round(w/75)); st=[box(-w/2-60+(w+120)*i/n+4,-w/2-60+(w+120)*(i+1)/n-4,-14,30,h+4,h+215) for i in range(n)]
        return [('kozijn en roeden',comp(q),kl),('glas',box(-w/2+20,w/2-20,140,146,20,h-20),'glaslicht'),('dorpel',box(-w/2-70,w/2+70,-70,190,-75,0),'hardsteen'),('strek',comp(st),'rbak1')]
    if ty=='D': return [('kozijn',box(-w/2,w/2,30,190,0,h).cut(box(-w/2+90,w/2-90,20,200,-10,h-90)),'wit'),('deur',box(-w/2+90,w/2-90,130,175,0,h-90).cut([box(a,b,120,142,c,d) for a,b in((-w/2+190,-40),(40,w/2-190)) for c,d in((200,h*.4),(h*.47,h*.86))]),'deurgroen'),('stoep',box(-w/2-60,w/2+60,-260,60,0,90),'hardsteen')]
    if ty=='DB':
        P=korf(w/2,h,w*.22,0); return [('rollaag',pp(P.buffer(230).difference(P).intersection(sbox(-9e3,h-w*.3,9e3,9e3)),-12,40),'rbak1'),('poort',pp(P,150,200).cut([box(x-6,x+6,140,165,0,h) for x in np.arange(-w/2+90,w/2,110)]),'deurzwart')]
    return _venster(ty,w,h)
def wand(nm,A,B,z0,z1,ops,groep,spek=False,P=None):
    """vlakke bakstenen gevel met openingen in massa nm; z0..z1 of vrije vorm P (mm)"""
    M,L,_=vlak(A,B); P=P or sbox(0,z0*1000,L,z1*1000); g=[]
    for u,z,w,h,ty in ops:
        g.append(mal(korf(w*500,h*1000,w*220,0),u*1000,z*1000) if ty=='DB' else sbox((u-w/2)*1000,z*1000,(u+w/2)*1000,(z+h)*1000)); GAT.setdefault(nm,[]).append(_tr(pp(g[-1],-200,360),M)); UN.setdefault((ty,round(w*1000),round(h*1000)),[]).append((M*schuif(u*1000,0,z*1000),groep))
    bekleed(assen(M),P.difference(shapely.union_all(g)) if g else P,rijen(0,spek),groep); return M,L
# ================================================================ 2. De Olifant [F][H]
GO=G2+'/Gevel Grote Markt'; M2,L2,_=vlak((0.,0.),(7.5,.3)); F=lambda xr:(xr+.55)*.932*1000        # F: plaats uit de rechtgetrokken foto
HO=10050.; gat2=[]; vr2=[]; xp=F(1.99); PO=korf(1900,5150,2150,-50)
gat2.append(pp(mal(PO,xp,0),-300,900)); vr2.append(mal(PO.buffer(300),xp,0))
q=[s.common(box(-3e3,3e3,-400,700,0,9e3)) for s in ringen(PO,[(0,70,130,500),(70,130,50,500),(130,215,95,500),(215,300,-45,400)])]
for e in(-1,1): q.append(pp(LS([(e*640,5385),(e*330,5470),(e*150,5650),(e*70,5850)]).buffer(52),-60,30))
q+=[box(-330,330,-70,40,5830,5930),Part.makeCone(60,210,330,V(0,-30,5560)).common(box(-400,400,-400,30,0,9e3))]+[s for e in(-1,1) for s in(box(min(e*1900,e*2210),max(e*1900,e*2210),-60,300,0,420),box(min(e*1880,e*2220),max(e*1880,e*2220),-75,300,2960,3060))]
NO_=korf(255,6780,255,5930); vr2.append(mal(NO_.buffer(130),xp,0)); gat2.append(pp(mal(NO_,xp,0),-100,300)); q+=[pp(NO_.buffer(130).difference(NO_).intersection(sbox(-900,5930,900,9e3)),-35,60)]
zet('Poort - gelede omlijsting en beeldnis',_tr(comp(q),M2*schuif(xp,0,0)),GO,'grijssteen'); mesh('Beeldje in de nis',maria_staand(760,True),GO,'beeldsteen',[M2*schuif(xp,110,5930)])
w3=[F(x) for x in(2.15,3.72,5.28)]; w2_=[F(x) for x in(5.10,6.68)]
for XX,w,z0,h in((w3,1300,7060,2200),(w2_,1340,4130,1570),(w2_,1220,1690,1650)):
    for x in XX: gat2.append(box(x-w/2,x+w/2,-300,500,z0,z0+h)); vr2.append(sbox(x-w/2,z0,x+w/2,z0+h))
zetkruis('Olifant kruisvenster verdieping',kruis(1300,2200,1260,False,False),[M2*schuif(x,0,7060) for x in w3],GO); zetkruis('Olifant kruisvenster entresol',kruis(1340,1570,950,False,False,'grijssteen'),[M2*schuif(x,0,4130) for x in w2_],GO); zetkruis('Olifant venster begane grond',kruis(1220,1650,900,False,False,'wit'),[M2*schuif(x,0,1690) for x in w2_],GO)
q=[box(a-35,b+35,-35,120,z0,z1) for a,b,z0,z1 in((w3[0]-790,w3[0]-650,7060,9260),(w3[2]+650,w3[2]+790,7060,9260))]; q+=[box(w3[i]+650,w3[i+1]-650,-25,300,7060,9260) for i in(0,1)]+[box(w3[0]-820,w3[2]+820,-45,150,9260,9370),lijst([(-90,8265),(-90,8300),(70,8380),(70,8230)],w3[0]-690,w3[2]+690)]
vr2.append(sbox(w3[0]-825,7060,w3[2]+825,9370)); zet('Olifant - omlijsting vensterrij',_tr(comp(q),M2),GO,'zandsteen')
q=[]; bg_=korf(640,3920,480,3340)
for x in w2_: q+=[pp(mal(bg_,x,0),70,300)]+[s for s in ringen(mal(bg_,x,0),[(0,55,20,250),(55,110,-30,250)])]; vr2.append(mal(bg_.buffer(110),x,0).intersection(sbox(0,3340,9e4,9e4)))
q+=[box(w2_[0]-790,w2_[1]+790,-40,60,1580,1690)]+[box(x-55,x+55,-28,300,1690,5700) for x in(w2_[0]-725,(w2_[0]+w2_[1])/2,w2_[1]+725)]; vr2+=[sbox(w2_[0]-780,1580,w2_[1]+780,4130),sbox(w2_[0]-780,4130,w2_[1]+780,5700)]
zet('Olifant - omlijsting onderbouw',_tr(comp(q),M2),GO,'grijssteen'); bkv=shapely.union_all([sbox(w2_[0]-780,3340,w2_[1]+780,4130)]).difference(shapely.union_all([mal(bg_.buffer(110),x,0) for x in w2_])); q=[]; dq=[]
kd_=bpv(400,1330,620,60)
for x in w2_: P=mal(kd_,x,0); gat2.append(pp(P,-300,600)); vr2.append(P.buffer(150).intersection(sbox(0,0,9e4,9e4))); q+=[s.common(box(0,9e3,-300,600,0,3e3)) for s in ringen(P,[(0,60,40,300),(60,150,-22,300)])]; dq.append(pp(P,200,240))
zet('Olifant - kelderdeurtjes omlijsting',_tr(comp(q),M2),GO,'lijst'); zet('Olifant - kelderdeurtjes',_tr(comp(dq),M2),GO,'deurzwart')
def strek(cx,z,w,rh,n=11,b=330):                 # ontlastingsboog van wigvormige stenen
    R=(w*w/4+rh*rh)/(2*rh); c=(cx,z+rh-R); a=math.asin(w/2/R); r=[]
    for i in range(n):
        a0,a1=[math.pi/2+a-2*a*k/n for k in(i,i+1)]; r.append(Polygon([(c[0]+q_*math.cos(t),c[1]+q_*math.sin(t)) for q_,t in((R,a0),(R,a1),(R+b,a1),(R+b,a0))]).buffer(-5,join_style=2))
    return r
bs=sum([strek(x,9385,1400,120) for x in w3]+[strek(x,5905,1380,420) for x in w2_],[]); vr2+=[b.buffer(6) for b in bs]; zet('Olifant - ontlastingsbogen',_tr(comp([pp(b,-14-(i%3)*3,60) for i,b in enumerate(bs)]),M2),GO,'grijs1')
nis_=box(xp-400,xp+400,-300,100,5700,7000); zet('Olifant - waterlijsten',_tr(comp([lijst([(-100,z-20),(-100,z+15),(0,z+80),(20,z+80),(20,z-80),(-40,z-80)],0,L2) for z in(5790,6960)]).cut(nis_),M2),GO,'grijssteen'); vr2+=[sbox(0,5715,L2,5865),sbox(0,6885,L2,7035)]
R_=sbox(0,0,L2,HO).difference(shapely.union_all(vr2)); bekleed(assen(M2),R_.intersection(sbox(0,0,L2,5790)),[(i*285.,(i+1)*285.,'grs') for i in range(25)],GO); bekleed(assen(M2),R_.intersection(sbox(0,5790,L2,HO)),rij_('wit'),GO)
dg=prisma([mm(p) for p in((xp/1000-1.9,.3),(xp/1000+1.9,.35),(2.8,9.6),(-1.05,9.6))],-60,5150); po=prisma([mm(p) for p in((0,0),(7.5,.3),(6.95,9.0),(3.0,9.4),(-.9,8.9),(-.4,3.4))],0,HO)
zet('Olifant - massa',po.cut([_tr(g,M2) for g in gat2]+[dg]),G2+'/Muren','voeg')
for A_,B_ in(((2.8,9.6),(xp/1000+1.9,.35)),((xp/1000-1.9,.3),(-1.05,9.6))): MT_,LT_,_=vlak(A_,B_); bekleed(assen(MT_),sbox(0,0,LT_-650,5140) if A_[1]>5 else sbox(650,0,LT_,5140),rijen(0,False),G2+'/Doorgang')
zet('Doorgang - balken',comp([box(-900,4400,y*1000-110,y*1000+110,4900,5150) for y in(1.6,2.9,4.2,5.5,6.8,8.1)]).common(dg),G2+'/Doorgang','hout')
wand('Olifant achter',(3.0,9.4),(-.9,8.9),5.15,10.05,[(1.1,6.6,1.2,2.2,'W'),(2.7,6.6,1.2,2.2,'W')],G2+'/Achtergevel')
# trapdakkapellen [F]
def eigen(f):
    global BUF; o,BUF=BUF,{}; f(); r,BUF=BUF,o; return r
UM=(V(0,0,0),V(1,0,0),V(0,0,1),V(0,-1,0)); GD=G6+'/Dakkapellen'; DK=[M2*schuif(F(x),0,10060) for x in(2.2,5.33)]; b=.93; zg=2.45; r_,T_=trapkap(0,b,zg,.17,3.95,4); full=[(-b,0),(b,0)]+r_; P=Polygon([mm(p) for p in full]).buffer(0)
k_=pp(P,0,330).fuse(box(-b*1000,b*1000,320,2500,0,zg*1000)).cut(box(-575,575,-90,300,250,1900)); reeks('Trapdakkapel - romp',k_,DK,GD,'voeg'); reeks('Trapdakkapel - dekstenen',dekstenen(0,T_,330,40).fuse([box(-b*1000-40,b*1000+40,-70,60,-40,40),box(-660,660,-35,60,1900,2000),box(-660,-575,-25,60,250,1900),box(575,660,-25,60,250,1900),box(-60,60,-45,10,2950,3500)]),DK,GD,'steendonker')
reeks('Trapdakkapel - leien kap',Part.Face(Part.makePolygon([V(x,320,z) for x,z in((-1060,2380),(1060,2380),(0,3620),(-1060,2380))])).extrude(V(0,2600,0)),DK,GD,'leidonker')
def bk():
    bekleed(UM,P.difference(sbox(-660,250,660,2000)),rij_('grs')[:0]+[(a,b_,'wit') for a,b_ in zip(_L,_L[1:])],'x')
    for e in(-1,1): bekleed((V(e*930,0 if e>0 else 2500,0),V(0,e,0),V(0,0,1),V(e,0,0)),sbox(0,0,2500,zg*1000),rij_('wit'),'x'); u=V(0,e,0); vv=V(-e*1060,0,1240); L=vv.Length; vv.normalize(); bekleed((V(e*1060,320 if e>0 else 2920,2380),u,vv,u.cross(vv)),sbox(0,0,2600,L),DAKRIJ['lei'],'x')
for (_,kl),l in eigen(bk).items(): mesh('Trapdakkapel - %s'%kl,np.concatenate(l).reshape(-1,3,3),GD,kl.replace('steen','grijs'),DK)
zetkruis('Trapdakkapel - kruisvenster',kruis(1150,1650,1060,True,False),[m*schuif(0,0,250) for m in DK],GD)
zet('Olifant - goot',_tr(comp([box(a,b_,-130,60,10040,10190) for a,b_ in((0,F(1.2)),(F(3.2),F(4.35)),(F(6.3),L2))]),M2),G6+'/Goten en regenpijpen','lood')
log('Olifant')
# ================================================================ daken [L]
GS=G6+'/Leien stadhuis'; YW,YO=14.75,13.35; ZE=13.2; ZN=20.45
dakunie('Dak stadhuis',[schild(7.0,24.25,.5,8.9,ZE,((11.1,4.75),(19.6,4.75)),ZN),([(7.1,4.75),(15.25,4.75),(15.25,YW-.4),(6.6,YW-.4)],schild(6.65,15.25,4.75,YW-.4,ZE,((11.1,4.75),(11.1,YW-.4)),ZN)[1]),schild(15.25,24.15,4.75,YO-.4,ZE,((19.6,4.75),(19.6,YO-.4)),ZN),schild(13.72,18.28,.75,4.75,14.4,((16.0,.75),(16.0,4.75)),20.05)],13.0,'lei',GS)
dakunie('Dak De Olifant',[schild(.02,7.45,.12,5.6,10.1,((.02,2.8),(7.45,2.8)),13.9),schild(-.3,6.6,2.8,8.9,10.6,((3.15,2.8),(3.15,7.2)),13.15)],10.0,'lei',G6+'/Leien De Olifant')
nk=lambda l,r=60:comp([buis(mm(a),mm(b_),r) for a,b_ in l]+[bol(*mm(a),r) for a,_ in l])
kz_=[((11.1,4.75,ZN),(19.6,4.75,ZN)),((11.1,4.75,ZN),(11.1,YW-.4,ZN)),((19.6,4.75,ZN),(19.6,YO-.4,ZN)),((11.1,4.75,ZN),(7.0,.5,ZE)),((19.6,4.75,ZN),(24.25,.5,ZE)),((16.0,.75,20.05),(16.0,4.5,20.05))]
zet('Nokken stadhuis',nk(kz_),GS,'lood'); zet('Nokken De Olifant',nk([((.02,2.8,13.9),(7.45,2.8,13.9)),((3.15,3.4,13.15),(3.15,7.2,13.15)),((3.15,7.2,13.15),(-.3,8.9,10.6)),((3.15,7.2,13.15),(6.6,8.9,10.6))],50),G6+'/Leien De Olifant','lood')
piron=comp([draai([(210,-150),(190,120),(90,330),(70,560),(130,640),(75,740),(60,900),(165,1010),(165,1150),(60,1260),(28,1420),(6,2150)])]); reeks('Piron op nok (koper)',piron,[schuif(x*1000,4750,ZN*1000) for x in(11.1,19.6)],GS,'koper')
# luikdakkapelletjes [F][H]: op het voorschild, twee op de achterste zijschilden
hz=lambda y:ZE+(ZN-ZE)/4.25*(y-.5); y_=1.25; KD=[plaats((0,-1,0),x*1000,y_*1000,hz(y_)*1000) for x in(11.25,12.75,19.35,20.9)]+[plaats((1,0,0),23250,10900,14600),plaats((-1,0,0),7900,10900,14700)]
reeks('Luikdakkapel - kastje',comp([box(-370,370,-60,900,-150,1150).cut(box(-280,280,-90,60,90,1060))]),KD,GD,'leidonker'); reeks('Luikdakkapel - kozijn',box(-330,330,-85,-20,40,1110).cut(box(-265,265,-90,0,105,1045)),KD,GD,'wit')
lk=Polygon([(-265,105),(265,105),(18,575),(265,1045),(-265,1045),(-18,575)]).buffer(0).union(shapely.Point(0,575).buffer(95)); reeks('Luikdakkapel - luik rood',box(-265,265,-30,0,105,1045),KD,GD,'luikrood'); reeks('Luikdakkapel - luik wit',pp(lk,-38,-28),KD,GD,'luikwit')
s0=[(-560,-330,1150),(560,-330,1150),(560,1300,1150),(-560,1300,1150)]; s1=[(-230,-60,1520),(230,-60,1520),(230,1300,1520),(-230,1300,1520)]; s2=(0,170,2350)
reeks('Luikdakkapel - spitsje',comp([veelvlak([s0,s1]+[(s0[i],s0[(i+1)%4],s1[(i+1)%4],s1[i]) for i in range(4)]),veelvlak([[(-230,-60,1520),(230,-60,1520),(230,400,1520),(-230,400,1520)]]+[(a,b_,s2) for a,b_ in(((-230,-60,1520),(230,-60,1520)),((230,-60,1520),(230,400,1520)),((230,400,1520),(-230,400,1520)),((-230,400,1520),(-230,-60,1520)))]),box(-575,575,-345,900,1110,1155)]),KD,GD,'leidonker')
reeks('Luikdakkapel - piron',draai([(60,2230),(42,2380),(85,2450),(85,2520),(35,2600),(5,3000)]).translated(V(0,170,0)),KD,GD,'koper')
# achtertopgevels in baksteen [F][L]
GA=G3+'/Achterbouw'
for nm,x0,xk,x1,yg,rm in(('west',6.8,11.1,15.25,YW,((9.9,13900,900,1100),(12.2,13900,900,1100),(11.1,16300,850,900))),('oost',15.25,19.6,24.35,YO,((17.6,13900,900,1100),(21.2,13900,900,1100)))):
    MG,LG,_=vlak((x1,yg),(x0,yg)); X=lambda x:(x1-x)*1000; PG=Polygon([(X(x1),12500),(X(x1),13400),(X(xk),20650),(X(x0),13400),(X(x0),12500)]); g=[]
    zet('Topgevel achter %s - massa'%nm,_tr(pp(PG,0,400).cut([box(X(x)-w/2,X(x)+w/2,-50,350,z,z+h) for x,z,w,h in rm]),MG),GA,'bakvoeg')
    for x,z,w,h in rm: g.append(sbox(X(x)-w/2,z,X(x)+w/2,z+h)); UN.setdefault(('W',w,h),[]).append((MG*schuif(X(x),0,z),GA))
    bekleed(assen(MG),PG.difference(shapely.union_all(g)),rijen(0,False),GA); zet('Topgevel achter %s - rollaag'%nm,_tr(comp([staaf((X(a),200,za_),(X(b_),200,zb_),460,90) for a,za_,b_,zb_ in((x1,13440,xk,20690),(xk,20690,x0,13440))]),MG),GA,'rbak1')
def schoor(i,x,y,a,b_,z0,z1):
    zet('Schoorsteen %d'%i,comp([box((x-a/2)*1000,(x+a/2)*1000,(y-b_/2)*1000,(y+b_/2)*1000,z0*1000,z1*1000),box((x-a/2)*1000-55,(x+a/2)*1000+55,(y-b_/2)*1000-55,(y+b_/2)*1000+55,z1*1000-230,z1*1000-90),box((x-a/2)*1000-60,(x+a/2)*1000+60,(y-b_/2)*1000-60,(y+b_/2)*1000+60,z1*1000,z1*1000+80)]),G6+'/Schoorstenen','bakvoeg')
    for A_,B_ in(((x-a/2,y-b_/2),(x+a/2,y-b_/2)),((x+a/2,y-b_/2),(x+a/2,y+b_/2)),((x+a/2,y+b_/2),(x-a/2,y+b_/2)),((x-a/2,y+b_/2),(x-a/2,y-b_/2))): M_,L_,_=vlak(A_,B_); bekleed(assen(M_),sbox(0,z0*1000,L_,z1*1000),rijen(0,False),G6+'/Schoorstenen')
schoor(1,20.0,12.5,1.25,.9,17.5,21.5); schoor(2,5.05,10.9,.9,.8,13.8,14.7)
massa('Opbouw westzijde',[(4.3,9.3),(7.1,9.3),(7.1,12.2),(4.3,12.2)],13.8,GA,10.0)
for A_,B_ in(((4.3,9.3),(7.1,9.3)),((7.1,12.2),(4.3,12.2)),((4.3,12.2),(4.3,9.3))): wand('Opbouw westzijde',A_,B_,10.65,13.8,[],GA)
log('daken')
# ================================================================ 3. achterbouw (1916-17) en westvleugel [L][F]
GW=G3+'/Westvleugel (St. Annastraat)'
RB=[(5.65,14.75),(14.0,14.75),(15.0,13.35),(24.05,13.35),(23.3,23.0),(17.9,23.3),(9.5,22.35),(5.45,22.0)]; massa('Achterbouw',RB,12.55,GA,-.7)
massa('Westvleugel zuid',[(2.95,9.4),(7.0,9.0),(6.6,14.2),(5.65,14.2),(5.5,20.5),(1.85,20.4)],10.65,GW,-.5); massa('Westvleugel noord',[(1.8,20.4),(5.5,20.4),(5.45,22.0),(9.55,22.35),(9.3,24.9),(10.0,25.0),(8.7,32.1),(-.2,30.3),(.8,25.2)],11.45,GW,-.7)
wand('Westvleugel zuid',(1.8,20.4),(2.95,9.4),-.5,10.65,[(u,z,1.15,h,'W') for u in(1.6,3.7,5.8,7.9,9.9) for z,h in((.9,1.9),(4.3,2.1),(7.8,1.7))],GW)
wand('Westvleugel noord',(-.2,30.3),(1.8,20.4),-.6,11.45,[(u,z,1.15,h,'W') for u in(1.4,3.6,5.8,8.0) for z,h in((.9,1.9),(4.3,2.1),(8.0,2.0))],GW); wand('Achterbouw',(5.45,22.0),(5.65,14.2),10.65,12.55,[],GA); wand('Achterbouw',(23.95,14.2),(23.3,23.0),-.3,12.55,[(u,z,1.2,1.9,'W') for u in(2.2,6.2) for z in(4.6,8.6)],GA)
wand('Westvleugel noord',(8.7,32.1),(-.2,30.3),10.9,11.45,[],GW); wand('Westvleugel noord',(9.3,24.9),(10.,25.),-.7,11.45,[],GW)
ZB=-.7; wand('Westvleugel noord',(9.55,22.35),(9.3,24.9),0,12.15,[(1.3,5.2,.7,1.3,'Q')],GW); wand('Westvleugel noord',(10.,25.),(8.7,32.1),0,12.15,[(u,z,1.25,h,'Q') for u in(1.4,3.4) for z,h in((1.1,2.2),(4.9,2.2),(8.8,1.9))]+[(5.6,0,1.35,2.9,'DB'),(5.6,4.9,1.25,2.2,'Q'),(5.6,8.8,1.25,1.9,'Q')],GW)
# achtergevel aan de binnenplaats [F 20324383, 20324473]
ub=lambda x:(17.9-x)*1.006; MB_,LB_=wand('Achterbouw',(17.9,23.3),(9.5,22.35),0,13.25,[(ub(16.6),9.4,2.15,3.05,'W3'),(ub(12.95),9.4,1.45,3.05,'W3'),(ub(10.85),9.4,1.45,3.05,'W3'),(ub(13.0),5.6,1.5,2.0,'W'),(ub(10.8),5.6,1.5,2.0,'W'),(ub(12.75),1.5,.7,.65,'W'),(ub(11.0),0,1.4,2.15,'DB')],GA)
# plinten, kroonlijsten, platte daken
def kroon(nm,ln,z,groep,b_=260,h=240):           # witte gootlijst langs gevellijn
    q=[]
    for A_,B_ in ln: M_,L_,_=vlak(A_,B_); q.append(_tr(lijst([(-b_,z*1000-h+90),(-b_,z*1000+40),(60,z*1000+40),(60,z*1000-h),(-60,z*1000-h),(-90,z*1000-h+90)],-60,L_+60),M_))
    zet(nm,comp(q),groep,'wit')
ZB=0.; kroon('Achterbouw - kroonlijst',[((17.9,23.3),(9.5,22.35)),((23.95,14.2),(23.3,23.0)),((9.5,22.35),(5.45,22.0)),((23.3,23.0),(17.9,23.3))],12.55,GA); kroon('Westvleugel - kroonlijst',[((9.55,22.35),(9.3,24.9)),((10.,25.),(8.7,32.1)),((8.7,32.1),(-.2,30.3)),((-.2,30.3),(1.8,20.4))],11.45,GW); kroon('Westvleugel zuid - kroonlijst',[((1.85,20.4),(2.95,9.4))],10.65,GW,200,200)
GP=G6+'/Platte daken'; pd=[(RB,12.55),([(3.0,9.4),(7.0,9.0),(6.6,14.2),(5.65,14.2),(5.5,20.4),(1.85,20.4)],10.65),([(1.8,20.4),(5.5,20.4),(5.45,22.0),(9.55,22.35),(9.3,24.9),(10.0,25.0),(8.7,32.1),(-.2,30.3),(.8,25.2)],11.45),([(17.2,29.65),(17.9,23.3),(23.3,23.0),(23.05,29.65)],11.75)]
zet('Platte daken - dakbedekking',comp([prisma([mm(p) for p in list(Polygon(P_).buffer(-.12,join_style=2).exterior.coords)[:-1]],z*1000,z*1000+25) for P_,z in pd]),GP,'dakgrijs')
kp_=comp([box(-450,450,-450,450,0,220),Part.makeSphere(560,V(0,0,-130)).common(box(-420,420,-420,420,200,600))]); reeks('Lichtkoepel',kp_,[schuif(x*1000,y*1000,z*1000) for x,y,z in((8.9,18.2,12.57),(14.3,18.6,12.57),(17.0,18.3,12.57),(19.6,20.6,12.57),(20.2,16.2,12.57),(3.4,18.5,10.67),(3.8,14.6,10.67),(18.6,26.8,11.77),(21.1,26.9,11.77),(20.6,24.6,11.77),(4.0,26.5,11.47))],GP,'loodwit')
# ================================================================ traptoren [F 20324384]
GTt=G3+'/Traptoren'; tx,ty_,tr=15.05,23.9,1.6; zt0,zt1=-.7,4.15; za=[]; n=48
P_=[(tx+tr*math.cos(2*math.pi*i/n),ty_+tr*math.sin(2*math.pi*i/n)) for i in range(n)]; rt=[]; z=0; k=0
while z<(zt1-zt0)*1000:
    sp_=k in(0,1,2,16,17,30,31,45,46,58,59,66); h_=150 if k<3 else 92 if sp_ else 62; rt.append((z,z+h_,'wit' if sp_ else 'bak')); z+=h_; k+=1
rw=rt; ZB=zt0; hoek=lambda a:int(round(a/(2*math.pi/n)))%n; aw=hoek(math.radians(112)); luw=[hoek(math.radians(d)) for d in(20,160)]; ML=[]
massa('Traptoren',P_,zt1,GTt,zt0)
for i in range(n):
    M_,L_,_=vlak(P_[i],P_[(i+1)%n]); q=sbox(0,0,L_,(zt1-zt0)*1000)
    if i in(aw,aw+1): q=q.difference(sbox(-10,2700,L_+10,3550))
    bekleed(assen(M_),q,rw,GTt)
ZB=0.; a_=2*math.pi*(aw+1)/n; nt=(math.cos(a_),math.sin(a_),0); MTt=plaats(nt,(tx+tr*nt[0])*1000,(ty_+tr*nt[1])*1000,-700)
zet('Traptoren - venster',_tr(comp([box(-300,300,-40,130,2560,3680).cut(box(-190,190,-60,60,2700,3550))]),MTt),GTt,'zandsteen'); zet('Traptoren - glas',_tr(box(-200,200,30,40,2690,3560),MTt),GTt,'glas'); zet('Traptoren - tralies',_tr(comp([box(x-9,x+9,-8,10,2700,3550) for x in(-95,0,95)]+[box(-190,190,-8,10,z-9,z+9) for z in(2910,3125,3340)]),MTt),GTt,'ijzer')
zet('Traptoren - jaarsteen 1589',_tr(comp([box(-280,280,-26,60,4080,4440).cut(box(-235,235,-40,-12,4125,4395)),pp(tekst('1589',0,4175,170),-24,-8)]),MTt),GTt,'lijst')
kn_=draai([(1860,0),(1860,50),(1650,180),(1180,760),(620,1700),(110,2550),(110,2620),(170,2700),(170,2860),(90,2960),(60,3080),(150,3180),(150,3300),(20,3420)]); kn_.translate(V(tx*1000,ty_*1000,4150)); zet('Traptoren - leien kegel',kn_,GTt,'leidonker')
prf=[(1868,40),(1662,185),(1192,768),(632,1708),(120,2555)]; tk=[]; zz=np.arange(40,2540,150.); rr=np.interp(zz,[p[1] for p in prf],[p[0] for p in prf])
for j in range(len(zz)-1):
    m_=max(8,int(2*math.pi*rr[j]/240)); o=(j%2)*.5
    for i in range(m_):
        a0,a1=[2*math.pi*(i+o+e)/m_ for e in(.03,.97)]; A1,A2=[(rr[j]+16)*np.array([math.cos(a),math.sin(a)]) for a in(a0,a1)]; B1,B2=[(rr[j+1]+4)*np.array([math.cos(a),math.sin(a)]) for a in(a0,a1)]; p=[(*A1,zz[j]),(*A2,zz[j]),(*B2,zz[j+1]),(*B1,zz[j+1])]; tk+=[(p[0],p[1],p[2]),(p[0],p[2],p[3])]
tk=np.array(tk)+np.array([tx*1000,ty_*1000,4150]); mesh('Traptoren - leien',tk,GTt,'lei1')
# houten overloop naast de toren
zet('Houten overloop',comp([prisma([mm(p) for p in((16.55,23.15),(17.95,23.3),(17.75,24.95),(16.55,24.75))],2350,4450).cut(box(16700,17600,24600,25100,3330,4100))]+[prisma([mm(p) for p in((16.4,23.1),(18.0,23.3),(17.85,25.1),(16.45,24.9))],4450,4550)]),GTt,'hout'); MH=plaats((-.12,1,0),17150,24850,3330); zet('Houten overloop - raam',_tr(comp([box(-430,430,-20,30,0,770).cut(box(-370,370,-30,40,60,710))]+[box(x-10,x+10,-8,15,0,770) for x in(-185,0,185)]+[box(-430,430,-8,15,z-10,z+10) for z in(270,490)]),MH),GTt,'wit'); zet('Houten overloop - glas',_tr(box(-420,420,8,12,10,760),MH),GTt,'glas')
# ================================================================ oostblok en oostvleugel (galerij 1638) [F 20324395/472]
GE=G3+'/Oostvleugel'; W0=(16.85,32.1); W1=(12.65,43.2); pe=(.935,.354); br=6.3; E0,E1=[(p[0]+br*pe[0],p[1]+br*pe[1]) for p in(W0,W1)]; ZG=7.6
massa('Oostblok',[(17.2,29.65),(17.9,23.3),(23.3,23.0),(23.05,29.65)],11.75,GE,-.7); massa('Tussenlid',[W0,(17.2,29.65),(23.05,29.65),E0],ZG,GE,-.7); massa('Oostvleugel',[W0,E0,E1,W1],ZG,GE,-.7)
ZB=-.7; yk=lambda y:W0[1]-y; Mo,Lo=wand('Oostblok',(17.2,29.65),(17.9,23.3),0,12.45,[(1.3,.95,1.15,2.0,'W'),(1.3,4.1,1.15,2.75,'W'),(3.6,4.1,1.15,2.75,'W'),(1.4,8.7,1.1,2.4,'W'),(3.7,8.7,1.1,2.4,'W'),(3.0,0,1.05,2.35,'D'),(4.4,0,1.15,2.35,'D')],GE); wand('Tussenlid',W0,(17.2,29.65),0,8.3,[(1.2,.95,1.15,2.0,'W'),(1.2,4.1,1.15,2.75,'W')],GE)
wand('Oostblok',(23.05,29.65),(17.2,29.65),7.6,12.45,[],GE); wand('Oostblok',(23.3,23.0),(23.05,29.65),0,12.45,[(u,z,1.2,1.9,'W') for u in(1.8,4.6) for z in(1.2,5.0,8.9)],GE); wand('Tussenlid',(23.05,29.65),E0,0,8.3,[(2.3,4.4,1.1,1.8,'W')],GE); wand('Oostvleugel',E0,E1,0,8.3,[(u,z,1.15,1.9,'W') for u in(1.9,4.6,7.3,10.0) for z in(1.1,4.7)],GE)
Lw=math.dist(W0,W1); off=.43; bw=2.2; uc=[off+bw*(i+.5) for i in range(5)]; ops=[(u,.75,1.15,1.65,'W') for u in uc[:4]]+[(uc[4],0,1.15,2.45,'D')]+[(u,3.95,1.15,2.95,'W') for u in uc]
AB=korf(880,3560,820,2720); Mw,Lw_=vlak(W1,W0)[:2]; ring=shapely.union_all([mal(AB.buffer(215).intersection(sbox(-2e3,2740,2e3,9e3)),u*1000,0) for u in uc]); rijen_=rijen; rijen=lambda zw,spek=True,**k:[(z,z+(135 if (z in SPK) else 68),'wit' if z in SPK else 'bak') for z in RZ] if spek else rijen_(zw,False); SPK=set(); RZ=[]
z_=0.
while z_<41000:
    i_=len(RZ); RZ.append(z_); sp_=i_%11==5; SPK.update([z_] if sp_ else []); z_+=135 if sp_ else 68
wP=sbox(0,0,Lw_,8300).difference(ring.difference(shapely.union_all([mal(AB,u*1000,0) for u in uc]))); wand('Oostvleugel',W1,W0,0,8.3,ops,GE,True,wP)
BM=[Mw*schuif(u*1000,0,0) for u in uc]; q=[s.common(box(-1100,1100,-300,300,2740,5e3)) for s in ringen(AB,[(0,95,-30,120),(95,215,-75,120)])]; q=[comp(q).cut([_tr(box(-4,4,-90,-60,0,1500),App.Placement(V(0,0,2740),App.Rotation(V(0,1,0),d)).toMatrix()) for d in(-64,-38,-13,13,38,64)]),box(-85,85,-110,100,3545,3810)]
reeks('Galerijboog',comp(q),BM,GE,'zandsteen'); UB=korf(690,7560,560,3950); bl=UB.buffer(150).difference(UB).intersection(sbox(-2e3,6700,2e3,9e3)); reeks('Blinde boog verdieping',pp(bl,-32,40),BM,GE,'rbak0')
zu=[draai([(175,0),(175,380),(150,420),(178,470),(135,520),(135,560),(150,590),(128,620),(118,2240),(140,2260),(140,2290),(120,2310),(150,2430),(215,2560)]),box(-190,190,-190,190,0,330),box(-225,225,-225,225,2560,2640),box(-205,205,-205,205,2640,2745)]
for lv,(r0,z0) in enumerate(((150,2370),(185,2470))): zu+=[Part.makeSphere(38 if lv else 30,V(r0*math.cos(t),r0*math.sin(t),z0)) for t in[2*math.pi*(i+.5*lv)/8 for i in range(8)]]
reeks('Galerijzuil',comp(zu),[Mw*schuif((off+bw*i)*1000,-20,0) for i in range(6)],GE,'zuilsteen')
kn_=[box(-60,60,-430,0,0,130),profiel([(-430,130),(0,130),(0,0),(-120,-120),(-60,-150),(0,-150)],-45,45)]
ZB=0.; q=[]
for A_,B_ in((W1,W0),(W0,(17.2,29.65)),(E0,E1),((23.05,29.65),E0)): M_,L_,_=vlak(A_,B_); q+=[_tr(box(0,L_,-420,40,ZG*1000-40,ZG*1000+130).cut(box(-5,L_+5,-390,-120,ZG*1000,ZG*1000+200)),M_)]+[_tr(box(u-55,u+55,-330,20,ZG*1000-150,ZG*1000-40),M_) for u in np.arange(350,L_,740)]
zet('Oostvleugel - bakgoten op klossen',comp(q),G6+'/Goten en regenpijpen','wit')
hl_=4.6/3.15; wz=lambda s:[(W0[0],W0[1],ZG,hl_*pe[0],hl_*pe[1]),(E0[0],E0[1],ZG,-hl_*pe[0],-hl_*pe[1])]; k=.42
dakunie('Dak oostvleugel',[([(p[0]+d_*-.354,p[1]+d_*.935) for p,d_ in((W0,k),(E0,k),(E1,-k),(W1,-k))],wz(0))],ZG-.1,'pan',G6+'/Pannen oostvleugel'); dakunie('Dak tussenlid',[([W0,(17.2,29.65),(23.05,29.65),E0],[(W0[0],W0[1],ZG,1.19,.17),(E0[0],E0[1],ZG,-1.22,0.03)])],ZG-.1,'pan',G6+'/Pannen oostvleugel')
c0,c1=[((a[0]+b_[0])/2,(a[1]+b_[1])/2) for a,b_ in((W0,E0),(W1,E1))]; zet('Nokvorst oostvleugel',nk([((c0[0]-.15,c0[1]+.4,ZG+4.6),(c1[0]+.15,c1[1]-.4,ZG+4.6))],85),G6+'/Pannen oostvleugel','pan')
dak_=lambda z0:[(-.2,0),(br+.2,0),(br+.2,z0),(br/2,z0+4.6),(-.2,z0)]
ZB=-.7; vrijgevel('Trapgevel noord',E1,W1,br/2,ZG+.7+.35,.38,ZG+.7+5.35,8,GE,dak_(ZG+.7),[(1.7,5.0,1.1,1.8,'W'),(4.6,5.0,1.1,1.8,'W'),(3.15,8.7,1.0,1.5,'W')],d=.42); vrijgevel('Trapgevel zuid',W0,E0,br/2,ZG+.7+.35,.38,ZG+.7+5.35,8,GE,dak_(ZG+.7),[],d=.42)
# ================================================================ poort aan de noordzijde [F 20032325/26, 20324472]
GH=G3+'/Poort noordzijde'; Mp,Lp,_=vlak((7.1,40.45),(12.78,42.65)); hP=4.65*1000; gx=2650.; PB=korf(1330,3850,1330,0); Pm=sbox(0,0,Lp,hP); PP_=mal(PB.buffer(260),gx,0); zet('Poortmuur - kern',_tr(pp(Pm,0,420).cut(pp(mal(PB,gx,0),-50,500)),Mp),GH,'bakvoeg')
bekleed(assen(Mp),Pm.difference(PP_),rijen(0),GH); o,u_,v_,n_=assen(Mp); bekleed((o+u_*Lp-n_*420,u_*-1,v_,n_*-1),shapely.affinity.scale(Pm.difference(PP_),-1,1,origin=(Lp/2,0)),rijen(0),GH)
R=PB.buffer(260).difference(PB).intersection(sbox(-2e3,0,2e3,9e3)); q=[]
for i in range(15):
    a0,a1=math.pi*i/15,math.pi*(i+1)/15; q.append(pp(R.intersection(sbox(-2e3,2520,2e3,9e3)).intersection(Polygon([(0,2520)]+[(4e3*math.cos(a),2520+4e3*math.sin(a)) for a in(a0,a1)])).buffer(-5),-35-(i%2)*8,460+(i%2)*8))
q+=[box(min(e*1330,e*(1590+(i%2)*60)),max(e*1330,e*(1590+(i%2)*60)),-40-(i%2)*25,470,i*280+5,(i+1)*280-5) for e in(-1,1) for i in range(9)]+[box(min(e*1290,e*1640),max(e*1290,e*1640),-75,490,2400,2520) for e in(-1,1)]
zet('Poort - boogstenen',_tr(comp(q),Mp*schuif(gx,0,0)),GH,'zandsteen'); zet('Poortmuur - ezelsrug',_tr(profiel([(-70,hP),(-70,hP+50),(210,hP+190),(490,hP+50),(490,hP)],0,Lp),Mp),GH,'hardsteen')
zp=comp([draai([(270,0),(270,520),(235,570),(265,640),(215,700),(200,740),(185,2330),(215,2350),(215,2390),(190,2410),(225,2560),(300,2700)]),box(-290,290,-290,290,0,460),box(-310,310,-310,310,2700,2830)]+[Part.makeSphere(55,V(r0*math.cos(t),r0*math.sin(t),z0)) for r0,z0,o_2 in((235,2480,0),(275,2600,.5)) for t in[2*math.pi*(i+o_2)/8 for i in range(8)]])
MZ=[Mp*schuif(gx+e*1920,-290,0) for e in(-1,1)]; reeks('Poortzuil',zp,MZ,GH,'zuilsteen')
lw=vloei([('e',(0,60,230),(150,190,210)),('k',(0,20,300),(0,-40,560),120,110),('e',(0,-90,700),(115,125,125)),('e',(0,-190,665),(62,70,52)),('e',(0,-20,640),(150,95,170)),('k',(-105,-50,470),(-120,-150,120),52,44),('k',(105,-50,470),(120,-150,120),52,44),('e',(-120,-190,55),(58,85,42)),('e',(120,-190,55),(58,85,42)),('e',(-150,20,110),(75,160,100)),('e',(150,20,110),(75,160,100)),('e',(-75,-40,815),(28,20,30)),('e',(75,-40,815),(28,20,30)),('k',(0,-205,130),(0,-205,390),115,95)],k=26,st=13); mesh('Schildhoudende leeuw',lw,GH,'zuilsteen',[m*schuif(0,30,2830) for m in MZ])
zet('Poort - schilden van de leeuwen',comp([_tr(pp(mal(shapely.affinity.scale(SCHP,.62,.62,origin=(0,0)),0,270),-300,-262),m*schuif(0,30,2830)) for m in MZ]),GH,'lijst')
q=[box(x-32,x+32,120,170,60,3e3+500*0+min(850,0)+0) for x in range(-1260,-60,135)]+[box(-1310,-20,170,215,z-60,z+60) for z in(420,1550,2380)]; q=[_tr(comp(q),App.Placement(V(-1310,150,0),App.Rotation(V(0,0,1),72)).toMatrix()*schuif(1310,-150,0))]; q+=[box(-1330,1330,140,260,2440,2600)]+[pp(PB.intersection(sbox(x-34,2600,x+34,4e3)),170,215) for x in range(-1260,1300,135)]
zet('Poort - houten hek',_tr(comp(q),Mp*schuif(gx,0,0)),GH,'hout')
# lantaarns en regenpijpen binnenplaats
lt=comp([box(-22,22,-14,0,-200,320),buis((0,-10,180),(0,-560,220),14),buis((0,-10,-120),(0,-420,190),10),Part.makeTorus(95,8,V(0,-150,70),V(1,0,0)),Part.makeCone(110,30,70,V(0,-560,170)),Part.makeCone(185,60,130,V(0,-560,680)),Part.makeCone(60,15,150,V(0,-560,810))]+[buis((110*math.cos(t),-560+110*math.sin(t),240),(175*math.cos(t),-560+175*math.sin(t),680),9) for t in[i*math.pi/3 for i in range(6)]])
ML_=[Mw*schuif((off+bw*3)*1000,0,4300),MB_*schuif(ub(11.0)*1000,0,3000)]; reeks('Wandlantaarn',lt,ML_,G3+'/Aankleding','ijzer'); reeks('Wandlantaarn - glas',Part.makeCone(100,165,430,V(0,-560,245)),ML_,G3+'/Aankleding','lamp')
rp=[]
for M_,u,z in((MB_,ub(15.2)*1000,13000),(MB_,ub(17.75)*1000,13000),(Mw,(off+bw*3)*1000-330,8150),(Mo,120,11800),(vlak(W0,(17.2,29.65))[0],100,8150)): rp+=[_tr(comp([buis((u,-95,90),(u,-95,z),46),box(u-120,u+120,-210,-5,z-60,z+170)]+[box(u-60,u+60,-150,0,zz-15,zz+15) for zz in range(1200,int(z),2200)]),M_)]
zet('Binnenplaats - regenpijpen',comp(rp),G6+'/Goten en regenpijpen','loodwit')
# kanon op de binnenplaats [F 20324472]
wiel=[Part.makeTorus(560,34,V(0,0,0),V(1,0,0)),Part.makeCylinder(75,180,V(-90,0,0),V(1,0,0))]+[buis((0,60*math.cos(t),60*math.sin(t)),(0,540*math.cos(t),540*math.sin(t)),20) for t in[i*math.pi/6 for i in range(12)]]; Mk=App.Placement(V(11300,27200,-700),App.Rotation(V(0,0,1),-28)).toMatrix(); reeks('Kanon - wiel',comp(wiel),[Mk*schuif(x,0,595) for x in(-430,430)],G3+'/Aankleding','ijzer')
lp_=draai([(0,-150),(60,-120),(60,-60),(125,-40),(135,200),(115,260),(105,900),(90,960),(80,1500),(105,1560),(105,1640),(52,1645),(52,1400),(0,1400)]); lp_=_tr(lp_,App.Placement(V(0,250,700),App.Rotation(V(1,0,0),78)).toMatrix()); zet('Kanon - loop',_tr(lp_,Mk),G3+'/Aankleding','ijzer'); zet('Kanon - affuit',_tr(comp([box(-480,480,-60,60,540,650),box(-170,-100,-350,1250,420,760),box(100,170,-350,1250,420,760),box(-170,170,1000,1200,150,430)]),Mk),G3+'/Aankleding','hout')
ZB=0.; log('achterzijde')
# ================================================================ vensters plaatsen, massa's uitsnijden, bekleding wegschrijven
NMV={'W':'Wit raam','W3':'Glas-in-loodraam wit','Q':'Stalen raam','D':'Deur','DB':'Boogpoortje'}
for (ty,w,h),pl_ in sorted(UN.items()):
    for dn,s,kl in venster(ty,w,h): reeks('%s %dx%d - %s'%(NMV[ty],w/10,h/10,dn),s,[p for p,_ in pl_],'7 Vensters achterzijde/%s'%NMV[ty],kl)
GAT['Olifant achter']=GAT.get('Olifant achter',[])
for nm,(g,l) in MAS.items():
    s=fuse(l); c=GAT.get(nm,[]); s=s.cut(c) if c else s; zet(nm+' - massa',s,g,'bakvoeg')
BD=0
for (g,kl),l in sorted(BUF.items()): t=np.concatenate(l); BD+=len(t); mesh('%s - %s'%(g.split(' ',1)[1].replace('/',' '),kl),t,g,kl)
log('%d driehoeken bekleding'%BD)
# ================================================================ terrein
T='8 Terrein'; zet('Grote Markt - keien',prisma([mm(p) for p in((-60,-75),(75,-75),(75,-7.2),(-60,-7.2))],-120,0),T,'waaier'); zet('Grote Markt - trottoir',prisma([mm(p) for p in((-60,-6.9),(75,-6.9),(75,1.2),(-60,1.2))],-120,8),T,'klinker'); zet('Grote Markt - goot',box(-60000,75000,-7200,-6900,-120,-12),T,'hardsteen')
zet('St. Annastraat',comp([veelvlak([[(-3500,900,-900),(4600,900,-900),(4600,34000,-900),(-3500,34000,-900)][::-1],[(-3500,900,8),(4600,900,8),(4600,34000,-600),(-3500,34000,-600)],[(-3500,900,-900),(4600,900,-900),(4600,900,8),(-3500,900,8)],[(4600,900,-900),(4600,34000,-900),(4600,34000,-600),(4600,900,8)],[(4600,34000,-900),(-3500,34000,-900),(-3500,34000,-600),(4600,34000,-600)],[(-3500,34000,-900),(-3500,900,-900),(-3500,900,8),(-3500,34000,-600)]])]),T,'klinker')
zet('Binnenplaats - kinderkopjes',prisma([mm(p) for p in((8.5,22),(18.2,23),(16.95,32.2),(12.6,43.4),(11.5,52),(3.5,52),(6.5,40),(8.7,32))],-820,-700),T,'waaier')
bb=comp([draai([(180,0),(260,60),(700,250),(1050,430),(1050,480),(960,480),(700,330),(0,330)])]); BKN=[schuif(x*1000,y*1000,8) for x,y in((-3.6,-4.6),(10.2,-4.4),(22.6,-4.6))]; reeks('Bloembak',bb,BKN,T,'steendonker'); reeks('Bloembak - aarde',Part.makeCylinder(955,20,V(0,0,430)),BKN,T,'hout')
reeks('Vlaggenmast',comp([Part.makeCylinder(130,60),Part.makeCone(62,28,11800,V(0,0,60)),Part.makeSphere(75,V(0,0,11900))]),[schuif(x*1000,-5600,8) for x in(7.45,14.9)],T,'loodwit'); reeks('Paaltje',draai([(60,0),(60,780),(75,800),(75,830),(60,850),(40,930)]),[schuif(x*1000,-6500,8) for x in np.arange(-8,34,2.8)],T,'paal')
# controle: DUBBEL = bekledingen die in hetzelfde vlak over elkaar liggen
_dub=[]
for i_,(a__,p_) in enumerate(VLK):
    for b__,r__ in VLK[:i_]:
        t_=invlak(a__,b__,r__)
        if t_ is not None and p_.intersection(t_).area>5e4: _dub.append((round(p_.intersection(t_).area/1e6,2),tuple(round(k/1000,1) for k in a__[0])))
log('DUBBEL: %d'%len(_dub)); [print('  ',d) for d in _dub[:20]]
opslaan()
