"""simulate_budget.py - 1 Jan, 27.3m for four places (Ben: -0.3m), Ben's swaps around the Arsenal double-up. Built from simulate_white.py: squads with and without White, no-shows and automatic subs, shared clean sheets and team goals.
Means are tied to the levelled averages; goals, clean sheets and bonus give the spread. White never came on in his seven non-starts, so a missed start always brings on the sub."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, alternatives as A
cs=dict(A.LU.consensus(A.table())); f=A.f_; COST=A.COST; nm=A.nm; E=A.E; T=A.T; START=dict(A.P.START); START.update(A.P.PST)
LF=dict(LIV=2.84,ARS=2.84,MCI=2.01,BHA=2.0,LEE=1.56,SUN=1.42,NFO=1.6,BRE=2.04,HUL=.91,IPS=.61,CHE=1.98); LA=dict(LIV=.87,ARS=.61,MCI=1.13,BHA=1.27,LEE=.9,SUN=.91,NFO=.98,BRE=1.09,HUL=1.42,IPS=2.84,CHE=1.19)
GA={'Haaland':(.72,.13),'Isak':(.68,.15),'Thiago':(.62,.2),'Calvert-Lewin':(.48,.12),'Wirtz':(.385,.41),'Szoboszlai':(.27,.37),'Gibbs-White':(.37,.33),'Ødegaard':(.25,.42),'Groß':(.3,.34),'Gabriel':(.17,.06),'White':(.03,.27),'De Cuyper':(.2,.26),'Hume':(.1,.17),'Mukiele':(.1,.1),'Muharemović':(.06,.05),"O'Nien":(.07,.06),'Egan':(.04,.02),'Tzolis':(.3,.3),'Crooks':(.05,.05)}
DC={'Gabriel':.28,'Muharemović':.56,'Mukiele':.45,"O'Nien":.45,'Hume':.07,'White':.1,'Szoboszlai':.2,'Egan':.5}
def sim(ids,N,rng,Wp,Wv):
    teams={T[E[i]['team']] for i in ids}; gf={t:rng.poisson(LF.get(t,1.2),N) for t in teams}; ga={t:rng.poisson(LA.get(t,1.5),N) for t in teams}; P={};S={}
    for i in ids:
        n=nm(i); t=T[E[i]['team']]; k=E[i]['element_type']; g_,a_=GA.get(n,(0,0)); p=Wp if n=='White' else START.get(i,0.)
        G=rng.binomial(gf[t],min(.9,g_/LF.get(t,1.2))); As=rng.binomial(gf[t],min(.9,a_/LF.get(t,1.2))); c0=(ga[t]==0)
        full=rng.random(N)<(.82 if n in('White','De Cuyper') else .97)
        x=2.*full+1.*~full+{1:10,2:6,3:5,4:4}[k]*G+3*As+{1:4,2:4,3:1,4:0}[k]*(c0&full)-(k<3)*(ga[t]//2)+2*(rng.random(N)<DC.get(n,0))
        x=x+np.minimum(3,(G>0)*1.3*(rng.random(N)<.75)+(As>0)*.8*(rng.random(N)<.6)+(c0&(k<3))*.9*(rng.random(N)<.45))
        cam=0. if n=='White' or k<3 else .55
        m=Wv if n=='White' else (cs.get(i,0)-(1-p)*cam)/p if p>.05 and cs.get(i,0)>0 else 0
        x=x+(m-x.mean()) if m else x*0
        st=rng.random(N)<p; cm=rng.random(N)<cam; P[i]=np.where(st,x,np.where(cm,1.,0.)); S[i]=st|cm
    return P,S
def score(P,S,xi,bench,cap,vice,N):
    k=lambda i:E[i]['element_type']; tot=sum(P[i] for i in xi)+np.where(S[cap],P[cap],P[vice]); 
    used={b:np.zeros(N,bool) for b in bench}; cnt={q:sum(S[i]&(k(i)==q) for i in xi).astype(int) if True else 0 for q in (1,2,3,4)}
    miss={q:sum((~S[i]) for i in xi if k(i)==q) if any(k(i)==q for i in xi) else np.zeros(N,int) for q in (1,2,3,4)}
    out=sum(miss[q] for q in (2,3,4)); need={2:3,3:2,4:1}
    for b in bench[1:]:
        q=k(b); gap=np.zeros(N,bool)
        for z in (2,3,4):
            if z!=q: gap|=(cnt[z]<need[z])
        short=sum(np.maximum(0,need[z]-cnt[z]) for z in (2,3,4))
        ok=S[b]&(out>0)&((cnt[q]<need[q])|(out>short)); tot=tot+np.where(ok,P[b],0.); cnt[q]=cnt[q]+ok; out=out-ok
    return tot
sq=lambda s:[f(z) for z in s.split(',')]

GA.update({'Barnes':(.27,.2),'Jacquet':(.06,.05),'Elvedi':(.04,.06),'João Pedro':(.45,.12),'Calafiori':(.1,.1)}); DC.update({'Jacquet':.39,'Elvedi':.33})
LF['NEW']=1.2; LA['NEW']=1.98

GA.update({'Bogle':(.13,.13),'Kayode':(.06,.19)}); DC.update({'Bogle':.2})
fm=lambda d,m,fw,sub="O'Nien:SUN":(f'Trafford:LEE,{d},De Cuyper:BHA,Wirtz:LIV,Gibbs-White:NFO,Barnes:NEW,{m},Haaland:MCI,Isak:LIV,{fw}',f"Leno:FUL,{sub},Crooks:HUL,O'Shea:IPS")
H='Hume:SUN'; W='White:ARS'; GR='Groß:BHA'; SZ='Szoboszlai:LIV'; OD='Ødegaard:ARS'; TH='Thiago:BRE'; DL='Calvert-Lewin:LEE'; MK='Mukiele:SUN'; GB='Gabriel:ARS'
C={'Gabriel, Gross, Thiago (0.3 over)':fm(f'{H},{GB}',GR,TH),
'White, Gross, Thiago':fm(f'{H},{W}',GR,TH),
'White, Szoboszlai, Thiago':fm(f'{H},{W}',SZ,TH),
'White, Szoboszlai, Thiago, Mukiele sub':fm(f'{H},{W}',SZ,TH,MK),
'White, Szob, Thiago, Mukiele on, Hume sub':fm(f'{MK},{W}',SZ,TH,H),
'Mukiele, Szoboszlai, Thiago':fm(f'{H},{MK}',SZ,TH),
'Bogle, Szoboszlai, Thiago':fm(f'{H},Bogle:LEE',SZ,TH),
'Jacquet, Odegaard, Thiago':fm(f'{H},Jacquet:LIV',OD,TH),
'Gabriel, Gross, DCL':fm(f'{H},{GB}',GR,DL),
'Gabriel, Szoboszlai, DCL':fm(f'{H},{GB}',SZ,DL)}
N=60000; allp={i for a,b in C.values() for i in sq(a)+sq(b)}
for Wp,Wv in ((.75,5.3),(.85,5.3)):
    rng=np.random.default_rng(19); P,S=sim(allp,N,rng,Wp,Wv); base=None; print(f'White starts {Wp:.0%}, worth {Wv} if he does')
    for t,(a,b) in C.items():
        xi,be=sq(a),sq(b); v=score(P,S,xi,be,f('Wirtz:LIV'),f('Haaland:MCI'),N); base=v if base is None else base
        print(f"   {t:44s} {v.mean():.2f} ({v.mean()-base.mean():+.2f}) | bottom tenth {np.quantile(v,.1):.0f} top tenth {np.quantile(v,.9):.0f} | averages only {sum(cs[i] for i in xi):.2f}")
