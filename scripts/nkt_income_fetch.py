import json, hashlib, urllib.request, datetime, pathlib, csv, itertools
P="https://aci-pxweb-proxy.ruotsalainen-marko.workers.dev/"
OUT=pathlib.Path("nkt-income-artifact")
OUT.mkdir(exist_ok=True)
manifest=[]
def save(name, raw):
    (OUT/name).write_bytes(raw)
    manifest.append({"file":name,"sha256":hashlib.sha256(raw).hexdigest()})
def fetch(path, body=None):
    url=P+"?up=statfin&p="+path
    req=urllib.request.Request(url,data=body,headers={"Content-Type":"application/json","User-Agent":"curl/8.5.0"})
    with urllib.request.urlopen(req,timeout=90) as r:
        return r.read()
import time
tables=[("population","StatFin/vaerak/11re.px"),("migration","StatFin/muutl/11a2.px"),("jobs","StatFin/tyokay/115h.px"),("employed","StatFin/tyokay/115i.px"),("employer","StatFin/tyokay/115j.px"),("commuting","StatFin/tyokay/115p.px")]
errors=[]
for name,path in tables:
    try:
        raw=fetch(path)
        save(name+".metadata.json",raw)
        q=[]
        for v in json.loads(raw)["variables"]:
            vals=v["values"]
            if v.get("time") or v["code"]=="timeperiod_y":
                vals=[x for x in vals if x.isdigit() and 2009<=int(x)<=2025]
            elif v["code"].lower().startswith("alue"):
                vals=[x for x in vals if x.removeprefix("KU") in ("297","749","140","925","263","402","MK11","SSS") or x=="11"]
                assert vals, "No selected areas"
            assert vals, v["code"]
            q.append({"code":v["code"],"selection":{"filter":"item","values":vals}})
        body=json.dumps({"query":q,"response":{"format":"json-stat2"}}).encode()
        save(name+".query.json",body)
        time.sleep(4)
        save(name+".json",fetch(path,body))
    except Exception as e:
        errors.append({"table":name,"error":str(e)})
    finally:
        time.sleep(4)
save("errors.json",json.dumps(errors).encode())
(OUT/"manifest.json").write_text(json.dumps({"retrieved_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"proxy":P,"files":manifest},indent=2))
if errors:
    raise RuntimeError(str(errors))
