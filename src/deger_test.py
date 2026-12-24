import os,sys,time,datetime as dt,statistics as S,requests
sys.path.insert(0,'src'); import iddaa
from collections import defaultdict,Counter
s=requests.Session(); s.headers['x-apisports-key']=os.environ['API_FOOTBALL_KEY']
def get(p,**q):
    for w in (0,3,10,20):
        time.sleep(w+.15); b=s.get('https://v3.football.api-sports.io/'+p,params=q,timeout=40).json()
        if not b.get('errors'): return b
    print('hata',p,b['errors']); return {'response':[],'paging':{'total':1}}
I=iddaa.Iddaa(); ev=(I._get('events?st=1&type=0&version=0') or {}).get('events') or []
print('iddaa maç',len(ev))
for e in ev[:2]: print(e.get('hn'),e.get('an'),[(m.get('st'),m.get('sov'),[(o.get('n'),o.get('odd')) for o in m.get('o') or []]) for m in (e.get('m') or [])[:6]])
def fair(o):  # güç yöntemi ile marj temizleme
    lo,hi=0.5,3
    for _ in range(50):
        k=(lo+hi)/2
        if sum((1/x)**k for x in o)>1: lo=k
        else: hi=k
    return [(1/x)**k for x in o]
day=dt.date.today(); by=defaultdict(list)
for e in ev:
    d=e.get('d') or 0; d=d/1000 if d>1e11 else d; by[int(d)//60].append(e)
rec=[]; nfx=nm=0
MK={'1x2':('Match Winner',['Home','Draw','Away']),'ou':('Goals Over/Under',['Over 2.5','Under 2.5']),'kg':('Both Teams Score',['Yes','No'])}
for k in range(4):
    D=(day+dt.timedelta(days=k)).isoformat()
    fx={f['fixture']['id']:f for f in get('fixtures',date=D)['response']}
    p=n=1
    while p<=n and p<=120:
        b=get('odds',date=D,page=p); n=(b.get('paging') or {}).get('total') or 1; p+=1
        for it in b['response']:
            f=fx.get(it['fixture']['id'])
            if not f or f['fixture']['status']['short']!='NS': continue
            nfx+=1; h,a=f['teams']['home']['name'],f['teams']['away']['name']; t=f['fixture']['timestamp']//60
            best,sc=None,0
            for dd in range(-5,6):
                for e in by.get(t+dd,[]):
                    x=min(iddaa._sim(h,e.get('hn','')),iddaa._sim(a,e.get('an','')))
                    if x>sc: best,sc=e,x
            if sc<.65: continue
            nm+=1; W={}
            for bk in it['bookmakers']:
                for mk in bk['bets']:
                    for key,(nmk,vals) in MK.items():
                        if mk['name']==nmk:
                            v={str(z['value']):float(z['odd']) for z in mk['values']}
                            if all(q in v for q in vals): W.setdefault(key,{})[bk['name']]=[v[q] for q in vals]
            for m in best.get('m') or []:
                st=m.get('st'); o={str(z.get('n')):z.get('odd') for z in m.get('o') or []}
                if st==1: key,ks=('1x2',['1','0' if '0' in o else 'X','2'])
                elif st==101 and str(m.get('sov'))=='2.5': key,ks='ou',['Üst','Alt']
                elif st==89: key,ks='kg',['Var','Yok']
                else: continue
                od=[o.get(q) for q in ks]
                if key not in W or not all(x and x>1.01 for x in od): continue
                fs=[fair(x) for x in W[key].values()]; cons=[S.median(z) for z in zip(*fs)]; tt=sum(cons); cons=[c/tt for c in cons]
                pin=fair(W[key]['Pinnacle']) if 'Pinnacle' in W[key] else None
                for i,(x) in enumerate(od):
                    rec.append((key,ks[i],x,cons[i],pin[i] if pin else None,len(fs),f"{h}-{a} ~ {best.get('hn')}-{best.get('an')}",D,sum(1/y for y in od)-1,sum(1/y for y in (W[key].get('Bet365') or od))-1,(f['league']['country'],f['league']['name'])))
print('oranlı maç',nfx,'eşleşen',nm,'seçenek',len(rec))
for key in MK:
    r=[x for x in rec if x[0]==key]
    if not r: continue
    e=sorted(x[2]*x[3]-1 for x in r); q=[x for x in r if x[4]]; pe=[x[2]*x[4]-1 for x in q]
    print(key,len(r),'iddaa marjı %.1f%% bet365 marjı %.1f%%'%(100*S.mean(x[8] for x in r),100*S.mean(x[9] for x in r)),'ort EV %.1f%%'%(100*S.mean(e)),'EV>0:',sum(z>0 for z in e),'EV>3%:',sum(z>.03 for z in e),'| Pinnacle',len(q),'EV>0',sum(z>0 for z in pe),'EV>3%',sum(z>.03 for z in pe))
print('EN İYİ'); 
for x in sorted([x for x in rec if x[5]>=4],key=lambda x:-x[2]*x[3])[:40]: print('%+.1f%%'%(100*(x[2]*x[3]-1)),'pin %+.1f%%'%(100*(x[2]*x[4]-1)) if x[4] else 'pin yok',x[0],x[1],x[2],'adil %.2f'%(1/x[3]),'n',x[5],x[6],x[7],x[10])
