import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import alternatives as A
cs=A.LU.consensus(A.table()); f=A.f_; COST=A.COST
def show(t,xi,cap,bench=()):
    I=[f(n) for n in xi]; v=[cs.get(i,0) for i in I]; print(f"{t:34s} {sum(v)+cs[f(cap)]:.2f} | XI cost {sum(COST[i] for i in I):.1f} | "+', '.join(f"{A.nm(i)} {cs.get(i,0):.2f}" for i in I))
base=['Gabriel:ARS','Hume:SUN','Wirtz:LIV','Ødegaard:ARS','Szoboszlai:LIV','Gibbs-White:NFO','Haaland:MCI','Isak:LIV']
show('PICK Trafford DeCuyper Gross',base+['Trafford:LEE','De Cuyper:BHA','Groß:BHA'],'Haaland:MCI')
show('Raya',base+['Raya:ARS','De Cuyper:BHA','Groß:BHA'],'Haaland:MCI')
show('Mukiele',base+['Trafford:LEE','Mukiele:SUN','Groß:BHA'],'Haaland:MCI')
show('DCL for Gross',base+['Trafford:LEE','De Cuyper:BHA','Calvert-Lewin:LEE'],'Haaland:MCI')
show('Hume out, Mukiele in',[b for b in base if 'Hume' not in b]+['Trafford:LEE','De Cuyper:BHA','Mukiele:SUN','Groß:BHA'],'Haaland:MCI')
show('Thiago for Isak',[b for b in base if 'Isak' not in b]+['Trafford:LEE','De Cuyper:BHA','Thiago:BRE','Groß:BHA'],'Haaland:MCI')
show('Thiago for MGW',[b for b in base if 'Gibbs' not in b]+['Trafford:LEE','De Cuyper:BHA','Thiago:BRE','Groß:BHA'],'Haaland:MCI')
show('CURRENT SQUAD best XI',['Trafford:LEE','De Cuyper:BHA','Muharemović:LEE','Silva:BOU','Ødegaard:ARS','Wirtz:LIV','Barnes:NEW','Groß:BHA','Haaland:MCI','N.Jackson:AVL','Thiago:BRE'],'Haaland:MCI')
show('FPL SCOUT',['Trafford:LEE','Jacquet:LIV','White:ARS','Hume:SUN','Rogers:CHE','Wirtz:LIV','Gibbs-White:NFO','Eze:ARS','Haaland:MCI','Thiago:BRE','Calvert-Lewin:LEE'],'Haaland:MCI')
show('FFS BUS TEAM',['Trafford:LEE','White:ARS','Jacquet:LIV','De Cuyper:BHA','Wirtz:LIV','Gibbs-White:NFO','Rogers:CHE','Eze:ARS','Haaland:MCI','Calvert-Lewin:LEE','Thiago:BRE'],'Haaland:MCI')
