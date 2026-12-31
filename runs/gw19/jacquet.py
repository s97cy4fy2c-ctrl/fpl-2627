import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import alternatives as A
cs=A.LU.consensus(A.table()); f=A.f_; J,H,G,D=f('Jacquet:LIV'),f('Hume:SUN'),f('Gabriel:ARS'),f('De Cuyper:BHA'); I,W,S_=f('Isak:LIV'),f('Wirtz:LIV'),f('Szoboszlai:LIV'); T=f('Trafford:LEE')
pick=[f(n) for n in ('Trafford:LEE','Gabriel:ARS','De Cuyper:BHA','Hume:SUN','Wirtz:LIV','Ødegaard:ARS','Szoboszlai:LIV','Gibbs-White:NFO','Groß:BHA','Haaland:MCI','Isak:LIV')]; base=sum(cs[i] for i in pick)+cs[f('Haaland:MCI')]
print('PICK',round(base,2),{A.nm(i):round(cs[i],2) for i in (J,D,f('Mukiele:SUN'),f('Muharemović:LEE'),H,G,f('Thiago:BRE'),I,W,S_)})
for t,a in (('Jacquet, any',dict(xi_in=[J,H])),('no Isak',dict(xi_in=[J,H],xi_out=[I])),('no Szoboszlai',dict(xi_in=[J,H],xi_out=[S_])),('no Wirtz',dict(xi_in=[J,H],xi_out=[W])),('for Gabriel',dict(xi_in=[J,H],xi_out=[G])),('for Gabriel, no Isak',dict(xi_in=[J,H],xi_out=[G,I])),('for Hume',dict(xi_in=[J,G,D],xi_out=[H]))):
    r=A.solve(cs,**a); print(f"{t:22s} {r['v']-base:+.2f}",A.line(r))
for k in ('Jacquet:LIV','Araujo:LIV','De Cuyper:BHA','Mukiele:SUN'): i=f(k); print(k,A.P.OUT.get(i),'planner',round(A.P.score(i,19),2),'starts',A.P.PST.get(i))
