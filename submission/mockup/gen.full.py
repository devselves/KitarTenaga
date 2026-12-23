import json, math
BG='#0E1F1C'; PANEL='#16302B'; LINE='#2A4A43'; TXT='#DFF5EA'; MUT='#9DBFB2'; GRN='#6FD08C'; ORG='#FF9A4D'
SG="font-family: 'Space Grotesk', sans-serif; font-weight: 700"
TABS=[('Pool','Map'),('Main','Diary'),('Pilot','Pilot'),('Lab','Lab'),('Report','Report'),('Paths','Paths')]
IC={
'rice':'M4 12h16a8 8 0 0 1-16 0Z M9 8c0-2 2-2 2-4 M14 8c0-2 2-2 2-4',
'leaf':'M5 19C5 9 12 5 20 5c0 8-4 15-14 15Z M5 19l9-9',
'fish':'M3 12c4-6 10-6 14 0-4 6-10 6-14 0Z M17 12l4-4v8Z',
'cyl':'M8 7h8v13H8Z M10 7V4h4v3',
'bolt':'M13 3 5 14h6l-1 7 8-11h-6Z',
'sun':'M12 8a4 4 0 1 0 .1 0Z M12 2v3 M12 19v3 M2 12h3 M19 12h3 M5 5l2 2 M17 17l2 2 M19 5l-2 2 M7 17l-2 2',
'house':'M4 11l8-7 8 7v9H4Z M10 20v-5h4v5',
'drop':'M12 3c4 5 6 8 6 11a6 6 0 0 1-12 0c0-3 2-6 6-11Z',
'sprout':'M12 21v-9 M12 12c0-4-3-6-7-6 0 4 3 6 7 6Z M12 15c0-3 3-5 7-5 0 3-3 5-7 5Z',
'people':'M8 11a3 3 0 1 0-.1 0Z M16 11a3 3 0 1 0-.1 0Z M2 20c0-4 3-6 6-6s6 2 6 6 M14 14c4-1 8 1 8 6',
'flame':'M12 3c3 4 6 6 6 10a6 6 0 0 1-12 0c0-2 1-4 3-5 0 2 1 3 2 3 0-3 0-5 1-8Z',
'bin':'M5 7h14l-1 13H6Z M3 7h18 M9 7V4h6v3',
'flask':'M9 3h6 M10 3v6l-5 10a1 1 0 0 0 1 2h12a1 1 0 0 0 1-2l-5-10V3',
'tank':'M5 9v9a7 2.5 0 0 0 14 0V9 M5 9a7 2.5 0 0 0 14 0 M5 9c2-5 12-5 14 0',
'alert':'M12 4 2 20h20Z M12 10v5 M12 17.5v.5',
'check':'M4 12l5 5L20 6',
'play':'M8 5v14l11-7Z','pause':'M8 5v14 M16 5v14',
'no':'M12 3a9 9 0 1 0 .1 0Z M6 6l12 12',
}
def ic(n,sz=24,c=GRN,w=1.8): return '<svg viewBox="0 0 24 24" aria-hidden="true" style="width: %dpx; height: %dpx; flex: none"><path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"></path></svg>'%(sz,sz,IC[n],c,w)
def nav(cur):
    o='<nav aria-label="Screens" style="margin-top: auto; display: grid; grid-template-columns: repeat(%d, minmax(0, 1fr)); border-top: 1px solid %s; background: %s">'%(len(TABS),LINE,BG)
    for f,l in TABS:
        on=f==cur
        o+='<a href="%s.dc.html" style="display: flex; align-items: center; justify-content: center; height: 52px; font-size: 12px; font-weight: 600; text-decoration: none; color: %s; border-top: 2px solid %s">%s</a>'%(f,GRN if on else MUT,GRN if on else 'transparent',l)
    return o+'</nav>'
def page(name,title,h,body,script):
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
a{color:#6FD08C}a:hover{color:#9BE3B0}
input[type=range]{accent-color:#6FD08C}
</style>
</helmet>
<div style="width: 390px; height: %dpx; box-sizing: border-box; display: flex; flex-direction: column; background: %s; color: %s; font-family: Inter, system-ui, sans-serif; font-size: 14px; line-height: 1.4">
<div style="padding: 20px 20px 16px; display: flex; flex-direction: column; gap: 14px">
%s
</div>
%s
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='%s'>
%s
</script>
</body>
</html>
'''%(title,h,BG,TXT,body,nav(name),json.dumps({'$preview':{'width':390,'height':h}}),script)
def chip(t,c=ORG): return '<span style="display: inline-block; padding: 2px 8px; border: 1px solid %s; border-radius: 999px; font-size: 11px; font-weight: 600; color: %s; white-space: nowrap">%s</span>'%(c,c,t)
def top(label,ex=True): return '<div style="display: flex; justify-content: space-between; align-items: center"><div style="font-size: 12px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: %s">%s</div>%s</div>'%(GRN,label,chip('Example') if ex else '')
def h1(t): return '<h1 style="margin: 0; %s; font-size: 28px; line-height: 1.15">%s</h1>'%(SG,t)
def card(inner,extra=''): return '<div style="background: %s; border: 1px solid %s; border-radius: 16px; padding: 14px; display: flex; flex-direction: column; gap: 10px; %s">%s</div>'%(PANEL,LINE,extra,inner)
def small(t,c=MUT): return '<div style="font-size: 12px; color: %s">%s</div>'%(c,t)
def btn(href,t): return '<a href="%s" style="display: flex; align-items: center; justify-content: center; height: 48px; border-radius: 14px; background: %s; color: %s; font-weight: 600; font-size: 15px; text-decoration: none">%s</a>'%(href,GRN,BG,t)
def tile(icon,val,unit,label,c=GRN): return '<div style="background: %s; border: 1px solid %s; border-radius: 16px; padding: 12px; display: flex; flex-direction: column; gap: 4px; align-items: flex-start">%s<div style="%s; font-size: 24px; line-height: 1.1">%s <span style="font-size: 12px; font-weight: 500; color: %s">%s</span></div><div style="font-size: 12px; color: %s">%s</div></div>'%(PANEL,LINE,ic(icon,24,c),SG,val,MUT,unit,MUT,label)
BASE='class Component extends DCLogic {\nrenderVals() { return {}; }\n}'
F={}

# 1 Diary
days=[('M',430),('T',410),('W',440),('T',420),('F',460),('S',460),('S',180)]
bars=''.join('<div style="display: flex; flex-direction: column; align-items: center; gap: 4px"><div style="font-size: 11px; color: %s">%d</div><div style="width: 28px; height: %dpx; background: %s; border-radius: 6px"></div><div style="font-size: 12px; color: %s">%s</div></div>'%(MUT,k,round(k/460*70),GRN if k>300 else ORG,MUT,d) for d,k in days)
b=top('Waste diary')+h1('Week complete. Nothing typed.')
b+=card('<div style="display: flex; align-items: baseline; gap: 8px"><div style="%s; font-size: 40px; line-height: 1">400</div><div style="color: %s">kg a day, on average</div></div><div style="display: flex; justify-content: space-between; align-items: flex-end; height: 110px">%s</div>'%(SG,MUT,bars))
b+='<div style="display: flex; justify-content: space-between; align-items: center"><div style="font-weight: 600">Three sorted bins</div>'+chip('Logged automatically',GRN)+'</div>'
b+='<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">'+tile('rice','120','kg','Bin 1: rice, noodles')+tile('leaf','220','kg','Bin 2: veg, fruit')+tile('fish','60','kg','Bin 3: meat, fish')+'</div>'
b+='<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">'+tile('cyl','120','a month','LPG, read from bill',ORG)+tile('bolt','30,000','kWh','TNB, read from bill',ORG)+'</div>'
b+=card('<div style="display: flex; justify-content: space-between; align-items: center"><div style="display: flex; align-items: center; gap: 8px; font-weight: 600"><span aria-hidden="true" style="width: 10px; height: 10px; border-radius: 50%; background: {{ dot }}"></span>Live from the scale</div>'+chip('Next build')+'</div><div style="display: flex; align-items: center; gap: 14px"><div data-picture-slot style="width: 84px; height: 84px; flex: none; border-radius: 12px; background: #0E1F1C; border: 1px dashed #2A4A43; display: flex; align-items: center; justify-content: center; font-size: 11px; color: #9DBFB2">Bin photo</div><div><div style="%s; font-size: 36px; line-height: 1">{{ live }} <span style="font-size: 14px; font-weight: 500; color: #9DBFB2">kg</span></div><div style="font-size: 12px; color: #9DBFB2">Bin 2 on its scale now. The photo shows its condition.</div></div></div>'%SG)
b+=btn('Pilot.dc.html','Run the virtual pilot')
F['Main']=page('Main','Waste diary',960,b,'''class Component extends DCLogic {
constructor(props) { super(props); this.state = { i: 0 }; this.timer = null; }
componentDidMount() { var self = this; this.timer = setInterval(function () { self.setState({ i: self.state.i + 1 }); }, 900); }
componentWillUnmount() { if (this.timer) clearInterval(this.timer); }
renderVals() {
var R = [38.2, 38.5, 38.4, 38.4, 38.3, 38.4, 38.4, 38.6], i = this.state.i;
return { live: R[i % R.length].toFixed(1), dot: i % 2 ? '#6FD08C' : '#2A4A43' };
}
}''')

# 2 Pilot
week=[430,410,440,420,460,460,180]; VSW=0.2657; Y=0.4216; K=0.15
g=[];cum=[];c=0
for t in range(1,31):
    x=sum(week[(s-1)%7]*VSW*Y*(math.exp(-K*(t-s))-math.exp(-K*(t-s+1))) for s in range(1,t+1))
    c+=x*35.88/46.04/14; g.append(round(x,1)); cum.append(round(c,1))
svg='''<svg viewBox="0 0 350 200" role="img" aria-label="Digester tank: the gas dome and the stove flame grow as gas builds up" style="width: 100%; height: auto; display: block">
<rect x="14" y="118" width="46" height="52" rx="5" fill="none" stroke="#9DBFB2" stroke-width="2"></rect>
<rect x="10" y="110" width="54" height="9" rx="3" fill="#9DBFB2"></rect>
<path d="M66 140 H96" stroke="#6FD08C" stroke-width="2.5" stroke-dasharray="5 5" fill="none"></path>
<path d="M91 134 L99 140 L91 146" stroke="#6FD08C" stroke-width="2.5" fill="none"></path>
<path d="{{ domePath }}" fill="#FF9A4D" fill-opacity="0.3" stroke="#FF9A4D" stroke-width="2"></path>
<path d="M104 102 V166 A82 20 0 0 0 268 166 V102" fill="#16302B" stroke="#6FD08C" stroke-width="2"></path>
<path d="M104 130 A82 20 0 0 0 268 130 V166 A82 20 0 0 1 104 166 Z" fill="#6FD08C" fill-opacity="0.22"></path>
<ellipse cx="186" cy="102" rx="82" ry="20" fill="#0E1F1C" stroke="#6FD08C" stroke-width="2"></ellipse>
<path d="M268 110 H300 V140" stroke="#FF9A4D" stroke-width="2.5" fill="none"></path>
<rect x="282" y="162" width="54" height="8" rx="3" fill="#9DBFB2"></rect>
<g transform="{{ flameT }}"><path d="M0 0 C-12 -10 -7 -22 0 -34 C7 -22 12 -10 0 0 Z" fill="#FF9A4D"></path></g>
<text x="37" y="190" text-anchor="middle" font-size="11" fill="#9DBFB2">Waste</text>
<text x="186" y="196" text-anchor="middle" font-size="11" fill="#9DBFB2">54 m³ tank</text>
<text x="309" y="190" text-anchor="middle" font-size="11" fill="#9DBFB2">Stove</text>
</svg>'''
def stat(label,hole,unit): return '<div style="background: %s; border: 1px solid %s; border-radius: 14px; padding: 10px"><div style="%s; font-size: 24px; line-height: 1.1">{{ %s }}</div><div style="font-size: 11px; color: %s">%s</div></div>'%(PANEL,LINE,SG,hole,MUT,unit)
b=top('Virtual pilot')+h1('Day {{ day }} of 30')
b+=card(svg,'padding: 8px')
b+='<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">'+stat('','feed','kg fed today')+stat('','gas','m³ gas today')+stat('','cyl','cylinders saved')+'</div>'
b+='<div style="display: flex; align-items: flex-end; gap: 2px; height: 46px" aria-hidden="true"><sc-for list="{{ spark }}" as="s" hint-placeholder-count="30"><div style="flex: 1; height: {{ s.h }}; background: {{ s.c }}; border-radius: 2px"></div></sc-for></div>'
b+='<div style="display: flex; align-items: center; gap: 12px"><button type="button" onClick="{{ run }}" aria-label="{{ runLabel }}" style="width: 52px; height: 52px; flex: none; border-radius: 50%; border: none; background: #6FD08C; cursor: pointer; display: flex; align-items: center; justify-content: center"><sc-if value="{{ paused }}" hint-placeholder-val="{{ true }}">'+ic('play',24,BG,2.2)+'</sc-if><sc-if value="{{ running }}" hint-placeholder-val="{{ false }}">'+ic('pause',24,BG,2.6)+'</sc-if></button><input aria-label="Day" type="range" min="1" max="30" step="1" value="{{ day }}" onChange="{{ setDay }}" style="flex: 1; height: 44px"></div>'
b+='<div style="display: flex; align-items: center; gap: 10px; min-height: 48px; padding: 8px 12px; box-sizing: border-box; border-radius: 14px; border: 1px solid {{ noteC }}"><sc-if value="{{ hasWarn }}" hint-placeholder-val="{{ true }}">'+ic('alert',22,ORG)+'</sc-if><sc-if value="{{ noWarn }}" hint-placeholder-val="{{ false }}">'+ic('check',22,GRN,2.2)+'</sc-if><div style="font-size: 13px; font-weight: 600">{{ note }}</div></div>'
b+=small('Gas curve B(t) = B0(1 − e<sup>−kt</sup>), k = 0.15 a day '+chip('assumption'))
b+=btn('Lab.dc.html','Where do the numbers come from?')
F['Pilot']=page('Pilot','Virtual pilot',844,b,'''class Component extends DCLogic {
constructor(props) { super(props); this.state = { day: 1, running: false }; this.timer = null; }
componentWillUnmount() { this.stop(); }
stop() { if (this.timer) { clearInterval(this.timer); this.timer = null; } }
renderVals() {
var G = %s, C = %s, W = [430,410,440,420,460,460,180];
var d = this.state.day, feed = W[(d - 1) %% 7], gas = G[d - 1], olr = feed * 0.2657 / 54;
var h = 6 + 46 * gas / 46.1, f = 0.35 + 0.95 * gas / 46.1, note = 'Steady. Loading is in the safe range.', warn = false;
if (olr > 2.2) { note = 'Overfeeding: ' + feed + ' kg is too much for this tank.'; warn = true; }
else if (feed < 300) { note = 'Half-day feed. Gas dips tomorrow.'; warn = true; }
else if (d <= 6) { note = 'Start-up: ' + Math.round(gas / 44.8 * 100) + '%% of full gas. Keep your LPG.'; warn = true; }
var self = this;
return {
day: d, feed: feed, gas: gas.toFixed(1), cyl: C[d - 1].toFixed(1),
domePath: 'M104 102 Q186 ' + (102 - 2 * h).toFixed(1) + ' 268 102 A82 20 0 0 1 104 102 Z',
flameT: 'translate(309 160) scale(' + f.toFixed(2) + ')',
spark: G.map(function (v, i) { return { h: Math.round(v / 46.1 * 100) + '%%', c: i + 1 === d ? '#FF9A4D' : (i < d ? '#6FD08C' : '#2A4A43') }; }),
hasWarn: warn, noWarn: !warn, note: note, noteC: warn ? '#FF9A4D' : '#6FD08C',
running: this.state.running, paused: !this.state.running, runLabel: this.state.running ? 'Pause' : 'Run 30 days',
setDay: function (e) { self.stop(); self.setState({ day: Number(e.target.value), running: false }); },
run: function () {
if (self.state.running) { self.stop(); self.setState({ running: false }); return; }
self.setState({ day: self.state.day >= 30 ? 1 : self.state.day, running: true });
self.timer = setInterval(function () {
if (self.state.day >= 30) { self.stop(); self.setState({ running: false }); }
else self.setState({ day: self.state.day + 1 });
}, 450);
}
};
}
}'''%(json.dumps(g),json.dumps(cum)))

# 3 Lab
nodes=[
 {'id':0,'icon':'bin','val':'400 kg','label':'waste a day','how':'120 + 220 + 60 kg','src':'Bin scales, last 7 days. Updates with every weighing','asm':''},
 {'id':1,'icon':'flask','val':'106 kg','label':'organic solids','how':'120×37.8% + 220×19.6% + 60×43.1% = 114.3 kg dry, × 93%','src':'Dry matter by food: Al-Wahaibi 2020','asm':'93% of dry matter is organic'},
 {'id':2,'icon':'tank','val':'44.8 m³','label':'methane a day','how':'106.3 kg × 0.527 × 80%','src':'Buswell equation on Walker 2017 waste','asm':'80% of the ceiling is our factor'},
 {'id':3,'icon':'cyl','val':'75','label':'LPG cylinders a month','how':'44.8 × 35.88 ÷ 46.04 ÷ 14 kg × 30','src':'Heating values: Engineering ToolBox','asm':'Biogas and LPG burn equally well'},
]
def node(n):
    i=n['id']
    arrow='' if i==0 else '<div aria-hidden="true" style="height: 14px; width: 2px; background: #2A4A43; margin: 0 auto"></div>'
    return arrow+'<button type="button" onClick="{{ pick%d }}" aria-pressed="{{ on%d }}" style="display: flex; align-items: center; gap: 12px; height: 60px; padding: 0 14px; border-radius: 16px; border: 2px solid {{ c%d }}; background: #16302B; color: #DFF5EA; font: inherit; text-align: left; cursor: pointer">%s<span style="%s; font-size: 22px">%s</span><span style="font-size: 13px; color: #9DBFB2">%s</span></button>'%(i,i,i,ic(n['icon'],26),SG,n['val'],n['label'])
b='<div style="display: flex; justify-content: space-between; align-items: center"><div style="font-size: 12px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #6FD08C">The Lab</div>'+chip('Recalculates by itself',GRN)+'</div>'+h1('Tap a number')
b+='<div style="display: flex; flex-direction: column">'+''.join(node(n) for n in nodes)+'</div>'
b+=card('<div style="font-family: ui-monospace, Menlo, monospace; font-size: 14px; color: #DFF5EA">{{ how }}</div><div style="display: flex; gap: 8px; align-items: center; font-size: 12px; color: #9DBFB2">'+chip('Source',GRN)+'<span>{{ src }}</span></div><sc-if value="{{ hasAsm }}" hint-placeholder-val="{{ true }}"><div style="display: flex; gap: 8px; align-items: center; font-size: 12px; color: #9DBFB2">'+chip('Assumption')+'<span>{{ asm }}</span></div></sc-if>','min-height: 108px; box-sizing: border-box')
b+=small('Nothing to enter. Code reruns the formulas on every new weight. The AI never writes a number.',TXT)
b+=btn('Report.dc.html','Open the report')
F['Lab']=page('Lab','The Lab',844,b,'''class Component extends DCLogic {
constructor(props) { super(props); this.state = { sel: 3 }; }
renderVals() {
var self = this, N = %s, n = N[this.state.sel], out = { how: n.how, src: n.src, asm: n.asm, hasAsm: n.asm !== '' };
N.forEach(function (x) { var on = self.state.sel === x.id; out['on' + x.id] = on; out['c' + x.id] = on ? '#6FD08C' : '#2A4A43'; out['pick' + x.id] = function () { self.setState({ sel: x.id }); }; });
return out;
}
}'''%json.dumps([{k:n[k] for k in ('id','how','src','asm')} for n in nodes]))

# 4 Proof
def bar(label,val,c): return '<div style="display: flex; align-items: center; gap: 8px"><div style="width: 68px; font-size: 12px; color: %s">%s</div><div style="flex: 1; height: 14px; background: %s; border-radius: 7px"><div style="width: %d%%; height: 100%%; background: %s; border-radius: 7px"></div></div><div style="width: 40px; text-align: right; font-weight: 600; font-size: 13px">%s</div></div>'%(MUT,label,BG,round(val/0.62*100),c,('%.3f'%val))
def plant(name,meas,err,note): return card('<div style="display: flex; justify-content: space-between; align-items: center; gap: 8px"><div style="font-weight: 600">%s</div>%s</div>%s%s%s'%(name,chip(err),bar('Measured',meas,MUT),bar('Our model',0.422,GRN),small(note)))
b=top('Proof',False)+h1('Within 30% on two real plants')
b+=plant('Walker 2017, London',0.596,'29% low','Above the theoretical ceiling: an upper bound.')
b+=plant('Banks 2011, UK',0.398,'6% high','Run with Walker\'s waste mix.')
b+=small('Methane, m³ per kg of organic solids.')
b+='<div style="display: flex; gap: 12px; align-items: center; padding: 14px; border: 1px solid #FF9A4D; border-radius: 16px">'+ic('alert',28,ORG)+'<div><div style="font-weight: 600; font-size: 15px">A screen, not a lab test</div><div style="display: flex; gap: 6px; flex-wrap: wrap; margin-top: 6px">'+chip('2 plants only')+chip('80% is our factor')+chip('no Johor data')+'</div></div></div>'
b+=btn('Report.dc.html','Open the report')
# Proof screen removed from the mockup on 14 Dec (owners want the answer, not the error analysis); code kept for reference

# 5 Report
def pay(label,lo,mid,hi,c): return '<div style="display: flex; flex-direction: column; gap: 4px"><div style="display: flex; justify-content: space-between; align-items: baseline"><span style="font-size: 13px; color: %s">%s</span><span style="%s; font-size: 20px; color: %s">%s years</span></div><div style="position: relative; height: 12px; background: %s; border-radius: 6px"><div style="position: absolute; top: 0; bottom: 0; left: %.1f%%; width: %.1f%%; background: %s; opacity: 0.45; border-radius: 6px"></div><div style="position: absolute; top: -3px; bottom: -3px; left: %.1f%%; width: 4px; background: %s; border-radius: 2px"></div></div><div style="font-size: 11px; color: %s">range %s to %s</div></div>'%(MUT,label,SG,c,mid,BG,lo/16*100,(hi-lo)/16*100,c,mid/16*100,c,MUT,lo,hi)
b=top('Report')
b+=card('<div style="display: flex; align-items: center; gap: 14px">'+ic('cyl',44,ORG)+'<div><div style="%s; font-size: 52px; line-height: 1">75</div><div style="color: %s">LPG cylinders replaced a month</div></div></div><div style="position: relative; height: 16px; background: %s; border-radius: 8px"><div style="position: absolute; top: 0; bottom: 0; left: 43.3%%; width: 35%%; background: %s; opacity: 0.45; border-radius: 8px"></div><div style="position: absolute; top: -3px; bottom: -3px; left: 62.5%%; width: 4px; background: %s; border-radius: 2px"></div></div><div style="display: flex; justify-content: space-between; font-size: 11px; color: %s"><span>0</span><span>range 52–94 · ±30%% vs 2 real plants</span><span>you buy 120</span></div>'%(SG,MUT,BG,GRN,GRN,MUT))
b+=card('<div style="display: flex; justify-content: space-between; align-items: center"><div style="font-weight: 600">Payback</div>'+chip('RM250,000 tank: assumption')+'</div>'+pay('If you pay RM70 a cylinder',3.2,4.0,5.7,GRN)+pay('If you pay RM26 (subsidised)',8.6,10.7,15.3,ORG)+small('Simple payback. Running costs not included.'))
b+='<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">'+tile('tank','48–66','m³','Tank size')+tile('bin','227','kg a day','Break-even. You: 400')+'</div>'
b+='<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">'+''.join('<div style="display: flex; flex-direction: column; align-items: center; gap: 4px; text-align: center; font-size: 11px; color: %s">%s%s</div>'%(MUT,ic('no',22,ORG),t) for t in ('No gas stored indoors','No burning waste','No homemade biodiesel'))+'</div>'
b+=btn('Paths.dc.html','How to pay, and other paths')
F['Report']=page('Report','Report',844,b,BASE)

# 6 Paths
def row(icon,name,pay,c=GRN): return '<div style="display: flex; align-items: center; gap: 12px; min-height: 52px; padding: 6px 12px; box-sizing: border-box; background: %s; border: 1px solid %s; border-radius: 14px">%s<div style="flex: 1; font-weight: 600">%s</div>%s</div>'%(PANEL,LINE,ic(icon,24),name,chip(pay,c))
b=top('Paths',False)+h1('Other ways, and who pays')
b+='<div style="display: flex; flex-direction: column; gap: 8px">'+row('people','Pool with neighbours','shared savings')+row('bolt','Green electricity (TNB)','monthly bill')+row('sun','Rooftop solar','savings or loan')+row('drop','Sell used oil','income')+row('sprout','Composter','no scheme found',ORG)+'</div>'
b+='<div style="display: flex; align-items: center; gap: 14px; padding: 14px; border: 1px solid #FF9A4D; border-radius: 16px"><div style="text-align: center"><div style="%s; font-size: 40px; line-height: 1; color: #FF9A4D">17</div><div style="font-size: 11px; color: %s">days left</div></div><div><div style="font-weight: 600">Green loan guarantee (GTFS 5.0)</div><div style="font-size: 12px; color: %s">Ends 31 Dec 2026, or at RM1 billion. Source: CGC, checked 12 Dec.</div></div></div>'%(SG,MUT,MUT)
b+=small('GITA tax allowance: new rules proposed from 1 Jan 2027.')
b+='<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-weight: 600">Before buying a digester</div><div style="display: flex; gap: 6px; flex-wrap: wrap">'+''.join(chip(t,GRN) for t in ('Lab test','2 quotes','Council approval','Fertiliser outlet'))+'</div></div>'
b+=btn('Pool.dc.html','Find neighbours')
F['Paths']=page('Paths','Paths',844,b,BASE)

# 7 Map (file stays Pool.dc.html so links keep working)
HOST=(175,178)
SITES=[(1,'Canteen',60,(62,92)),(2,'Restoran',45,(292,128)),(3,'Kopitiam',25,(282,264)),(4,'40 homes',40,(70,268))]
m='<div style="position: relative; height: 336px; border: 1px solid #2A4A43; border-radius: 16px; overflow: hidden; background-color: #16302B; background-image: linear-gradient(#1D3B35 2px, transparent 2px), linear-gradient(90deg, #1D3B35 2px, transparent 2px); background-size: 70px 62px">'
m+='<div aria-hidden="true" style="position: absolute; left: 25px; top: 28px; width: 300px; height: 300px; border-radius: 50%; border: 2px dashed {{ ringC }}; box-sizing: border-box"></div>'
for n,name,kg,(x,y) in SITES:
    dx=x-HOST[0]; dy=y-HOST[1]
    m+='<div aria-hidden="true" style="position: absolute; left: %dpx; top: %dpx; width: %dpx; height: 2px; background: #6FD08C; transform-origin: 0 50%%; transform: rotate(%.1fdeg); opacity: {{ l%d }}"></div>'%(HOST[0],HOST[1],round(math.hypot(dx,dy)),math.degrees(math.atan2(dy,dx)),n)
m+='<div style="position: absolute; left: %dpx; top: %dpx; width: 56px; height: 56px; border-radius: 50%%; background: #FF9A4D; display: flex; align-items: center; justify-content: center">%s</div>'%(HOST[0]-28,HOST[1]-28,ic('tank',30,BG,2))
m+='<div style="position: absolute; left: %dpx; top: %dpx; width: 110px; text-align: center; font-size: 11px; font-weight: 600">Food court 150 kg<br><span style="color: #FF9A4D">digester here</span></div>'%(HOST[0]-55,HOST[1]+30)
for n,name,kg,(x,y) in SITES:
    m+='<button type="button" onClick="{{ pick%d }}" aria-pressed="{{ on%d }}" aria-label="%s, %d kg a day" style="position: absolute; left: %dpx; top: %dpx; width: 48px; height: 48px; border-radius: 50%%; border: 2px solid #6FD08C; background: {{ bg%d }}; color: {{ fg%d }}; %s; font-size: 16px; cursor: pointer; padding: 0">%d</button>'%(n,n,name,kg,x-24,y-24,n,n,SG,kg)
    m+='<div aria-hidden="true" style="position: absolute; left: %dpx; top: %dpx; width: 90px; text-align: center; font-size: 11px; color: #9DBFB2">%s</div>'%(x-45,y+26,name)
m+='<div style="position: absolute; left: 10px; top: 8px; font-size: 11px; color: #9DBFB2">Tap a pin to join. kg a day.</div>'
m+='<div aria-hidden="true" style="position: absolute; left: 148px; bottom: 6px; display: flex; align-items: center; gap: 6px; font-size: 11px; color: #9DBFB2"><span style="display: inline-block; width: 40px; height: 2px; background: #9DBFB2"></span>1 km</div>'
m+='<a href="Main.dc.html" aria-label="Kak Ros, 400 kg a day, passes alone. Open her diary" style="position: absolute; left: 258px; top: 14px; width: 48px; height: 48px; border-radius: 50%; background: #6FD08C; color: #0E1F1C; display: flex; align-items: center; justify-content: center; text-decoration: none; "+SG+"; font-size: 16px">400</a>'
m+='<div aria-hidden="true" style="position: absolute; left: 222px; top: 64px; width: 120px; text-align: center; font-size: 11px; color: #9DBFB2">Kak Ros · passes alone</div>'
m+='</div>'
b=top('Cluster map')+h1('Find the neighbours that make it work.')
b+=m
b+=card('<div style="display: flex; justify-content: space-between; align-items: baseline"><div><span style="%s; font-size: 26px">{{ total }} kg</span> <span style="font-size: 12px; color: #9DBFB2">pooled, {{ count }} sites</span></div><div style="text-align: right"><span style="%s; font-size: 26px; color: {{ barC }}">{{ pay }}</span> <span style="font-size: 12px; color: #9DBFB2">years payback</span></div></div><div style="position: relative; height: 18px; background: #0E1F1C; border: 1px solid #2A4A43; border-radius: 9px; overflow: hidden"><div style="position: absolute; left: 0; top: 0; bottom: 0; width: {{ barW }}; background: {{ barC }}"></div><div style="position: absolute; left: 64.9%%; top: 0; bottom: 0; width: 2px; background: #DFF5EA"></div></div><div style="display: flex; justify-content: space-between; align-items: center; gap: 8px"><div style="font-size: 13px; font-weight: 600; color: {{ barC }}">{{ verdict }}</div><div style="font-size: 12px; color: #9DBFB2; white-space: nowrap">break-even 227 kg</div></div><div style="display: flex; justify-content: space-between; align-items: baseline; border-top: 1px solid #2A4A43; padding-top: 10px"><div style="font-weight: 600">Points today</div><div style="font-size: 12px; color: #9DBFB2">10 a kg · 100 points = RM1 cashback</div></div><div aria-hidden="true" style="display: flex; height: 14px; border-radius: 7px; overflow: hidden; background: #0E1F1C"><div style="width: {{ w0 }}; background: #FF9A4D"></div><div style="width: {{ w1 }}; background: #6FD08C"></div><div style="width: {{ w2 }}; background: #9BE3B0"></div><div style="width: {{ w3 }}; background: #4FAE74"></div><div style="width: {{ w4 }}; background: #CFEFD9"></div></div><div style="font-size: 12px; color: #DFF5EA">{{ shares }}</div>'%(SG,SG))
b+='<div style="display: flex; justify-content: center; gap: 6px; flex-wrap: wrap">'+chip('Payback and cashback rate: example estimates')+'</div>'
F['Pool']=page('Pool','Cluster map',844,b,"""class Component extends DCLogic {
constructor(props) { super(props); this.state = { on: [false, false, false, false] }; }
renderVals() {
var self = this, kg = [60, 45, 25, 40], on = this.state.on, total = 150, count = 1, v = {};
for (var i = 0; i < 4; i++) { if (on[i]) { total += kg[i]; count++; } }
var ok = total >= 227;
[0, 1, 2, 3].forEach(function (i) {
var n = i + 1;
v['on' + n] = on[i] ? 'true' : 'false';
v['bg' + n] = on[i] ? '#6FD08C' : '#0E1F1C';
v['fg' + n] = on[i] ? '#0E1F1C' : '#6FD08C';
v['l' + n] = on[i] ? '1' : '0';
v['pick' + n] = function () { var next = self.state.on.slice(); next[i] = !next[i]; self.setState({ on: next }); };
});
v.total = total; v.count = count;
var names = ['Food court', 'Canteen', 'Restoran', 'Kopitiam', 'Homes'], all = [150].concat(kg), act = [true].concat(on), parts = [];
for (var j = 0; j < 5; j++) { var sh = act[j] ? all[j] / total * 100 : 0; v['w' + j] = sh.toFixed(1) + '%'; if (act[j] && j > 0) parts.push(names[j] + ' ' + (all[j] * 10) + ' pts = RM' + (all[j] / 10).toFixed(2)); }
v.shares = parts.length ? parts.join(' · ') : 'Add a neighbour to start earning. The host pays cashback from its gas savings.';
v.pay = (250000 / (157.2 * total)).toFixed(1);
v.barW = Math.min(100, total / 350 * 100).toFixed(1) + '%';
v.barC = ok ? '#6FD08C' : '#FF9A4D';
v.ringC = ok ? '#6FD08C' : '#2A4A43';
v.verdict = ok ? 'Past break-even. Worth a lab test.' : (227 - total) + ' kg a day short. Add a neighbour.';
return v;
}
}""")

boards={};x=0
for f,l in TABS:
    boards[f+'.dc.html']={'x':x,'y':0,'w':390,'h':960 if f=='Main' else 844,'title':l,'is_interactive':True}; x+=470
canvas={'v':3,'createdOnFiles':{'v':1,'at':'2026-12-12T02:00:00Z'},'title':'Kitar Tenaga mockup','launch':{'view':'canvas'},'pages':[],'boards':boards,'order':[f+'.dc.html' for f,_ in TABS],'notes':{},'designSystems':[]}
open('project/canvas.json','w').write(json.dumps(canvas,indent=1))
for f,src in F.items(): open('project/%s.dc.html'%f,'w').write(src); print(f,len(src))
