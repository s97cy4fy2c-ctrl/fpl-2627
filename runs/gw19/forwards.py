import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import alternatives as A
cs=dict(A.LU.consensus(A.table())); f=A.f_; H=f('Hume:SUN'); G=f('Gabriel:ARS'); W=f('White:ARS'); base=63.80  # the recommended team after the 23:20 Solio update
F={n:f(n) for n in ('Havertz:ARS','Calvert-Lewin:LEE','Kostoulas:BHA','Delap:NFO','Groß:BHA','Isak:LIV','Thiago:BRE')}
for n,i in F.items(): print(n,round(cs[i],2),A.P.OUT.get(i),'starts',A.P.PST.get(i))
for n in ('Havertz:ARS','Calvert-Lewin:LEE','Kostoulas:BHA','Delap:NFO'):
    r=A.solve(cs,xi_in=[H,F[n]]); q=A.solve(cs,xi_in=[H,F[n]],xi_out=[F['Isak:LIV']]); print(n,f"{r['v']-base:+.2f}",A.line(r)); print('   no Isak',f"{q['v']-base:+.2f}",A.line(q))
