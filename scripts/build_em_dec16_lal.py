"""East+Midwest 12/16 live — two new CBO campaigns (operator 2026-12-12: 「还有什么广告可以建？」 → 「两个」).

  L  US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | 付费学员 Lookalike 1% | 12/16
     = a fresh customer-list audience built IN THIS ACCOUNT from the 🇺🇸 Paid Student List ($799) tab
       (emails/phones normalised + SHA-256 hashed inside the runner, nothing printed), then a US 1%
       lookalike off it. Targeting = campaign B's ad set (geo 7州+Ontario, Chinese locales, age, placements,
       15-day registrant exclusion) with the interests removed, the lookalike added and Advantage+ audience
       OFF so the lookalike is a hard limit. Ads: 林書豪 + 华人孩子（双语） + V7 MC.
  W  US East+Midwest | Food兴趣 | CBO 1-1-2 | 华人孩子+林書豪 | 12/16
     = campaign A's ad set targeting cloned 1:1 (the only audience still converting this week, CPL ~RM60),
       with the West's best-selling video 「华人孩子在美国很难长高」 next to 林書豪. Ads: 华人孩子（双语） + 林書豪.
  * OUTCOME_SALES, campaign budget RM100/day each, Highest volume; pixel CompleteRegistration.
  * Creatives = ones already in this account (approved copy; link kidsgrowthformula.com/us-register).
  * NO end_time. Built PAUSED (operator sets WhatsApp + strategy type by hand). Idempotent by name.
"""
from __future__ import annotations

import datetime as dt
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_em_ab_nov as em  # noqa: E402
from build_em_dec9_cbo import clean  # noqa: E402
from build_lookalike_paidlist import GID, _sha, norm_email, norm_phone  # noqa: E402
from build_west_ab_nov import throttle_tolerant  # noqa: E402

from adbot.clients.sheets import SheetsClient  # noqa: E402
from adbot.commands import graph_client  # noqa: E402
from adbot.settings import load_settings  # noqa: E402

ACCT = em.ACCT
DAILY = 10000
PROMO = {"pixel_id": em.PIXEL_ID, "custom_event_type": "COMPLETE_REGISTRATION"}
SRC_PREFIX = "EM US PAID STUDENTS"

ADS = {"林書豪": "120254483493750558",      # A — MAR Video 5 林書豪story
       "华人孩子": "120255680363530558",    # Video 1：华人孩子在美国很难长高（双语）
       "V7MC": "120254483493500558"}       # A — Video 7 MC
FOOD_SRC = "120254483484520558"  # A — Food兴趣 ad set
BI_SRC = "120256164341250558"    # B — 州级 B&I ad set (template for the lookalike ad set)

CAMP_L = "US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | 付费学员 Lookalike 1% | 12/16"
SET_L = "付费学员 Lookalike 1% | 7州+Ontario | 林書豪+华人孩子+V7MC"
CAMP_W = "US East+Midwest | Food兴趣 | CBO 1-1-2 | 华人孩子+林書豪 | 12/16"
SET_W = "Food兴趣 | A geo | 华人孩子+林書豪"


def build_lookalike(g, s) -> str:
    auds = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/customaudiences",
                                                    {"fields": "id,name", "limit": 500})}
    lal = next((aid for n, aid in auds.items() if n.startswith("Lookalike (US, 1%) - " + SRC_PREFIX)), None)
    if lal:
        print(f"  lookalike already exists: {lal}", flush=True)
        return lal

    sc = SheetsClient(s.secrets.google_sa_json)
    ssid = s.cpa.spreadsheet_id
    meta = (sc._svc.spreadsheets()
            .get(spreadsheetId=ssid, fields="sheets.properties(title,sheetId)").execute())
    tab = next(sh["properties"]["title"] for sh in meta["sheets"] if sh["properties"].get("sheetId") == GID)
    rows = sc.read_tab(ssid, tab)
    hdr = email_col = phone_col = None
    for i, row in enumerate(rows[:20]):
        low = [str(c).strip().lower() for c in row]
        ecol = next((j for j, c in enumerate(low) if "email" in c), None)
        if ecol is not None:
            hdr, email_col = i, ecol
            phone_col = next((j for j, c in enumerate(low)
                              if "whatsapp" in c or "phone" in c or "號碼" in c or "号码" in c), None)
            break
    if email_col is None:
        raise SystemExit("no email column found")
    data = []
    for row in rows[hdr + 1:]:
        e = norm_email(row[email_col]) if len(row) > email_col else ""
        p = norm_phone(row[phone_col]) if phone_col is not None and len(row) > phone_col else ""
        if e or p:
            data.append([_sha(e) if e else "", _sha(p) if p else ""])
    print(f"  seed rows prepared: {len(data)} (hashed; no PII printed)", flush=True)

    src_name = f"{SRC_PREFIX} {(dt.datetime.utcnow() + dt.timedelta(hours=8)).date().isoformat()}"
    src_id = auds.get(src_name) or g._request("POST", f"{ACCT}/customaudiences", data={
        "name": src_name, "subtype": "CUSTOM", "customer_file_source": "USER_PROVIDED_ONLY",
        "description": "🇺🇸 Paid Student List ($799) — buyers (hashed)"})["id"]
    up = g._request("POST", f"{src_id}/users", data={"payload": json.dumps(
        {"schema": ["EMAIL", "PHONE"], "data": data})})
    print(f"  source {src_id} ({src_name}) upload: received={up.get('num_received')} "
          f"invalid={up.get('num_invalid_entries')}", flush=True)
    time.sleep(5)
    lal = g._request("POST", f"{ACCT}/customaudiences", data={
        "name": f"Lookalike (US, 1%) - {src_name}", "subtype": "LOOKALIKE",
        "origin_audience_id": src_id, "lookalike_spec": json.dumps({"country": "US", "ratio": 0.01})})["id"]
    print(f"  lookalike US 1%: {lal}", flush=True)
    return lal


def main() -> None:
    s = load_settings()
    g = throttle_tolerant(graph_client(s))
    cre = {}
    for k, ad in ADS.items():
        r = g._request("GET", ad, params={"fields": "name,creative{id}"})
        cre[k] = (r["name"], r["creative"]["id"])
        print(f"  {k}: creative {cre[k][1]}  {cre[k][0]}", flush=True)

    lal = build_lookalike(g, s)

    t_l = clean(g._request("GET", BI_SRC, params={"fields": "targeting"})["targeting"])
    t_l.pop("flexible_spec", None)
    t_l["custom_audiences"] = [{"id": lal}]
    t_l["targeting_automation"] = {"advantage_audience": 0}
    if not t_l.get("excluded_custom_audiences"):
        t_l["excluded_custom_audiences"] = em.EXCLUDE
    t_w = clean(g._request("GET", FOOD_SRC, params={"fields": "targeting"})["targeting"])
    for k, t in (("L", t_l), ("W", t_w)):
        print(f"  targeting {k}: {json.dumps(t, ensure_ascii=False)[:900]}", flush=True)

    camps = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/campaigns", {"fields": "id,name", "limit": 500})}
    out = []
    for cname, aname, targ, vids in ((CAMP_L, SET_L, t_l, ["林書豪", "华人孩子", "V7MC"]),
                                     (CAMP_W, SET_W, t_w, ["华人孩子", "林書豪"])):
        cid = camps.get(cname) or g.create_campaign(
            ACCT, name=cname, objective="OUTCOME_SALES", buying_type="AUCTION", status="PAUSED",
            special_ad_categories=[], daily_budget=DAILY, bid_strategy="LOWEST_COST_WITHOUT_CAP")["id"]
        time.sleep(2)
        have = {r["name"]: r["id"] for r in g._get_all(f"{cid}/adsets", {"fields": "id,name"})}
        asid = have.get(aname) or g.create_adset(
            ACCT, campaign_id=cid, name=aname, optimization_goal="OFFSITE_CONVERSIONS",
            billing_event="IMPRESSIONS", promoted_object=PROMO, targeting=json.dumps(targ),
            status="PAUSED")["id"]
        time.sleep(3)
        have_ads = {r["name"]: r["id"] for r in g._get_all(f"{asid}/ads", {"fields": "id,name"})}
        ads = []
        for v in vids:
            name, crid = cre[v]
            adid = have_ads.get(name) or g.create_ad(ACCT, name=name, adset_id=asid,
                                                     creative={"creative_id": crid}, status="PAUSED")["id"]
            ads.append(adid)
            time.sleep(2)
        r = g._request("GET", asid, params={"fields": "end_time,status"})
        print(f"== {cid} {cname}\n   ad set {asid} {aname} end_time={r.get('end_time')} "
              f"status={r.get('status')}\n   ads {ads}", flush=True)
        out.append({"campaign": cid, "adset": asid, "ads": ads})
    print("IDS " + json.dumps(out, ensure_ascii=False))
    print("DONE")


if __name__ == "__main__":
    main()
