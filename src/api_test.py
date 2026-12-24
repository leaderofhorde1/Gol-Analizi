import os,time,datetime as dt,statistics as S,requests
from collections import Counter,defaultdict
s=requests.Session(); s.headers['x-apisports-key']=os.environ['API_FOOTBALL_KEY']
def get(p,**q):
    for w in (0,3,10,20):
        time.sleep(w+.12)
        try: b=s.get('https://v3.football.api-sports.io/'+p,params=q,timeout=40).json()
        except Exception: continue
        if not b.get('errors'): return b
    return {'response':[],'paging':{'total':1}}
def fair(o):
    lo,hi=.5,3
    for _ in range(40):
        k=(lo+hi)/2
        if sum((1/x)**k for x in o)>1: lo=k
        else: hi=k
    return [(1/x)**k for x in o]
MK={'1x2':('Match Winner',['Home','Draw','Away']),'ou':('Goals Over/Under',['Over 2.5','Under 2.5']),'kg':('Both Teams Score',['Yes','No'])}
R=[];bk=Counter();calls=0;today=dt.date.today();lag=[]
print('BASLA')
for k in range(-9,2):
    D=(today+dt.timedelta(days=k)).isoformat(); fx={f['fixture']['id']:f for f in get('fixtures',date=D)['response']}
    p=n=1;c=0
    while p<=n and p<=150:
        b=get('odds',date=D,page=p);calls+=1;n=(b.get('paging')or{}).get('total')or 1;p+=1
        for it in b['response']:
            f=fx.get(it['fixture']['id']); 
            if not f: continue
            c+=1; W=defaultdict(dict); h,a=f['goals']['home'],f['goals']['away']; st=f['fixture']['status']['short']
            sc=f['score']['fulltime']; h,a=sc['home'],sc['away']
            try: lag.append((f['fixture']['timestamp']-dt.datetime.fromisoformat(it['update']).timestamp())/3600)
            except Exception: pass
            for B in it['bookmakers']:
                bk[B['name']]+=1
                for m in B['bets']:
                    for key,(nm,vals) in MK.items():
                        if m['name']==nm:
                            v={str(z['value']):float(z['odd']) for z in m['values']}
                            if all(q in v and v[q]>1 for q in vals): W[key][B['name']]=[v[q] for q in vals]
            for key,w in W.items():
                if len(w)<5: continue
                fs=[fair(x) for x in w.values()]; con=[S.median(z) for z in zip(*fs)]; t=sum(con); con=[z/t for z in con]
                for i in range(len(con)):
                    od=sorted(((x[i],nm) for nm,x in w.items()),reverse=True)
                    win=None
                    if st in('FT','AET','PEN') and h is not None: win=(('h' if h>a else 'd' if h==a else 'a')=='hda'[i]) if key=='1x2' else ((h+a>2)==(i==0)) if key=='ou' else ((h>0 and a>0)==(i==0))
                    R.append((D,key,i,con[i],od[0][0],od[1][0],od[0][1],win,len(w),k))
    print(D,'sayfa',n,'maç',c)
print('istek',calls,'siteler',bk.most_common(20)); print('oran son güncelleme maçtan kaç saat önce medyan',S.median(lag) if lag else None)
def rep(n,b,j):
    b=[x for x in b if x[7] is not None]
    if len(b)<10: print(n,'n',len(b));return
    p=[x[j]-1 if x[7] else -1 for x in b];m=sum(p)/len(p);sd=(sum((z-m)**2 for z in p)/len(p)/len(p))**.5
    print(f"{n}: n={len(b)} ROI {100*m:+.1f}% ±{196*sd:.1f} beklenen {100*sum(x[3]*x[j]-1 for x in b)/len(b):+.1f}%")
for key in MK:
    T=[x for x in R if x[1]==key]; rep(key+' hepsi en iyi oran',T,4)
    for al in(0,.02,.03,.05): rep(f'{key} en iyi >%{al*100:.0f}',[x for x in T if x[3]*x[4]>1+al and x[4]<8],4); rep(f'{key}   2. en iyi >%{al*100:.0f}',[x for x in T if x[3]*x[5]>1+al and x[5]<8],5)
print('hangi site en iyi (>%2)',Counter(x[6] for x in R if x[3]*x[4]>1.02 and x[4]<8).most_common(10))
print('gelecek maçlarda >%2 aday',sum(1 for x in R if x[9]>=0 and x[7] is None and x[3]*x[4]>1.02 and x[4]<8))
