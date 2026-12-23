import json,os
s=open(os.path.expanduser('~/Desktop/iceland-trip-site/index.html')).read()
V=json.JSONDecoder().raw_decode(s[s.index('const V=')+8:])[0]
C={'冰河':['Skaftafellsheiði','Kristínar','Skálafell'],'瀑布':['Skógá','Glymur'],'黑沙海岸':['Hatta'],'彩色山':['Landmanna','Græni','Móskarð','Kerlingar','Hátindur'],'熔岩火山':['Stóri-Hrútur','Hekla','Laki','Sveifluháls','Gjátindur'],'地熱溫泉':['Reykjadalur','Hengill','Hrómundar','Kerlingar'],'高地山谷':['Þórsmörk','Útigöngu'],'大地裂谷':['Ármannsfell','Gjátindur']}
cnt={}
for v in V:
    hs={n for c,n in zip(v['days'],v['names']) if '抵達' not in c}
    v['got']=[k for k,p in C.items() if any(n.startswith(x) for n in hs for x in p)]
    for n in hs: cnt[n]=cnt.get(n,0)+1
for v in V:
    u=[n.split('(')[0][:14] for c,n in zip(v['days'],v['names']) if '抵達' not in c and cnt[n]<=2]
    print(v['id'],len(v['got']),''.join(k[:2]+' ' for k in v['got']),'| 大景',v['big'],v['n'],'險',v['risk'],'€',v['eur'],'營',v['camp'],'爬',v['up'],'| 少見',u)
json.dump({v['id']:v['got'] for v in V},open('data/got.json','w'),ensure_ascii=False)
