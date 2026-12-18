import json, os, re, requests
API="https://commons.wikimedia.org/w/api.php"; UA="elios-guides-bot/1.0 (+https://github.com/PhysicsEDU-Boris/elios-guides)"
OK=re.compile(r"^(CC0|Public domain|PD\b|CC BY(-SA)? \d)", re.I)
def clean(h): return re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",h or "")).strip()
Q=json.load(open("queries.json")); os.makedirs("out",exist_ok=True); res={}
for date,qs in Q.items():
    seen=set(); res[date]=[]
    for q in qs:
        p={"action":"query","format":"json","generator":"search","gsrnamespace":6,"gsrlimit":15,"gsrsearch":f"{q} filetype:bitmap",
           "prop":"imageinfo","iiprop":"url|size|mime|extmetadata","iiurlwidth":400,"iiextmetadatafilter":"LicenseShortName|Artist|ImageDescription|DateTimeOriginal"}
        pages=(requests.get(API,params=p,timeout=30,headers={"User-Agent":UA}).json().get("query") or {}).get("pages") or {}
        for pg in sorted(pages.values(),key=lambda x:x.get("index",0)):
            if len(res[date])>=10: break
            i=(pg.get("imageinfo") or [{}])[0]; m=i.get("extmetadata") or {}
            lic=clean((m.get("LicenseShortName") or {}).get("value"))
            if i.get("mime")!="image/jpeg" or max(i.get("width",0),i.get("height",0))<1600 or not OK.match(lic): continue
            u=i["url"].split("?")[0]
            if u in seen: continue
            seen.add(u); n=len(res[date]); fn=f"out/{date}_{n}.jpg"
            try: open(fn,"wb").write(requests.get(i["thumburl"],timeout=30,headers={"User-Agent":UA}).content)
            except Exception as e: fn=str(e)
            res[date].append({"n":n,"q":q,"title":pg["title"],"url":u,"w":i["width"],"h":i["height"],"license":lic,
              "artist":clean((m.get("Artist") or {}).get("value"))[:100],"desc":clean((m.get("ImageDescription") or {}).get("value"))[:200],
              "date":clean((m.get("DateTimeOriginal") or {}).get("value"))[:30]})
json.dump(res,open("out/results.json","w"),indent=1,ensure_ascii=False)
