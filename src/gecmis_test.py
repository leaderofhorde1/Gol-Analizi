import csv,io,requests,random,datetime as dt
from collections import defaultdict
L='E0 E1 E2 E3 EC SC0 SC1 SC2 SC3 D1 D2 I1 I2 SP1 SP2 F1 F2 N1 B1 P1 T1 G1'.split()
SE='1920 2021 2122 2223 2324 2425 2526 2627'.split()
F=lambda x:float(x) if x not in('',None) and x.replace('.','',1).isdigit() and float(x)>1 else None
M=[];bad=0
for se in SE:
    for l in L:
        try:
            r=requests.get(f'https://www.football-data.co.uk/mmz4281/{se}/{l}.csv',timeout=30)
            if r.status_code!=200: bad+=1;continue
            for x in csv.DictReader(io.StringIO(r.content.decode('utf-8-sig','replace'))):
                if (x.get('FTHG') or '').isdigit(): x['_l']=l;x['_s']=se;M.append(x)
        except Exception as e: bad+=1
print('BASLA maç',len(M),'dosya yok',bad)
def fair(o):
    lo,hi=.5,3
    for _ in range(40):
        k=(lo+hi)/2
        if sum((1/x)**k for x in o)>1: lo=k
        else: hi=k
    return [(1/x)**k for x in o]
S=[]  # her seçenek
for x in M:
    h,a=int(x['FTHG']),int(x['FTAG'])
    for mk,suf,res in (('1x2',['H','D','A'],['H' if h>a else 'D' if h==a else 'A']),('ou',['>2.5','<2.5'],['>2.5' if h+a>2 else '<2.5'])):
        g=lambda p:[F(x.get(p+s)) for s in suf]
        av,mx,b3,avc,mxc=g('Avg'),g('Max'),g('B365'),g('AvgC'),g('MaxC')
        if not all(av+mx+avc+mxc): continue
        fa,fc=fair(av),fair(avc)
        for i,s in enumerate(suf):
            S.append(dict(mk=mk,s=x['_s'],l=x['_l'],w=s in res,av=av[i],mx=mx[i],b3=b3[i],mxc=mxc[i],avc=avc[i],f=fa[i],fc=fc[i],id=len(S)))
print('seçenek',len(S))
def rep(n,b,o):
    if len(b)<20: print(n,'n',len(b));return
    p=[(q[o]-1) if q['w'] else -1 for q in b]; m=sum(p)/len(p); sd=(sum((z-m)**2 for z in p)/len(p))**.5/len(p)**.5
    clv=sum(q[o]*q['fc']-1 for q in b)/len(b)
    print(f"{n}: n={len(b)} isabet %{100*sum(q['w'] for q in b)/len(b):.0f} ort oran {sum(q[o] for q in b)/len(b):.2f} ROI {100*m:+.1f}% ±{196*sd:.1f} | kapanışa göre değer {100*clv:+.1f}%")
for mk in('1x2','ou'):
    T=[q for q in S if q['mk']==mk]; print('=====',mk)
    rep('hepsi ortalama oran',T,'av');rep('hepsi en yüksek oran',T,'mx')
    for al in (0,.02,.04,.06,.1):
        b=[q for q in T if q['mx']*q['f']>1+al and q['mx']<8]; rep(f'EN YÜKSEK oran, değer>%{al*100:.0f}',b,'mx')
    for al in (0,.02,.04,.06):
        b=[q for q in T if q['b3'] and q['b3']*q['f']>1+al and q['b3']<8]; rep(f'TEK SİTE Bet365, değer>%{al*100:.0f}',b,'b3')
    for al in (.02,.04): 
        for se in SE: rep(f'  en yüksek >%{al*100:.0f} sezon {se}',[q for q in T if q['s']==se and q['mx']*q['f']>1+al and q['mx']<8],'mx')
    # iddaa benzetimi: ~%21 marj
    for q in T:
        q['idd']=q['f'] and max(1.01,1/(q['f']*1.207))
    rep('İDDAA benzetimi (%21 pay) hepsi',T,'idd')
    b=[q for q in T if q['idd']*q['fc']>1]; rep('İDDAA + kapanış oranını önceden BİLSEYDİK',b,'idd'); print('   oranı: 1000 seçenekte',round(1000*len(b)/len(T),1))
    for lo,hi in((1,1.4),(1.4,1.7),(1.7,2.2),(2.2,3.5),(3.5,8),(8,99)):
        rep(f'  iddaa benzetimi adil oran {lo}-{hi}',[q for q in T if lo<=1/q['f']<hi],'idd')
