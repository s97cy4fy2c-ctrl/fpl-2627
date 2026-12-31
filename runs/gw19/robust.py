import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import alternatives as A
from collections import Counter
E,T,cs0,f_,nm,LU,COST=A.E,A.T,A.LU.consensus(A.table()),A.f_,A.nm,A.LU,A.COST
H=f_('Hume:SUN')
fx=lambda names:[f_(n) for n in names]
def tot(xi,cap,cs=cs0): return sum(cs[i] for i in xi)+cs[cap]
hume=A.solve(cs0,xi_in=[H]); print('HUME BASE',A.line(hume)); free=A.solve(cs0); print('FREE',A.line(free),'| Hume costs',round(free['v']-hume['v'],2))
for t,a in (('Hume+Trafford',dict(xi_in=[H,f_('Trafford')])),('Hume+Raya',dict(xi_in=[H,f_('Raya')])),('Hume+Trafford+DCL',dict(xi_in=[H,f_('Trafford'),f_('Calvert-Lewin')])),('Hume+Trafford+noGabriel',dict(xi_in=[H,f_('Trafford')],xi_out=[f_('Gabriel')])),('Hume+Trafford+Thiago+noIsak',dict(xi_in=[H,f_('Trafford'),f_('Thiago:BRE')],xi_out=[f_('Isak')])),('Hume+DeCuyper',dict(xi_in=[H,f_('De Cuyper'),f_('Trafford')])),('Hume no Wirtz',dict(xi_in=[H],xi_out=[f_('Wirtz')])),('Hume no MGW',dict(xi_in=[H],xi_out=[f_('Gibbs-White')])),('Hume no Szob',dict(xi_in=[H],xi_out=[f_('Szoboszlai')])),('Hume no Ode',dict(xi_in=[H],xi_out=[f_('Ødegaard')])),('Hume no Gross',dict(xi_in=[H],xi_out=[f_('Groß')])),('Hume JP',dict(xi_in=[H,f_('João Pedro')])),('Hume Havertz',dict(xi_in=[H,f_('Havertz')])),('Hume Bruno',dict(xi_in=[H,f_('B.Fernandes')])),('Hume Barnes',dict(xi_in=[H,f_('Barnes')]))):
    r=A.solve(cs0,**a); print(f'  {t:28s} {r["v"]-hume["v"]:+.2f}',A.line(r))
src=sorted({k for v in A.table().values() for k in v})
print('\nLEAVE ONE SOURCE OUT (Hume starts)')
for s in src:
    c=LU.consensus(A.table(drop=[s])); r=A.solve(c,xi_in=[H]); q=A.solve(c); print(f'  no {s:8s}',', '.join(map(nm,r['xi'])),'C',nm(r['cap']),'| Hume costs',round(q['v']-r['v'],2))
random.seed(19); cn=Counter(); cc=Counter(); hc=[]; N=60
for _ in range(N):
    w=[random.choice(src) for _ in src]; tb={}
    for i,v in A.table().items():
        x={f'{s}{k}':v[s] for k,s in enumerate(w) if s in v}
        if x: tb[i]=x
    c=LU.consensus(tb,60); r=A.solve(c); q=A.solve(c,xi_in=[H]); cn.update(map(nm,q['xi'])); cc[nm(q['cap'])]+=1; hc.append(r['v']-q['v'])
print('\nSOURCES RESAMPLED',N,'times, Hume starting: share of times in the eleven'); print('  ',', '.join(f'{a} {b/N:.0%}' for a,b in cn.most_common(24))); print('   captain',dict(cc),'| Hume cost: median',round(sorted(hc)[N//2],2),'share over 0.3:',f'{sum(x>.3 for x in hc)/N:.0%}')
for k in (1,2,3,4): print(k,[(e['web_name'],T[e['team']],e['now_cost']/10,e['minutes'],e['status']) for e in sorted((e for e in A.b['elements'] if e['element_type']==k and e['status']=='a'),key=lambda e:(e['now_cost'],-e['minutes']))[:9]])
