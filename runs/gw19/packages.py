import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import alternatives as A
cs=A.LU.consensus(A.table()); f=A.f_; C=A.COST; n=lambda s:f(s)
B=['Raya:ARS','Hume:SUN','Jacquet:LIV','Elvedi:LEE','Wirtz:LIV','Gibbs-White:NFO','Barnes:NEW','Groß:BHA','Haaland:MCI','Isak:LIV','João Pedro:CHE']
def go(t,sw,jp=None):
    c=dict(cs); 
    if jp: c[f('João Pedro:CHE')]=jp
    x=[sw.get(z,z) for z in B]; I=[f(z) for z in x]; b0=sum(c[f(z)] for z in B); print(f"{t:44s} {sum(c[i] for i in I)-b0:+.2f} | cost {sum(C[i] for i in I)-sum(C[f(z)] for z in B):+.1f} | total Wirtz C {sum(c[i] for i in I)+c[f('Wirtz:LIV')]:.1f}, Haaland C {sum(c[i] for i in I)+c[f('Haaland:MCI')]:.1f}")
J,K,L,D,G_,T_,X,E_='João Pedro:CHE','Jacquet:LIV','Elvedi:LEE','De Cuyper:BHA','Gabriel:ARS','Thiago:BRE','Calvert-Lewin:LEE','Delap:NFO'
for jp in (None,4.9):
    print('Joao Pedro at',jp or round(cs[f(J)],2)); 
    for t,s in (('Thiago for JP',{J:T_}),('DCL for JP',{J:X}),('Delap for JP',{J:E_}),('Gabriel for Jacquet',{K:G_}),('De Cuyper for Elvedi',{L:D}),('De Cuyper for Jacquet',{K:D}),('De Cuyper for Hume',{'Hume:SUN':D}),('A Thiago + Gabriel',{J:T_,K:G_}),('B DCL + Gabriel + De Cuyper/Elvedi',{J:X,K:G_,L:D}),('D Thiago + De Cuyper/Elvedi',{J:T_,L:D}),('Delap + Gabriel + De Cuyper/Elvedi',{J:E_,K:G_,L:D})): go(t,s,jp)
