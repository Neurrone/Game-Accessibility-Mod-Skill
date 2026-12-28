"""Turns transcripts of subagents into files that can be read completely, and prints cost and time of each.

    python -I transcript.py <folder with the agent-<id>.jsonl files> <output folder> <name>=<agent id> ...

Writes <name>.txt (steps with time, context and cost; long results cut in the middle), <name>.json (for ideal.py) and
<name>/<call>.txt (whole results). Transcripts are private: the output folder must be outside this repository, and nothing of it is committed anywhere.
Prices are in price(), in dollars per million tokens, for Opus 5.6: change them for another model.
"""
import json,sys,os,datetime as D
if len(sys.argv)<4: sys.exit(__doc__)
A,O=sys.argv[1],os.path.abspath(sys.argv[2])
here=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if os.path.normcase(O+os.sep).startswith(os.path.normcase(here+os.sep)): sys.exit('Transcripts are private: choose an output folder outside this repository')
N=dict(a.split('=',1) for a in sys.argv[3:])
ts=lambda d:D.datetime.fromisoformat(d['timestamp'].replace('Z','+00:00')).timestamp() if d.get('timestamp') else None
def cut(x,a,b): return x if len(x)<=a+b+300 else x[:a]+f'\n[... {len(x)-a-b} characters left out ...]\n'+x[-b:]
def price(u):
    c=u.get('cache_creation') or {};w1=c.get('ephemeral_1h_input_tokens',0);w=u.get('cache_creation_input_tokens',0)-w1
    return (u.get('input_tokens',0)*4+w*5+w1*8+u.get('cache_read_input_tokens',0)*.2+u.get('output_tokens',0)*20)/1e6
for k,i in N.items():
    os.makedirs(f'{O}/{k}',exist_ok=True)
    L=[json.loads(l) for l in open(f'{A}/agent-{i}.jsonl',encoding='utf8')]
    steps={};order=[];usage={};calls=[];cid={};out=[];last=None;t0=min(filter(None,map(ts,L)));n=0;tab=[];prev=t0
    seen=set();top=t0
    for d in L:
        t=ts(d) or prev
        if d.get('uuid') in seen or (t<top-60 and d.get('type')=='assistant'): continue
        seen.add(d.get('uuid'));top=max(top,t)
        if d.get('subtype')=='compact_boundary': out.append(f'\n######## COMPACTION at {t-t0:.0f}s, before: {d["compactMetadata"].get("preTokens")} tokens');continue
        m=d.get('message') or {};c=m.get('content')
        if d.get('type')=='assistant':
            if m['id'] not in steps:
                n+=1;steps[m['id']]=n;order.append(m['id']);out.append(('S',m['id']))
                tab.append(dict(step=n,start=prev-t0));
            usage[m['id']]=m['usage'];s=steps[m['id']];tab[s-1]['end']=t-t0
            for b in c:
                y=b.get('type')
                if y=='thinking' and b.get('thinking'): out.append('[thinking] '+b['thinking'])
                elif y=='text': out.append('[says] '+b['text'])
                elif y=='tool_use':
                    x=b['input'];q=len(calls)+1;cid[b['id']]=q
                    txt=x.get('command') or json.dumps(x,ensure_ascii=False)
                    calls.append(dict(call=q,step=s,tool=b['name'],sent=len(json.dumps(x,ensure_ascii=False)),t=t))
                    out.append(f'[CALL {q} {b["name"]}, sent {len(txt)} chars] '+cut(txt,5000,1500))
        elif isinstance(c,list):
            for b in c:
                if b.get('type')=='tool_result':
                    x=b.get('content');img=0
                    if not isinstance(x,str): img=sum(y.get('type')=='image' for y in x or []);x=''.join(y.get('text','') for y in x or [])
                    q=cid.get(b['tool_use_id'])
                    if not q or 'got' in calls[q-1]: continue
                    r=calls[q-1];r.update(got=len(x),images=img,secs=round(t-r['t'],1));open(f'{O}/{k}/{q:03}.txt','w',encoding='utf8').write(x)
                    out.append(f'[RESULT {q}: {len(x)} chars{", %d image"%img if img else ""}, {t-r["t"]:.1f}s] '+cut(x,1800,1200));prev=t
                elif b.get('type')=='text': out.append('[user/summary] '+b['text']);prev=t
        elif isinstance(c,str): out.append('[user/summary] '+c);prev=t
    txt=[];tab[0]['start']=tab[0]['start'] or 0
    for o in out:
        if isinstance(o,tuple):
            u=usage[o[1]];z=tab[steps[o[1]]-1];ctx=u.get('input_tokens',0)+u.get('cache_read_input_tokens',0)+u.get('cache_creation_input_tokens',0)
            z.update(ctx=ctx,new=u.get('cache_creation_input_tokens',0)+u.get('input_tokens',0),read=u.get('cache_read_input_tokens',0),out=u.get('output_tokens',0),usd=round(price(u),4))
            txt.append(f'\n==== STEP {z["step"]} at {z["start"]:.0f}s: model {z["end"]-z["start"]:.0f}s, context {ctx}, new input {z["new"]}, output {z["out"]}, ${z["usd"]:.3f}')
        else: txt.append(o)
    for r in calls: r.pop('t')
    open(f'{O}/{k}.txt','w',encoding='utf8').write('\n'.join(txt));json.dump(dict(steps=tab,calls=calls,total=tab[-1]['end']-tab[0]['start']),open(f'{O}/{k}.json','w'))
    mt=sum(z['end']-z['start'] for z in tab)
    print(f'{k:9} file {sum(map(len,txt)):7} steps {len(tab):3} calls {len(calls):3} usd {sum(z["usd"] for z in tab):.2f} minutes {(tab[-1]['end']-tab[0]['start'])/60:.1f} model {mt/60:.1f} tools(sum) {sum(r.get("secs",0) for r in calls)/60:.1f} output {sum(z["out"] for z in tab)} new {sum(z["new"] for z in tab)} cached {sum(z["read"] for z in tab)}')
