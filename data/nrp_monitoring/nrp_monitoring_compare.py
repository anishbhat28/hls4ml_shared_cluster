import csv, collections, sys, re, json, statistics as st
# usage: python3 nrp_monitoring_compare.py PAPER_DATA_DIR EXPORT_DIR [EXPORT_DIR ...]
sys.path.insert(0,sys.argv[1])
from links import L
ours={x['name']:x for x in L}
f=lambda s: float(s) if s not in ('',None) else None
def norm(pod):
    p=re.sub(r'-[a-z0-9]{5}$','',pod)
    stage=None
    m=re.search(r'-(s[123])$',p)
    if m: stage=m.group(1); p=p[:-3]
    if p.startswith('rw-'): p=p[3:]
    m2=re.match(r'(pair1|pair2|solo|rg-p1|rg-p2|rg-t1|rg-t2|rg-r1|rg-r2|rg-r3)-',p)
    if m2: p=m2.group(1)
    return p,stage
rows=[]; unmatched=set()
for d in sys.argv[2:]:
    C={r['pod']:r for r in csv.DictReader(open(d+'/containers.csv')) if r['container']=='build'}
    U=collections.defaultdict(list)
    for r in csv.DictReader(open(d+'/container_usage.csv')):
        if r['pod'] in C and r['container']=='build': U[r['pod']].append(r)
    NC=collections.defaultdict(dict)
    for r in csv.DictReader(open(d+'/node_cpu.csv')):
        NC[r['node']][r['time_utc']]=(f(r['busy_cores']),f(r['cpu_count']),f(r['load1']))
    for pod,c in C.items():
        n,stage=norm(pod)
        if n not in ours: unmatched.add(pod); continue
        u=U[pod]
        rss=[f(r['mem_rss_gib']) for r in u if f(r['mem_rss_gib']) is not None]
        ws=[f(r['mem_working_set_gib']) for r in u if f(r['mem_working_set_gib']) is not None]
        cache=[f(r['mem_cache_gib']) for r in u if f(r['mem_cache_gib']) is not None]
        cpu=[f(r['cpu_cores']) for r in u if f(r['cpu_cores']) is not None]
        link=[r for r in u if (f(r['cpu_cores']) or 0)>1.5]   # multi-core phase = link
        oth=[];nc=[]
        for r in link:
            nd=NC[c['node']].get(r['time_utc'])
            if nd and nd[0] is not None:
                oth.append(nd[0]-f(r['cpu_cores'])); 
                if nd[1]: nc.append(nd[1])
        rows.append(dict(pod=pod,name=n,stage=stage,req_cpu=f(c['cpu_request_cores']),req_mem=f(c['mem_request_gib']),
            lim_mem=f(c['mem_limit_gib']),n=len(u),
            rss=max(rss) if rss else None, ws=max(ws) if ws else None, cache=max(cache) if cache else None,
            cpu_mean=st.mean(cpu) if cpu else None, cpu_link=st.mean([f(r['cpu_cores']) for r in link]) if link else None,
            link_min=len(link)*30/60 if link else 0,
            other=st.mean(oth) if oth else None, ncpu=max(nc) if nc else None,
            ours_peak=ours[n]['peak'], ours_link=ours[n]['link'], outcome=ours[n]['outcome'], cpu_type=ours[n]['cpu'], round=ours[n]['round']))
json.dump(rows,open('rows.json','w'),indent=1)
print('unmatched',sorted(unmatched))
for r in sorted(rows,key=lambda r:r['name']):
    print(f"{r['name'][:24]:24s} {str(r['stage']):4s} req {r['req_cpu']:.0f}/{r['req_mem']:.0f}G  ours {r['ours_peak']:5.2f} rss {r['rss'] or 0:5.2f} ws {r['ws'] or 0:5.2f} cache {r['cache'] or 0:5.2f} | cpu {r['cpu_mean'] or 0:4.2f} linkcpu {r['cpu_link'] or 0:4.2f} | linkmin {r['link_min']:5.0f} vs {r['ours_link']:5.0f} | others {r['other'] if r['other'] is not None else -1:6.1f}/{r['ncpu']} {r['cpu_type'][:14]} {r['outcome']}")
