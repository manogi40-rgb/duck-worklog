import json, random, datetime as dt
random.seed(7)
AREAS=[253,363,363,416,140]
def alloc(total):
    s=sum(AREAS); r=[int(total*a/s) for a in AREAS]; r[0]+=total-sum(r); return {str(i+1):v for i,v in enumerate(r)}
def ds(d): return d.isoformat()
store={'cycles':{},'entries':{},'days':{},'settle':{},'todos':{},'settings':{},'usage':{},'backups':{},'sfiles':{}}
eid=[0]
def ent(c,d,h,t,q,ft=None,pen=0):
    eid[0]+=1; e={'c':c,'d':ds(d),'h':h,'t':t,'q':q,'by':'u1','at':0}
    if ft: e['ft']=ft
    if pen: e['pen']=pen
    store['entries']['e%d'%eid[0]]=e
# 사료통(1동·5동)으로 받은 사료는 앱처럼 칸막이 안 동끼리 마릿수대로 나눠 적는다
def penfeed(c,d,heads,p,q,ft):
    m=[1,2,3] if p==1 else [5,4]; s=sum(heads[str(h)] for h in m); left=q
    for h in m[1:]:
        v=round(q*heads[str(h)]/s); left-=v; ent(c,d,h,'feed',v,ft,p)
    ent(c,d,p,'feed',left,ft)
WX=['clear','partly','cloudy','clear','rain','clear','partly','snow']
def make_cycle(stock, total, end_day, split_day, shipped=None, base_t=0.0):
    cid=stock.strftime('%Y%m%d')+'_%d'%total
    heads=alloc(int(round(total*1.02))); doc=alloc(total)
    store['cycles'][cid]={'stockDate':ds(stock),'total':total,'heads':{k:v for k,v in heads.items()},'docHeads':doc,'extra':0,
        'note':'○○부화장 · 체리밸리','serviceRate':0.02,'expectedWeight':None,'createdAt':0}
    if shipped: store['cycles'][cid]['shipDate']=ds(shipped)
    # 크럼블: 입식 이틀 전 1동·5동 사료통
    penfeed(cid,stock-dt.timedelta(days=2),heads,1,2500,'crumble'); penfeed(cid,stock-dt.timedelta(days=2),heads,5,1200,'crumble')
    for day in range(1,end_day+1):
        d=stock+dt.timedelta(days=day-1)
        houses=[1,5] if day<split_day else [1,2,3,4,5]
        for h in houses:
            dead=max(0,int(random.gauss(9 if day<5 else 4 if day<15 else 2, 2)))
            cull=max(0,int(random.gauss(2 if day>10 else 0.5,1.2)))
            if h==5 and day>=split_day: dead//=2
            if dead: ent(cid,d,h,'dead',dead)
            if cull: ent(cid,d,h,'cull',cull)
        # 외부 날씨
        ot=base_t+6-day*0.15+random.uniform(-3,3)
        store['days']['%s_%s_0'%(cid,ds(d))]={'c':cid,'d':ds(d),'h':0,'wx':random.choice(WX),'tmax':round(ot+6,1),'tmin':round(ot-5,1),'hmax':random.randint(70,95),'hmin':random.randint(35,55),'ws':round(random.uniform(0.5,4),1),'wd':random.choice(['북','북서','서','남동'])}
        for h in [1,2,3,4,5]:
            if day<split_day and h not in (1,5):
                if day==split_day-1: pass
                continue
            heads_now=int(heads[str(h)])
            it=max(18,32-day*0.45)+random.uniform(-1,1)
            dd={'c':cid,'d':ds(d),'h':h,'tmax':round(it+2,1),'tmin':round(it-2,1),'hmax':random.randint(70,85),'hmin':random.randint(50,62),
                'wat':round(heads_now*(0.05+day*0.012)*random.uniform(.93,1.07)),'fdm':round(60+day*9*random.uniform(.9,1.1))}
            if day==split_day: dd['mv']=True
            if day in (split_day+5, split_day+13) and h!=5: dd['rot']=True; dd['wat']=round(dd['wat']*.85); dd['fdm']=round(dd['fdm']*.85)
            if day==split_day+7: dd['hk']=True; dd['hkg']=300
            store['days']['%s_%s_%d'%(cid,ds(d),h)]=dd
        if day in (split_day-6,):
            penfeed(cid,d,heads,1,4000,'early'); penfeed(cid,d,heads,5,2000,'early')
        if day==split_day:
            for h,q in ((2,2500),(3,2500),(4,3000)): ent(cid,d,h,'feed',q,'early')
        for k in range(1,6):
            if day==split_day+4*k and day<=end_day-1:
                for h,q in ((1,2300),(2,3200),(3,3200),(4,3700),(5,1300)): ent(cid,d,h,'feed',q,'late')
                for h,r in ((1,420+60*k),(2,300+40*k),(3,350+30*k),(4,380+50*k),(5,150+20*k)): store['days']['%s_%s_%d'%(cid,ds(d),h)]['rem']=r
    store['days']['%s_%s_1'%(cid,ds(stock+dt.timedelta(days=2)))]['memo']='물통 높이 조절'
    k='%s_%s_3'%(cid,ds(stock+dt.timedelta(days=split_day+4)))
    if k in store['days']: store['days'][k]['memo']='3동 설사 조금 보임, 관찰'
    if k in store['days']: store['days'][k]['med']='전해질 2kg (음수)'
    k2='%s_%s_2'%(cid,ds(stock+dt.timedelta(days=end_day-1)))
    if k2 in store['days']: store['days'][k2]['med']='비타민제 1L'
    return cid
TERMS={'live':2150,'chick':1250,'feed':760,'feedLate':720,'eco':30,'otherSub':0}
a=make_cycle(dt.date(2026,7,15),14500,42,14,shipped=dt.date(2026,8,25),base_t=24)
store['settle'][a]={'c':a,'terms':TERMS,'ship':{'date':'2026-08-25','heads':14150,'weights':[11000,10950,10980,10935]},'shipBackedUp':True,'etc':[]}
b=make_cycle(dt.date(2026,9,10),15000,42,15,shipped=dt.date(2026,10,21),base_t=14)
store['settle'][b]={'c':b,'terms':TERMS,'ship':{'date':'2026-10-21','heads':14650,'weights':[11450,11400,11430,11428]},'shipBackedUp':True,'etc':[{'name':'약품비','amt':350000,'memo':'영양제'}]}
c=make_cycle(dt.date(2026,11,12),15000,24,15,base_t=3)
store['settle'][c]={'c':c,'terms':TERMS}
p='20270108_0'
store['cycles'][p]={'stockDate':'2027-01-08','total':0,'heads':{},'docHeads':{},'extra':0,'note':'','serviceRate':0.02,'expectedWeight':None,'createdAt':0}
store['settings']['index']={'ids':[a,b,c,p]}
store['settings']['defaults']={'terms':TERMS}
store['settings']['subsidy']={'fuel':{str(m):v for m,v in zip(range(1,13),[100,100,80,50,0,0,0,0,0,50,80,100])},'litter':{str(m):30 for m in range(1,13)}}
store['usage']['__TODAY__']={'total':8350,'by':{'owner':6100,'staff':2250}}
store['settings']['supplies']={'items':{'s1':{'cat':'cons','name':'LED 전구 20W','unit':'개','buys':[{'d':'2026-11-20','q':20,'price':60000,'shop':'○○철물'}],'uses':[{'d':'2026-12-01','q':3,'memo':'3동 조명 교체'}]},'s2':{'cat':'cons','name':'케이블 타이 300mm','unit':'봉','buys':[{'d':'2026-10-02','q':5,'price':25000,'shop':'○○철물'}],'uses':[{'d':'2026-11-15','q':2}]},'s3':{'cat':'mach','name':'온풍기 (2동)','memo':'○○ 40만kcal, 2022년 설치','logs':[{'t':'buy','d':'2026-11-05','part':'점화 플러그','q':4,'amt':48000,'shop':'△△기계'},{'t':'svc','d':'2026-11-28','title':'점화 플러그 교체','part':'점화 플러그','q':2},{'t':'fix','d':'2026-10-14','title':'송풍 모터 소음 → 베어링 교체','amt':180000,'shop':'△△기계'}]},'s4':{'cat':'eq','name':'굴삭기 DX55','memo':'2019년식','logs':[{'t':'buy','d':'2026-09-12','part':'엔진오일 20L','q':2,'amt':220000,'shop':'○○농기계'},{'t':'buy','d':'2026-09-12','part':'오일 필터','q':2,'amt':36000,'shop':'○○농기계'},{'t':'svc','d':'2026-09-20','title':'엔진오일·필터 교환','part':'오일 필터','q':1,'hr':2350},{'t':'fix','d':'2026-11-03','title':'유압호스 터짐 교체','amt':350000,'shop':'○○중기','hr':2412}]},'s5':{'cat':'eq','name':'트랙터 (LS)','logs':[{'t':'svc','d':'2026-08-30','title':'로터리 칼날 교체','amt':240000,'shop':'○○농기계'}]}}}
store['todos']['t1']={'side':'o2s','text':'4동 급수라인 청소','done':False,'at':1764900000000,'by':'owner','h':4}
store['todos']['t2']={'side':'o2s','text':'왕겨 300kg 2동에 깔기','done':False,'at':1764900000000,'by':'owner','h':2}
store['todos']['t3']={'side':'s2o','text':'소독약 주문 필요','done':False,'at':1764900000000,'by':'staff','h':0}
open('/home/claude/duck-worklog/_tools/manual/seed.json','w').write(json.dumps(store,ensure_ascii=False))
print(a,b,c,len(store['entries']),len(store['days']))
