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
for name,path in [("regional_production","StatFin/altp/12bd.px")]:
    raw=fetch(path)
    save(name+".metadata.json",raw)
    meta=json.loads(raw)
    q=[]
    for v in meta["variables"]:
        vals=v["values"]
        if v.get("time") or v["code"]=="timeperiod_y":
            vals=[x for x in vals if x.isdigit() and 2000<=int(x)<=2025]
            assert vals, "No annual observations"
        if name in ("regional_production","regional_hours"):
            labels=v.get("valueTexts",vals)
            if v["code"].lower().startswith("alue"):
                vals=[x for x,l in zip(vals,labels) if x in ("MK09","MK10","MK11","MK12","MK15","MK16","MK17","MK18","MK19") or any(t in l.lower() for t in ("oulun","vaasan","raahen","rovaniemen","kokkolan","kuopion","joensuun","mikkelin","lappeenrannan")) or l.strip().upper()=="KOKO MAA"]
                assert vals, "Regional selection empty"
            elif v["code"].lower().startswith("taloustoimi"):
                vals=[x for x in vals if x in (("B1GPH","B1GMH","D1K") if name=="regional_production" else ("E1","E2","E12","E22"))]
                assert vals, "Transaction selection empty"
            elif v["code"].lower().startswith("sektori"):
                vals=[x for x in vals if x=="S1"]
                assert vals, "Sector total missing"
        if name=="investment_detail":
            if v["code"].startswith("taloustoimi"):
                vals=[x for x in vals if x in ("P51K","P51CK","NKANTA")]
            elif v["code"].startswith("sektoriluokitus"):
                vals=["S1"]
            elif v["code"].startswith("toimiala"):
                vals=[x for x in vals if x=="SSS" or len(x)==1 or x in ("J62_J63","O845","O846","M72")]
            elif v["code"].startswith("varojen"):
                vals=[x for x in vals if x in ("N0","N111","N112","N1121","N1122","N1123","N113","N1131","N1132_N1139","N114","N115","N116","N117","N1171")]
            elif v["code"]=="contentscode":
                vals=[x for x in vals if x in ("ntp-cp","ntp-vv_hinta_2015")]
        if name=="investment":
            labels=v.get("valueTexts",vals)
            if "P51K" in vals:
                vals=[x for x in vals if x in ("P51K","P51CK","NKANTA","BKANTA")]
            elif "S1" in vals:
                vals=[x for x in vals if x in ("S1","S1Y","S11","S12","S13","S14","S15")]
            elif "N0" in vals:
                vals=["N0"]
            elif len(vals)>100:
                vals=[x for x,l in zip(vals,labels) if l.strip().lower()=="yhteensä"]
                assert vals, "Industry total not found"
        q.append({"code":v["code"],"selection":{"filter":"item","values":vals}})
    body=json.dumps({"query":q,"response":{"format":"json-stat2"}}).encode()
    save(name+".query.json",body)
    if name in ("regional_production","regional_hours"):
        area=next(x for x in q if x["code"].lower().startswith("alue"))
        for region in area["selection"]["values"]:
            sub=[{**x,"selection":{**x["selection"],"values":[region]}} if x is area else x for x in q]
            payload=json.dumps({"query":sub,"response":{"format":"json-stat2"}}).encode()
            save(name+"."+region+".query.json",payload)
            import time
            time.sleep(3)
            save(name+"."+region+".json",fetch(path,payload))
        continue
    raw=fetch(path,body)
    save(name+".json",raw)
    d=json.loads(raw)
    dims=d["id"]
    def keys(dim):
        idx=d["dimension"][dim]["category"]["index"]
        return sorted(idx,key=idx.get) if isinstance(idx,dict) else idx
    with (OUT/(name+".csv")).open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f)
        w.writerow(dims+[x+"_label" for x in dims]+["value"])
        for i,combo in enumerate(itertools.product(*(keys(x) for x in dims))):
            labels=[d["dimension"][x]["category"].get("label",{}).get(k,k) for x,k in zip(dims,combo)]
            values=d["value"]
            value=values.get(str(i)) if isinstance(values,dict) else values[i]
            w.writerow(list(combo)+labels+[value])
    file=OUT/(name+".csv")
    manifest.append({"file":file.name,"sha256":hashlib.sha256(file.read_bytes()).hexdigest()})
(OUT/"manifest.json").write_text(json.dumps({"retrieved_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"proxy":P,"files":manifest},indent=2))
