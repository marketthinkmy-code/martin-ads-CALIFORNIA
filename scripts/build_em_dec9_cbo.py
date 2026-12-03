"""East+Midwest 12/9 live — 2 CBO 1-1-3 campaigns (operator 2026-12-03: 「我建议要那种 1-1-3 的」,
「A、B、C 都要，今晚7点开」). A = the existing Food 1-1-4 campaign re-opened (done by set_status);
this script builds B and C.

  B  US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Business & Industry
     geo / locales / exclusions cloned from the EM Broad A+ 新V5 ad set (7 states + Ontario);
     interests cloned from the West "Business & Industry" ad set; age 35–65, Advantage+ audience OFF.
     Videos: 新馬 V7 + 新V5 + 新V8.
  C  US East+Midwest | 城市级 | CBO 1-1-3 | F&R
     targeting cloned 1:1 from the EM 城市级 F&R 新V8 ad set (9 cities + Toronto) — the cell that won.
     Videos: 新V5 + 新V6 + 新馬 V7.
  D  US East+Midwest | 州级 7州+Ontario | CBO 1-1-5 | Broad A+ | 新馬 5 支 (operator 12/3: 「新马 5 支也建一个
     1-1-5…不要开先，可以留子弹，星期日开」) — targeting cloned 1:1 from the EM Broad A+ 新V5 ad set
     (Advantage+ audience ON, EM's best cell). Videos: 新馬 H1 / V7 / V8 / V9 / V10. Stays PAUSED.
  * OUTCOME_SALES, campaign budget RM60/day, Highest volume; pixel CompleteRegistration.
  * Creatives: the creative already running on each video's EM Broad A+ ad (same approved copy).
  * NO end_time (operator 2026-12-03: 「下次建广告不要有结束时间」). Built PAUSED. Idempotent by name.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_em_ab_nov as em  # noqa: E402
from build_west_ab_nov import throttle_tolerant  # noqa: E402

from adbot.commands import graph_client  # noqa: E402
from adbot.settings import load_settings  # noqa: E402

ACCT = em.ACCT
DAILY = 6000
PROMO = {"pixel_id": em.PIXEL_ID, "custom_event_type": "COMPLETE_REGISTRATION"}
READ_ONLY = {"targeting_relaxation_types", "dt_consolidation_state"}

# EM ads whose creative we reuse
ADS = {"新V5": "120255769889810558", "新V6": "120255769891890558",
       "新V8": "120255769895180558", "新馬V7": "120255804646700558"}
NM_ADSETS = {"新馬H1": "120255804643430558", "新馬V8": "120255804647900558",
             "新馬V9": "120255804655660558", "新馬V10": "120255804666850558"}
GEO_SRC = "120255769888460558"       # EM Broad A+ 新V5 (7州+Ontario)
CITY_SRC = "120255732348620558"      # EM 城市级 F&R 新V8
BI_SRC = "120249432931650259"        # West Business & Industry × 新馬 V7 (interests only)

BUILD = [
    ("US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Business & Industry | 12/9 live",
     "Business & Industry | 7州+Ontario | 新馬V7+新V5+新V8", "bi", ["新馬V7", "新V5", "新V8"]),
    ("US East+Midwest | 城市级 | CBO 1-1-3 | F&R | 12/9 live",
     "Family and Relationships | 城市级 9 cities+Toronto | 新V5+新V6+新馬V7", "city", ["新V5", "新V6", "新馬V7"]),
    ("US East+Midwest | 州级 7州+Ontario | CBO 1-1-5 | Broad A+ | 新馬 5 支 | 12/9 live",
     "Broad A+ | 7州+Ontario | 新馬 H1+V7+V8+V9+V10", "broad", ["新馬H1", "新馬V7", "新馬V8", "新馬V9", "新馬V10"]),
]


def strip_flex(flex):
    out = []
    for block in flex:
        nb = {k: [{"id": str(i["id"])} for i in v if isinstance(i, dict) and i.get("id")]
              for k, v in block.items() if isinstance(v, list)}
        nb = {k: v for k, v in nb.items() if v}
        if nb:
            out.append(nb)
    return out


def clean(t):
    t = {k: v for k, v in t.items() if k not in READ_ONLY and not k.startswith("effective_")}
    if "excluded_custom_audiences" in t:
        t["excluded_custom_audiences"] = [{"id": str(a["id"])} for a in t["excluded_custom_audiences"]]
    if "flexible_spec" in t:
        t["flexible_spec"] = strip_flex(t["flexible_spec"])
    for k in ("age_range",):
        t.pop(k, None)
    return t


def main() -> None:
    g = throttle_tolerant(graph_client(load_settings()))
    cre = {}
    for k, ad in ADS.items():
        r = g._request("GET", ad, params={"fields": "name,creative{id}"})
        cre[k] = (r["name"], r["creative"]["id"])
        print(f"  {k}: creative {cre[k][1]}  {cre[k][0]}", flush=True)
    for k, asid in NM_ADSETS.items():
        r = g._get_all(f"{asid}/ads", {"fields": "name,creative{id}"})[0]
        cre[k] = (r["name"], r["creative"]["id"])
        print(f"  {k}: creative {cre[k][1]}  {cre[k][0]}", flush=True)

    geo = g._request("GET", GEO_SRC, params={"fields": "targeting"})["targeting"]
    bi_flex = strip_flex(g._request("GET", BI_SRC, params={"fields": "targeting"})["targeting"].get("flexible_spec", []))
    city = clean(g._request("GET", CITY_SRC, params={"fields": "targeting"})["targeting"])
    t_bi = {"geo_locations": clean({"x": 0, **{"geo_locations": geo["geo_locations"]}})["geo_locations"],
            "locales": geo.get("locales", [20, 21, 22]),
            "excluded_custom_audiences": [{"id": str(a["id"])} for a in geo.get("excluded_custom_audiences", [])] or em.EXCLUDE,
            "age_min": 35, "age_max": 65, "targeting_automation": {"advantage_audience": 0},
            "flexible_spec": bi_flex}
    broad = clean(geo)
    targets = {"bi": t_bi, "city": city, "broad": broad}
    for k, t in targets.items():
        print(f"  targeting {k}: {json.dumps(t, ensure_ascii=False)[:600]}", flush=True)

    camps = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/campaigns", {"fields": "id,name", "limit": 500})}
    out = []
    for cname, aname, tkey, vids in BUILD:
        cid = camps.get(cname) or g.create_campaign(
            ACCT, name=cname, objective="OUTCOME_SALES", buying_type="AUCTION", status="PAUSED",
            special_ad_categories=[], daily_budget=DAILY, bid_strategy="LOWEST_COST_WITHOUT_CAP")["id"]
        time.sleep(2)
        have = {r["name"]: r["id"] for r in g._get_all(f"{cid}/adsets", {"fields": "id,name"})}
        asid = have.get(aname) or g.create_adset(
            ACCT, campaign_id=cid, name=aname, optimization_goal="OFFSITE_CONVERSIONS",
            billing_event="IMPRESSIONS", promoted_object=PROMO, targeting=json.dumps(targets[tkey]),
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
        print(f"== {cid} {cname}\n   ad set {asid} {aname} end_time={r.get('end_time')} status={r.get('status')}\n   ads {ads}", flush=True)
        out.append({"campaign": cid, "adset": asid, "ads": ads})
    print("IDS " + json.dumps(out))
    print("DONE")


if __name__ == "__main__":
    main()
