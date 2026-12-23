# Kitar Tenaga mockup generator, two-screen flow (14 Dec): Map (join + points) -> Paths (pay).
# The earlier seven-screen version is kept in gen.full.py for reference.
import json, math, re, os
BG='#0E1F1C'; PANEL='#16302B'; LINE='#2A4A43'; TXT='#DFF5EA'; MUT='#9DBFB2'; GRN='#6FD08C'; ORG='#FF9A4D'
SG="font-family: 'Space Grotesk', sans-serif; font-weight: 700"
IC={
'bolt':'M13 3 5 14h6l-1 7 8-11h-6Z',
'sun':'M12 8a4 4 0 1 0 .1 0Z M12 2v3 M12 19v3 M2 12h3 M19 12h3 M5 5l2 2 M17 17l2 2 M19 5l-2 2 M7 17l-2 2',
'drop':'M12 3c4 5 6 8 6 11a6 6 0 0 1-12 0c0-3 2-6 6-11Z',
'sprout':'M12 21v-9 M12 12c0-4-3-6-7-6 0 4 3 6 7 6Z M12 15c0-3 3-5 7-5 0 3-3 5-7 5Z',
'flame':'M12 3c3 4 6 6 6 10a6 6 0 0 1-12 0c0-2 1-4 3-5 0 2 1 3 2 3 0-3 0-5 1-8Z',
'tank':'M5 9v9a7 2.5 0 0 0 14 0V9 M5 9a7 2.5 0 0 0 14 0 M5 9c2-5 12-5 14 0',
'coin':'M12 3a9 9 0 1 0 .1 0Z M9.5 15c.6.8 1.5 1.2 2.5 1.2 1.5 0 2.6-.8 2.6-2s-1-1.8-2.6-2.2-2.5-1-2.5-2.1 1-2 2.5-2c1 0 1.8.4 2.4 1.1 M12 6v1 M12 17v1',
'bank':'M3 10l9-6 9 6Z M5 10v8 M9.5 10v8 M14.5 10v8 M19 10v8 M3 20h18',
'doc':'M6 3h9l4 4v14H6Z M15 3v4h4 M9 12h7 M9 16h7',
'check':'M4 12l5 5L20 6','arrow':'M5 12h14 M13 6l6 6-6 6',
}
def ic(n,sz=24,c=GRN,w=1.8): return '<svg viewBox="0 0 24 24" aria-hidden="true" style="width: %dpx; height: %dpx; flex: none"><path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"></path></svg>'%(sz,sz,IC[n],c,w)
def chip(t,c=ORG): return '<span style="display: inline-block; padding: 2px 8px; border: 1px solid %s; border-radius: 999px; font-size: 11px; font-weight: 600; color: %s; white-space: nowrap">%s</span>'%(c,c,t)
def steps(cur):
    o='<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 6px" aria-label="Step %d of 3">'%cur
    for n,l in ((1,'Find neighbours'),(2,'Earn points'),(3,'How to pay')):
        on=n<=cur
        o+='<div style="display: flex; flex-direction: column; gap: 6px"><div style="height: 4px; border-radius: 2px; background: %s"></div><div style="font-size: 11px; font-weight: 600; color: %s">%d. %s</div></div>'%(GRN if on else LINE,TXT if on else MUT,n,l)
    return o+'</div>'
def top(): return '<div style="display: flex; justify-content: space-between; align-items: center"><div style="%s; font-size: 16px; letter-spacing: 0.02em; color: %s">Kitar Tenaga</div>%s</div>'%(SG,GRN,chip('Example'))
def h1(t): return '<h1 style="margin: 0; %s; font-size: 26px; line-height: 1.15">%s</h1>'%(SG,t)
def sub(t): return '<div style="font-size: 14px; color: %s">%s</div>'%(MUT,t)
def card(inner,extra=''): return '<div style="background: %s; border: 1px solid %s; border-radius: 18px; padding: 16px; display: flex; flex-direction: column; gap: 12px; %s">%s</div>'%(PANEL,LINE,extra,inner)
def cta(href,t): return '<a href="%s" style="display: flex; align-items: center; justify-content: center; gap: 8px; height: 52px; border-radius: 16px; background: %s; color: %s; font-weight: 600; font-size: 16px; text-decoration: none">%s%s</a>'%(href,GRN,BG,t,ic('arrow',20,BG,2.2))
def page(title,h,body,script):
    return '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Space+Grotesk:wght@500;700&amp;display=swap" rel="stylesheet">
<style>
body{margin:0}
</style>
</helmet>
<div style="width: 390px; min-height: %dpx; box-sizing: border-box; display: flex; flex-direction: column; background: %s; color: %s; font-family: Inter, system-ui, sans-serif; font-size: 14px; line-height: 1.4">
<div style="padding: 22px 20px 24px; display: flex; flex-direction: column; gap: 18px">
%s
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='%s'>
%s
</script>
</body>
</html>
'''%(title,h,BG,TXT,body,json.dumps({'$preview':{'width':390,'height':h}}),script)

# ---------------- Map: steps 1 and 2 ----------------
HOST=(175,128); MW,MH=350,270
SITES=[(1,'Canteen',60,(60,62)),(2,'Restoran',45,(292,70)),(3,'Kopitiam',25,(286,210)),(4,'40 homes',40,(62,214))]
m='<div style="position: relative; height: %dpx; border: 1px solid %s; border-radius: 18px; overflow: hidden; background-color: #132A26; background-image: linear-gradient(#18332E 2px, transparent 2px), linear-gradient(90deg, #18332E 2px, transparent 2px); background-size: 70px 54px">'%(MH,LINE)
m+='<div aria-hidden="true" style="position: absolute; left: %dpx; top: %dpx; width: 260px; height: 260px; border-radius: 50%%; background: {{ ringC }}"></div>'%(HOST[0]-130,HOST[1]-130)
for n,name,kg,(x,y) in SITES:
    dx=x-HOST[0]; dy=y-HOST[1]
    m+='<div aria-hidden="true" style="position: absolute; left: %dpx; top: %dpx; width: %dpx; height: 3px; border-radius: 2px; background: %s; transform-origin: 0 50%%; transform: rotate(%.1fdeg); opacity: {{ l%d }}"></div>'%(HOST[0],HOST[1]-1,round(math.hypot(dx,dy)),math.degrees(math.atan2(dy,dx)),n,) if False else '<div aria-hidden="true" style="position: absolute; left: %dpx; top: %dpx; width: %dpx; height: 3px; border-radius: 2px; background: %s; transform-origin: 0 50%%; transform: rotate(%.1fdeg); opacity: {{ l%d }}"></div>'%(HOST[0],HOST[1]-1,round(math.hypot(dx,dy)),GRN,math.degrees(math.atan2(dy,dx)),n)
m+='<div style="position: absolute; left: %dpx; top: %dpx; width: 60px; height: 60px; border-radius: 50%%; background: %s; box-shadow: 0 0 0 6px #132A26; display: flex; align-items: center; justify-content: center">%s</div>'%(HOST[0]-30,HOST[1]-30,ORG,ic('tank',32,BG,2))
m+='<div style="position: absolute; left: %dpx; top: %dpx; width: 124px; padding: 3px 0; border-radius: 8px; background: #132A26; text-align: center; font-size: 12px; font-weight: 600">Food court · 150 kg<br><span style="color: %s">shared digester</span></div>'%(HOST[0]-62,HOST[1]+36,ORG)
for n,name,kg,(x,y) in SITES:
    m+='<button type="button" onClick="{{ pick%d }}" aria-pressed="{{ on%d }}" aria-label="%s, %d kg a day" style="position: absolute; left: %dpx; top: %dpx; width: 52px; height: 52px; border-radius: 50%%; border: 2px solid %s; box-shadow: 0 0 0 5px #132A26; background: {{ bg%d }}; color: {{ fg%d }}; %s; font-size: 17px; cursor: pointer; padding: 0">%d</button>'%(n,n,name,kg,x-26,y-26,GRN,n,n,SG,kg)
    m+='<div aria-hidden="true" style="position: absolute; left: %dpx; top: %dpx; width: 100px; display: flex; justify-content: center"><span style="padding: 1px 8px; border-radius: 8px; background: #132A26; font-size: 12px; color: %s">%s</span></div>'%(x-50,y+31,TXT,name)
m+='</div>'
def stat(val,unit,c=TXT): return '<div style="display: flex; flex-direction: column; gap: 2px"><div style="%s; font-size: 26px; line-height: 1.05; color: %s">%s</div><div style="font-size: 12px; color: %s">%s</div></div>'%(SG,c,val,MUT,unit)
b=top()+steps(2)
b+='<div style="display: flex; flex-direction: column; gap: 6px">'+h1('One kitchen is too small. Add the neighbours.')+sub('Tap a neighbour to pool its food waste. Numbers are kg a day.')+'</div>'
b+=m
b+=card('<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px">'+stat('{{ total }} kg','pooled a day')+stat('{{ cyl }}','cylinders a month')+stat('{{ pay }} yrs','payback','{{ barC }}')+'</div><div style="display: flex; align-items: center; gap: 10px; padding-top: 12px; border-top: 1px solid %s"><div style="width: 12px; height: 12px; flex: none; border-radius: 50%%; background: {{ barC }}"></div><div style="font-size: 14px; font-weight: 600; color: {{ barC }}">{{ verdict }}</div></div>'%LINE)
def prow(n,name,kg):
    return '<button type="button" onClick="{{ pick%d }}" aria-pressed="{{ on%d }}" style="display: flex; align-items: center; gap: 12px; min-height: 64px; padding: 8px 14px; box-sizing: border-box; border-radius: 16px; border: 2px solid {{ rb%d }}; background: %s; color: %s; font: inherit; text-align: left; cursor: pointer"><div style="flex: 1; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px; font-weight: 600">%s</span><span style="font-size: 12px; color: %s">%d kg a day</span></div><div style="display: flex; flex-direction: column; align-items: flex-end; gap: 2px"><span style="%s; font-size: 20px; color: {{ pc%d }}">{{ pts%d }}</span><span style="font-size: 12px; color: %s">{{ rm%d }}</span></div></button>'%(n,n,n,PANEL,TXT,name,MUT,kg,SG,n,n,MUT,n)
b+='<div style="display: flex; flex-direction: column; gap: 10px"><div style="display: flex; align-items: center; gap: 10px">'+ic('coin',26,ORG)+'<div><div style="%s; font-size: 20px">Neighbours earn points</div><div style="font-size: 12px; color: %s">10 points a kg · 100 points = RM1 cashback</div></div></div>'%(SG,MUT)
b+=''.join(prow(n,name,kg) for n,name,kg,_ in SITES)
b+='<div style="font-size: 13px; color: %s; text-align: center">{{ paid }}</div></div>'%MUT
b+=cta('Paths.dc.html','Next: how to pay for it')
b+='<div style="font-size: 12px; color: %s; text-align: center">All sites are examples. Payback and cashback rate are estimates.</div>'%MUT
MAP_JS="""class Component extends DCLogic {
constructor(props) { super(props); this.state = { on: [false, false, false, false] }; }
renderVals() {
var self = this, kg = [60, 45, 25, 40], on = this.state.on, nk = 0, v = {};
for (var i = 0; i < 4; i++) { if (on[i]) nk += kg[i]; }
var total = 150 + nk, saving = 157.2 * total, cash = 36.5 * nk, pay = 250000 / (saving - cash), ok = pay <= 7;
[0, 1, 2, 3].forEach(function (i) {
var n = i + 1;
v['on' + n] = on[i] ? 'true' : 'false';
v['bg' + n] = on[i] ? '#6FD08C' : '#132A26';
v['fg' + n] = on[i] ? '#0E1F1C' : '#6FD08C';
v['l' + n] = on[i] ? '1' : '0';
v['rb' + n] = on[i] ? '#6FD08C' : '#2A4A43';
v['pc' + n] = on[i] ? '#FF9A4D' : '#6FD08C';
v['pts' + n] = on[i] ? (kg[i] * 300).toLocaleString('en-US') + ' pts' : '+ Join';
v['rm' + n] = on[i] ? 'RM' + (kg[i] * 3) + ' a month' : 'earn RM' + (kg[i] * 3) + ' a month';
v['pick' + n] = function () { var next = self.state.on.slice(); next[i] = !next[i]; self.setState({ on: next }); };
});
v.total = total;
v.cyl = Math.round(total * 0.18725);
v.pay = pay.toFixed(1);
v.barC = ok ? '#6FD08C' : '#FF9A4D';
v.ringC = ok ? 'rgba(111, 208, 140, 0.16)' : 'rgba(111, 208, 140, 0.06)';
v.verdict = ok ? 'Pays back within 7 years, after cashback.' : 'Not yet. Add a neighbour.';
v.paid = nk ? 'The host pays RM' + (nk * 3) + ' a month from RM' + (Math.round(saving / 12 / 10) * 10).toLocaleString('en-US') + ' of gas savings.' : 'Cashback is paid by the host from its gas savings.';
return v;
}
}"""
MAP_BODY=b

# ---------------- Paths: step 3 ----------------
def prow2(icon,name,note,right,c=GRN): return '<div style="display: flex; align-items: center; gap: 12px; min-height: 60px; padding: 8px 14px; box-sizing: border-box; background: %s; border: 1px solid %s; border-radius: 16px">%s<div style="flex: 1; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px; font-weight: 600">%s</span><span style="font-size: 12px; color: %s">%s</span></div>%s</div>'%(PANEL,LINE,ic(icon,26,c),name,MUT,note,right)
b=top()+steps(3)
b+='<div style="display: flex; flex-direction: column; gap: 6px">'+h1('How the shared digester gets paid for')+sub('Three ways to cover RM250,000, with the deadline on each.')+'</div>'
b+='<div style="display: flex; flex-direction: column; gap: 10px">'
b+=prow2('flame','Gas savings','About RM4,190 a month at 320 kg',chip('5.7 yrs',GRN))
b+=prow2('bank','Green loan guarantee','GTFS 5.0, ends 31 Dec 2026','<div style="display: flex; flex-direction: column; align-items: flex-end"><span style="%s; font-size: 22px; line-height: 1; color: %s">17</span><span style="font-size: 11px; color: %s">days left</span></div>'%(SG,ORG,MUT),ORG)
b+=prow2('doc','Tax allowance (GITA)','Rules change 1 Jan 2027 (proposed)',chip('check first'),ORG)
b+='</div>'
b+='<div style="display: flex; flex-direction: column; gap: 10px"><div style="%s; font-size: 18px">If the cluster does not pay</div>'%SG
b+='<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">'
for icon,name,note in (('bolt','Green electricity','TNB tariff, no equipment'),('sun','Rooftop solar','Solar ATAP'),('drop','Sell used oil','income'),('sprout','Composter','no scheme found')):
    b+='<div style="display: flex; flex-direction: column; gap: 6px; padding: 14px; background: %s; border: 1px solid %s; border-radius: 16px">%s<span style="font-size: 14px; font-weight: 600">%s</span><span style="font-size: 12px; color: %s">%s</span></div>'%(PANEL,LINE,ic(icon,24),name,MUT,note)
b+='</div></div>'
b+='<div style="display: flex; flex-direction: column; gap: 10px"><div style="%s; font-size: 18px">Before anyone buys</div><div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">'%SG
for t in ('Lab test of the waste','Two supplier quotes','Council approval','Outlet for the fertiliser'):
    b+='<div style="display: flex; align-items: center; gap: 8px; font-size: 13px">%s%s</div>'%(ic('check',18,GRN,2.4),t)
b+='</div></div>'
b+='<a href="Pool.dc.html" style="display: flex; align-items: center; justify-content: center; height: 52px; border-radius: 16px; border: 2px solid %s; color: %s; font-weight: 600; font-size: 16px; text-decoration: none">Back to the map</a>'%(GRN,GRN)
b+='<div style="font-size: 12px; color: %s; text-align: center">Sources: CGC (checked 12 Dec), The Star. Figures are examples.</div>'%MUT
PATHS_BODY=b
BASE='class Component extends DCLogic {\nrenderVals() { return {}; }\n}'
H={'Pool':int(os.environ.get('H_POOL','1230')),'Paths':int(os.environ.get('H_PATHS','960'))}
F={'Pool':page('Map',H['Pool'],MAP_BODY,MAP_JS),'Paths':page('Paths',H['Paths'],PATHS_BODY,BASE)}
os.makedirs('project',exist_ok=True); os.makedirs('preview',exist_ok=True)
for f,src in F.items(): open('project/%s.dc.html'%f,'w').write(src); print(f,len(src))

# ---------------- static previews (holes filled in Python) for local screenshots ----------------
def mapvals(on):
    kg=[60,45,25,40]; nk=sum(k for k,o in zip(kg,on) if o); total=150+nk; saving=157.2*total; cash=36.5*nk; pay=250000/(saving-cash); ok=pay<=7; v={}
    for i in range(4):
        n=i+1; o=on[i]
        v.update({'on%d'%n:'true' if o else 'false','bg%d'%n:GRN if o else '#132A26','fg%d'%n:BG if o else GRN,'l%d'%n:'1' if o else '0','rb%d'%n:GRN if o else LINE,'pc%d'%n:ORG if o else GRN,
                  'pts%d'%n:('{:,} pts'.format(kg[i]*300) if o else '+ Join'),'rm%d'%n:('RM%d a month'%(kg[i]*3) if o else 'earn RM%d a month'%(kg[i]*3)),'pick%d'%n:''})
    v.update({'total':total,'cyl':round(total*0.18725),'pay':'%.1f'%pay,'barC':GRN if ok else ORG,'ringC':'rgba(111, 208, 140, 0.16)' if ok else 'rgba(111, 208, 140, 0.06)',
              'verdict':'Pays back within 7 years, after cashback.' if ok else 'Not yet. Add a neighbour.','paid':('The host pays RM%d a month from RM%s of gas savings.'%(nk*3,'{:,}'.format(round(saving/12/10)*10)) if nk else 'Cashback is paid by the host from its gas savings.')})
    return v
def prev(body,vals,name):
    html=re.sub(r'\{\{\s*([\w]+)\s*\}\}',lambda mm:str(vals[mm.group(1)]),body)
    open('preview/%s.html'%name,'w').write('<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet"><style>body{margin:0}</style></head><body><div id="root" style="width: 390px; box-sizing: border-box; display: flex; flex-direction: column; background: %s; color: %s; font-family: Inter, system-ui, sans-serif; font-size: 14px; line-height: 1.4"><div style="padding: 22px 20px 24px; display: flex; flex-direction: column; gap: 18px">%s</div></div></body></html>'%(BG,TXT,html))
prev(MAP_BODY,mapvals([False]*4),'map0'); prev(MAP_BODY,mapvals([True,False,False,False]),'map1'); prev(MAP_BODY,mapvals([True,True,False,False]),'map2'); prev(MAP_BODY,mapvals([True]*4),'map4'); prev(PATHS_BODY,{},'paths')
for st in ([0,0,0,0],[1,0,0,0],[1,1,0,0],[1,1,1,1]): v=mapvals(st); print(st,v['total'],v['cyl'],v['pay'],v['verdict'],v['paid'])
