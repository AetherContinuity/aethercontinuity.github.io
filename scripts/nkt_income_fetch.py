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
for name,path in [("regional_production","StatFin/altp/12bd.px"),("regional_hours","StatFin/altp/12bg.px"),("regional_labour","StatFin/tyti/13al.px"),("accounts","StatFin/ntp/15ae.px"),("income","StatFin/tjt/11wh.px"),("regional_income","StatFin/altp/12bf.px"),("public_debt","StatFin/jali/122g.px"),("investment","StatFin/ntp/15af.px"),("investment_detail","StatFin/ntp/15af.px"),("public_finance","StatFin/ntp/15ah.px")]:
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
                vals=[x for x,l in zip(vals,labels) if x.startswith(("MK","SK")) or l.strip().upper()=="KOKO MAA"]
                assert vals, "Regional selection empty"
            elif v["code"].lower().startswith("taloustoimi"):
                vals=[x for x in vals if x in (("B1G","B1GMH","D1") if name=="regional_production" else ("E1","E2","E12","E22"))]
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
# Comparable regional accounts, with national benchmarks and Berlin separately.
import urllib.parse
geo=["FI","FI1D","FI1B","FI19","FI1C","FI20","DE","DE4","DE8","DED","DEE","DEG","DE3","DE1","DE2","DE5","DE6","DE7","DE9","DEA","DEB","DEC","DEF"]
for name, dataset, filters in [
    ("eu_regional_income","nama_10r_2hhinc",[("unit","MIO_EUR"),("unit","EUR_HAB"),("na_item","B5N"),("na_item","B6N"),("direct","BAL")]),
    ("eu_regional_gdp","nama_10r_2gdp",[("unit","EUR_HAB"),("unit","MIO_EUR")])]:
    url="https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"+dataset+"?"+urllib.parse.urlencode([("lang","EN"),("sinceTimePeriod","2000")]+[("geo",g) for g in geo]+filters)
    save(name+".query.json",json.dumps({"url":url}).encode())
    with urllib.request.urlopen(url,timeout=120) as response:
        raw=response.read()
    data=json.loads(raw)
    assert data.get("value"), name+" returned no observations"
    save(name+".json",raw)
# Labour market: harmonised regional unemployment and national employment.
for name,dataset,filters in [
    ("eu_regional_longterm","lfst_r_lfu2ltu",[("sex","T"),("age","Y15-74"),("unit","THS_PER"),("unit","PC_ACT"),("freq","A")]+[("geo",g) for g in geo]),
    ("eu_regional_unemployment","lfst_r_lfu3rt",[("sex","T"),("age","Y15-74"),("unit","PC"),("freq","A")]+[("geo",g) for g in geo]),
    ("eu_national_employment","nama_10_pe",[("unit","THS_PER"),("na_item","EMP_DC"),("geo","FI"),("geo","DE")])]:
    url="https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"+dataset+"?"+urllib.parse.urlencode([("lang","EN"),("sinceTimePeriod","2000")]+filters)
    save(name+".query.json",json.dumps({"url":url}).encode())
    with urllib.request.urlopen(url,timeout=120) as response:
        raw=response.read()
    assert json.loads(raw).get("value"), name+" returned no observations"
    save(name+".json",raw)
# Sectoral value added, compensation, employment and hours; retain source units.
for name,dataset,filters in [
    ("eu_sector_value_added","nama_10_a64",[("na_item","B1G"),("na_item","D1"),("geo","FI"),("geo","DE")]),
    ("eu_sector_employment","nama_10_a64_e",[("na_item","EMP_DC"),("na_item","SAL_DC"),("geo","FI"),("geo","DE")]),
    ("eu_real_gdp","nama_10_gdp",[("na_item","B1GQ"),("geo","FI"),("geo","DE")])]:
    url="https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"+dataset+"?"+urllib.parse.urlencode([("lang","EN"),("sinceTimePeriod","2000")]+filters)
    save(name+".query.json",json.dumps({"url":url}).encode())
    with urllib.request.urlopen(url,timeout=180) as response:
        raw=response.read()
    assert json.loads(raw).get("value"), name+" returned no observations"
    save(name+".json",raw)
(OUT/"manifest.json").write_text(json.dumps({"retrieved_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"proxy":P,"files":manifest},indent=2))
