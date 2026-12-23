import json,os,re
exec(open('mk.py').read().split("page='''")[0])
P=json.load(open('data/points.json'))
pts={'hike':{n:x for n,x in P['hike'].items() if x},'sight':{n:x for n,x in P['sight'].items() if x}}
miss=sorted({n for v in V for n in v['names'] if n in G and n not in pts['hike']}); assert not miss,miss
SEE={d['路線']:d.get('主要看什麼','') for d in (dict(zip(h[0],r)) for r in h[1:])}
RISK={d['路線']:d.get('主要風險','') for d in (dict(zip(h[0],r)) for r in h[1:])}
KM={d['路線']:d.get('距離(km)','') for d in (dict(zip(h[0],r)) for r in h[1:])}
EXT=json.load(open('data/ext.json'))
page='''<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>冰島行程地圖</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#FFFCF6;color:#3E3A39;font-family:Huninn,"PingFang TC",sans-serif;display:grid;grid-template-columns:minmax(0,58fr) minmax(0,42fr);grid-template-rows:auto minmax(0,1fr);height:100vh}
header{grid-column:1/3;padding:8px 14px;border-bottom:3px solid #3E3A39;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
h1{font-size:18px;margin:0 10px 0 0}button{font:inherit;border:2px solid #3E3A39;border-radius:20px;background:#fff;padding:1px 12px;cursor:pointer}button.on{background:#F6D27A}
#left{overflow:auto;border-right:3px solid #3E3A39}#right{display:flex;flex-direction:column;min-height:0}
#map{height:44%;flex:none;background:#A8D3E6;border-bottom:3px solid #3E3A39}#detail{overflow:auto;padding:10px 14px;font-size:14px}
table{border-collapse:collapse;width:100%;table-layout:fixed;font-size:11px}th{position:sticky;top:0;background:#FFFCF6;border-bottom:2px solid #3E3A39;padding:4px 1px;cursor:pointer}
td{padding:4px 2px;border-bottom:1px solid #ddd;text-align:center;vertical-align:middle;overflow:hidden}
td.ver{text-align:left;font-size:12px;line-height:1.35;padding-left:8px}td.ver b{font-size:14px}
td.day span{display:block;white-space:nowrap;text-overflow:ellipsis;overflow:hidden;font-size:10px}
tbody tr{cursor:pointer}tr.on td{border-bottom:3px solid #3E3A39;border-top:3px solid #3E3A39;background-color:#FDF0CC}
.d{display:grid;grid-template-columns:44px 44px 1fr;gap:6px;padding:6px 0;border-bottom:1px dashed #ccc;align-items:center}.d small{color:#776f6c;display:block}
#legend{font-size:12px;margin-left:auto}h2{font-size:17px;margin:0 0 4px}
.hero{display:flex;gap:10px;align-items:center;margin-bottom:8px}.badge{flex:none;background:#3E3A39;color:#FFFCF6;border-radius:12px;padding:6px 12px;font:bold 20px sans-serif}
.hero h2{font-size:24px;line-height:1.3;margin:0}.chip{display:inline-block;border:1.5px solid #3E3A39;border-radius:20px;padding:0 9px;margin:3px 5px 0 0;font-size:12px;line-height:20px}
.tags .chip{font-size:14px;line-height:26px;padding:0 13px;border-width:2px}
.stats{display:grid;grid-template-columns:repeat(6,1fr);gap:6px;margin:10px 0}.stat{border:2px solid #3E3A39;border-radius:12px;text-align:center;padding:5px 2px}.stat b{font-size:17px;display:block;line-height:1.3}.stat small{font-size:10px}
.date{font-size:16px}.ic{width:42px;height:42px;border:2px solid #3E3A39;border-radius:50%;display:flex;align-items:center;justify-content:center}.nm{font-size:15px}
#tip{display:none;position:fixed;z-index:9;max-width:300px;white-space:pre-line;background:#3E3A39;color:#FFFCF6;border-radius:10px;padding:8px 12px;font-size:13px;line-height:1.6;pointer-events:none}
.warn{cursor:help}tr.g td{position:sticky;top:26px;background:#3E3A39;color:#FFFCF6;text-align:left;padding:6px 10px;font-size:12px;z-index:1}tr.g b{font-size:14px}
tr.g{cursor:pointer}
</style>
<header><h1>冰島 7/3–7/11</h1><span id="f"></span><label style="font-size:13px"><input type="checkbox" onchange="showSight=this.checked;draw()">全部景點</label><span id="legend"></span></header>
<div id="left"><table id="t"></table></div><div id="right"><div id="map"></div><div id="detail"></div></div>
<script>
const V=__V__, P=__P__;
const COAST=[[-22.7,63.81],[-21.4,63.85],[-20.9,63.88],[-20.2,63.75],[-19.6,63.53],[-18.7,63.4],[-17.9,63.52],[-17.6,63.74],[-16.9,63.82],[-16.2,64.05],[-15.2,64.28],[-14.5,64.45],[-14,64.65],[-13.6,65],[-13.5,65.1],[-13.9,65.4],[-14.4,65.75],[-14.9,66],[-14.6,66.38],[-15.4,66.15],[-16,66.53],[-16.5,66.5],[-16.8,66.15],[-17.4,66.2],[-18.2,66.15],[-18.05,65.66],[-18.5,66.1],[-19.4,66.07],[-19.7,65.75],[-20.1,66.1],[-20.35,66.05],[-20.45,65.65],[-21.1,65.45],[-21.4,66],[-22.4,66.45],[-23.2,66.4],[-23.8,66.1],[-24.5,65.5],[-23.9,65.4],[-22.4,65.55],[-21.8,65.35],[-22.6,65.1],[-24.05,64.88],[-23.8,64.75],[-22.4,64.8],[-22,64.55],[-22.1,64.31],[-21.7,64.25],[-22,64.15],[-22.7,64.08]];
const xy=(lat,lon)=>[(lon+25)*42.3,(67-lat)*100];
const ICE=[['Vatnajökull',64.42,-16.8,46,30],['Mýrdalsjökull',63.66,-19.1,15,12],['Langjökull',64.68,-20.15,11,22],['Hofsjökull',64.82,-18.85,14,14]];
const TOWN=[['Reykjavík',64.14,-21.94],['KEF',63.99,-22.6],['Selfoss',63.93,-21.0],['Hvolsvöllur',63.75,-20.22],['Vík',63.42,-19.0],['Skaftafell',64.02,-16.97],['Höfn',64.25,-15.21]];
const short=n=>(n.replace('Þórsmörk:','').match(/^[^(（ ]+/)||[n])[0];
const st='stroke="#3E3A39" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"';
const ICON={
 山:['<path d="M-9 7L0-8 9 7Z" fill="#c9a27e"/><path d="M-3.5-2.2L0-8 3.5-2.2 1-3.5-1-1.5Z" fill="#FFFCF6"/>'],
 冰河:['<path d="M-9 7L-5-4-1 1 3-8 9 7Z" fill="#e8f7fd"/><path d="M-4 3h5M1 5h4" fill="none"/>'],
 瀑布:['<path d="M-8-7h16v4h-16z" fill="#c9a27e"/><path d="M-4-3h8v9h-8z" fill="#A8D3E6"/><path d="M-1-2v7M2-1v4" fill="none"/><ellipse cx="0" cy="7" rx="8" ry="2.5" fill="#FFFCF6"/>'],
 海灘:['<path d="M-9 3q9-5 18 0v4h-18z" fill="#4a4543"/><path d="M-9-2q3-3 6 0t6 0t6 0" fill="none"/><path d="M3 2l2-10 3 10z" fill="#6b6361"/>'],
 溫泉:['<ellipse cx="0" cy="4" rx="9" ry="4" fill="#A8D3E6"/><path d="M-4 0q-3-3 0-5t0-4M1 0q-3-3 0-5t0-4M6 0q-3-3 0-5" fill="none"/>'],
 火山:['<path d="M-9 7L-3-4h6L9 7Z" fill="#8a6a60"/><path d="M-3-4l2 4 2-2 2-2z" fill="#F2A497"/><path d="M0-6v-3M-4-6l-2-2M4-6l2-2" fill="none"/>'],
 彩色山:['<path d="M-10 7Q-4-10 1 0Q5-7 10 7Z" fill="#F6D27A"/><path d="M-6 3Q-3-2 1 3M3 2q2-3 4 1" fill="none" style="stroke:#e0705c"/>'],
 峽谷:['<path d="M-9-7h6l3 9 3-9h6v14h-18z" fill="#B9DAA5"/><path d="M-3-7l3 9 3-9" fill="none"/><path d="M0 2v5" style="stroke:#4a90b0"/>'],
 景點:['<circle r="5" fill="#F6D27A"/>']};
const HK=[['Glymur|Skógá','瀑布'],['Reykjadalur','溫泉'],['Skaftafellsheiði|Kristínar|Skálafell–Hj','冰河'],['Landmanna|Græni|Móskarð','彩色山'],['Hekla|Stóri-Hrútur|Laki|Kerlingar|Hrómundar|Hengill','火山'],['Tindfjöll|Gjátindur','峽谷']];
ICON['恢復']=['<path d="M-9 5v-10M-9 1h18v4M9 5v-5q-1-3-5-3h-6v4" fill="#FFFCF6"/><circle cx="-5" cy="-2" r="2.2" fill="#F2A497"/><path d="M2-8h4l-4 4h4" fill="none"/>'];
const kind=(n,isHike)=>{if(n.startsWith('恢復日'))return '恢復';for(const [re,k] of isHike?HK:[['冰|jökull|lón|Fjallsár','冰河'],['沙灘|Reynisfjara|海灘|鑽石','海灘'],['foss|瀑布','瀑布'],['溫泉|Lagoon|泳池|laug|Fontana|Baths|Hot','溫泉'],['峽|gljúfur|gil|Gjáin|Þingvellir','峽谷'],['火山|火口|Kerið|Geysir|熔岩|Laki|Eldgjá','火山']])if(new RegExp(re,'i').test(n))return k;return isHike?'山':'景點'};
const icon=(k,x,y,scale,title)=>`<g transform="translate(${x} ${y}) scale(${scale})" ${st}>${title?`<title>${esc(title)}</title>`:''}${ICON[k][0]}</g>`;
const LAND=['Reynisfjara','Skógafoss','Seljalandsfoss','Gullfoss','Geysir','Þingvellir','鑽石沙灘','Blue Lagoon','Fjaðrárgljúfur','Kerið','Háifoss','Sólheimajökull'];
let showSight=false;
const smooth=p=>{const m=i=>{const a=p[i%p.length],b=p[(i+1)%p.length];return [(a[0]+b[0])/2,(a[1]+b[1])/2]};return 'M'+m(0)+p.map((_,i)=>'Q'+p[(i+1)%p.length]+' '+m(i+1)).join('')+'Z'};
function draw(){
 const v=V.find(x=>x.id==cur);
 const stops=v?v.names.map((n,i)=>({n,day:i+1,c:P.hike[n]})).concat(EXT[v.id].map((e,i)=>({n:e.n,day:9+i,extra:true,c:P.hike[e.n]}))).filter(p=>p.c):[];
 let x0=40,y0=190,w=470,h=190;                      // 南半部全景
 if(stops.length){const q=stops.map(p=>xy(...p.c)),X=q.map(p=>p[0]),Y=q.map(p=>p[1]);
  const asp=map.clientWidth/map.clientHeight;
  w=Math.max(Math.max(...X)-Math.min(...X)+80,(Math.max(...Y)-Math.min(...Y)+60)*asp,200);h=w/asp;
  x0=(Math.min(...X)+Math.max(...X)-w)/2;y0=(Math.min(...Y)+Math.max(...Y)-h)/2}
 const u=Math.max(w/map.clientWidth,h/map.clientHeight);  // 一個螢幕像素
 let s=`<svg viewBox="${x0} ${y0} ${w} ${h}" width="100%" height="100%" stroke="#3E3A39" stroke-linejoin="round" stroke-linecap="round">`+
  `<path d="${smooth(COAST.map(c=>xy(c[1],c[0])))}" fill="#B9DAA5" stroke-width="${3*u}"/>`;
 for(const [n,la,lo,rx,ry] of ICE){const [x,y]=xy(la,lo);s+=`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="#FFFCF6" stroke="#A8D3E6" stroke-width="${3*u}"/><text x="${x}" y="${y}" text-anchor="middle" font-size="${11*u}" fill="#5a8aa0" stroke="none">${n}</text>`}
 for(const [n,la,lo] of TOWN){const [x,y]=xy(la,lo);s+=`<rect x="${x-3*u}" y="${y-3*u}" width="${6*u}" height="${6*u}" fill="#F6D27A" stroke-width="${1.5*u}"/><text x="${x}" y="${y+14*u}" text-anchor="middle" font-size="${11*u}" fill="#3E3A39" stroke="none">${n}</text>`}
 const used=new Set(stops.map(p=>p.n));
 for(const [n,c] of Object.entries(P.sight)){const l=LAND.find(k=>n.includes(k));if(!showSight&&(!l||v))continue;const [x,y]=xy(...c);
  s+=icon(kind(n,false),x,y,u*(l?1.15:.9),n);if(l&&!v)s+=`<text x="${x}" y="${y+20*u}" text-anchor="middle" font-size="${10*u}" fill="#3E3A39" stroke="none">${esc(l)}</text>`}
 for(const [n,c] of Object.entries(P.hike)){if(v||used.has(n))continue;const [x,y]=xy(...c);s+=`<g opacity="${v?.45:1}">${icon(kind(n,true),x,y,u*(v?.9:1.2),n)}</g>`}
 if(stops.length){
  const q=stops.map(p=>{const [x,y]=xy(...p.c);return {...p,x,y,px:x,py:y}}),r=13*u;
  for(let k=0;k<80;k++)for(const a of q)for(const b of q){if(a===b)continue;let dx=a.px-b.px,dy=a.py-b.py,d=Math.hypot(dx,dy);if(d<r*2.4){const m=(r*2.4-d)/2;if(!d){dx=a.day-b.day;dy=1;d=Math.hypot(dx,dy)}a.px+=dx/d*m;a.py+=dy/d*m;b.px-=dx/d*m;b.py-=dy/d*m}}
  s+=`<polyline points="${q.filter(p=>p.day>=8).map(p=>p.x+','+p.y).join(' ')}" fill="none" stroke="#3f7fb5" stroke-width="${3*u}" stroke-dasharray="${3*u} ${6*u}"/><polyline points="${q.filter(p=>!p.extra).map(p=>p.x+','+p.y).join(' ')}" fill="none" stroke="#e0705c" stroke-width="${3*u}" stroke-dasharray="${7*u} ${6*u}"/>`;
  const mid=x0+w/2;
  for(const p of q){const left=p.px<mid-w*.15;
   s+=`<line x1="${p.x}" y1="${p.y}" x2="${p.px}" y2="${p.py}" stroke-width="${1.5*u}"/><circle cx="${p.px}" cy="${p.py}" r="${r}" fill="${p.extra?'#F6D27A':'#F2A497'}" stroke-width="${2.5*u}"/>`+icon(kind(p.n,true),p.px,p.py-r-9*u,u*1.3)+`<text x="${p.px}" y="${p.py}" text-anchor="middle" dominant-baseline="central" font-size="${13*u}" font-weight="700" fill="#3E3A39" stroke="none">${p.day}</text>`+
   `<text x="${p.px+(left?-r-3*u:r+3*u)}" y="${p.py+4*u}" text-anchor="${left?'end':'start'}" font-size="${12*u}" fill="#3E3A39" stroke="#FFFCF6" stroke-width="${3*u}" paint-order="stroke">${esc(short(p.n))}</text>`}
 }
 map.innerHTML=s+'</svg>';
}
const SEE=__SEE__;
let key='id',dir=1,cur=null,mode='全部';
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const BG={恢復:'#e9e0f5',山:'#efe3d6',冰河:'#dff1fb',瀑布:'#d4ecf5',海灘:'#dcd7d5',溫泉:'#d6f0e8',火山:'#f9dcd4',彩色山:'#fcefc6',峽谷:'#e2f0d6',景點:'#fff'};
const svg=(k,z)=>`<svg width="${z}" height="${z}" viewBox="-11 -11 22 22"><g ${st}>${ICON[k][0]}</g></svg>`;
const moveDay=c=>c.startsWith('抵達');
const RISK=__RISK__, KM=__KM__, EXT=__EXT__;
const closed=new Set();
const GROUPS=[['冰河','🚗 開車往東南看冰河','一般租車，一路開到 Skaftafell；瀑布＋冰川，車程最長',['A1','A2','A3','C1','F1','F2']],
 ['近郊','🚗 開車不跑遠','一般租車，只在首都與西南；熔岩、溫泉河、流紋岩山',['F3']],
 ['高地','🚌 搭巴士進高地','落地直接進 Þórsmörk 山谷過夜，之後才取車；彩色山、尖峰',['B1','B2','B3','D1','D2','D3']],
 ['四驅','🚙 租四驅闖內陸','火山、地熱谷、荒原；最貴，F 路可能還沒開',['C2','E1','E2','E3']]];
const gof=id=>GROUPS.find(g=>g[3].includes(id));
const label=id=>{const g=gof(id);return g[0]+' '+(g[3].indexOf(id)+1)};
const why=n=>esc('危險高：'+(RISK[n]||'清單沒有寫原因')).replace(/"/g,'&quot;');
const warn=n=>`<span class="warn" data-tip="${why(n)}">⚠️</span>`;
function table(){
 f.innerHTML=['全部',...GROUPS.map(g=>g[0])].map(m=>`<button class="${m==mode?'on':''}" data-m="${m}">${m}</button> `).join('');
 const th=(k,l,w)=>`<th data-k="${k}" style="width:${w}">${l}${key==k?(dir>0?'▲':'▼'):''}</th>`;
 const row=v=>`<tr data-id="${v.id}" class="${cur==v.id?'on':''}"><td class="ver"><b>${label(v.id)}</b> <small>${v.id}</small><br>${esc(v.title)}</td>`+
  v.names.map((n,i)=>{if(moveDay(v.days[i]))return '<td class="day">🚌<span>進山</span></td>';const k=kind(n,true);return `<td class="day" style="background:${BG[k]}">${svg(k,22)}<span>${esc(short(n))}</span>${v.days[i].includes('⚠️')?warn(n):''}</td>`}).join('')+
  `<td>${v.big}/${v.n}</td><td>${v.risk}天</td><td>${v.eur.toLocaleString()}</td></tr>`;
 t.innerHTML='<thead><tr>'+th('id','版本','19%')+[3,4,5,6,7,8,9,10].map(d=>`<th>7/${d}</th>`).join('')+th('big','大景','6%')+th('risk','⚠️','5%')+th('eur','€','7%')+'</tr></thead><tbody>'+
 GROUPS.filter(g=>mode=='全部'||g[0]==mode).map(g=>`<tr class="g" data-g="${g[0]}"><td colspan="12">${closed.has(g[0])?"▶":"▼"} <b>${g[1]}</b>（${g[3].length} 版）　${g[2]}</td></tr>`+(closed.has(g[0])?"":
  V.filter(v=>g[3].includes(v.id)).sort((a,b)=>dir*String(a[key]).localeCompare(String(b[key]),'zh',{numeric:true})).map(row).join(''))).join('')+'</tbody>';
}
function nights(text){const o={};for(const l of text.split('\\n')){const m=l.match(/^7\\/(\\d+)(?:–(\\d+))? (.*)$/);if(m)for(let d=+m[1];d<=+(m[2]||m[1]);d++)o[d]=m[3]}return o}
function info(){
 const v=V.find(x=>x.id==cur),z=nights(v.stay),[story,tags='']=v.intro.split('✦');
 const chip=(t,c)=>`<span class="chip" style="background:${c||'#fff'}">${t}</span>`;
 const stat=(n,l,c)=>`<div class="stat" style="background:${c}"><b>${n}</b><small>${l}</small></div>`;
 const camp=(v.stay.match(/露營 (\\d)/)||[0,0])[1];
 detail.innerHTML=`<div class="hero"><span class="badge">${label(v.id)}</span><h2>${esc(v.title)}</h2></div>`+
 `<div class="tags">${tags.trim().split('・').filter(Boolean).map((t,i)=>chip(esc(t),['#F2A497','#F6D27A','#A8D3E6'][i%3])).join('')}</div>`+
 `<div class="stats">`+stat(v.big+'/'+v.n,'大景天','#dff1fb')+`<div class="stat warn" style="background:#f9dcd4" data-tip="${v.names.map((n,i)=>v.days[i].includes('⚠️')?'7/'+(i+3)+' '+why(n).replace('危險高：',short(n)+'：'):'').filter(Boolean).join('&#10;')||'沒有危險高的路線'}"><b>${v.risk} 天</b><small>危險高 ⓘ</small></div>`+stat(v.up.toLocaleString(),'爬升 m','#e2f0d6')+stat(v.rent+' 天',v.mode=='四驅'?'租四驅':'租車','#efe3d6')+stat(camp+' 晚','露營','#d6f0e8')+stat('€'+v.eur.toLocaleString(),'2 人・不含機票','#fcefc6')+`</div><p>${esc(story.trim())}</p>`+
 v.days.map((c,i)=>{const n=v.names[i],mv=moveDay(c),m=c.match(/　(\\d+)/),k=mv?null:kind(n,true),home=z[i+3]||'';
  return `<div class="d"><div class="date"><b>第${i+1}天</b><small>7/${i+3}</small></div><div class="ic" style="background:${mv?'#fff':BG[k]}">${mv?'🚌':svg(k,30)}</div><div><b class="nm">${mv?'下午搭巴士進 Þórsmörk':esc(n)}</b><small>${mv?'班次待確認':esc(n=='恢復日'?c.split('　')[1].split('\\n')[0]:SEE[n]||'')}</small>`+
  (k?chip(k,BG[k]):'')+(!mv&&KM[n]?chip('↔ '+KM[n]+' km'):'')+(m?chip('↗ '+m[1]+' m'):'')+(c.includes('⚠️')?`<span class="chip warn" style="background:#f9dcd4" data-tip="${why(n)}">⚠️ 危險高</span>`:'')+(c.includes('取車')?chip('🚗 取車','#F6D27A'):'')+(home?chip('🛏 '+esc(home),home.includes('露營')?'#d6f0e8':home.includes('山屋')?'#efe3d6':'#fff'):'')+`</div></div>`}).join('')+`<h3>多待幾天</h3>`+EXT[v.id].map((e,i)=>`<div class="d"><div class="date"><b>+${i+1} 天</b></div><div class="ic" style="background:${BG[kind(e.n,true)]}">${svg(kind(e.n,true),30)}</div><div><b class="nm">7/${11+i}　${esc(e.n)}</b><small>${esc(SEE[e.n]||'')}</small>`+chip('↔ '+e.km+' km')+chip('↗ '+e.up+' m')+(e.bus?chip('🚌 搭高地巴士'):'')+chip('7/'+(12+i)+' 回程')+chip('朋友多請 '+(i+1)+' 天')+chip('累計約 +€'+((v.mode=='四驅'?500:420)*(i+1)).toLocaleString(),'#fcefc6')+`</div></div>`).join('');
}
function show(id){cur=id;table();draw();info()}
const tip=document.createElement('div');tip.id='tip';document.body.appendChild(tip);
document.addEventListener('mouseover',e=>{const w=e.target.closest('[data-tip]');if(!w){tip.style.display='none';return}
 tip.textContent=w.dataset.tip;tip.style.display='block';const r=w.getBoundingClientRect();
 tip.style.left=Math.max(8,Math.min(r.left,innerWidth-tip.offsetWidth-8))+'px';
 tip.style.top=(r.bottom+tip.offsetHeight+8>innerHeight?r.top-tip.offsetHeight-6:r.bottom+6)+'px'});
document.addEventListener('click',e=>{const m=e.target.closest('[data-m]'),th=e.target.closest('[data-k]'),tr=e.target.closest('tr[data-id]'),g=e.target.closest('tr[data-g]');
 if(g){const k=g.dataset.g;closed.has(k)?closed.delete(k):closed.add(k);table();return}
 if(m){mode=m.dataset.m;table()}else if(th){const k=th.dataset.k;dir=key==k?-dir:1;key=k;table()}else if(tr)show(tr.dataset.id)});
show(location.hash.slice(1)||'F1');onresize=draw;legend.innerHTML=Object.keys(ICON).map(k=>`<svg width="20" height="20" viewBox="-11 -11 22 22" style="vertical-align:middle"><g ${st}>${ICON[k][0]}</g></svg>${k}`).join(' ');
</script></html>'''
js=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
out=os.path.expanduser('~/Desktop/iceland-trip-site/index.html')
open(out,'w').write(page.replace('__V__',js(V)).replace('__P__',js(pts)).replace('__SEE__',js(SEE)).replace('__RISK__',js(RISK)).replace('__KM__',js(KM)).replace('__EXT__',js(EXT)))
open('map.js','w').write(open(out).read().rsplit('<script>',1)[1].split('</script>')[0])
print(out,len(pts['hike']),len(pts['sight']))
