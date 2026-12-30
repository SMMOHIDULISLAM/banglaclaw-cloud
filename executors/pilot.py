"""Allowlisted, pure calculation handlers; local only, no external actions."""
from datetime import date
from decimal import Decimal, InvalidOperation, localcontext
import json
import sys

MAX_ROWS=10000
def number(value, *, nonnegative=False):
    if not isinstance(value,(str,int)) or isinstance(value,bool) or len(str(value))>40:
        raise ValueError("use decimal strings or integers")
    try: n=Decimal(value)
    except InvalidOperation: raise ValueError("invalid decimal") from None
    if not n.is_finite() or abs(n)>Decimal("1e18") or n.as_tuple().exponent < -8:
        raise ValueError("decimal out of range")
    if nonnegative and n<0: raise ValueError("negative amount")
    return n
def rows(data):
    if not isinstance(data,list) or not 1<=len(data)<=MAX_ROWS or any(not isinstance(x,dict) for x in data):
        raise ValueError("invalid records")
    return data
def field(row,key):
    val=row.get(key)
    if not isinstance(val,str) or not val.strip() or len(val)>128: raise ValueError("invalid "+key)
    return val
def dated(v):
    if not isinstance(v,str) or len(v)!=10: raise ValueError("expected ISO date")
    return date.fromisoformat(v)
def unique(records,key):
    seen=set()
    for r in records:
        v=field(r,key)
        if v in seen: raise ValueError("duplicate "+key)
        seen.add(v)
def currency(row):
    c=field(row,"currency")
    if len(c)!=3 or not c.isascii() or not c.isalpha() or not c.isupper():
        raise ValueError("expected three-letter currency code")
    return c
def amount(d): return format(d,"f")

def maturity(payload):
    as_of=dated(payload["as_of"]); records=rows(payload["records"]); unique(records,"id")
    buckets={}
    for r in records:
        d=(dated(r["maturity"])-as_of).days; c=currency(r)
        bucket="overdue" if d<0 else "0-30" if d<=30 else "31-90" if d<=90 else "91-365" if d<=365 else "366+"
        v=buckets.setdefault(c,{}); v[bucket]=v.get(bucket,Decimal(0))+number(r["amount"],nonnegative=True)
    return {"as_of":as_of.isoformat(),"currencies":{c:{"buckets":{k:amount(v) for k,v in b.items()},"total":amount(sum(b.values()))} for c,b in buckets.items()}}

def concentration(payload):
    records=rows(payload["records"]); groups={}
    for r in records:
        c=currency(r); key=field(r,"customer_id"); v=groups.setdefault(c,{})
        v[key]=v.get(key,Decimal(0))+number(r["amount"],nonnegative=True)
    output={}
    for c,g in groups.items():
        total=sum(g.values()); ranked=sorted(g.values(),reverse=True)
        output[c]={"total":amount(total),"customers":len(g),"top_one_pct":None,"top_five_pct":None,"hhi_0_to_10000":None}
        if total:
            with localcontext() as ctx:
                ctx.prec=36
                shares=[v/total for v in ranked]; q=Decimal("0.0001")
                output[c].update(top_one_pct=amount((shares[0]*100).quantize(q)),top_five_pct=amount((sum(shares[:5])*100).quantize(q)),hhi_0_to_10000=amount((sum(s*s for s in shares)*10000).quantize(q)))
    return {"currencies":output}

def inventory(payload):
    records=rows(payload["records"]); seen=set(); out=[]
    for r in records:
        sku,loc,unit=field(r,"sku"),field(r,"location"),field(r,"unit")
        if (sku,loc) in seen: raise ValueError("duplicate SKU/location")
        seen.add((sku,loc))
        book=number(r["book"],nonnegative=True); actual=number(r["actual"],nonnegative=True)
        diff=actual-book
        result={"sku":sku,"location":loc,"unit":unit,"quantity_variance":amount(diff)}
        if "unit_cost" in r:
            result.update(currency=currency(r),value_variance=amount(diff*number(r["unit_cost"],nonnegative=True)))
        out.append(result)
    return {"items":out,"note":"Quantity totals across unlike units are not combined."}

def intervals(payload):
    records=rows(payload["records"]); keys=set(); groups={}
    for r in records:
        horizon=r.get("horizon")
        if type(horizon) is not int or not 1<=horizon<=10000: raise ValueError("invalid horizon")
        origin=dated(r["origin"]); target=dated(r["target"])
        if target<=origin or (origin,target,horizon) in keys: raise ValueError("invalid or duplicate forecast")
        keys.add((origin,target,horizon))
        lo,hi,actual=(number(r[k]) for k in ("lower","upper","actual"))
        if lo>hi: raise ValueError("inverted interval")
        n,covered,width=groups.get(horizon,(0,0,Decimal(0)))
        groups[horizon]=(n+1,covered+int(lo<=actual<=hi),width+hi-lo)
    with localcontext() as ctx:
        ctx.prec=36
        return {"horizons":{str(h):{"n":n,"covered":k,"coverage_pct":amount((Decimal(k)*100/n).quantize(Decimal("0.0001"))),"mean_width":amount((w/n).quantize(Decimal("0.0001")))} for h,(n,k,w) in sorted(groups.items())}}

def availability(payload):
    records=rows(payload["records"]); seen=set(); out=[]
    for r in records:
        category,period,c=field(r,"category"),field(r,"period"),currency(r)
        if (category,period,c) in seen: raise ValueError("duplicate budget category")
        seen.add((category,period,c)); budget=number(r["budget"],nonnegative=True); actual=number(r["actual"]); open_commitment=number(r["open_commitment"],nonnegative=True)
        available=budget-actual-open_commitment
        out.append({"category":category,"period":period,"currency":c,"available":amount(available),"over_budget":available<0})
    return {"items":out,"assumption":"Open commitments must exclude amounts already posted as actuals."}
HANDLERS={"deposit-maturity-ladder":maturity,"customer-concentration-analysis":concentration,
          "inventory-count-variance":inventory,"forecast-interval-calibration":intervals,"budget-commitment-availability":availability}
def run(name,payload):
    if name not in HANDLERS or not isinstance(payload,dict): raise ValueError("unsupported skill or input")
    try:
        with localcontext() as ctx:
            ctx.prec=60
            return HANDLERS[name](payload)
    except (KeyError,TypeError,InvalidOperation): raise ValueError("missing or invalid input") from None
def main():
    raw=sys.stdin.buffer.read(2_000_001)
    if len(raw)>2_000_000: raise ValueError("input too large")
    if len(sys.argv)!=2: raise ValueError("supply one allowlisted skill name")
    print(json.dumps(run(sys.argv[1],json.loads(raw)),ensure_ascii=False))
if __name__=="__main__": main()
