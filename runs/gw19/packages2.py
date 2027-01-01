import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import alternatives as A
cs=A.LU.consensus(A.table()); f=A.f_; C=A.COST
B=['Raya:ARS','Hume:SUN','Jacquet:LIV','Elvedi:LEE','Wirtz:LIV','Gibbs-White:NFO','Barnes:NEW','Groß:BHA','Haaland:MCI','Isak:LIV','João Pedro:CHE']
for z in ('Trafford:LEE','Raya:ARS','White:ARS','Gabriel:ARS','Calafiori:ARS','J.Timber:ARS','Saliba:ARS','Mosquera:ARS','Hincapie:ARS','Hincapié:ARS'):
    try: print(z,round(cs[f(z)],2),C[f(z)])
    except Exception as e: print(z,'?',e)
def go(t,sw):
    x=[sw.get(z,z) for z in B]; I=[f(z) for z in x]; b0=sum(cs[f(z)] for z in B); print(f"{t:52s} {sum(cs[i] for i in I)-b0:+.2f} | cost {sum(C[i] for i in I)-sum(C[f(z)] for z in B):+.1f} | Wirtz C {sum(cs[i] for i in I)+cs[f('Wirtz:LIV')]:.2f}")
R,J,K,L,D,G_,T_,X,W,TR='Raya:ARS','João Pedro:CHE','Jacquet:LIV','Elvedi:LEE','De Cuyper:BHA','Gabriel:ARS','Thiago:BRE','Calvert-Lewin:LEE','White:ARS','Trafford:LEE'
go('last advice: DCL, Gabriel, De Cuyper',{J:X,K:G_,L:D})
go('his: Trafford, De Cuyper, White, Thiago',{R:TR,J:T_,K:W,L:D})
go('Trafford, De Cuyper, Gabriel, Thiago',{R:TR,J:T_,K:G_,L:D})
go('Trafford, De Cuyper, Gabriel, DCL',{R:TR,J:X,K:G_,L:D})
go('Raya, De Cuyper, White, Thiago',{J:T_,K:W,L:D})
go('Trafford, De Cuyper, Jacquet, Thiago',{R:TR,J:T_,L:D})
go('Raya, De Cuyper, Jacquet, Thiago',{J:T_,L:D})
