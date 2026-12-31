"""planner.py - the one score. Whole-path FPL planner for entry 50930.

METHOD FROZEN 29 Dec 2026. Change it only at a method review (after GW19, after GW28). Bug fixes any time.
WHEN and WHICH PATH:  planner.py --paths fh19wc20 [--first "N.Jackson>João Pedro:CHE;Calafiori>Elvedi" | --first roll] [--alts 4]
WHO (the margin):     planner.py --compare "Groß,Palmer:CHE,Rogers" --weeks 20-23     first name is the plan, the rest challenge it
TARGET SQUAD:         planner.py --paths fh19wc20 --squad 20
CAPTAIN:              printed every run for the opening week
CHIP TIMING:          planner.py --to 37 --paths fh19wc20,fh19wc31 --moves "MCI-MUN:30>32,FUL-LIV:30>32" --bb 32   expected blanks and doubles, and a Bench Boost week. Slow.
Other options: --gw N --to N --p "João Pedro:CHE=0.75" --keep --buy --ban --xi --save file.json (projections, for grading later)
Free transfers, bank and selling prices come from fpl_state.py. Not modelled: price moves, bans, why a player missed matches.
Start chance and thin records: availability.py. --start "Name:CLB=0.85" sets a player's chance for every week (use it after an injury).
--lineup --starts plans/starts_gwN.csv --outside plans/outside_gwN.csv   the whole XI and bench in one table. Columns: player (Name:CLB), then one a source.
--freehit (same two files)   the best one-week 15, with every close call. --keep and --ban force names. --bench 0 spends nothing on the bench.
--sweep N   every legal single swap against making no move, finalists re-run a fifth worse. Run this before naming anyone."""
import sys
import argparse,json,math,os,statistics as S,time,urllib.request as U
from concurrent.futures import ThreadPoolExecutor as TP
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import coo_matrix
sys.path.insert(0,'/home/user/f/skills/gameweek-review/scripts/')
import fpl_state as FS, availability as AV, lineup as LU
API='https://fantasy.premierleague.com/api/'; ENTRY=50930; CACHE='/tmp/planner_cache_v3.json'
def get(p): return json.loads(U.urlopen(U.Request(API+p,headers={'User-Agent':'Mozilla/5.0'}),timeout=45).read())
def pull():
    if os.path.exists(CACHE) and time.time()-os.path.getmtime(CACHE)<900: return json.load(open(CACHE))
    b=get('bootstrap-static/'); done=max([e['id'] for e in b['events'] if e['finished']] or [0]); cur=max([e['id'] for e in b['events'] if e['is_current']] or [done])
    ids=[e['id'] for e in b['elements'] if e['starts']>=3]; hi=get(f'entry/{ENTRY}/history/'); pk=get(f"entry/{ENTRY}/event/{FS.squad_event(hi['chips'],cur)}/picks/"); ids+=[p['element'] for p in pk['picks'] if p['element'] not in ids]
    with TP(12) as ex: full=dict(zip(map(str,ids),ex.map(lambda i:get(f'element-summary/{i}/'),ids))); h={i:v['history'] for i,v in full.items()}; past={i:v['history_past'][-2:] for i,v in full.items()}
    d=dict(past=past,b=b,fx=get('fixtures/'),h=h,pk=pk,hi=hi,tr=get(f'entry/{ENTRY}/transfers/')); json.dump(d,open(CACHE,'w')); return d
ap=argparse.ArgumentParser(); [ap.add_argument('--'+a,type=t,default=v) for a,t,v in [('gw',int,0),('to',int,0),('p',str,''),('keep',str,''),('buy',str,''),('ban',str,''),('paths',str,''),('ft',int,-1),('compare',str,''),('weeks',str,''),('squad',int,0),('moves',str,''),('bb',int,0),('save',str,''),('first',str,''),('start',str,''),('sweep',int,0),('starts',str,''),('outside',str,''),('bench',float,.05),('alts',int,0),('disc',float,.92),('ftval',float,.8),('pool',int,26)]]; ap.add_argument('--xi',action='store_true'); ap.add_argument('--lineup',action='store_true'); ap.add_argument('--freehit',action='store_true'); A=ap.parse_args()
D=pull(); D['h']={k:AV.finished_only(v,D['fx']) for k,v in D['h'].items()}; b=D['b']; T={t['id']:t['short_name'] for t in b['teams']}; E={e['id']:e for e in b['elements'] if str(e['id']) in D['h']}
GW=A.gw or next(e['id'] for e in b['events'] if e['is_next']); TO=A.to or GW+6; WK=list(range(GW,TO+1))
own=[p['element'] for p in D['pk']['picks']]; BANK=D['pk']['entry_history']['bank']/10
buy=FS.purchase_prices(D['tr'],D['hi']['chips']); A.ft=FS.free_transfers(D['hi']['current'],D['hi']['chips'],GW) if A.ft<0 else A.ft
sell=lambda i:FS.sell_price(E[i]['now_cost'],buy.get(i,E[i]['now_cost']-E[i]['cost_change_start']))/10
COST={i:(sell(i) if i in own else e['now_cost']/10) for i,e in E.items()}
def find(s):
    n,_,c=s.strip().partition(':'); r=[i for i,e in E.items() if e['web_name']==n and (not c or T[e['team']]==c)]; assert r,'unknown player '+s; return max(r,key=lambda i:E[i]['minutes'])
lst=lambda s:[find(x) for x in s.split(',') if x.strip()]
PST={find(x.split('=')[0]):float(x.split('=')[1]) for x in A.p.split(',') if '=' in x}
for z,v in (LU.read_table(A.starts) if A.starts else {}).items():
    if find(z) not in PST: PST[find(z)]=min(.97,S.mean(v.values())/100)  # predicted line-ups beat history for the opening week
OUT={find(z):v for z,v in (LU.read_table(A.outside) if A.outside else {}).items()}
for i,e in E.items():
    if e['status']=='d' and i not in PST: PST[i]=(e['chance_of_playing_next_round'] or 0)/100*AV.start_chance(D['h'][str(i)])
START={i:AV.start_chance(D['h'][str(i)]) for i in E}; START.update({find(x.split('=')[0]):float(x.split('=')[1]) for x in A.start.split(',') if '=' in x})
MINS={i:sum(x['minutes'] for x in D['h'][str(i)]) for i in E}
# team rates: 50/50 season and last six
xc={}; FX={}
for i,e in E.items():
    for h in D['h'][str(i)]:
        if h['minutes']>=90: xc.setdefault(e['team'],{})[h['round']]=float(h['expected_goals_conceded'])
for f in D['fx']:
    if f['event']: FX.setdefault((f['team_h'],f['event']),[]).append((f['team_a'],1,f['team_h_difficulty'])); FX.setdefault((f['team_a'],f['event']),[]).append((f['team_h'],0,f['team_a_difficulty']))
TI={v:k for k,v in T.items()}
for mv in A.moves.split(',') if A.moves else []:
    t_,g_=mv.strip().split(':'); h_,a_=(TI[x] for x in t_.split('-')); g0,g1=map(int,g_.split('>'))
    for u,v in ((h_,a_),(a_,h_)): r_=next(x for x in FX[(u,g0)] if x[0]==v); FX[(u,g0)].remove(r_); FX.setdefault((u,g1),[]).append(r_)
xf={}
for (t,g),l in FX.items():
    for o,_,_ in l:
        if g in xc.get(o,{}): xf.setdefault(t,{})[g]=xc[o][g]
def mix(x):
    a={t:S.mean(v.values()) for t,v in x.items()}; r={t:S.mean([v[g] for g in sorted(v)][-6:]) for t,v in x.items()}; m=S.mean(a.values()); n=S.mean(r.values()); return {t:.5*a[t]/m+.5*r[t]/n for t in x},m
DEFI,mx=mix(xc); ATT,_=mix(xf); PG={1:10,2:6,3:5,4:4}; CS={1:4,2:4,3:1,4:0}; DC={2:10,3:12,4:12}
def base(i):
    e=E[i]; h=[x for x in D['h'][str(i)] if x['starts']]; k=e['element_type']
    if len(h)<3: return None
    def r(L):
        w=sum(x['minutes']/90*DEFI[x['opponent_team']] for x in L) or 1; return sum(float(x['expected_goals']) for x in L)/w,sum(float(x['expected_assists']) for x in L)/w
    s,l=r(h),r(h[-6:]); m=min(1,sum(x['minutes'] for x in h[-6:])/len(h[-6:])/90)
    return dict(G=(s[0]+l[0])/2,A=(s[1]+l[1])/2,m=m,dc=sum((x['defensive_contribution'] or 0)>=DC.get(k,99) for x in h)/len(h),sv=sum(x['saves'] or 0 for x in h[-6:])/len(h[-6:])/3 if k==1 else 0,p90=e['total_points']/max(e['minutes'],1)*90,w=len(h)/(len(h)+10),recent=sum(x['minutes'] for x in D['h'][str(i)][-3:]))
BS={i:base(i) for i in E}
def raw(i,g):
    q=BS[i]; e=E[i]; k=e['element_type']
    if q is None or (e['status'] in 'isun' and g<=GW+1): return 0.
    t=0
    for o,home,fd in FX.get((e['team'],g),[]):
        d=DEFI[o]*(1.09 if home else .91)*q['m']; gp,ap_=PG[k]*q['G']*d,3*q['A']*d; lam=mx*DEFI[e['team']]*ATT[o]*(.91 if home else 1.09); cs=math.exp(-lam)
        x=2+gp+ap_+CS[k]*cs-(.4*lam if k<3 else 0)+2*q['dc']+q['sv']+.14*(gp+ap_); y=q['p90']*(1+.15*(3-fd))*.85
        t+=.5*x+.5*(q['w']*y+(1-q['w'])*x)
    return t
AVG={k:S.mean([raw(i,GW) for i in E if BS[i] and E[i]['element_type']==k and BS[i]['recent']>=90 and FX.get((E[i]['team'],GW))] or [3.5]) for k in (1,2,3,4)}
def score(i,g,fit=False):
    t=raw(i,g)
    if not t: return 0.
    n_=len(FX.get((E[i]['team'],g),[])) or 1; p=PST.get(i,START[i]) if g==GW and not fit else START[i]
    return n_*AV.expected(AV.trust(t/n_,MINS[i],AVG[E[i]['element_type']]),p)
elig=[i for i,e in E.items() if BS[i] and (i in own or e['web_name'] in A.first or e['web_name'] in A.compare or i in lst(A.buy) or (e['status'] in 'ad' and BS[i]['recent']>=90))]
SC={(i,g):score(i,g) for i in elig for g in WK}; tot={i:sum(SC[i,g]*A.disc**(g-GW) for g in WK) for i in elig}
FIRST=None if not A.first else [] if A.first=='roll' else [tuple(find(z) for z in m.split('>')) for m in A.first.split(';')]
P=set(own)|set(lst(A.keep))|set(lst(A.buy))|{x for m in FIRST or [] for x in m}
for k in (1,2,3,4):
    L=[i for i in elig if E[i]['element_type']==k]
    for key in (tot.get,lambda i:SC[i,GW],lambda i:tot[i]/COST[i]): P|=set(sorted(L,key=key,reverse=True)[:A.pool//(3 if k==1 else 1)//2])
def best_xi(sq,g):
    by={k:sorted((SC[i,g] for i in sq if E[i]['element_type']==k),reverse=True) for k in (1,2,3,4)}
    return by[1][0]+max(sum(by[2][:d])+sum(by[3][:m])+sum(by[4][:10-d-m]) for d in range(3,6) for m in range(2,6) if 1<=10-d-m<=3)
def swaps():
    """every legal affordable single swap: (gain this week, gain a week over the four after next, out, in)"""
    team=lambda i:E[i]['team']; W=[g for g in WK if g>GW+1][:4]; h0=best_xi(own,GW); h1={g:best_xi(own,g) for g in W}; r=[]
    for o in own:
        for i in elig:
            if i in own or i in lst(A.ban) or E[i]['element_type']!=E[o]['element_type'] or COST[i]>COST[o]+BANK+1e-9: continue
            q=[x for x in own if x!=o]+[i]
            if sum(team(x)==team(i) for x in q)<=3: r.append((best_xi(q,GW)-h0,S.mean(best_xi(q,g)-h1[g] for g in W),o,i))
    return r
def shortlist(r,k):
    out=[]
    for key in (lambda x:x[0]+4*x[1],lambda x:x[0]):
        seen=set()
        for x in sorted(r,key=key,reverse=True):
            if x[3] in seen: continue
            seen.add(x[3]); out+=[x] if x not in out else []
            if len(seen)==k: break
    return out
SWEEP=swaps() if A.sweep else []; SHORT=shortlist(SWEEP,A.sweep) if A.sweep else []; P|={x[3] for x in SHORT}
P=[i for i in P if i not in lst(A.ban)]; n=len(P); nm=lambda i:f"{E[i]['web_name']}[{T[E[i]['team']]}]"
FORM={1:(2,1,1),2:(5,3,5),3:(5,2,5),4:(3,1,3)}; CAP=next((i for i in own if E[i]['web_name']=='Haaland'),None)
def freehit(g):
    c=np.r_[np.zeros(n),[-SC[i,g] for i in P]]; R=[];lo=[];hi=[]
    def con(v,l,h): R.append(v);lo.append(l);hi.append(h)
    for k,(q,l,h) in FORM.items():
        f=np.array([E[i]['element_type']==k for i in P],float); con(np.r_[f,np.zeros(n)],q,q); con(np.r_[np.zeros(n),f],l,h)
    for t in {E[i]['team'] for i in P}: con(np.r_[[E[i]['team']==t for i in P],np.zeros(n)],0,3)
    con(np.r_[[COST[i] for i in P],np.zeros(n)],0,sum(COST[i] for i in own)+BANK+1e-6); con(np.r_[np.zeros(n),np.ones(n)],11,11); R=np.vstack(R+[np.c_[-np.eye(n),np.eye(n)]]); s=milp(c,constraints=LinearConstraint(R,lo+[-1]*n,hi+[0]*n),integrality=np.ones(2*n),bounds=Bounds(0,1))
    y=[P[j] for j in range(n) if s.x[n+j]>.5]; return -s.fun+max(SC[i,g] for i in y),y
def solve(fh=None,wc=None,first=None,limit=40,cuts=()):
    """first: list of (out,in) forced in the opening week, [] = no move, None = free choice"""
    W=[g for g in WK if g!=fh]; K=len(W); N=4*n*K+2*K; Z=lambda k,j:3*n*K+2*K+k*n+j; X=lambda k,j:k*n+j; Y=lambda k,j:(K+k)*n+j; B=lambda k,j:(2*K+k)*n+j; F=lambda k:3*n*K+k; H=lambda k:3*n*K+K+k
    c=np.zeros(N); r,q,v,lo,hi=[],[],[],[],[]
    def con(t,l,h):
        for a,x in t: r.append(len(lo)); q.append(a); v.append(x)
        lo.append(l); hi.append(h)
    ub=np.ones(N)
    for k,g in enumerate(W):
        w=A.disc**(g-GW)
        for j,i in enumerate(P): c[Y(k,j)]-=w*SC[i,g]*(0 if g==A.bb else .95); c[X(k,j)]-=w*SC[i,g]*(1 if g==A.bb else .05); con([(Y(k,j),1),(X(k,j),-1)],-1,0); c[Z(k,j)]-=w*SC[i,g]; con([(Z(k,j),1),(Y(k,j),-1)],-1,0)
        for t,(a,l,h) in FORM.items():
            J=[j for j in range(n) if E[P[j]]['element_type']==t]; con([(X(k,j),1) for j in J],a,a); con([(Y(k,j),1) for j in J],l,h)
        con([(Y(k,j),1) for j in range(n)],11,11); con([(Z(k,j),1) for j in range(n)],1,1); con([(X(k,j),COST[P[j]]) for j in range(n)],0,sum(COST[i] for i in own)+BANK+1e-6)
        for t in {E[i]['team'] for i in P}: con([(X(k,j),1) for j in range(n) if E[P[j]]['team']==t],0,3)
        for j,i in enumerate(P):
            if k: con([(B(k,j),1),(X(k,j),-1),(X(k-1,j),1)],0,9)
            else: con([(B(k,j),1),(X(k,j),-1)],-float(i in own),9)
        ub[F(k)]=5; ub[H(k)]=0 if g!=wc else 15; c[H(k)]=0
        con([(B(k,j),1) for j in range(n)]+[(F(k),-1),(H(k),-1)],-99,0)
        if k: 
            gain=1-(W[k-1]==wc)  # official rules: no extra transfer after a Free Hit or Wildcard week, saved ones are kept
            con([(F(k),1),(F(k-1),-1)]+[(B(k-1,j),1) for j in range(n)]+[(H(k-1),-1)],-9,gain)
        else: con([(F(0),1)],A.ft,A.ft)
    c[F(K-1)]-=A.ftval; [c.__setitem__(B(K-1,j),c[B(K-1,j)]+A.ftval) for j in range(n)]
    for i in lst(A.keep): con([(X(0,P.index(i)),1)],1,1)
    for i in lst(A.buy): con([(X(0,P.index(i)),1)],1,1)
    if first is not None:
        sq=set(own)-{o for o,_ in first}|{x for _,x in first}; [con([(X(0,j),1)],float(i in sq),float(i in sq)) for j,i in enumerate(P)]
    for u in cuts: con([(B(0,P.index(i)),1) for i in u],0,len(u)-1) if u else con([(B(0,j),1) for j in range(n)],1,9)
    s=milp(c,constraints=LinearConstraint(coo_matrix((v,(r,q)),shape=(len(lo),N)).tocsr(),lo,hi),integrality=np.r_[np.ones(3*n*K),np.zeros(2*K),np.ones(n*K)],bounds=Bounds(np.zeros(N),ub),options=dict(time_limit=limit,mip_rel_gap=.0015))
    if s.x is None: return None
    val=-s.fun; prev=set(own); log=[]
    for k,g in enumerate(W):
        sq={P[j] for j in range(n) if s.x[X(k,j)]>.5}; y=[P[j] for j in range(n) if s.x[Y(k,j)]>.5]; log.append((g,sorted(prev-sq,key=lambda i:E[i]['element_type']),sorted(sq-prev,key=lambda i:E[i]['element_type']),y,sorted(sq-set(y),key=lambda i:-SC[i,g]))); prev=sq
    if fh: z,fx_=freehit(fh); val+=z*A.disc**(fh-GW)
    return dict(val=val,log=log,fh=(fh,fx_) if fh else None)
def show(t,r,base):
    print(f"\n{t}: total {r['val']:.1f} ({r['val']-base:+.1f} v first path)"); 
    for g,o,i,y,be in r['log']:
        if o or A.xi and g==GW: print(f"  GW{g}: "+(', '.join(map(nm,o))+' -> '+', '.join(map(nm,i)) if o else 'roll')+(f"\n     XI {', '.join(map(nm,y))} | bench {', '.join(map(nm,be))}" if A.xi and g==GW else ''))
        elif g==GW: print(f'  GW{g}: roll')
        if g==A.squad: print(f"     TARGET SQUAD GW{g}: XI {', '.join(map(nm,y))} | bench {', '.join(map(nm,be))} | cost {sum(COST[x] for x in y+be):.1f} of {sum(COST[x] for x in own)+BANK:.1f}")
def compare():
    a,_,z=(A.weeks or f'{GW}-{GW+3}').partition('-'); wk=range(int(a),int(z or a)+1); L=lst(A.compare); m={i:S.mean(score(i,g,True) for g in wk) for i in L}
    print(f'\nWHO, GW{a}-{z or a}, points a game if fit. Plan: {nm(L[0])} {m[L[0]]:.2f}')
    for i in sorted(L[1:],key=lambda i:-m[i]): print(f"  {nm(i):24s} {m[i]:.2f}  edge {m[i]-m[L[0]]:+.2f}  {FS.verdict(m[i]-m[L[0]])}  | price {COST[i]:.1f} v {COST[L[0]]:.1f} | owned {E[i]['selected_by_percent']}%")
    q={i:S.mean(raw(i,g) for g in wk) for i in L}; pa={}
    for i in L:
        v=D['past'].get(str(i),[]); mm=sum(p['minutes'] for p in v); pa[i]=f"{sum(p['total_points'] for p in v)/mm*90:.1f}" if mm>=900 else 'n/a'
    print('SENSE TEST: if every one of them were fit, starting and as good as he has looked'); r1=sorted(L,key=lambda i:-q[i]); r2=sorted(L,key=lambda i:-m[i])
    for i in r1: print(f"  {nm(i):24s} {q[i]:.2f}  | last two seasons {pa[i]} per 90 | {MINS[i]} mins this season, start chance {START[i]:.0%}")
    if r1!=r2: print('  The two orders differ. The gap is doubt (minutes, thin record), not quality. That judgement goes to Ben, with a lean.')
def sweep(fh=None):
    """the whole market against doing nothing, each finalist re-run with its projection cut by a fifth"""
    hold=solve(fh,None,[])['val']; print(f'MARKET SWEEP: {len(SWEEP)} legal single swaps tested. Value to GW{TO} against making no move:'); rows=[]
    for a,b_,o,i in SHORT:
        r=solve(fh,None,[(o,i)]); keep={g:SC[i,g] for g in WK}
        for g in WK: SC[i,g]*=.8
        q=solve(fh,None,[(o,i)])
        for g in WK: SC[i,g]=keep[g]
        if r and q: rows.append((r['val']-hold,q['val']-hold,a,b_,o,i))
    for v,w,a,b_,o,i in sorted(rows,reverse=True):
        tag='STANDS' if min(v,w)>=0 else 'FRAGILE' if v>0 else 'no'
        print(f'  {tag:8s}{nm(o)} -> {nm(i)}: {v:+.1f}, a fifth worse {w:+.1f} | GW{GW} {a:+.1f} | later {b_:+.1f} a week | starts {START[i]:.0%}, {MINS[i]} mins')
def lineup():
    pos={i:E[i]['element_type'] for i in own}; mine={i:score(i,GW) for i in own}; cs=LU.consensus({i:dict(OUT.get(i,{}),planner=score(i,GW)) for i in set(own)|set(OUT) if BS.get(i)}); av={i:cs[i] for i in own}
    xi=LU.best(own,av,pos); bn=LU.bench(own,xi,av,pos); src=sorted({k for v in OUT.values() for k in v})
    print(f"LINE-UP GW{GW}, levelled average of the planner and {', '.join(src) or 'nothing else: get outside projections'}")
    for i in sorted(own,key=lambda i:-av[i]): print(f"  {'XI   ' if i in xi else 'bench'} {nm(i):22s} {av[i]:.2f} | planner {mine[i]:.2f} | "+' '.join(f'{k} {OUT.get(i,{}).get(k,float("nan")):.2f}' for k in src)+f" | starts {PST.get(i,START[i]):.0%} {'predicted line-ups' if i in PST else 'HISTORY ONLY'}")
    print('  bench order: '+', '.join(map(nm,bn)))
    for d,a,b_ in LU.close(own,xi,av,pos): print(f"  {'YOUR CALL' if d<.3 else 'LEAN     '} {nm(a)} over {nm(b_)} by {d:.2f}")
def free_hit(g=None):
    """best one-week 15 on the levelled average. Bench counts a little, so it can play."""
    g=g or GW; cs=LU.consensus({i:dict(OUT.get(i,{}),planner=score(i,g)) for i in set(elig)|set(OUT) if BS.get(i)}); pool=[i for i in cs if cs[i]>2 and i not in lst(A.ban)]
    for k in (1,2,3,4):  # the cheapest available names, so money can move from the bench to the XI
        for e in sorted((e for e in b['elements'] if e['element_type']==k and e['status']=='a' and e['id'] not in pool),key=lambda e:(e['now_cost'],-e['minutes']))[:6]:
            i=e['id']; E.setdefault(i,e); COST.setdefault(i,e['now_cost']/10); cs[i]=cs.get(i,0.); BS.setdefault(i,None); pool.append(i); START.setdefault(i,0.)
    n_=len(pool); must=lst(A.keep)
    c=np.r_[[-A.bench*cs[i] for i in pool],[-(1-A.bench)*cs[i] for i in pool],[-cs[i] for i in pool]]; M_,lo,hi=[],[],[]
    def con(v,l,h): M_.append(v); lo.append(l); hi.append(h)
    z=np.zeros(n_)
    for k,(q,l,h) in FORM.items():
        f=np.array([E[i]['element_type']==k for i in pool],float); con(np.r_[f,z,z],q,q); con(np.r_[z,f,z],l,h)
    for t in {E[i]['team'] for i in pool}: con(np.r_[[float(E[i]['team']==t) for i in pool],z,z],0,3)
    con(np.r_[[COST[i] for i in pool],z,z],0,sum(COST[i] for i in own)+BANK+1e-6); con(np.r_[z,np.ones(n_),z],11,11); con(np.r_[z,z,np.ones(n_)],1,1)
    R=np.vstack(M_+[np.c_[-np.eye(n_),np.eye(n_),np.zeros((n_,n_))],np.c_[np.zeros((n_,n_)),-np.eye(n_),np.eye(n_)]]); s=milp(c,constraints=LinearConstraint(R,lo+[-1]*(2*n_),hi+[0]*(2*n_)),integrality=np.ones(3*n_),bounds=Bounds(np.r_[[float(i in must) for i in pool],z,z],1),options={'time_limit':60})
    sq=[i for j,i in enumerate(pool) if s.x[j]>.5]; pos={i:E[i]['element_type'] for i in pool}; xi=LU.best(sq,cs,pos); bn=LU.bench(sq,xi,cs,pos); cap=sorted(xi,key=lambda i:-cs[i])
    print(f"FREE HIT GW{g}: {sum(cs[i] for i in xi)+cs[cap[0]]:.1f} points, cost {sum(COST[i] for i in sq):.1f} of {sum(COST[i] for i in own)+BANK:.1f}")
    def row(i): return f"{nm(i):22s} filler | {COST[i]:.1f}" if BS.get(i) is None else f"{nm(i):22s} {cs[i]:.2f} | {COST[i]:.1f} | planner {score(i,g):.2f} "+' '.join(f'{k} {v:.2f}' for k,v in OUT.get(i,{}).items())+f" | starts {PST.get(i,START[i]):.0%}{'' if i in PST else ' HISTORY ONLY'}"
    for i in xi+bn: print('  '+('XI    ' if i in xi else 'bench ')+row(i))
    print('  captain order: '+', '.join(f'{nm(i)} {cs[i]:.2f}' for i in cap[:5])); spare=sum(COST[i] for i in own)+BANK-sum(COST[i] for i in sq)
    cl=sorted((cs[a]-cs[b_],a,b_) for a in xi for b_ in pool if b_ not in sq and pos[a]==pos[b_] and COST[b_]<=COST[a]+spare+1e-6 and sum(E[x]['team']==E[b_]['team'] for x in sq if x!=a)<3)
    for d,a,b_ in [x for x in cl if x[0]<.5][:14]: print(f"  {'YOUR CALL' if d<.3 else 'LEAN     '} {nm(a)} over {nm(b_)} by {d:.2f}")
def captains():
    r=sorted(((E[i]['web_name'],score(i,GW)) for i in own if BS[i]),key=lambda x:-x[1])[:4]; hh=[x for x in ((E[i]['web_name'],score(i,GW)) for i in own if BS[i]) if x[0]=='Haaland']
    print(f"CAPTAIN GW{GW}: {FS.captain(r+[h for h in hh if h not in r])} | "+', '.join(f'{n_} {v:.1f}' for n_,v in r)+' (single points)')

import random
g=GW; cs=LU.consensus({i:dict(OUT.get(i,{}),planner=score(i,g)) for i in set(elig)|set(OUT) if BS.get(i)}); pool=[i for i in cs if cs[i]>2]
for k in (1,2,3,4):
    for e in sorted((e for e in b['elements'] if e['element_type']==k and e['status']=='a' and e['id'] not in pool),key=lambda e:(e['now_cost'],-e['minutes']))[:4]:
        i=e['id']; E.setdefault(i,e); COST.setdefault(i,e['now_cost']/10); cs[i]=0.; pool.append(i); START[i]=0.
n_=len(pool); pos={i:E[i]['element_type'] for i in pool}; BUD=sum(COST[i] for i in own)+BANK; pr=lambda i:PST.get(i,START[i]); z=np.zeros(n_)
def solve1(w,xi_in=(),ban=(),keep=(),cuts=()):
    c=np.r_[[-w*cs[i] for i in pool],[-(1-w)*cs[i] for i in pool],[-cs[i] for i in pool]]; M_,lo,hi=[],[],[]
    def con(v,l,h): M_.append(v); lo.append(l); hi.append(h)
    for k,(q,l,h) in FORM.items():
        f=np.array([pos[i]==k for i in pool],float); con(np.r_[f,z,z],q,q); con(np.r_[z,f,z],l,h)
    for t in {E[i]['team'] for i in pool}: con(np.r_[[float(E[i]['team']==t) for i in pool],z,z],0,3)
    con(np.r_[[COST[i] for i in pool],z,z],0,BUD+1e-6); con(np.r_[z,np.ones(n_),z],11,11); con(np.r_[z,z,np.ones(n_)],1,1)
    for q in cuts: con(np.r_[[float(i in q) for i in pool],z,z],0,14)
    R=np.vstack(M_+[np.c_[-np.eye(n_),np.eye(n_),np.zeros((n_,n_))],np.c_[np.zeros((n_,n_)),-np.eye(n_),np.eye(n_)]])
    lb=np.r_[[float(i in keep) for i in pool],[float(i in xi_in) for i in pool],z]; ub=np.r_[[float(i not in ban) for i in pool],np.ones(2*n_)]
    s=milp(c,constraints=LinearConstraint(R,lo+[-1]*(2*n_),hi+[0]*(2*n_)),integrality=np.ones(3*n_),bounds=Bounds(lb,ub),options={'time_limit':20,'mip_rel_gap':1e-6})
    if s.x is None: return None
    return tuple(sorted(i for j,i in enumerate(pool) if s.x[j]>.5)),[i for j,i in enumerate(pool) if s.x[n_+j]>.5]
full=lambda i:(cs[i]-(1-pr(i))*2.2)/pr(i) if pr(i)>.05 else 0
N=12000; rnd=random.Random(5); U_={}
def draw(i):
    if i not in U_: 
        q=random.Random(i); p=pr(i); f=full(i); U_[i]=[(f if x<p else 1.3 if x<p+(1-p)*.45*(p>.05) else None) for x in (q.random() for _ in range(N))]
    return U_[i]
def sim(sq,xi):
    bn=LU.bench(sq,xi,cs,pos); o=sorted(xi,key=lambda i:-cs[i]); cp,vc=o[0],o[1]; t=0; A_={i:draw(i) for i in sq}
    for n in range(N):
        out=[i for i in xi if A_[i][n] is None]; t+=sum(A_[i][n] or 0 for i in xi)
        if out:
            f={k:sum(pos[i]==k for i in xi) for k in (1,2,3,4)}
            for j in bn:
                v=A_[j][n]
                if v is None: continue
                for q in out:
                    f2=dict(f); f2[pos[q]]-=1; f2[pos[j]]+=1
                    if f2[1]==1 and f2[2]>=3 and f2[3]>=2 and f2[4]>=1: f=f2; out.remove(q); t+=v; break
                if not out: break
        a=A_[cp][n]; t+=a if a is not None else (A_[vc][n] or 0)
    return t/N
H=find('Hume:SUN'); MU=find('Mukiele:SUN'); IS=find('Isak:LIV'); DL=find('Calvert-Lewin:LEE')
# distinct starting elevens, bench worth almost nothing: cut on the XI
def top(tag,k,**kw):
    bans=[]; cs0=dict(cs); out=[]
    r0=solve1(.003,**kw); q=[(r0,())]; seen=set(); res=[]
    base=kw.pop('ban',())
    if r0: res.append(r0)
    for i in r0[1]:
        if i in kw.get('xi_in',()): continue
        r=solve1(.003,ban=tuple(base)+(i,),**kw)
        if r: res.append(r)
    res=sorted({tuple(sorted(x[1])):x for x in res}.values(),key=lambda x:-(sum(cs[i] for i in x[1])+max(cs[i] for i in x[1])))[:k]
    print('##',tag)
    for sq,xi in res:
        bn=LU.bench(sq,xi,cs,pos); print(f"  XI {sum(cs[i] for i in xi)+max(cs[i] for i in xi):.2f} | with subs {sim(sq,xi):.2f} | cost {sum(COST[i] for i in sq):.1f} | {', '.join(E[i]['web_name'] for i in sorted(xi,key=lambda i:(pos[i],-cs[i])))} | bench {', '.join(E[i]['web_name']+'['+T[E[i]['team']]+'] '+str(COST[i]) for i in bn)} = {sum(COST[i] for i in bn):.1f}")
top('Hume starts, anyone else',6,xi_in=(H,)); top('Hume starts, no Mukiele',4,xi_in=(H,),ban=(MU,)); top('no restriction',2); top('Hume starts, no Gross',3,xi_in=(H,),ban=(find('Groß:BHA'),))
for z in ('Gabriel:ARS','Mukiele:SUN','Hume:SUN','De Cuyper:BHA','Ajer:BRE','Groß:BHA','Ødegaard:ARS','Szoboszlai:LIV','Wirtz:LIV','Gibbs-White:NFO','Isak:LIV','Thiago:BRE','Haaland:MCI','Trafford:LEE'):
    i=find(z); print(z,round(cs[i],2),COST[i],f'{pr(i):.0%}',end=' | ')
