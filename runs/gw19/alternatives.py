"""alternatives.py - the best Free Hit teams under many conditions, on planner.py's own levelled average.
Usage: python3 runs/gw19/alternatives.py plans/starts_gw19.csv plans/outside_gw19.csv
Every team: 2-5-5-3, max 3 a club, inside selling prices plus bank, cheapest second goalkeeper, bench at almost no weight (s12)."""
import sys,os,random,json
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); S_=os.path.join(R,'skills/gameweek-review/scripts'); sys.path.insert(0,S_)
st,ou=sys.argv[1],sys.argv[2]; sys.argv=['planner.py','--freehit','--starts',st,'--outside',ou]
import planner as P, numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
E,T,b,LU,COST,FORM=P.E,P.T,P.b,P.LU,P.COST,P.FORM
g=P.GW; BUD=sum(COST[i] for i in P.own)+P.BANK
def table(drop=(),only=None):
    t={}
    for i in set(P.elig)|set(P.OUT):
        if not P.BS.get(i): continue
        v=dict(P.OUT.get(i,{}),planner=P.score(i,g)); v={k:x for k,x in v.items() if k not in drop and (only is None or k in only)}
        if v: t[i]=v
    return t
def pool_of(cs):
    pool=[i for i in cs if cs[i]>2]; cs=dict(cs)
    for k in (1,2,3,4):
        for e in sorted((e for e in b['elements'] if e['element_type']==k and e['status']=='a' and e['id'] not in pool),key=lambda e:(e['now_cost'],-e['minutes']))[:6]:
            i=e['id']; E.setdefault(i,e); COST.setdefault(i,e['now_cost']/10); cs.setdefault(i,0.); pool.append(i)
    return pool,cs
def solve(cs,xi_in=(),xi_out=(),cuts=(),cap=None,bench=.003,gap=0,formation=None):
    pool,cs=pool_of(cs); n=len(pool); z=np.zeros(n); M,lo,hi=[],[],[]
    c=np.r_[[-bench*cs[i] for i in pool],[-(1-bench)*cs[i] for i in pool],[-cs[i] for i in pool]]
    def con(v,l,h): M.append(v); lo.append(l); hi.append(h)
    for k,(q,l,h) in FORM.items():
        f=np.array([E[i]['element_type']==k for i in pool],float); con(np.r_[f,z,z],q,q); con(np.r_[z,f,z],l,h) if not formation or k==1 else con(np.r_[z,f,z],formation[k-2],formation[k-2])
    for t in {E[i]['team'] for i in pool}: con(np.r_[[float(E[i]['team']==t) for i in pool],z,z],0,3)
    con(np.r_[[COST[i] for i in pool],z,z],0,BUD+1e-6); con(np.r_[z,np.ones(n),z],11,11); con(np.r_[z,z,np.ones(n)],1,1)
    for u in cuts: con(np.r_[z,[float(i in u) for i in pool],z],0,10)
    A=np.vstack(M+[np.c_[-np.eye(n),np.eye(n),np.zeros((n,n))],np.c_[np.zeros((n,n)),-np.eye(n),np.eye(n)]])
    L=np.r_[z,[float(i in xi_in) for i in pool],[float(i==cap) for i in pool]]; H=np.r_[np.ones(n),[float(i not in xi_out) for i in pool],np.ones(n)]
    s=milp(c,constraints=LinearConstraint(A,lo+[-1]*(2*n),hi+[0]*(2*n)),integrality=np.ones(3*n),bounds=Bounds(L,H),options={'time_limit':60})
    if s.x is None: return None
    sq=[i for j,i in enumerate(pool) if s.x[j]>.5]; xi=[i for j,i in enumerate(pool) if s.x[n+j]>.5]; cp=[i for j,i in enumerate(pool) if s.x[2*n+j]>.5][0]
    return dict(v=sum(cs[i] for i in xi)+cs[cp],xi=sorted(xi,key=lambda i:(E[i]['element_type'],-cs[i])),bench=[i for i in sq if i not in xi],cap=cp,cost=sum(COST[i] for i in sq))
nm=lambda i:E[i]['web_name']
def line(r): return f"{r['v']:.2f} | {', '.join(map(nm,r['xi']))} (C {nm(r['cap'])}) | bench {', '.join(map(nm,r['bench']))} | {r['cost']:.1f}"
f_=P.find
if __name__=='__main__':
    cs=LU.consensus(table()); json.dump({nm(i)+':'+T[E[i]['team']]:round(v,3) for i,v in cs.items()},open('/tmp/cs19.json','w'),ensure_ascii=False)
    print('LEVELLED AVERAGE, top by position')
    for k in (1,2,3,4): print(' ',', '.join(f"{nm(i)} {cs[i]:.2f} ({COST[i]:.1f})" for i in sorted((i for i in cs if E[i]['element_type']==k),key=lambda i:-cs[i])[:16]))
    print('\nTOP TEN ELEVENS'); cuts=[]
    for _ in range(10): r=solve(cs,cuts=cuts); print(' ',line(r)); cuts.append(r['xi'])
    print('\nCONDITIONS')
    H=f_('Hume:SUN'); C=dict(HumeStarts=dict(xi_in=[H]),NoHaaland=dict(xi_out=[f_('Haaland')]),NoIsak=dict(xi_out=[f_('Isak')]),HumeNoIsak=dict(xi_in=[H],xi_out=[f_('Isak')]),DCL=dict(xi_in=[f_('Calvert-Lewin')]),HumeDCL=dict(xi_in=[H,f_('Calvert-Lewin')]),HumeThiago=dict(xi_in=[H,f_('Thiago:BRE')]),HumeDCLThiago=dict(xi_in=[H,f_('Calvert-Lewin'),f_('Thiago:BRE')]),HumeMukiele=dict(xi_in=[H,f_('Mukiele')]),HumeNoMukiele=dict(xi_in=[H],xi_out=[f_('Mukiele')]),NoGabriel=dict(xi_out=[f_('Gabriel')]),HumeNoGabriel=dict(xi_in=[H],xi_out=[f_('Gabriel')]),HumeRogers=dict(xi_in=[H,f_('Rogers')]),HumeMuharemovic=dict(xi_in=[H,f_('Muharemović')]),HumeJacquet=dict(xi_in=[H,f_('Jacquet')]),HumeNoHaaland=dict(xi_in=[H],xi_out=[f_('Haaland')]))
    for k,a in C.items():
        r=solve(cs,**a); print(f'  {k:16s}',line(r) if r else None)
    for fm in ((3,4,3),(3,5,2),(4,4,2),(4,3,3),(4,5,1),(5,3,2),(5,4,1)): r=solve(cs,xi_in=[H],formation=fm); print('  Hume',fm,line(r) if r else None)
