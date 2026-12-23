import math, json
mix={'rice':(120,.378),'veg':(220,.196),'meat':(60,.431)}   # kg/day, dry matter (Al-Wahaibi 2020 Table 1)
VSTS=0.93; CEIL=0.527; F=0.80; CH4=35.88; LPG=46.04; K=0.15; COST=250000
wet=sum(a for a,_ in mix.values()); dm=sum(a*b for a,b in mix.values()); vs=dm*VSTS
print('wet',wet,'DM %.1f (%.1f%%)'%(dm,dm/wet*100),'VS %.1f (%.1f%%)'%(vs,vs/wet*100))
for k,(a,b) in mix.items(): print(k,a,'DM %.1f VS %.1f'%(a*b,a*b*VSTS))
def cyl(y): return vs*y*CH4/LPG*30/14
y=CEIL*F
for name,yy in (('low -30%',y*.7),('forecast',y),('ceiling',CEIL)):
    c=cyl(yy); print('%-9s y=%.3f CH4/day %.1f m3  per wet kg %.3f  cyl/mo %.1f  RM70/yr %.0f pay %.1f  RM26/yr %.0f pay %.1f'%(name,yy,vs*yy,vs*yy/wet,c,c*70*12,COST/(c*70*12),c*26*12,COST/(c*26*12)))
print('size m3 at 1.6: %.0f  at 2.2: %.0f'%(vs/1.6,vs/2.2))
# break-even kg/day for 7-year payback at RM70, forecast and range
for yy in (y*.7,y,CEIL):
    need=COST/7/12/70; print('breakeven kg/day %.0f'%(need/(cyl(yy)/wet)))
week=[430,410,440,420,460,460,180]; V=54
out=[];cum=0
for t in range(1,31):
    g=0
    for s in range(1,t+1):
        f=week[(s-1)%7]*vs/wet
        g+=f*y*(math.exp(-K*(t-s))-math.exp(-K*(t-s+1)))
    cum+=g*CH4/LPG/14
    olr=week[(t-1)%7]*vs/wet/V
    out.append((t,round(g,1),round(cum,1),round(olr,2)))
print(out)
lo,hi=y*.7*vs/wet,CEIL*vs/wet
print('steady CH4 m3/day %.1f'%(vs*y))
print('household 1 kg: CH4 %.3f-%.3f m3, LPG %.0f-%.0f g, minutes on a 2 kW burner %.0f-%.0f, sen at RM26 %.0f-%.0f'%(lo,hi,lo*CH4/LPG*1000,hi*CH4/LPG*1000,lo*CH4*1000/2/60,hi*CH4*1000/2/60,lo*CH4/LPG/14*2600,hi*CH4/LPG/14*2600))
