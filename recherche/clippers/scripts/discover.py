import subprocess, json, time, collections, sys
INF = {
 "hitchens": ["alex hitchens"],
 "menace": ["la menace youtubeur", "la menace maxime", "lamenace alpha", "la menace femmes"],
 "raptor": ["raptor dissident", "le raptor"],
 "escufon": ["thaïs d'escufon", "thais d'escufon"],
}
SUFFIX = ["", " clip", " clips", " shorts", " extrait", " live", " best of", " réaction", " femmes", " débat"]
out = []
for key, names in INF.items():
    qs = []
    for n in names:
        for s in (SUFFIX if len(names) <= 2 else ["", " clip", " shorts", " extrait"]):
            qs.append(n + s)
    for q in qs:
        r = subprocess.run(["yt-dlp","--flat-playlist","-J",f"ytsearch50:{q}"],capture_output=True,text=True,timeout=120)
        try:
            d = json.loads(r.stdout)
        except Exception:
            print("FAIL", q, r.stderr[-200:], file=sys.stderr); continue
        for e in d.get("entries") or []:
            out.append({"inf":key,"q":q,"channel":e.get("channel"),"cid":e.get("channel_id"),"title":e.get("title"),"id":e.get("id"),"views":e.get("view_count")})
        print(key, q, len(d.get("entries") or []), file=sys.stderr)
        time.sleep(3)
json.dump(out, open("search_hits.json","w"), ensure_ascii=False)
