import sys,os,itertools
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import alternatives as A
cs=dict(A.LU.consensus(A.table())); f=A.f_; E,T,nm=A.E,A.T,A.nm
for n,p in (("Crooks:HUL",None),("O'Shea:IPS",None)): cs.setdefault(f(n),1.5)
COST=A.COST; BUD=A.BUD
st=[e for e in A.b['elements'] if e['web_name']=='Steele' and T[e['team']]=='BHA'][0]['now_cost']/10
I=f('Isak:LIV'); raw=cs[I]
XI=[f(n) for n in ('Raya:ARS','Hume:SUN','Jacquet:LIV','Elvedi:LEE','Wirtz:LIV','Gibbs-White:NFO','Barnes:NEW','Groß:BHA','Haaland:MCI','Isak:LIV','João Pedro:CHE')]; BN=[f(n) for n in ("O'Nien:SUN",'Crooks:HUL',"O'Shea:IPS")]
W,H=f('Wirtz:LIV'),f('Haaland:MCI')
cost=lambda xi:sum(COST[i] for i in xi)+sum(COST[i] for i in BN)+st
print('budget',round(BUD,1),'spent',round(cost(XI),1),'left',round(BUD-cost(XI),1)); print({nm(i):(round(cs[i],2),round(COST[i],1)) for i in XI})
for q,lab in ((None,'Isak 90% to start'),(.8,'Isak 80%')):
    if q: cs[I]=q*(raw-.09)/.91+(1-q)*1.0
    b_w=sum(cs[i] for i in XI)+cs[W]; b_h=sum(cs[i] for i in XI)+cs[H]; print('\n'+lab,'| Isak',round(cs[I],2),'| team, Wirtz (C)',round(b_w,2),'| Haaland (C)',round(b_h,2))
    left=BUD-cost(XI); club=lambda sq:max(sum(E[i]['team']==t for i in sq) for t in {E[i]['team'] for i in sq})
    out=[]
    for a in XI:
        if a in (W,H): continue
        for b_ in cs:
            if b_ in XI or b_ in BN or cs[b_]<3.8: continue
            if E[b_]['element_type']!=E[a]['element_type'] or COST[b_]-COST[a]>left+1e-6: continue
            sq=[x for x in XI if x!=a]+[b_]+BN
            if club(sq)>3: continue
            out.append((cs[b_]-cs[a],COST[b_]-COST[a],a,b_))
    out.sort(reverse=True,key=lambda x:x[0])
    for g,c,a,b_ in out[:16]: print(f'   {nm(a)} -> {nm(b_)}: {g:+.2f}, costs £{c:+.1f}m')
    pr=[]
    for x,y in itertools.combinations(out[:60],2):
        if x[2]==y[2] or x[3]==y[3] or x[1]+y[1]>left+1e-6: continue
        sq=[i for i in XI if i not in (x[2],y[2])]+[x[3],y[3]]+BN
        if club(sq)<=3: pr.append((x[0]+y[0],x[1]+y[1],x,y))
    pr.sort(reverse=True,key=lambda z:z[0])
    for g,c,x,y in pr[:8]: print(f'   PAIR {g:+.2f}, £{c:+.1f}m: {nm(x[2])} -> {nm(x[3])}, {nm(y[2])} -> {nm(y[3])}')
