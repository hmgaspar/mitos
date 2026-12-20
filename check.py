"""Run after editing the data: python3 check.py"""
import json,pathlib,sys
D=pathlib.Path(__file__).parent/'data'
load=lambda n:json.loads((D/n).read_text())
chars,links,stories,icons=load('characters.json'),load('connections.json'),load('stories.json'),load('icons.json')
ids=[c['id'] for c in chars];err=[]
thread_ids=[c['id'] for t in load('threads.json') for c in load(f'threads/{t}.json')['characters']]
end=max(e['to'] for e in load('eras.json'))
err+=[f'duplicate id: {i}' for i in set(ids) if ids.count(i)>1]
for c in chars:
    for k in ('id','name','icon','when','row','role','summary','wikipedia'):
        if k not in c: err.append(f"{c.get('id')}: missing {k}")
    if c['icon'] not in icons: err.append(f"{c['id']}: unknown icon {c['icon']}")
    if not (0<=c['when']<=end and c['row'] in range(7)): err.append(f"{c['id']}: when must be 0 to the end of the last era and row 0-6")
for l in links:
    for k in ('from','to'):
        if l[k] not in ids: err.append(f"connection '{l['label']}': unknown character {l[k]}")
    if l['type'] not in ('parent','love','conflict','help','kin','then'): err.append(f"{l['from']}->{l['to']}: unknown type")
for s in stories:
    for st in s['steps']:
        err+=[f"story {s['id']}: unknown character {f}" for f in st['focus'] if f not in ids+thread_ids]
for s in stories:
    for st in s['steps']:
        sc=st.get('scene')
        if not sc: err.append(f"story {s['id']}: '{st['title']}' has no scene");continue
        if sc['set'] not in ('sea','land','hall','maze','night'): err.append(f"scene '{sc['caption']}': unknown set")
        err+=[f"scene '{sc['caption']}': icon {i[0]} is not in icons.json" for i in sc['items'] if i[0] not in icons]
groups=[g['id'] for g in load('groups.json')]
sids=[s['id'] for s in stories]
for s in stories:
    if s.get('group') not in groups: err.append(f"story {s['id']}: group must be one of {groups}")
    err+=[f"story {s['id']}: 'more' points to unknown story {st['more']}" for st in s['steps'] if st.get('more') and st['more'] not in sids]
for t in load('tales.json'):
    err+=[f"tale {t['title']}: unknown character {w}" for w in t['who'] if w not in ids]
for i,a in enumerate(chars):
    for b in chars[i+1:]:
        if a['row']==b['row'] and abs(a['when']-b['when'])<2.8 or abs(a["row"]-b["row"])==1 and abs(a["when"]-b["when"])<1.25: err.append(f"{a["id"]} and {b['id']} overlap: change row or when")
places=load('places.json');other=load('otherworld.json');places=places+other['places'];pids={p['id'] for p in places}|{p['id'] for t_ in load('threads.json') if load(f'threads/{t_}.json').get('atlas') for w_ in load('threads/'+load(f'threads/{t_}.json')['atlas']+'.json').values() for p in w_['places']};st_={s['id']:s for s in stories}
err+=[f"place {p['id']}: unknown character {c}" for p in places for c in p['characters'] if c not in ids]
err+=[f"place {p['id']}: unknown icon {p['icon']}" for p in places if p['icon'] not in icons]
err+=[f"story {s['id']}: unknown place {x['place']}" for s in stories for x in s['steps'] if x.get('place') and x['place'] not in pids]
for j in load('journeys.json')+other['journeys']:
    err+=[f"journey {j['id']}: bad stop {q['place']}" for q in j['stops'] if q['place'] not in pids or ('story' in q and (q['story'] not in st_ or q['step']>=len(st_[q['story']]['steps'])))]
err+=[f"word {w['word']}: unknown character {w['who']}" for w in load('glossary.json') if w.get('who') and w['who'] not in ids]

# threads: later works with their own cast; Greek characters are shared by id
import os
for tid in load('threads.json'):
    th=load(f'threads/{tid}.json');tids=[c['id'] for c in th['characters']];shared=list(th['nodes'])
    err+=[f'thread {tid}: {i} is both new and shared' for i in tids if i in ids]
    err+=[f'thread {tid}: shared character {i} not in characters.json' for i in shared if i not in ids]
    nodes=[(c['id'],c['when'],c['row']) for c in th['characters']]+[(i,w,r) for i,(w,r) in th['nodes'].items()]
    end_=max(e['to'] for e in th['eras'])
    for c in th['characters']:
        for k in ('id','name','icon','when','row','role','summary','wikipedia'):
            if k not in c: err.append(f"thread {tid} {c.get('id')}: missing {k}")
        if c['icon'] not in icons: err.append(f"thread {tid} {c['id']}: unknown icon {c['icon']}")
    for i,(a,wa,ra) in enumerate(nodes):
        if not (0<=wa<=end_ and ra in range(7)): err.append(f'thread {tid} {a}: outside the eras or rows 0-6')
        for b,wb,rb in nodes[i+1:]:
            if ra==rb and abs(wa-wb)<2.8 or abs(ra-rb)==1 and abs(wa-wb)<1.7: err.append(f'thread {tid}: {a} and {b} are too close')
    have=set(tids)|set(shared)
    for l in th['connections']:
        for k in ('from','to'):
            if l[k] not in have: err.append(f"thread {tid} connection '{l['label']}': {l[k]} is not on the thread")
        if l['type'] not in ('parent','love','conflict','help','kin','then'): err.append(f"thread {tid}: unknown type {l['type']}")
    if th.get('story') and th['story'] not in sids: err.append(f"thread {tid}: unknown story {th['story']}")
    BAD=('sees','speaks','hears','compared','example','castle','named','praises','debates','meets','is stopped','examiners','dream','dawn')
    if tid=='dante': err+=[f"thread {tid}: weak line '{l['label']}' ({l['from']}>{l['to']}), see README rule" for l in th['connections'] if any(w in l['label'] for w in BAD)]
    err+=[f'thread {tid}: {i} has no connection' for i in have if tid!='dante' and not any(i in (l['from'],l['to']) for l in th['connections'])]

# thread atlases: every place needs known characters, icons and coordinates; journeys need known places
allids=ids+thread_ids
for tid in load('threads.json'):
    th=load(f'threads/{tid}.json')
    if not th.get('atlas'):continue
    at=load(f"threads/{th['atlas']}.json");pp=[]
    for wk,w in at.items():
        for p in w['places']:
            pp.append(p['id'])
            err+=[f"atlas {tid} {p['id']}: unknown character {c}" for c in p['characters'] if c not in allids]
            if p['icon'] not in icons:err.append(f"atlas {tid} {p['id']}: unknown icon")
            if not(('lon' in p and 'lat' in p) or ('x' in p and 'y' in p)):err.append(f"atlas {tid} {p['id']}: no coordinates")
        for j in w['journeys']:err+=[f"atlas {tid} journey {j['id']}: bad stop {q['place']}" for q in j['stops'] if q['place'] not in [p['id'] for p in w['places']]]
    for c in th['characters']:
        if not any(c['id'] in p['characters'] for w in at.values() for p in w['places']):err.append(f"atlas {tid}: {c['id']} is on no place")

print('\n'.join(err) or f'OK: {len(chars)} characters, {len(links)} connections, {len(stories)} stories, {len(places)} places')
sys.exit(bool(err))
