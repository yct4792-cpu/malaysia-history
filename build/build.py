"""从 build/ 里的文本源生成 data-*.js、en-*.js、lib/geo.js。
用法: python3 build.py [含 Natural Earth geojson 的文件夹；省略则保留现有 lib/geo.js]
需要 ne_10m_admin_1_states_provinces.geojson 和 ne_50m_admin_0_countries.geojson。"""
import json, sys, os
here=os.path.dirname(os.path.abspath(__file__)); out=os.path.dirname(here)
sys.path.insert(0,here); import content as M
J=lambda o: json.dumps(o, ensure_ascii=False, separators=(',',':'))
def lines(f): return [l.rstrip('\n') for l in open(os.path.join(here,f),encoding='utf-8') if l.strip()]
def W(name, body): open(os.path.join(out,name),'w',encoding='utf-8').write(body)
def wjs(name, d): W(name, ''.join(f'window.{k}={J(v)};\n' for k,v in d.items()))
def wen(name, d): W(name, 'var EN = window.EN = window.EN || {};\n'+''.join(f'EN.{k}={J(v)};\n' for k,v in d.items()))
num=lambda s: int(s) if s.strip() else None

GROUPS=[('pre','史前时代','Prehistory','#8c6a2f'),('early','早期王国与港市','Early kingdoms and ports','#c2410c'),('melaka','马六甲与同期苏丹国','Melaka and its age','#b91c1c'),
 ('states','各州苏丹王朝','The state sultanates','#15803d'),('euro','葡、荷与暹罗','Portuguese, Dutch and Siam','#6b4c9a'),('brit','英殖民与日占','British rule and occupation','#1d4ed8'),
 ('indep','走向独立','Road to independence','#0e7490'),('msia','马来西亚','Malaysia','#9a3412')]
L=lines('periods.txt'); PER=[]; EP={}
assert len(L)%5==0,len(L)
for i in range(0,len(L),5):
    a=L[i].split('|'); assert len(a)==16, a
    pid,g,fl,s,e,n,full,en,enfull,cap,ecap,f,ef,l,el,q=a
    d,de=L[i+1],L[i+2]; h,he=L[i+3].split(';'),L[i+4].split(';'); assert len(h)==len(he),pid
    e=None if e=='null' else num(e)
    PER.append(dict(id=pid,n=n,full=full,en=en,s=int(s),e=e,approx=int('a' in fl),period=int('p' in fl),g=g,cap=cap,f=f,l=l,d=d,h=h,q=q))
    EP[pid]=dict(n=en,full=enfull,cap=ecap,f=ef,l=el,d=de,h=he)
PIDS={p['id'] for p in PER}
wjs('data-periods.js',{'GROUPS':[dict(id=g,n=z,c=c) for g,z,e,c in GROUPS],'PER':PER}); wen('en-periods.js',{'GROUPS':{g:e for g,z,e,c in GROUPS},'PER':EP})
# 君主
RUL={}; ER={}; p=None
for l in lines('rulers.txt'):
    if l[0]=='@': p=l[1:]; assert p in PIDS,p; continue
    a=l.split('|'); t,en,s,e,z,en_note=a[:6]; ap=0; b=dd=None
    for x in a[6:]:
        if x=='a': ap=1
        elif x.startswith('b'): b=int(x[1:])
        elif x.startswith('d'): dd=int(x[1:])
    e=None if e=='null' else int(e)
    RUL.setdefault(p,[]).append([t,en,int(s),e,z,ap,t.split('（')[0],b,dd]); ER.setdefault(p,[]).append([en,en_note])
wjs('data-rulers.js',{'RUL':RUL})
# 首相（PM）、最高元首（PRES）、副首相（VPS）
PARTIES={'al':('联盟（巫统）','Alliance (UMNO)','#0e7490'),'bn':('国阵（巫统）','Barisan Nasional (UMNO)','#1d4ed8'),'ph':('希望联盟','Pakatan Harapan','#c2410c'),'pn':('国民联盟','Perikatan Nasional','#15803d')}
PM=[]; EPM=[]
for l in lines('primeministers.txt'):
    no,n,en,pt,terms,b,dd,z,ze=l.split('|')
    tt=[]
    for x in terms.split(','):
        y=x.split('~'); tt.append([y[0], y[1] or None]+([y[2]] if len(y)>2 else []))
    PM.append([num(no),n,en,pt,tt,num(b),num(dd),z,n]); EPM.append(ze)
PRES=[]; EPR=[]
for k,l in enumerate(lines('agong.txt')):
    n,en,a,b,born,dd,z,ze=l.split('|')
    PRES.append([k+1,n,en,a,b or None,num(born),num(dd),z,n.split('（')[0]]); EPR.append(ze)
VPS=[]
for k,l in enumerate(lines('dpm.txt')):
    n,en,a,b=l.split('|'); VPS.append([k+1,n,en,a,b or None])
wjs('data-pms.js',{'PARTIES':{k:dict(n=v[0],c=v[2]) for k,v in PARTIES.items()},'PM':PM,'PRES':PRES,'VPS':VPS})
wen('en-rulers.js',{'RUL':ER,'PM':EPM,'PRES':EPR,'PARTIES':{k:v[1] for k,v in PARTIES.items()}})
# 大事与地点
LOC={}
for l in lines('loc.txt'):
    k,z,lon,lat=l.split('|'); LOC[k]=[z,float(lon),float(lat)]
CATS=['政治','战争','宗教','文化','科技','经济','对外交流']; ECATS=['Politics','War','Religion','Culture','Science & Technology','Economy','Foreign relations']
EVT=[]; EE=[]
for l in lines('events.txt'):
    s,e,p,c,pl,t,te,d,de=l.split('|'); assert p in PIDS,l; assert not pl or pl in LOC,pl
    EVT.append([int(s),num(e),t,p,CATS[int(c)],d,t.strip('《》'),pl]); EE.append([te,de])
wjs('data-events.js',{'CATS':CATS,'EVT':EVT}); wjs('data-loc.js',{'LOC':LOC})
LAWCATS=['宪政与王权','土地与经济','宗教与习俗','治安与司法','教育与语言','社会与劳工','条约与对外']
ELC=['Constitution & rulers','Land & economy','Religion & custom','Law & order','Education & language','Society & labour','Treaties']
LAWS=[]; EL=[]
for l in lines('laws.txt'):
    y,t,en,c,p,d,de=l.split('|'); assert p in PIDS,l
    LAWS.append([int(y),t,en,LAWCATS[int(c)],p,d,t.strip('《》')]); EL.append(de)
LAWS_i=sorted(range(len(LAWS)),key=lambda i:LAWS[i][0])
wjs('data-laws.js',{'LAWCATS':LAWCATS,'LAWS':[LAWS[i] for i in LAWS_i]}); wen('en-events.js',{'CATS':dict(zip(CATS,ECATS)),'LAWCATS':dict(zip(LAWCATS,ELC)),'EVT':EE,'LAWS':[EL[i] for i in LAWS_i]})
PCATS=['宗教与哲人','学者与教育','作家与史家','艺术与娱乐','科学与医学','实业与社会领袖','王后与女性','抗争与独立','政治人物','体育','旅行者与外来观察者']
EPC=['Religion','Scholars & education','Writers & historians','Arts & entertainment','Science & medicine','Business & community','Queens & women','Resistance & independence','Politics','Sport','Travellers & observers']
PEOPLE=[]; EPE=[]
for l in lines('people.txt'):
    n,en,b,dd,c,p,d,de=l.split('|'); assert p in PIDS,l
    PEOPLE.append([n,en,num(b),num(dd),PCATS[int(c)],p,d,n]); EPE.append(de)
def key(i):
    x=PEOPLE[i]
    return (x[2] if x[2] is not None else (x[3]-50 if x[3] is not None else next(q['s'] for q in PER if q['id']==x[5])),i)
o=sorted(range(len(PEOPLE)),key=key)
wjs('data-people.js',{'PCATS':PCATS,'PEOPLE':[PEOPLE[i] for i in o]}); wen('en-people.js',{'PCATS':dict(zip(PCATS,EPC)),'PEOPLE':[EPE[i] for i in o]})
# 地名与地图
PL=[]; EPL=[]
for l in lines('places.txt'):
    old,orig,today,etoday,lon,lat,ids,d,de=l.split('|'); assert set(ids.split(','))<=PIDS,l
    PL.append([old,orig,today,etoday,float(lon),float(lat),ids,d]); EPL.append([orig,etoday,de])
LINES={k:dict(n=v[0],c=v[2],pts=v[3]) for k,v in M.LINES.items()}
MAPS=[]; EM={}
for mid,n,t,per,year,d,de,areas,marks,ln,pts in M.MAPS:
    assert per in PIDS and set(pts.split(','))<=PIDS, mid
    MAPS.append(dict(id=mid,n=n,t=t,per=per,year=year,d=d,areas=areas,marks=marks,lines=ln,pts=pts))
EMN={'m_600':('c. AD 600','Early port states'),'m_1500':('c. 1500','Melaka at its height'),'m_1650':('c. 1650','Many powers'),'m_1830':('c. 1830','Straits Settlements and sultanates'),'m_1914':('c. 1914','British Malaya and Borneo'),'m_1943':('1943–1945','Japanese occupation'),'m_1948':('1948','Federation and colonies'),'m_1963':('1963','Malaysia is formed'),'m_now':('Today','13 states and 3 federal territories')}
for m,row in zip(MAPS,M.MAPS): EM[m['id']]=dict(n=EMN[m['id']][0],t=EMN[m['id']][1],d=row[6])
wjs('data-places.js',{'PL':PL,'LINES':LINES,'MAPS':MAPS}); wen('en-places.js',{'PL':EPL,'LINES':{k:v[1] for k,v in M.LINES.items()},'MAPS':EM})
WREG=['中国','东南亚','亚洲其他','欧洲','中东与非洲','美洲','全球']; EWR=['China','Southeast Asia','Rest of Asia','Europe','Middle East & Africa','Americas','Global']
WORLD=[]; EWD=[]
for l in lines('world.txt'):
    y,r,t,q,te=l.split('|'); WORLD.append([int(y),WREG[int(r)],t,q]); EWD.append(te)
wjs('data-world.js',{'WREG':WREG,'WORLD':WORLD}); wen('en-world.js',{'WREG':dict(zip(WREG,EWR)),'WORLD':EWD})
# 故事
L=lines('stories.txt'); ST=[]; i=0
while i<len(L):
    a=L[i].split('|'); sid,p,y,leg,zh,en,ppl,q,qen=a; i+=1
    body=[]
    while i<len(L) and L[i][0]!='=': body.append(L[i]); i+=1
    assert len(body)==4 and p in PIDS, sid
    ST.append(dict(id=sid[1:],p=p,y=int(y),zh=zh,en=en or 'Merong Mahawangsa',tzh='\n\n'.join(body[:2]),ten='\n\n'.join(body[2:]),legend=leg=='1',people=[x for x in ppl.split(',') if x],q=q,qen=qen))
wjs('data-stories.js',{'STORIES':ST})
G=[]
for gid,zh,en,dzh,den,nodes,edges in M.GRAPHS:
    ids={n[0] for n in nodes}; assert all(a in ids and b in ids for a,b,*_ in edges),gid
    G.append(dict(id=gid,zh=zh,en=en,dzh=dzh,den=den,nodes=[dict(id=n[0],x=n[1],y=n[2],zh=n[3],en=n[4],szh=n[5],sen=n[6],k='m' if n[7] else 'p') for n in nodes],edges=[dict(a=a,b=b,t=t,zh=z,en=e) for a,b,t,z,e in edges]))
wjs('data-graphs.js',{'GRAPHS':G})
assert all(m[0] in PIDS for m in M.MEDIA)
wjs('data-media.js',{'MEDIA':[list(m) for m in M.MEDIA]})
# 底图
if len(sys.argv)>1:
    src=sys.argv[1]; MINLON,MAXLON,MINLAT,MAXLAT,K=95.0,120.0,-2.0,9.0,1.0; Z=30
    PX=lambda lon,lat: (round((lon-MINLON)*K*Z,1), round((MAXLAT-lat)*Z,1))
    def clip(ring):
        for ax,v,keep in ((0,MINLON,1),(0,MAXLON,-1),(1,MINLAT,1),(1,MAXLAT,-1)):
            res=[]
            for i,cur in enumerate(ring):
                prv=ring[i-1]; ci=(cur[ax]-v)*keep>=0; pi=(prv[ax]-v)*keep>=0
                if ci!=pi:
                    t=(v-prv[ax])/(cur[ax]-prv[ax]); res.append([prv[0]+t*(cur[0]-prv[0]), prv[1]+t*(cur[1]-prv[1])])
                if ci: res.append(cur)
            ring=res
            if not ring: break
        return ring
    def path(ring, tol):
        q=[]
        for p in ring:
            x=PX(*p)
            if not q or abs(x[0]-q[-1][0])+abs(x[1]-q[-1][1])>tol: q.append(x)
        if len(q)<3: return ''
        return 'M'+' '.join(f'{x:g},{y:g}' for x,y in q)+'Z'
    load=lambda n: json.load(open(os.path.join(src,n+'.geojson'),encoding='utf-8'))['features']
    polys=lambda g: g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    KEY={'Perlis':'Perlis','Kedah':'Kedah','Pulau Pinang':'Penang','Perak':'Perak','Selangor':'Selangor','Kuala Lumpur':'KL','Putrajaya':'Putrajaya','Negeri Sembilan':'NS','Melaka':'Melaka','Johor':'Johor','Pahang':'Pahang','Terengganu':'Terengganu','Kelantan':'Kelantan','Sarawak':'Sarawak','Sabah':'Sabah','Labuan':'Labuan'}
    S={}; best={}
    for f in load('ne_10m_admin_1_states_provinces'):
        p=f['properties']; adm=p['admin']
        if adm not in ('Malaysia','Singapore','Brunei'): continue
        k='Singapore' if adm=='Singapore' else 'Brunei' if adm=='Brunei' else KEY[p['name']]
        for poly in polys(f['geometry']):
            ring=poly[0]; d=path(ring,.7)
            if not d: continue
            S[k]=S.get(k,'')+d
            q=[PX(*c) for c in ring]; a=cx=cy=0
            for i in range(len(q)):
                (x1,y1),(x2,y2)=q[i-1],q[i]; c=x1*y2-x2*y1; a+=c; cx+=(x1+x2)*c; cy+=(y1+y2)*c
            if a and abs(a/2)>best.get(k,[0])[0]: best[k]=[abs(a/2),round(cx/(3*a),1),round(cy/(3*a),1)]
    other=''
    for f in load('ne_50m_admin_0_countries'):
        n=f['properties']['NAME']
        if n in ('Malaysia','Singapore','Brunei'): continue
        for poly in polys(f['geometry']):
            r=clip(poly[0])
            if r: other+=path(r,1.2)
    assert set(KEY.values())|{'Singapore','Brunei'}<=set(S), set(S)
    os.makedirs(os.path.join(out,'lib'),exist_ok=True)
    W('lib/geo.js','// 底图：Natural Earth（公有领域）；每度30像素。边界按原样，不代表任何立场\nwindow.GEO='+J(dict(k=K,w=PX(MAXLON,MAXLAT)[0],h=PX(MINLON,MINLAT)[1],minLon=MINLON,maxLat=MAXLAT,s=S,c={k:[v[1],v[2],round(v[0],1)] for k,v in best.items()},other=other))+';\n')
print('periods',len(PER),'rulers',sum(map(len,RUL.values())),'PMs',len(PM),'agong',len(PRES),'DPM',len(VPS),'events',len(EVT),'laws',len(LAWS),'people',len(PEOPLE),'places',len(PL),'maps',len(MAPS),'world',len(WORLD),'stories',len(ST),'graphs',len(G),'videos',len(M.MEDIA))
