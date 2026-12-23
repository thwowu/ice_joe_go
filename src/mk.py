import re,json,os
from _cli import cli
S='1P2Cp3weyJEgkv8CEMHVUEUTchr1yKeAwF_TxUq7oi3M'
get=lambda r: cli('gws','sheets','spreadsheets','values','get',params={'spreadsheetId':S,'range':r})['values']
h=get('健行清單'); G={d['路線']:d.get('景色分級(估計)','') for d in (dict(zip(h[0],r)) for r in h[1:])}
V=[]
for r in get('路線版本總表')[1:]:
    if len(r)<16 or not r[13]: continue
    days=r[2:10]; names=[c.split('　')[0] for c in days]; hikes=[n for n in names if n in G]
    V.append(dict(id=r[0],title=r[1],days=days,names=names,up=int(r[10]),risk=int(r[11]),intro=r[12],stay=r[13],car=r[14],cost=r[15],
      big=sum(G[n]=='大景' for n in hikes),n=len(hikes),
      mode='四驅' if '四驅' in r[14] else '巴士' if '抵達' in days[0] else '一般車',
      eur=int(re.search(r'€([\d,]+)',r[15]).group(1).replace(',','')),rent=int(r[14].split()[0]),camp=int(re.search(r'露營 (\d)',r[13]).group(1))))
assert len(V)==17,len(V)
