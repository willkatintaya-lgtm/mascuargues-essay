import subprocess, json, time, re, sys, collections
PAT = {
 "hitchens": re.compile(r"hitchens", re.I),
 "menace": re.compile(r"\bla\s?menace\b|lamenace|alexandrov", re.I),
 "raptor": re.compile(r"raptor", re.I),
 "escufon": re.compile(r"escufon|tha[iï]s\s+d", re.I),
}
hits = json.load(open("search_hits.json"))
cnt = collections.defaultdict(lambda: collections.Counter())
names = {}
seen=set()
for h in hits:
    if not h["cid"] or (h["id"],h["inf"]) in seen: continue
    seen.add((h["id"],h["inf"]))
    # count only hits whose title actually mentions the influencer
    if PAT[h["inf"]].search(h["title"] or "") or PAT[h["inf"]].search(h["channel"] or ""):
        cnt[h["cid"]][h["inf"]] += 1
    names[h["cid"]] = h["channel"]
# dedupe per video id
cands = [c for c,v in cnt.items() if sum(v.values()) >= 2]
print(len(cands), "candidates", file=sys.stderr)
res = []
def listing(cid, tab):
    r = subprocess.run(["yt-dlp","--flat-playlist","-J","--playlist-items","1-400",f"https://www.youtube.com/channel/{cid}/{tab}"],capture_output=True,text=True,timeout=300)
    try: return json.loads(r.stdout)
    except Exception: return None
for cid in cands:
    rec = {"cid":cid,"name":names[cid],"search_hits":dict(cnt[cid])}
    allt = []
    for tab in ["videos","shorts"]:
        d = listing(cid, tab)
        if not d: rec[tab+"_n"]=0; continue
        ents = d.get("entries") or []
        rec[tab+"_n"] = len(ents)
        rec.setdefault("followers", d.get("channel_follower_count"))
        rec.setdefault("desc", (d.get("description") or "")[:600])
        allt += [(e.get("title") or "", e.get("view_count") or 0) for e in ents]
        time.sleep(2)
    rec["total"] = len(allt)
    rec["match"] = {k: sum(1 for t,_ in allt if p.search(t)) for k,p in PAT.items()}
    rec["views_sum"] = sum(v for _,v in allt)
    rec["sample"] = [t for t,_ in allt[:8]]
    res.append(rec)
    json.dump(res, open("vetted.json","w"), ensure_ascii=False, indent=1)
    print(rec["name"], rec["total"], rec["match"], rec.get("followers"), file=sys.stderr)
json.dump(res, open("vetted.json","w"), ensure_ascii=False, indent=1)
