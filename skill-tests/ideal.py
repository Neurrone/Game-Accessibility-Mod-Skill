"""Compares runs with their ideal: the same subagent, told exactly where everything is that it needs.

    python -I ideal.py <output folder of transcript.py> <name> ...

Needs the readers' tables, judged/<name>.tsv, as reader.md describes. The ideal has the first request as it was, then one message
for each step that needs one of its own, each adding only the needed characters, and the written text without unneeded calls.
The ideal is the readers' estimate. The time does not count waiting for keys in the game as waste, so for a tester it is too good.
"""
import json,csv,collections as C,os,sys
if len(sys.argv)<3: sys.exit(__doc__)
os.chdir(sys.argv[1])
P=dict(w=5e-6,r=.2e-6,o=20e-6)
rows=[];T=C.Counter();allw=C.Counter()
for k in sys.argv[2:]:
    if not os.path.exists(f'judged/{k}.tsv'): print(k,'missing');continue
    d=json.load(open(f'{k}.json'));calls={c['call']:c for c in d['calls']};st=d['steps']
    J={}
    for r in csv.reader(open(f'judged/{k}.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        if r and r[0].strip().isdigit(): J[int(r[0])]=(int(float(r[1].replace(',','') or 0)),r[2].strip(),r[3].strip().lower())
    miss=set(calls)-set(J)
    got=sum(c.get('got',0) for c in calls.values());need=sum(min(J[q][0],calls[q]['got']) for q in J if q in calls and calls[q].get('got') is not None)
    base=st[0]['ctx'];new=sum(s['new'] for s in st);out=sum(s['out'] for s in st);read=sum(s['read'] for s in st);usd=sum(s['usd'] for s in st)
    sent=sum(c['sent'] for c in calls.values())
    imgs=sum(c.get('images',0) for c in calls.values())
    grown=0;prev=base # tokens added by results and own output, without rewriting after a compaction
    for s in st[1:]:
        if s['ctx']>prev: grown+=s['ctx']-prev
        prev=s['ctx']
    tpc=(grown-out-imgs*2000)/max(got,1)
    steps={}
    for q,(n,c,y) in J.items():
        if q in calls: steps.setdefault(calls[q]['step'],[]).append((y,n,calls[q]['sent']))
    istep=1+sum(any(y=='yes' for y,_,_ in v) for v in steps.values())
    keep=sum(x for v in steps.values() for y,_,x in v if y!='no')/max(sent,1)
    iout=out*keep;add=need*tpc+iout
    ctx=[base+add*i/max(istep-1,1) for i in range(istep)]
    iread=sum(ctx[:-1]);iw=min(base,st[0]['new'])+add
    iusd=iw*P['w']+iread*P['r']+iout*P['o']+st[0]['read']*P['r']
    # time: writing at the run's own speed, tools only for needed calls
    wall=d['total'];tool=0
    model=sum(s['end']-s['start'] for s in st);speed=model/out
    toolwall=max(wall-model,0);tk=sum(calls[q].get('secs',0) for q in J if q in calls and J[q][2]!='no')/max(sum(c.get('secs',0) for c in calls.values()),.01)
    imin=(iout*speed+toolwall*tk)/60
    w=C.Counter()
    for q,(n,c,y) in J.items():
        if q in calls: w[c]+=max(calls[q].get('got',0)-n,0)
    allw+=w
    rows.append((k,len(st),istep,got,need,usd,iusd,wall/60,imin))
    tin=new+read
    print(f'{k:9} steps {len(st)}/{istep}  read {got/1000:.0f}k/{need/1000:.0f}k = {got/need:.1f}x  cost {usd:.2f}/{iusd:.2f} = {usd/iusd:.1f}x  minutes {wall/60:.1f}/{imin:.1f} = {wall/60/imin:.1f}x  tokens/char {tpc:.2f} kept writing {keep:.0%}  not judged {sorted(miss)[:6]}')
    print('          waste',{a:f'{b/1000:.0f}k' for a,b in w.most_common()},' ideal end context',int(ctx[-1]))
print('waste in all',{a:f'{b/sum(allw.values()):.0%}' for a,b in allw.most_common()})

# Replays each run step by step without some of the waste: what would it have cost?
def sim(k,cut):
    d=json.load(open(f'{k}.json'));st=d['steps'];calls=d['calls'];J={int(r[0]):r for r in csv.reader(open(f'judged/{k}.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE) if r and r[0].isdigit()}
    tpc=.42;save={}
    for c in calls:
        r=J.get(c['call']);
        if not r: continue
        waste=max(c.get('got',0)-int(float(r[1].replace(',','') or 0)),0)
        save[c['step']]=save.get(c['step'],0)+waste*tpc*cut(r[2].strip(),r,c)
    usd=0;less=0
    for s in st:
        less+=save.get(s['step']-1,0)
        usd+=s['usd']-min(save.get(s['step']-1,0),s['new'])*P['w']-min(less,s['read'])*P['r']
    return usd,sum(s['usd'] for s in st),less
runs=[r[0] for r in rows]
for name,cut in (('no broad reading',lambda c,r,x:c=='broad'),('half of the broad reading',lambda c,r,x:.5*(c=='broad')),('no rereading',lambda c,r,x:c=='reread'),('no locating, failed, irrelevant',lambda c,r,x:c in('locating','failed','irrelevant'))):
    R=[sim(k,cut) for k in runs];print(name,'saves',[f'{k} {1-a/b:.0%}' for k,(a,b,_) in zip(runs,R)])
for k in runs:
    st=json.load(open(f'{k}.json'))['steps'];print(k,'written new %.2f  resent %.2f  output %.2f'%(sum(s['new'] for s in st)*5e-6,sum(s['read'] for s in st)*.2e-6,sum(s['out'] for s in st)*20e-6))
