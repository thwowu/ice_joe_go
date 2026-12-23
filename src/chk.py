import json,re,os
from _cli import cli
S='1P2Cp3weyJEgkv8CEMHVUEUTchr1yKeAwF_TxUq7oi3M'
get=lambda r:cli('gws','sheets','spreadsheets','values','get',params={'spreadsheetId':S,'range':r})['values']
v=get('路線版本總表!A1:S22');H=get('健行清單');h=H[0]
D={r[2]:dict(zip(h,r)) for r in H[1:] if len(r)>2}
W=json.load(open('data/why.json'));E=json.load(open('data/ext.json'));G=json.load(open('data/got.json'));L=json.load(open('data/lead.json'))
html=open(os.path.expanduser('~/Desktop/iceland-trip-site/index.html')).read()
for r in v[1:18]:
    r=r+['']*(19-len(r));i=r[0];days=r[2:10];bad=[];names=[c.split('　')[0].split('\n')[0] for c in days]
    hikes=[n for n in names if not n.startswith(('恢復日','抵達'))]
    if sum(n.startswith('恢復日') for n in names)!=1: bad.append('恢復日數')
    miss=[n for n in hikes if n not in D]; 
    if miss: bad.append(f'清單查無{miss}')
    up=sum(int(c.split('　')[1].split()[0]) for c in days if not c.startswith(('恢復日','抵達')))
    if str(up)!=r[10].replace(',',''): bad.append(f'爬升 {r[10]}≠{up}')
    hi=sum('⚠️' in c for c in days)
    if str(hi)!=r[11]: bad.append(f'危險 {r[11]}≠{hi}')
    for n in hikes:
        if n in D:
            x=[float(a) for a in re.findall(r'[\d.]+',D[n]['距離(km)'])]
            if x and max(x)>20: bad.append(f'>20km {n}')
            u=D[n]['爬升(m)'].replace(',','')
            c=next(c for c in days if c.startswith(n)).split('　')[1].split()[0]
            if u!=c: bad.append(f'{n} 爬升 表{c} 清單{u}')
    if len(set(hikes))!=len(hikes): bad.append('健行重複')
    lines=r[13].split('\n');night={}
    for l in lines[:-1]:
        d,pl=l.split(' ',1);a=int(d.split('–')[0].split('/')[1]);b=int(d.split('–')[-1].split('/')[-1])
        for x in range(a,b+1):
            if x in night: bad.append(f'住宿重疊7/{x}')
            night[x]=pl
    if sorted(night)!=list(range(3,11)): bad.append(f'住宿缺{sorted(night)}')
    cnt=[sum(k in p for p in night.values()) for k in ('房間','露營','山屋')]
    if [int(a) for a in re.findall(r'\d+',lines[-1])]!=cnt: bad.append(f'晚數 {lines[-1]} 實{cnt}')
    why,cost=W[i]
    m=re.search(r'(\d) ?天危險',cost)
    if m and int(m[1])!=hi: bad.append(f'文案危險{m[1]}實{hi}')
    m=re.search(r'露營 (\d) 晚',cost)
    if m and int(m[1])!=cnt[1]: bad.append(f'文案露營{m[1]}實{cnt[1]}')
    if '免露營' in why+cost and cnt[1]: bad.append('免露營不符')
    dup=[e['n'] for e in E.get(i,[]) if e['n'] in hikes]
    if dup: bad.append(f'加天重複主行程{dup}')
    gone=[n for n in ['Skálafell','Jarlhettur','Kálfstindar','Gullkista','Ingólfsfjall','Þríhyrningur','Hlöðufell','Útigönguhöfði','Bjarnarfell','Þórólfsfell','Gjátindur','Hrómundartindur'] if n in r[12]+why+json.dumps(L.get(i,''),ensure_ascii=False) and not any(n in x for x in hikes+[e['n'] for e in E.get(i,[])])]
    if gone: bad.append(f'文案提到不在行程{gone}')
    p=r[15]; m=re.search(r'露營',p)
    print(i,'景色',len(G[i]),'|',p.replace('\n',' / ')[:90],'|',bad or 'OK')

print('--- 車程估算 >3h')
from math import radians as R_,sin,cos,asin,sqrt
P={'Hvolsvöllur':(63.75,-20.22),'Vík':(63.42,-19.01),'Skaftafell':(64.016,-16.97),'Hof':(63.91,-16.71),'Selfoss':(63.93,-21.0),'Reykjavík':(64.14,-21.9),'Keflavík':(64.0,-22.56),'Laugarvatn':(64.215,-20.73),'Hella':(63.835,-20.40),'Klaustur':(63.79,-18.05),'Þingvellir':(64.28,-21.09),'Grindavík':(63.84,-22.43),'Þórsmörk':(63.685,-19.5),'Kerlingarfjöll':(64.65,-19.29),'Landmannalaugar':(63.99,-19.06),'Þjórsárdalur':(64.13,-19.9)}
def km(a,b):
    a,b=[tuple(map(R_,x)) for x in (a,b)]
    return 12742*asin(sqrt(sin((b[0]-a[0])/2)**2+cos(a[0])*cos(b[0])*sin((b[1]-a[1])/2)**2))
for r in v[1:18]:
    night={}
    for l in r[13].split('\n')[:-1]:
        d,pl=l.split(' ',1)
        for x in range(int(d.split('–')[0].split('/')[1]),int(d.split('–')[-1].split('/')[-1])+1): night[x]=next(P[k] for k in P if pl.startswith(k))
    for n,c in enumerate(r[2:10],3):
        nm=c.split('　')[0].split('\n')[0]
        if nm not in D or n-1 not in night or 'Þórsmörk' in nm: continue
        co=tuple(float(x) for x in D[nm]['座標'].split(',')[:2])
        hrs=(km(night[n-1],co)+km(co,night[n]))*1.35/70
        if hrs>3: print(r[0],f'7/{n}',nm[:20],f'{hrs:.1f}h')
