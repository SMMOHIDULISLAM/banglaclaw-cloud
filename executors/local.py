"""Free, deterministic, offline skills; no network, accounts, or external actions."""
import csv
import io
import re
from collections import defaultdict
from datetime import date
from decimal import Decimal, localcontext, InvalidOperation, ROUND_DOWN
from executors.agent_factory import NAMES as FACTORY, factory
from adapters.defensive_security import NAMES as SECURITY_SKILLS, run as security_run
from adapters.external_catalog import NAMES as EXTERNAL_SKILLS, run as external_run
from adapters.photocraft import NAMES as PHOTO_SKILLS, plan as photo_plan
from executors.pilot import HANDLERS, run as run_pilot, number, field, currency, amount

MAX_TEXT = 8000
MAX_ROWS = 1000

def string(p, key, limit=MAX_TEXT):
    v = p.get(key)
    if not isinstance(v, str) or not v.strip() or len(v) > limit:
        raise ValueError("invalid " + key)
    return v.strip()

def records(p):
    rows = p.get("records")
    if not isinstance(rows, list) or not 1 <= len(rows) <= MAX_ROWS or any(not isinstance(r, dict) for r in rows):
        raise ValueError("invalid records")
    return rows

def csv_import(p):
    """Import a user-mapped CSV from Xero, QuickBooks, or another ledger."""
    provider = string(p,"provider",32).lower()
    if provider not in ("xero","quickbooks","generic"):
        raise ValueError("unsupported provider")
    mapping = p.get("mapping")
    keys = {"id","account","debit","credit","currency","date"}
    if not isinstance(mapping,dict) or set(mapping) != keys or any(not isinstance(v,str) or not v for v in mapping.values()) or len(set(mapping.values())) != len(keys):
        raise ValueError("supply six unique source column names")
    raw = string(p,"csv",100000)
    reader = csv.DictReader(io.StringIO(raw.lstrip("\ufeff"), newline=""), strict=True)
    if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)) or not set(mapping.values()).issubset(reader.fieldnames):
        raise ValueError("missing or duplicate CSV headers")
    normalized = []
    for row in reader:
        if len(normalized) >= MAX_ROWS or None in row or any(v is None for v in row.values()):
            raise ValueError("invalid CSV row or row limit exceeded")
        normalized.append({k:row[v].strip() for k,v in mapping.items()})
    return {"provider":provider,"records":normalized, "validation":journal({"records":normalized}),"live_connection":False}

def journal(p):
    groups=defaultdict(lambda:[Decimal(0),Decimal(0)])
    accounts=defaultdict(lambda:[Decimal(0),Decimal(0)])
    for r in records(p):
        c=currency(r); ident=field(r,"id"); a=field(r,"account")
        day=date.fromisoformat(field(r,"date"))
        d=number(r.get("debit") or "0",nonnegative=True)
        cr=number(r.get("credit") or "0",nonnegative=True)
        if bool(d)==bool(cr): raise ValueError("each line requires exactly one positive debit or credit")
        totals=groups[(ident,c,day.isoformat())]; totals[0]+=d; totals[1]+=cr
        totals=accounts[(a,c)]; totals[0]+=d; totals[1]+=cr
    entries=[{"id":i,"currency":c,"date":day,"debit":amount(v[0]),"credit":amount(v[1]),"difference":amount(v[0]-v[1])} for (i,c,day),v in sorted(groups.items())]
    balances=[{"account":a,"currency":c,"debit":amount(v[0]),"credit":amount(v[1]),"net_debit":amount(v[0]-v[1])} for (a,c),v in sorted(accounts.items())]
    return {"balanced":all(Decimal(x["difference"])==0 for x in entries),"entries":entries,"trial_balance":balances,"posted":False}

def bank_reconciliation(p):
    c=currency(p)
    statement=number(p["statement_balance"]); book=number(p["book_balance"])
    deposits=number(p.get("deposits_in_transit","0"),nonnegative=True)
    checks=number(p.get("outstanding_checks","0"),nonnegative=True)
    credits=number(p.get("unrecorded_bank_credits","0"),nonnegative=True)
    charges=number(p.get("unrecorded_bank_charges","0"),nonnegative=True)
    bank=statement+deposits-checks+number(p.get("bank_error_adjustment","0"))
    books=book+credits-charges+number(p.get("book_error_adjustment","0"))
    return {"currency":c,"adjusted_bank":amount(bank),"adjusted_books":amount(books),"difference":amount(bank-books),"reconciled":bank==books,"journal_draft":{"bank_credits":amount(credits),"bank_charges":amount(charges),"note":"Verify counterparty accounts and errors before posting."},"posted":False}

def aging(p):
    asof=date.fromisoformat(string(p,"as_of",10))
    kind=string(p,"kind",16)
    if kind not in ("AR","AP"): raise ValueError("kind must be AR or AP")
    totals=defaultdict(lambda:defaultdict(Decimal))
    seen=set()
    for r in records(p):
        ident=field(r,"id"); c=currency(r); due=date.fromisoformat(field(r,"due_date"))
        if (c,ident) in seen: raise ValueError("duplicate invoice")
        seen.add((c,ident)); days=(asof-due).days
        bucket="current" if days<=0 else "1-30" if days<=30 else "31-60" if days<=60 else "61-90" if days<=90 else "91+"
        totals[c][bucket]+=number(r["open_amount"],nonnegative=True)
    return {"kind":kind,"as_of":asof.isoformat(),"currencies":{c:{k:amount(v) for k,v in sorted(b.items())} for c,b in sorted(totals.items())},"posted":False}

def depreciation(p):
    cost=number(p["cost"],nonnegative=True); residual=number(p["residual"],nonnegative=True)
    months=p.get("months")
    if type(months) is not int or not 1<=months<=1200 or residual>cost: raise ValueError("invalid life or residual")
    monthly=((cost-residual)/months).quantize(Decimal("0.01"), rounding=ROUND_DOWN)
    return {"currency":currency(p),"monthly":amount(monthly),"depreciable_amount":amount(cost-residual),"last_month_adjusted":amount(cost-residual-monthly*(months-1)),"posted":False}

def draft_plan(p, action, required):
    inputs={k:string(p,k,1000) for k in required}
    lang=p.get("language","en")
    if lang not in ("en","bn"): raise ValueError("language must be en or bn")
    greeting="আমি একটি AI সহকারী। আপনি কি কথা বলতে সম্মত?" if lang=="bn" else "I am an AI assistant. Are you willing to continue?"
    draft={"action":action,"mode":"draft_only","language":lang,"inputs":inputs,"approval_required":True,"executed":False,"next_step":"পর্যালোচনা ও অনুমোদন করুন।" if lang=="bn" else "Review and approve before any external action."}
    if action=="Prepare an outbound call":
        draft["simulated_turns"]=[{"speaker":"agent","text":greeting},{"speaker":"recipient","text":"[Await consent]"},{"speaker":"agent","text":inputs["purpose"]}]
        draft["stop_conditions"]=["No consent","Recipient opts out","Unapproved commitment"]
    elif action=="Prepare receptionist greeting and escalation":
        draft["script"]=[greeting,inputs["greeting"],"Escalate to: "+inputs["escalation"]]
    elif action in ("Prepare Bangla speech text","Prepare speech text in specified language"):
        draft["speech_text"]=inputs["text"]
        draft["note"]="No translation or synthesis performed by this handler; use local speech adapter with supported text."
    elif action=="Prepare email draft":
        draft["email"]={"to":inputs["recipient"],"subject":inputs["subject"],"body":inputs["body"]}
    elif action=="Prepare SMS draft":
        draft["sms"]={"to":inputs["recipient"],"body":inputs["message"]}
    elif action=="Prepare authorized Manus API request":
        draft["request_preview"]={"method":"POST","url":"https://api.manus.ai/v2/task.sendMessage","body":{"task_id":inputs["agent_task_id"],"message":{"content":inputs["instruction"]}}}
    elif action=="Prepare read-only Cue capability inquiry":
        draft["request_preview"]={"method":"GET","url":"https://api.manus.ai/v2/agent.list","note":"Identify the authorized agent and verify task capabilities before making any request."}
    elif action=="Prepare communication consent checklist":
        draft["checklist"]=["Check applicable local rules","Disclose AI identity","Obtain required consent before recording","Honor opt-outs","Do not impersonate"]
    return draft

# Each action deliberately returns a different, bounded task contract.
DRAFTS={
    "outbound-call":("Prepare an outbound call",("recipient","purpose")),
    "inbound-reception":("Prepare receptionist greeting and escalation",("organization","greeting","escalation")),
    "bangla-voice":("Prepare Bangla speech text",("text",)),
    "multilingual-voice":("Prepare speech text in specified language",("text","target_language")),
    "restaurant-reservation":("Prepare restaurant availability inquiry",("restaurant","date_time","party_size")),
    "appointment-scheduling":("Prepare appointment inquiry",("recipient","date_time","purpose")),
    "flight-inquiry":("Prepare flight information inquiry",("flight","question")),
    "order-status":("Prepare order status request",("merchant","order_reference")),
    "refund-assistance":("Prepare refund request",("merchant","order_reference","reason")),
    "customer-service":("Prepare customer service response",("issue","desired_resolution")),
    "agent-email":("Prepare email draft",("recipient","subject","body")),
    "agent-handoff":("Prepare agent-to-agent handoff",("agent","objective","constraints")),
    "manus-connector":("Prepare authorized Manus API request",("agent_task_id","instruction")),
    "cue-capabilities":("Prepare read-only Cue capability inquiry",("agent_task_id",)),
    "sms-draft":("Prepare SMS draft",("recipient","message")),
    "meeting-assistant":("Prepare meeting agenda and notes template",("topic","agenda")),
    "consent-management":("Prepare communication consent checklist",("purpose","jurisdiction")),
}
def call_summary(p):
    transcript=string(p,"transcript")
    lines=[line.strip() for line in transcript.splitlines() if line.strip()]
    return {"mode":"extractive","line_count":len(lines),"key_lines":lines[:8],"note":"First eight nonblank lines; verify commitments manually.","executed":False}

def language_detection(p):
    text=string(p,"text")
    bn=sum("\u0980"<=ch<="\u09ff" for ch in text)
    latin=sum(ch.isascii() and ch.isalpha() for ch in text)
    return {"script":"mixed" if bn and latin else "Bengali" if bn else "Latin" if latin else "unknown","bengali_chars":bn,"latin_chars":latin,"note":"Script heuristic, not language identification."}

def call_budget(p):
    mins=number(p["minutes"],nonnegative=True); rate=number(p["rate"],nonnegative=True); cap=number(p["budget"],nonnegative=True)
    estimate=mins*rate
    return {"currency":currency(p),"estimated":amount(estimate),"within_budget":estimate<=cap,"remaining":amount(cap-estimate),"executed":False}

LOCAL={"accounting-export-import":csv_import,"journal-validation":journal,"bank-reconciliation":bank_reconciliation,"receivable-payable-aging":aging,"straight-line-depreciation":depreciation,"call-summary":call_summary,"call-language-detection":language_detection,"call-budget":call_budget}
def list_skills():
    return [{"name":k,"mode":"local_calculation"} for k in sorted(set(LOCAL)|set(HANDLERS))]+[{"name":k,"mode":"draft_only","required":list(v[1])} for k,v in sorted(DRAFTS.items())]+[{"name":k,"mode":"plan_only","description":v} for k,v in sorted(PHOTO_SKILLS.items())]+[{"name":k,"mode":"plan_or_reference","description":v} for k,v in sorted(EXTERNAL_SKILLS.items())]+[{"name":k,"mode":"offline_evidence_review","description":v} for k,v in sorted(SECURITY_SKILLS.items())]+[{"name":k,"mode":"agent_factory","description":v} for k,v in sorted(FACTORY.items())]

def run(name,payload):
    if not isinstance(name,str) or not isinstance(payload,dict): raise ValueError("invalid skill input")
    try:
        with localcontext() as ctx:
            ctx.prec=60
            if name in FACTORY: return factory(name,payload)
            if name in LOCAL: return LOCAL[name](payload)
            if name in DRAFTS: return draft_plan(payload,*DRAFTS[name])
            if name in HANDLERS: return run_pilot(name,payload)
            if name in PHOTO_SKILLS: return photo_plan(name,payload)
            if name in EXTERNAL_SKILLS: return external_run(name,payload)
            if name in SECURITY_SKILLS: return security_run(name,payload)
            raise ValueError("unsupported skill")
    except (KeyError,TypeError,InvalidOperation,csv.Error) as exc:
        raise ValueError("invalid or missing skill input") from exc
