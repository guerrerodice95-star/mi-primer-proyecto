# Genera las velas diarias: historico real de Yahoo + ruta de precios futura (paradas).
# uso: python3 generar_datos.py <carpeta grafica>
import json, datetime as dt, numpy as np, sys
G=sys.argv[1]  # carpeta grafica/
rng=np.random.default_rng(7)
d=json.load(open(f'{G}/historico-oro.json'))['chart']['result'][0]; q=d['indicators']['quote'][0]
H=[]
for i,t in enumerate(d['timestamp']):
    if q['close'][i] is None: continue
    day=dt.datetime.fromtimestamp(t+d['meta']['gmtoffset'],dt.timezone.utc).date()
    o,h,l,c,v=q['open'][i],q['high'][i],q['low'][i],q['close'][i],q['volume'][i]
    path=[o]+list(np.linspace(o,c,25)[1:])  # history candles are complete
    H.append(dict(d=str(day),o=round(o,2),h=round(h,2),l=round(l,2),c=round(c,2),v=v))
last=dt.date.fromisoformat(H[-1]['d'])
HOL={(12,25),(1,1),(7,5),(11,25),(1,17),(2,21),(5,31),(9,6),(3,26)}
def nextday(x):
    x=x+dt.timedelta(days=1)
    while x.weekday()>=5 or (x.month,x.day) in HOL: x+=dt.timedelta(days=1)
    return x
# legs: (target, days, kind)  kind: 'up','dn','lat'
# Ruta del oro: subidas, bajadas, roturas de minimos y laterales hasta 8.500
L=[(4080,10,'t'),(3520,14,'t'),(3640,16,'lat'),(3280,6,'t'),(4050,18,'t'),(3960,14,'lat'),(3620,8,'t'),(3700,12,'lat'),
   (4700,20,'t'),(4600,14,'lat'),
   # v3: forma dibujada por Unai a partir de aqui
   (3950,16,'t'),(4050,12,'lat'),(5550,35,'t'),(5200,18,'t'),(5880,16,'t'),(5060,12,'t'),(6400,20,'t'),(6450,10,'lat'),
   (6850,20,'t'),(6070,12,'t'),(6650,10,'t'),(6600,22,'lat'),(6500,5,'t'),(6620,12,'lat'),(7300,16,'t'),(7150,5,'t'),(8500,16,'t')]
VBASE=float(np.median([h['v'] for h in H if h['v']]))
F=[]; stops=[]; bday=None; lastdir=None
p=H[-1]['c']; day=last
vol=0.016
for li,(tg,n,kind) in enumerate(L):
    p0=p
    floor,ceil=0,1e9
    if kind=='lat':
        lo,hi=sorted([p0,tg]); mid=(p0+tg)/2; amp=max(abs(p0-tg)/2, mid*0.03)
        if lastdir=='dn': floor=p0*1.002
        else: ceil=p0*0.998
        ph=rng.uniform(0,6.28)
        closes=[mid+amp*np.sin(ph+ (i+1)/n*2*np.pi*1.5)*rng.uniform(0.6,1.0)+rng.normal(0,mid*0.008) for i in range(n)]
        closes[-1]=tg
        for i in range(n-1):
            if closes[i]<floor*1.004: closes[i]=floor*(1.004+rng.uniform(0,0.015))
            if closes[i]>ceil*0.996: closes[i]=ceil*(0.996-rng.uniform(0,0.015))
    else:
        up=tg>p0
        lp=np.linspace(np.log(p0),np.log(tg),n+1)[1:]
        b=np.cumsum(rng.normal(0,vol*0.8,n)); b=b-np.linspace(0,b[-1],n)  # bridge
        closes=list(np.exp(lp+b))
        closes[-1]=tg
        # keep target as the extreme of the leg
        for i in range(n-1):
            closes[i]=min(closes[i],tg*0.985) if up else max(closes[i],tg*1.015)
        if up: ceil=tg; floor=p0
        else: floor=tg; ceil=p0
        for i in range(n-1):
            if closes[i]<floor*1.005: closes[i]=floor*(1.005+rng.uniform(0,0.02))
            if closes[i]>ceil*0.995: closes[i]=ceil*(0.995-rng.uniform(0,0.02))
        lastdir='up' if up else 'dn'
    for i,c in enumerate(closes):
        day=nextday(day)
        o=min(max(p*(1+rng.normal(0,0.006)),floor),ceil)
        steps=24
        br=np.cumsum(rng.normal(0,abs(c-o)*0.08+o*vol*0.18,steps)); br=br-np.linspace(0,br[-1],steps)
        path=list(np.linspace(o,c,steps+1)[1:]+br); path[-1]=c
        path=[o]+path
        end=(i==n-1 and kind!='lat')
        if end:
            up=tg>p0
            # finish on the extreme of the day
            path=[min(x,c) for x in path] if up else [max(x,c) for x in path]
        path=[min(max(x,floor),ceil) for x in path]; path[-1]=c
        hi_=max(path); lo_=min(path)
        wick=lambda: abs(rng.normal(0,o*0.006))
        h=min(ceil, hi_ if (end and up) else hi_+wick())
        l=max(floor, lo_ if (end and not up) else lo_-wick())
        r=abs(c/p-1)
        v=int(VBASE*(1+14*r)*rng.lognormal(0,0.28))
        F.append(dict(d=str(day),o=round(o,2),h=round(h,2),l=round(l,2),c=round(c,2),v=v,path=[round(x,2) for x in path],end=end))
        p=c
    if kind!='lat': stops.append(len(H)+len(F)-1)
    if tg==3280: bday=len(H)+len(F)-1
json.dump(dict(H=H,F=F,stops=stops,b=bday),open(f'{G}/data.json','w'))
print(len(H),len(F),F[-1]['d'],[ (F[s-len(H)]['d'],F[s-len(H)]['c']) for s in stops])
