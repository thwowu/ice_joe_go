import json,os
from _cli import cli
S='1P2Cp3weyJEgkv8CEMHVUEUTchr1yKeAwF_TxUq7oi3M'
def rows(tab,key):
    v=cli('gws','sheets','spreadsheets','values','get',params={'spreadsheetId':S,'range':tab})['values']
    out=[]
    for r in v[1:]:
        d={h:(r[i] if i<len(r) else '') for i,h in enumerate(v[0])}
        if d.get(key): out.append(d)
    return out
def pick(d,prefix): return next((v for k,v in d.items() if k.startswith(prefix)),'')
H=[[d['路線'],d.get('區域',''),pick(d,'景色分級'),pick(d,'主要看什麼'),pick(d,'距離'),pick(d,'爬升'),pick(d,'時間'),pick(d,'強度'),pick(d,'危險程度'),pick(d,'道路'),pick(d,'主要風險'),d.get('座標','')] for d in rows('健行清單','路線')]
P=[[d['名稱'],d.get('區域',''),pick(d,'類型'),pick(d,'建議停留'),pick(d,'熱門度'),pick(d,'無聊程度'),pick(d,'要報團'),pick(d,'要事先預約'),pick(d,'道路'),pick(d,'備註'),pick(d,'無聊原因'),d.get('座標','')] for d in rows('觀光清單','名稱')]
