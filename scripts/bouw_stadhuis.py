"""Oude Stadhuis, Grote Markt 1, Bergen op Zoom (gevel 1611, gerestaureerd 1930-38 en 1952-54) - FreeCAD-model van de buitenkant.
Draaien: scripts/bouw.sh. Document in mm; hieronder maten in meters. x = langs de voorgevel (oost), y = naar achter (noord), z = 0 = straat = NAP + 8,6 m.
[L] laserhoogte AHN + BAG-omtrek, [H] geveltekening H. van Heeswijk (RCE 20032317), [S] opmeting P.G. Schreurs 1890-91 (RCE 20032352-54), [F] rechtgetrokken foto's, [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Oude-Stadhuis'
for f_ in('gereedschap','bekleding','beelden'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
G1='1 Stadhuis'; G2='2 De Olifant (poorthuis)'; G3='3 Achterbouw en binnenplaats'; G6='6 Daken'; GN=G1+'/Natuursteen'; GV=G1+'/Vensters en deuren'; GT=G1+'/Topgevel'
def tekst(s,x,z,h,font='DejaVu Serif',b=None):
    """tekst als vlakken, midden op x, onderkant z, hoogte h (mm); b = gewenste breedte"""
    P=Polygon()
    for p in TextPath((0,0),s,size=100,prop=FontProperties(family=font,weight='bold')).to_polygons():
        if len(p)>3: P=P.symmetric_difference(Polygon(p).buffer(0))
    a=P.bounds; k=h/(a[3]-a[1]); kx=b/(a[2]-a[0]) if b else k
    return shapely.affinity.translate(shapely.affinity.scale(P,kx,k,origin=((a[0]+a[2])/2,a[1])),x-(a[0]+a[2])/2,z-a[1])
def mal(P,x,z): return shapely.affinity.translate(P,x,z)
def lijst(prof,a,b): return profiel(prof,a,b)
def bol(x,y,z,r): return Part.makeSphere(r,V(x,y,z))
# ================================================================ 1. stadhuis: voorgevel [H][F]
A=(7.5,.3); B=(25.05,0.); MT,LT,nT=vlak(A,B); U=lambda x:(x-7.5)*1000      # x (m) -> plaats op de gevel (mm)
XO=[8.43,10.30,12.15,14.05,17.80,19.72,21.65,23.62]; X2=[8.50,10.37,12.20,14.10,17.85,19.70,21.60,23.57]; XB=[8.40,10.27,12.13,14.0,17.75,19.65,21.55,23.48]
HB=13700.; X0=16.0                               # onderkant kantelen, hart topgevel
gat=[]; vrij=[]                                  # openingen in de muur (2D) en vrij te houden bekleding
def gatb(P,d=420): gat.append(_tr(pp(P,-300,d),MT)); vrij.append(P)
def ruit(a,b,z0,z1,y):                           # glas-in-lood met rechthoekige ruitjes
    n=max(3,round((b-a)/150)); m=max(3,round((z1-z0)/185)); return [box(a+(b-a)*i/n-5,a+(b-a)*i/n+5,y,y+7,z0,z1) for i in range(1,n)]+[box(a,b,y,y+7,z0+(z1-z0)*i/m-5,z0+(z1-z0)*i/m+5) for i in range(1,m)]
def kruis(w,h,zt,luik=False,blok=True,kleur='zandsteen',onder=True):
    """kruisvenster; oorsprong midden onder. zt = hart kalf"""
    f=80; st=[box(-w/2,w/2,70,240,0,h).cut(box(-w/2+f,w/2-f,60,250,f*.6,h-f))]+[box(-48,48,72,238,0,h)]; wt=[];gl=[];ij=[];lu=[];lw=[]
    if zt: st+=[box(-w/2,w/2,76,238,zt-48,zt+48),lijst([(20,zt-20),(20,zt+15),(78,zt+48),(78,zt-48)],-w/2-10,w/2+10)]
    for a,b in((-w/2+f,-48),(48,w/2-f)):
        for z0,z1,on in(((f*.6,zt-48,True),(zt+48,h-f,False)) if zt else ((f*.6,h-f,False),)):
            if on and luik:
                lu.append(box(a,b,92,118,z0,z1)); c=(a+b)/2; m=(z0+z1)/2; t=Polygon([(a,z0),(b,z0),(c+18,m),(b,z1),(a,z1),(c-18,m)]).buffer(0); k=shapely.Point(c,m).buffer(100); d=Polygon([(c-34,m+62),(c+34,m+62),(c-34,m-62),(c+34,m-62)]).buffer(0).union(shapely.Point(c,m).buffer(10))
                lw.append(pp(t.union(k).difference(d),86,93)); continue
            wt.append(box(a,b,120,172,z0,z1).cut(box(a+36,b-36,110,180,z0+36,z1-36))); gl.append(box(a+20,b-20,150,156,z0+20,z1-20)); ij+=ruit(a+36,b-36,z0+36,z1-36,141)
            n=4; ij+=[box(a+(b-a)*i/(n+1)-7,a+(b-a)*i/(n+1)+7,96,110,z0+(0 if not on else 20),z1-20) for i in range(1,n+1)] if not on else []
            ij+=[box(a-6,b+6,100,108,z0+(z1-z0)*i/4-6,z0+(z1-z0)*i/4+6) for i in(1,2,3)]
    if blok:
        z=0.; k=0
        while z<h-60:
            q=(210,95,150,95)[k%4]; zz=min(z+(290,250)[k%2],h); st+=[box(min(e*w/2,e*(w/2+q)),max(e*w/2,e*(w/2+q)),-15,75,z+3,zz-3) for e in(-1,1)]; z=zz; k+=1
        st+=[box(-w/2-95,w/2+95,-16,75,h,h+150).cut([box(x-3,x+3,-30,-10,h,h+200) for x in(-w/6,w/6)]),lijst([(-55,h+150),(-55,h+172),(10,h+200),(10,h+140)],-w/2-60,w/2+60)]
        if onder: st.append(lijst([(-45,-75),(-45,-45),(75,0),(75,-110),(0,-110)],-w/2-60,w/2+60))
    r=[('natuurstenen kruis',comp(st),kleur),('ramen wit',comp(wt),'wit'),('glas',comp(gl),'glas'),('lood en tralies',comp(ij),'ijzer')]
    if lu: r+=[('luiken rood',comp(lu),'luikrood'),('luiken wit',comp(lw),'luikwit')]
    return r
def zetkruis(nm,delen,mats,groep):
    for dn,s,kl in delen: reeks('%s - %s'%(nm,dn),s,mats,groep,kl)
for nm,XX,w,z0,h,zt in(('Kruisvenster verdieping 1',XO,1400,6960,2490,1420),('Kruisvenster verdieping 2',X2,1280,10560,2140,1210)):
    for x in XX: gatb(sbox(U(x)-w/2,z0,U(x)+w/2,z0+h),500); vrij.append(sbox(U(x)-w/2-95,z0+h,U(x)+w/2+95,z0+h+150))
    zetkruis(nm,kruis(w,h,zt),[MT*schuif(U(x),0,z0) for x in XX],GV)
# gelede korfbogen begane grond, gebruind door het weer [F]
def korf(w,zt,ri,zb): return Polygon([(p.x,p.z) for p in BG(w,zt,ri,zb).discretize(100)])
BIN=korf(690,5960,470,2440); PR=[(0,55,95,330),(55,90,130,330),(90,150,30,330),(150,190,65,330),(190,243,-28,300)]
bp_=[]; hoog=sbox(-3e3,4210,3e3,9e3); allb=Polygon()
for i,x in enumerate(XB):
    P=BIN if i!=3 else BIN.intersection(hoog); gatb(mal(P.buffer(190,join_style=2) if i==3 else P.buffer(190),U(x),0).intersection(sbox(-1e4,2440 if i!=3 else 4210,9e4,9e4)),600); vrij.append(mal(BIN.buffer(243).intersection(sbox(-3e3,2440 if i!=3 else 4210,3e3,9e3)),U(x),0))
def boogsteen(zb):
    q=ringen(BIN,PR); q=[s.common(box(-930,930,-400,500,zb,9000)) for s in q]
    kr=BIN.buffer(290).difference(BIN.buffer(238)).intersection(sbox(-932,5420,932,9e3)); q.append(pp(kr,-85,60))                                   # waterlijst boven de boog
    if zb<3000: q+=[box(min(e*600,e*930),max(e*600,e*930),-48,300,zb-10,zb+230) for e in(-1,1)]+[box(min(e*640,e*925),max(e*640,e*925),-38,300,zb+230,zb+300) for e in(-1,1)]     # basementen
    return comp(q)
M1=[MT*schuif(U(x),0,0) for i,x in enumerate(XB) if i!=3]; M4=[MT*schuif(U(XB[3]),0,0)]
reeks('Venstertravee begane grond - gelede boog',boogsteen(2440),M1,GN,'bruin'); reeks('Venstertravee boven de deur - gelede boog',boogsteen(4210),M4,GN,'bruin')
tym=BIN.buffer(5).intersection(sbox(-2e3,5470,2e3,9e3)); reeks('Boogveld',pp(tym,120,320),M1+M4,GN,'lijst')
zetkruis('Kruisvenster begane grond',kruis(1380,3030,1880,True,False,'grijssteen'),[m*schuif(0,55,2440) for m in M1],GV); zetkruis('Bovenlicht deur',kruis(1380,1200,None,False,False,'grijssteen'),[m*schuif(0,55,4270) for m in M4],GV)
reeks('Vensterdorpel begane grond',comp([lijst([(-60,2330),(-60,2365),(330,2450),(330,2300),(0,2300)],-700,700)]),M1,GN,'lijst')
# hoofddeur [F]
DR=korf(665,3860,470,1400); xd=U(14.0); gatb(mal(DR.buffer(150),xd,0).intersection(sbox(0,1390,9e4,9e3)),700); vrij.append(mal(DR.buffer(250),xd,0).intersection(sbox(0,1390,9e4,4215)))
q=[s.common(box(-3e3,3e3,-500,900,1390,4212)) for s in ringen(DR,[(0,50,110,420),(50,95,50,420),(95,150,85,420),(150,250,-15,400)])]+[pp(DR.buffer(300).difference(DR.buffer(235)).intersection(sbox(-960,3330,960,9e3)),-95,40),lijst([(-120,4150),(-120,4190),(60,4260),(60,4120),(-40,4120)],-960,960)]+[box(min(e*905,e*975),max(e*905,e*975),-90,40,3240,3350) for e in(-1,1)]
zet('Hoofdingang - gelede omlijsting',_tr(comp(q),MT*schuif(xd,0,0)),GN,'bruin'); zet('Hoofdingang - deur',_tr(pp(DR,300,350).cut([box(x-5,x+5,290,312,1400,4000) for x in range(-560,600,140)]),MT*schuif(xd,0,0)),GV,'deurgroen'); zet('Hoofdingang - beslag',_tr(comp([box(-560,560,290,300,z-28,z+28) for z in(1750,2950)]+[Part.makeTorus(70,11,V(90,280,2350),V(0,1,0))]),MT*schuif(xd,0,0)),GV,'ijzer')
# kelderluiken [F]
KL=[(8.27,.70,1.42,-.02),(18.08,.80,1.22,-.02),(22.93,.96,1.28,-.02)]; kd=[];kr=[]
for x,w,zt,zb in KL:
    P=korf(w*1000,zt*1000,w*520,zb*1000); gatb(mal(P,U(x),0),700); vrij.append(mal(P.buffer(230),U(x),0).intersection(sbox(0,420,9e4,9e3))); kd.append(pp(mal(P,U(x),0),240,290).cut([box(U(x)+c-5,U(x)+c+5,230,252,-100,2000) for c in range(-900,950,150)]+[box(U(x)-6,U(x)+6,230,270,-100,2000)])); n=13
    R=mal(P.buffer(230).difference(P),U(x),0).intersection(sbox(0,420,9e4,9e3)); c=(U(x),420.)
    for i in range(n):
        a0,a1=math.pi*i/n,math.pi*(i+1)/n; wg=Polygon([c,(c[0]+4e3*math.cos(a0),c[1]+4e3*math.sin(a0)),(c[0]+4e3*math.cos(a1),c[1]+4e3*math.sin(a1))]); kr.append(pp(R.intersection(wg).buffer(-4),-18-(i%2)*4,250))
zet('Kelderingangen - boogstenen',_tr(comp(kr),MT),GN,'zandsteen'); zet('Kelderingangen - luiken',_tr(comp(kd),MT),GV,'deurzwart'); zet('Kelderingangen - gehengen',_tr(comp([box(U(x)+e*w*980-(e>0)*430,U(x)+e*w*980+(e<0)*430,232,241,z-14,z+14) for x,w,zt,zb in KL for e in(-1,1) for z in(260,680)]),MT),GV,'ijzer')
# nissen met Prudentia en Justitia [F]
sn=[];gd=[];xn=U(15.93)
for zb in(7480,11080):
    P=korf(345,zb+1700,345,zb); vrij.append(mal(P.buffer(125),xn,0)); gat.append(_tr(fuse([Part.makeCylinder(345,1355,V(xn,0,zb)),Part.makeSphere(345,V(xn,0,zb+1355))]).common(box(xn-400,xn+400,-20,400,0,2e4)),MT))
    R=mal(P.buffer(125).difference(P),xn,0).intersection(sbox(0,zb,9e4,9e4)); sn+=[pp(R,-32,60).cut([box(xn-900,xn+900,-60,0,zb+c-4,zb+c+4) for c in(420,900,1290)]),box(xn-480,xn-335,-62,60,zb+1290,zb+1385),box(xn+335,xn+480,-62,60,zb+1290,zb+1385),box(xn-480,xn+480,-32,60,zb-190,zb)]
    c=draai([(0,0),(70,0),(95,60),(110,110),(250,250),(285,330),(230,395),(300,440),(330,500),(310,540),(350,590),(350,640)]).translated(V(xn,30,zb-610)); sn+=[c.common(box(xn-500,xn+500,-600,60,0,3e4)),Part.makeCylinder(270,95,V(xn,-10,zb+30))]; gd+=[bol(xn+e*c_,-70,zb+1338,26) for e in(-1,1) for c_ in(375,440)]
zet('Beeldnissen - omlijsting en console',_tr(comp(sn),MT),G1+'/Beelden','lijst'); zet('Beeldnissen - vergulde knoppen',_tr(comp(gd),MT),G1+'/Beelden','goud')
mesh('Beeld Prudentia',deugd(1470),G1+'/Beelden','beeldsteen',[MT*schuif(xn,-10,11205)]); mesh('Beeld Justitia',deugd(1470,True),G1+'/Beelden','beeldsteen',[MT*schuif(xn,-10,7605)])
o=(xn+162,-180,7605+1190); at=[buis(o,(o[0],o[1],o[2]-60),5),buis((o[0]-120,o[1],o[2]-62),(o[0]+120,o[1],o[2]-62),8)]+[s for e in(-1,1) for s in(buis((o[0]+e*115,o[1],o[2]-62),(o[0]+e*115-50,o[1],o[2]-330),3),buis((o[0]+e*115,o[1],o[2]-62),(o[0]+e*115+50,o[1],o[2]-330),3),Part.makeCone(18,62,42,V(o[0]+e*115,o[1],o[2]-368)))]
zet('Justitia - weegschaal',_tr(comp(at),MT),G1+'/Beelden','goud'); zw=[staaf((xn-150,-225,7605+760),(xn-95,-150,7605+1560),40,10),buis((xn-215,-250,7605+735),(xn-95,-235,7605+775),9),buis((xn-154,-235,7605+745),(xn-162,-245,7605+640),13)]; zet('Justitia - zwaard',_tr(comp(zw),MT),G1+'/Beelden','brons'); zet('Prudentia - spiegel',_tr(comp([buis((xn-159,-190,11205+960),(xn-190,-200,11205+1180),11),Part.makeCylinder(66,14,V(xn-196,-215,11205+1240),V(.15,-1,.1))]),MT),G1+'/Beelden','goud')
# waterlijsten [F]
w1=lijst([(-150,6700),(-150,6735),(-20,6830),(20,6830),(20,6590),(-40,6590),(-95,6640)],0,LT); w2=lijst([(-105,10425),(-105,10455),(0,10520),(20,10520),(20,10350),(-30,10350)],0,LT); ng=[box(xn-480,xn+480,-400,100,zb-640,zb+1900) for zb in(7480,11080)]
zet('Waterlijst boven begane grond',_tr(w1.cut(ng),MT),GN,'bruin'); zet('Waterlijst onder verdieping 2',_tr(w2.cut(ng),MT),GN,'lijst'); vrij+=[sbox(0,6600,LT,6820),sbox(0,10360,LT,10510)]
# kantelen [F][H]
kn=[(7.5,8.09),(8.27,8.86),(9.0,9.57),(9.78,10.35),(10.55,11.10),(11.30,11.86),(12.06,12.62)]+[(a,a+.56) for a in(19.41,20.25,21.12,21.95,22.79,23.62)]+[(24.48,25.05)]
sl=[]; kp=[]; P_=sbox(0,0,LT,HB)
for a,b in kn: a,b=U(a),U(b); P_=P_.union(sbox(a,HB-5,b,14300)); kp.append(comp([box(a-55,b+55,-70,420,14300,14355),veelvlak([[(a-55,-70,14355),(b+55,-70,14355),(b+55,420,14355),(a-55,420,14355)],[(a+40,40,14420),(b-40,40,14420),(b-40,310,14420),(a+40,310,14420)]]+[[(p[0],p[1],14355),(q_[0],q_[1],14355),(q_[2],q_[3],14420),(p[2],p[3],14420)] for p,q_ in zip([(a-55,-70,a+40,40),(b+55,-70,b-40,40),(b+55,420,b-40,310),(a-55,420,a+40,310)],[(b+55,-70,b-40,40),(b+55,420,b-40,310),(a-55,420,a+40,310),(a-55,-70,a+40,40)])])]))
for (a,b),(c,d) in zip(kn,kn[1:]):
    if c-b<1: sl.append(lijst([(-50,HB),(-50,HB+30),(175,HB+75),(400,HB+30),(400,HB)],U(b),U(c)))
sl+=[lijst([(-50,HB),(-50,HB+30),(175,HB+75),(400,HB+30),(400,HB)],U(12.62),U(12.95)),lijst([(-50,HB),(-50,HB+30),(175,HB+75),(400,HB+30),(400,HB)],U(19.05),U(19.41))]
zet('Kantelen - dekstenen',_tr(comp(kp+sl),MT),GN,'grijssteen')
# ================================================================ topgevel met voluten, fronton en obelisken [H][F]
xc=U(X0); b1,b2=2310.,1290.
T1=sbox(xc-b1,HB-5,xc+b1,16950); T2=sbox(xc-b2,16950,xc+b2,19860); P_=P_.union(T1).union(T2); vol=Polygon()
for e in(-1,1):
    for cx,cz,r,x_ in((b1+420,14470,470,b1),(b2+360,17560,360,b2)):
        c=shapely.Point(xc+e*cx,cz).buffer(r); vol=vol.union(c).union(Polygon([(xc+e*x_,cz+r*1.15),(xc+e*(cx+r*.2),cz+r*.98),(xc+e*(cx+r*.75),cz-r*.6),(xc+e*(cx+r*.75),(HB if r>400 else 17060)),(xc+e*x_,HB if r>400 else 17060)]).buffer(0))
vol=vol.difference(T1).difference(T2.intersection(sbox(-1e5,17060,1e5,1e5))).difference(sbox(-1e5,16950,1e5,17060)); zet('Topgevel - voluten',_tr(pp(vol,-10,400),MT),GT,'grijssteen')
sp=[]
for e in(-1,1):
    for cx,cz,r in((b1+420,14470,470),(b2+360,17560,360)):
        t=np.linspace(0,2.6*2*math.pi,90); rr=r*.93*(1-t/t[-1]*.9); l=shapely.LineString(np.c_[xc+e*cx-e*rr*np.cos(t+1.9),cz+rr*np.sin(t+1.9)]).buffer(r*.052,cap_style=1); sp.append(pp(l,-48,10)); sp.append(bol(xc+e*cx,-10,cz,r*.13))
        sp+=[pp(shapely.LineString([(xc+e*(cx-r*1.05),cz+r*1.12),(xc+e*(cx+r*.1),cz+r*.98)]).buffer(38),-52,10)]
zet('Topgevel - voluten krullen',_tr(comp(sp),MT),GT,'lijst'); zet('Topgevel - vergulde rozetten',_tr(comp([bol(xc+e*(b1+20 if z<16000 else b2+30),-45,z,48) for e in(-1,1) for z in(14985,17985)]),MT),GT,'goud')
hl=[lijst([(-190,17000),(-190,17050),(-120,17075),(480,17075),(480,16940),(-60,16940),(-110,16965)],xc-b1-230,xc+b1+230),lijst([(-70,16500),(-70,16540),(0,16570),(0,16450),(-30,16450)],xc-b1-70,xc+b1+70),lijst([(-45,16260),(-45,16300),(0,16320),(0,16240)],xc-b1-30,xc+b1+30),box(xc-b1-40,xc+b1+40,-22,0,16560,16945),lijst([(-60,HB+20),(-60,HB+50),(0,HB+80),(0,HB)],U(12.95),U(15.2)),lijst([(-60,HB+20),(-60,HB+50),(0,HB+80),(0,HB)],U(16.8),U(19.05)),lijst([(-40,19560),(-40,19590),(0,19610),(0,19530)],xc-b2-20,xc+b2+20)]
hl+=[box(xc+e*(b1-130)-130,xc+e*(b1-130)+130,-34,0,15050,16240) for e in(-1,1)]+[box(xc+e*(b2-85)-85,xc+e*(b2-85)+85,-34,0,17080,19530) for e in(-1,1)]
fr=[(xc-b2-190,19860),(xc+b2+190,19860),(xc+b2+190,19950),(xc,20620),(xc-b2-190,19950)]; FR=Polygon(fr); hl+=[pp(FR,20,460),pp(FR.difference(Polygon([(xc-b2+60,19985),(xc+b2-60,19985),(xc,20480)])),-140,30),pp(FR.difference(FR.buffer(-62,join_style=2)).difference(sbox(xc-b2,19800,xc+b2,19900)),-190,30)]
zet('Topgevel - lijsten en fronton',_tr(comp(hl),MT),GT,'steendonker'); vrij+=[sbox(xc-b1-40,16260,xc+b1+40,17075)]
zet('Opschrift MILLE PERICULIS SUPERSUM',_tr(pp(tekst('MILLE  PERICULIS  SUPERSUM',xc,16625,190,b=3950),-36,-20),MT),GT,'goud'); zet('Jaartal 1611',_tr(pp(tekst('1611',xc,20040,210),-30,24),MT),GT,'goud')
def obelisk(z0,z1,b): return comp([box(-b*1.25,b*1.25,-b*1.25,b*1.25,0,b*.9),veelvlak([[(-b,-b,b*.9),(b,-b,b*.9),(b,b,b*.9),(-b,b,b*.9)],[(-b*.45,-b*.45,z1),(b*.45,-b*.45,z1),(b*.45,b*.45,z1),(-b*.45,b*.45,z1)]]+[[(p[0]*b,p[1]*b,b*.9),(q[0]*b,q[1]*b,b*.9),(q[0]*b*.45,q[1]*b*.45,z1),(p[0]*b*.45,p[1]*b*.45,z1)] for p,q in zip([(-1,-1),(1,-1),(1,1),(-1,1)],[(1,-1),(1,1),(-1,1),(-1,-1)])]),Part.makeSphere(b*.55,V(0,0,z1+b*.4)),Part.makeCone(b*.4,6,b*3.2,V(0,0,z1+b*.7))])
reeks('Obelisk',obelisk(0,1130,125),[MT*schuif(xc+e*(b1-10),120,17075) for e in(-1,1)],GT,'grijssteen'); reeks('Obelisk top',obelisk(0,1050,125),[MT*schuif(xc,200,20560)],GT,'grijssteen')
# luik, klokopening, ronde vensters, wapens
LK=korf(575,15440,470,13560); gatb(mal(LK,xc,0),900); KO=korf(385,18560,385,17320); gatb(mal(KO,xc,0),900); vrij+=[mal(LK.buffer(170),xc,0),mal(KO.buffer(140),xc,0)]
q=[s.common(box(-3e3,3e3,-300,400,13430,2e4)) for s in ringen(LK,[(0,60,40,300),(60,170,-45,200)])]+[box(-780,780,-90,80,13420,13560),box(-95,95,-85,20,15480,15720)]+[box(min(e*560,e*800),max(e*560,e*800),-80,20,14880,14985) for e in(-1,1)]+[s.common(box(-3e3,3e3,-300,400,17200,2e4)) for s in ringen(KO,[(0,140,-40,200)])]+[box(-560,560,-80,60,17200,17320)]+[box(min(e*370,e*560),max(e*370,e*560),-62,20,18080,18175) for e in(-1,1)]
oc=[]
for x,z,r in((-1530,15610,245),(1530,15610,245),(0,19160,200)):
    P=shapely.Point(x,z).buffer(r,quad_segs=16); gatb(mal(P,xc,0),500); vrij.append(mal(P.buffer(105),xc,0)); q+=ringen(P,[(0,45,30,250),(45,105,-38,200)]); oc+=[box(x-r,x+r,150,156,z-r,z+r)]; q+=[box(x-14,x+14,130,150,z-r,z+r),box(x-r,x+r,130,150,z-14,z+14)]
q+=[pp(shapely.LineString([(e*330,19060),(e*230,18990),(e*90,18880),(0,18800)]).buffer(34),-40,10) for e in(-1,1)]
zet('Topgevel - omlijstingen',_tr(comp(q),MT*schuif(xc,0,0)),GT,'zandsteen'); zet('Topgevel - ronde vensters glas',_tr(comp(oc),MT*schuif(xc,0,0)),GT,'glas'); zet('Topgevel - luik',_tr(pp(LK,190,235).cut([box(x-7,x+7,180,206,13000,16000) for x in range(-520,560,80)]),MT*schuif(xc,0,0)),GT,'deurzwart')
kb=draai([(0,0),(20,0),(20,-40),(262,-20),(255,20),(205,120),(175,300),(150,410),(80,455),(0,460)]); kb.translate(V(xc,350,17560)); zet('Luidklok (1614)',_tr(kb,MT),GT,'brons'); zet('Klokkenstoel en tralies',_tr(comp([box(xc-420,xc+420,300,400,18020,18130),buis((xc,350,17530),(xc,350,17400),30)]+[buis((xc+c,60,17320),(xc+c,60,18600),9) for c in range(-330,340,110)]),MT),GT,'ijzer')
SCHP=Polygon([(-215,250),(215,250),(215,-40),(150,-190),(0,-280),(-150,-190),(-215,-40)]); krans=SCHP.buffer(75).union(shapely.union_all([shapely.Point(x,z).buffer(70) for x,z in((-250,270),(250,270),(-275,0),(275,0),(0,330),(0,-330),(-170,-250),(170,-250))]))
ml=[MT*schuif(xc+e*1530,0,14520) for e in(-1,1)]; vrij+=[]
reeks('Wapenschild - vergulde krul',pp(krans.difference(SCHP),-95,10),ml,GT,'goud'); reeks('Wapen Bergen op Zoom - veld',pp(SCHP,-70,10),ml[:1],GT,'luikrood')
kz=lambda x,z:shapely.LineString([(x-48,z-48),(x+48,z+48)]).buffer(17).union(shapely.LineString([(x-48,z+48),(x+48,z-48)]).buffer(17)); reeks('Wapen Bergen op Zoom - kruisen',pp(shapely.union_all([kz(-110,150),kz(110,150),kz(0,40)]),-80,-68),ml[:1],GT,'wit'); reeks('Wapen Bergen op Zoom - bergen',pp(shapely.union_all([shapely.Point(x,z).buffer(75) for x,z in((-75,-130),(75,-130),(0,-75),(0,-170))]).intersection(SCHP),-80,-68),ml[:1],GT,'groen')
reeks('Wapen Brabant - veld',pp(SCHP,-70,10),ml[1:],GT,'zwart'); LS=shapely.LineString; leeuw=shapely.union_all([LS([(40,-150),(10,-40),(-25,70)]).buffer(48),shapely.Point(-50,140).buffer(58),LS([(-95,130),(-125,118)]).buffer(18),LS([(-30,40),(-110,60),(-140,95)]).buffer(17),LS([(-15,-10),(-100,-20),(-135,10)]).buffer(17),LS([(30,-120),(-50,-130),(-80,-195)]).buffer(20),LS([(50,-150),(60,-215),(10,-235)]).buffer(20),LS([(60,-130),(130,-90),(95,0),(150,70),(110,150)]).buffer(14),shapely.Point(110,160).buffer(26)]); reeks('Wapen Brabant - leeuw',pp(leeuw.intersection(SCHP),-82,-68),ml[1:],GT,'goud')
# ================================================================ voorgevel bekleden en muur
W_=P_.difference(shapely.union_all(vrij)); BRU=shapely.union_all([sbox(0,5250,LT,6600),sbox(0,2440,U(14.98),5250),sbox(U(16.75),2440,U(24.45),5250)]); vlekken=shapely.union_all([shapely.Point(rng.uniform(0,LT),rng.uniform(2300,6600)).buffer(rng.uniform(150,420)) for _ in range(45)])
BRU=BRU.difference(vlekken.intersection(sbox(0,0,LT,3100))); rij_=lambda s:[(a,b,s) for a,b in zip(_L,_L[1:])]
bekleed(assen(MT),W_.difference(BRU),rij_('wit'),G1+'/Metselwerk voorgevel'); bekleed(assen(MT),W_.intersection(BRU),rij_('bru'),G1+'/Metselwerk voorgevel')
o_,u_,v_,n_=assen(MT); ACHT=P_.intersection(sbox(0,HB-300,LT,2e4)).difference(shapely.union_all([mal(LK,xc,0),mal(KO,xc,0)])); bekleed((o_-n_*400,u_*-1,v_,n_*-1),shapely.affinity.scale(ACHT,-1,1,origin=(0,0)),rij_('wit'),G1+'/Metselwerk voorgevel')
for e,x,z0,z1 in((-1,xc-b1,HB,16950),(1,xc+b1,HB,16950),(-1,xc-b2,17075,19860),(1,xc+b2,17075,19860)):
    P0=o_+u_*x-(n_*400 if e<0 else n_*0); bekleed((P0,n_*(1 if e<0 else -1),v_,u_*e),sbox(0,z0,400,z1),rij_('wit'),G1+'/Metselwerk voorgevel')
mu=pp(P_,0,400); mu.transformShape(MT); zet('Voorgevel - muur',fuse(list(mu.Solids)).cut([g for g in gat]),G1+'/Muren','voeg')
ach=prisma([mm(p) for p in((7.55,1.0),(24.95,.8),(24.0,13.35),(15.25,13.35),(15.25,14.75),(6.6,14.75))],0,13500); zet('Stadhuis voorhuis - massa',ach.cut(comp([_tr(box(U(15.2),U(16.9),-100,2200,13000,14200),MT)])),G1+'/Muren','donker')
log('voorgevel')
# zijmuren in baksteen: oost boven de buren, west boven De Olifant [F]
GZ=G1+'/Metselwerk zijmuren'; MO,LO,_=vlak((25.05,.0),(24.0,13.35)); bekleed(assen(MO),sbox(0,0,LO,13500),rijen(0,False),GZ); MW,LW,_=vlak((6.6,14.75),(7.5,.3)); bekleed(assen(MW),sbox(0,9000,LW,13500),rijen(0,False),GZ)
zet('Stadhuis - goten zijkant',comp([_tr(box(0,LO,-190,40,13480,13640),MO),_tr(box(0,LW,-190,40,13480,13640),MW)]),G6+'/Goten en regenpijpen','lood')
# ================================================================ bordes [F][H]
GB=G1+'/Bordes'; xb=U(13.62); hb=1440.; D=1950.; vl=1390.
MBR=MT*schuif(xb,0,0); q=[box(-hb+270,hb-270,-D+300,0,0,vl)]; n=8; tr=265.
for e in(-1,1):
    for i in range(n): a=hb-270+i*tr if e>0 else -hb+270-(i+1)*tr; q.append(box(a,a+tr,-D+330,0,0,vl*(n-i)/(n+1)))
zet('Bordes - treden en vloer',_tr(comp(q),MBR),GB,'hardsteen')
VS=sbox(-hb,0,hb,2230); wg=[]
for e in(-1,1): VS=VS.union(Polygon([(e*(hb-10),0),(e*(hb-10),1960),(e*(hb+1650),880),(e*(hb+2080),880),(e*(hb+2080),0)]))
wp=sbox(-480,1130,480,1990); zet('Bordes - borstwering kern',_tr(pp(VS,-D+16,-D+300),MBR),GB,'voeg'); bekleed(assen(MBR*schuif(0,-D+16,0)),VS.difference(wp).difference(sbox(-hb,0,-hb+300,2230)).difference(sbox(hb-300,0,hb,2230)),rij_('wit'),GB)
q=[box(min(e*(hb+20),e*(hb-300)),max(e*(hb+20),e*(hb-300)),-D-45,-D+320,0,2230).cut([box(-9e3,9e3,-D-60,-D-30,z-4,z+4) for z in range(260,2200,290)]) for e in(-1,1)]+[lijst([(-D-95,2230),(-D-95,2290),(-D-40,2345),(-D+340,2345),(-D+340,2230)],-hb-70,hb+70)]
for e in(-1,1): q+=[staaf((e*(hb-20),-D+155,1985),(e*(hb+1660),-D+155,905),380,110),box(min(e*(hb+1620),e*(hb+2120)),max(e*(hb+1620),e*(hb+2120)),-D-30,-D+340,870,960)]+[box(min(e*(hb-10),e*(hb-300)),max(e*(hb-10),e*(hb-300)),-D+320,-330,vl,2230),box(min(e*(hb+30),e*(hb-330)),max(e*(hb+30),e*(hb-330)),-D+320,-320,2230,2300)] if 0 else [staaf((e*(hb-20),-D+155,1985),(e*(hb+1660),-D+155,905),380,110),box(min(e*(hb+1620),e*(hb+2120)),max(e*(hb+1620),e*(hb+2120)),-D-30,-D+340,870,960)]
zet('Bordes - hoekpijlers en dekstenen',_tr(comp(q),MBR),GB,'zandsteen'); reeks('Bordes - bol op voet',comp([draai([(200,0),(200,60),(120,150),(105,230),(140,290)]),Part.makeSphere(205,V(0,0,455))]),[MBR*schuif(e*(hb-150),-D+150,2345) for e in(-1,1)],GB,'grijssteen')
sh=shapely.affinity.scale(SCHP,1.05,1.05,origin=(0,0)); rl=[box(-480,480,-D-12,-D+40,1130,1990).cut(box(-425,425,-D-30,-D+18,1185,1935)),pp(mal(sh,0,1530),-D-45,-D+20)]+[pp(mal(kz(x,z),0,1530),-D-60,-D-40) for x,z in((-110,150),(110,150),(0,40))]+[pp(mal(shapely.union_all([shapely.Point(x,z).buffer(70) for x,z in((-75,-130),(75,-130),(0,-75))]),0,1530),-D-58,-D-40)]+[box(-300,300,-D-40,-D+10,1810,1860)]
for e in(-1,1): rl+=[Part.makeSphere(52,V(e*335,-D+5,1770)),buis((e*335,-D+5,1700),(e*345,-D+5,1420),62),buis((e*330,-D+5,1430),(e*300,-D+5,1210),38),buis((e*355,-D+5,1430),(e*385,-D+5,1210),38),buis((e*330,-D,1650),(e*240,-D-20,1700),26)]
zet('Bordes - gebeeldhouwd stadswapen',_tr(comp(rl),MBR),GB,'lijst')
# lantaarn aan smeedijzeren arm [F]
q=[box(-20,20,-14,0,4300,5250),buis((0,-10,5150),(0,-620,5150),15),buis((0,-10,4600),(0,-560,5130),12),Part.makeTorus(110,10,V(0,-190,4960),V(1,0,0)),buis((0,-600,5150),(0,-600,4620),8),Part.makeCone(210,40,190,V(0,-600,4430)),Part.makeCone(150,190,480,V(0,-600,3950)).cut(Part.makeCone(140,180,480,V(0,-600,3950))).common(comp([box(-300,300,-600+a-9,-600+a+9,3900,4500) for a in(-150,-75,0,75,150)]+[box(a-9,a+9,-900,-300,3900,4500) for a in(-150,-75,0,75,150)]+[box(-300,300,-900,-300,z,z+14) for z in(3950,4180,4410)])),Part.makeCone(60,160,70,V(0,-600,3880))]
zet('Lantaarn bij de deur',_tr(comp(q),MT*schuif(U(15.35),0,0)),GB,'ijzer'); zet('Lantaarn bij de deur - glas',_tr(Part.makeCone(135,175,470,V(0,-600,3955)),MT*schuif(U(15.35),0,0)),GB,'lamp')
log('bordes')
exec(compile(open(ROOT+'/scripts/deel_achter.py').read(),'deel_achter.py','exec'))
