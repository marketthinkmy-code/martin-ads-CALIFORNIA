"""East+Midwest — three brand-new interest audiences (operator 2026-12-07: 「还有什么全新的受众可以尝试吗？」 → 「1 - 3」).
Each: 州级 7州+Ontario, CBO 1-1-3 RM60/day, targeting cloned 1:1 from campaign B's ad set (geo, Chinese
locales, age 35–65, Advantage+ audience OFF, placements, 15-day registrant exclusion) with ONLY the
flexible_spec replaced. Interest IDs were resolved live with adbot-targeting-search on 12/7 (never guessed);
Tutoring / Kumon / dietary supplements / TCM / pediatrics have no Meta interest and were left out.

  G  篮球/青少年运动 × 林書豪 + 15歲 + 新V6
  H  教育/升学     × 15歲 + 新V8 + 新V5
  I  健康/营养     × 新V6 + 林書豪 + V7 MC
Creatives = the ones already running (approved copy). NO end_time. Built PAUSED. Idempotent by name.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_em_ab_nov as em  # noqa: E402
from build_em_dec9_cbo import clean  # noqa: E402
from build_west_ab_nov import throttle_tolerant  # noqa: E402

from adbot.commands import graph_client  # noqa: E402
from adbot.settings import load_settings  # noqa: E402

ACCT = em.ACCT
DAILY = 6000
PROMO = {"pixel_id": em.PIXEL_ID, "custom_event_type": "COMPLETE_REGISTRATION"}
BI_SRC = "120256164341250558"   # B — 州级 B&I ad set (targeting template)

ADS = {"林書豪": "120254483493750558", "15歲": "120254483492810558", "V7MC": "120254483493500558",
       "新V6": "120255769891890558", "新V8": "120255769895180558", "新V5": "120255769889810558"}

INTERESTS = {
    "sports": ["6003369240775", "6003108220790", "6003446478480", "6769951158900", "6002929380259",
               "6003160002408"],   # Basketball, NBA, University basketball, Basketball players, Volleyball, team sport
    "edu": ["6015508263041", "6003126882382", "6003243462342", "6003308361514", "6003285403725",
            "6003232228485"],      # SAT, College admissions (US), Private school, Mathematics, EdTech, High school
    "health": ["6002933862573", "6003382102565", "6803120807074", "6003258544357", "6003311948999"],
                                   # Human nutrition, Healthy diet, Vitamins & supplements, Health & wellness, Vitamin Shoppe
}

BUILD = [
    ("US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | 篮球运动 | 新受众",
     "篮球运动 | 7州+Ontario | 林書豪+15歲+新V6", "sports", ["林書豪", "15歲", "新V6"]),
    ("US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | 教育升学 | 新受众",
     "教育升学 | 7州+Ontario | 15歲+新V8+新V5", "edu", ["15歲", "新V8", "新V5"]),
    ("US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | 健康营养 | 新受众",
     "健康营养 | 7州+Ontario | 新V6+林書豪+V7MC", "health", ["新V6", "林書豪", "V7MC"]),
]


def main() -> None:
    g = throttle_tolerant(graph_client(load_settings()))
    cre = {}
    for k, ad in ADS.items():
        r = g._request("GET", ad, params={"fields": "name,creative{id}"})
        cre[k] = (r["name"], r["creative"]["id"])
        print(f"  {k}: creative {cre[k][1]}  {cre[k][0]}", flush=True)

    base = clean(g._request("GET", BI_SRC, params={"fields": "targeting"})["targeting"])
    camps = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/campaigns", {"fields": "id,name", "limit": 500})}
    out = []
    for cname, aname, ikey, vids in BUILD:
        t = dict(base)
        t["flexible_spec"] = [{"interests": [{"id": i} for i in INTERESTS[ikey]]}]
        cid = camps.get(cname) or g.create_campaign(
            ACCT, name=cname, objective="OUTCOME_SALES", buying_type="AUCTION", status="PAUSED",
            special_ad_categories=[], daily_budget=DAILY, bid_strategy="LOWEST_COST_WITHOUT_CAP")["id"]
        time.sleep(2)
        have = {r["name"]: r["id"] for r in g._get_all(f"{cid}/adsets", {"fields": "id,name"})}
        asid = have.get(aname) or g.create_adset(
            ACCT, campaign_id=cid, name=aname, optimization_goal="OFFSITE_CONVERSIONS",
            billing_event="IMPRESSIONS", promoted_object=PROMO, targeting=json.dumps(t),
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
        r = g._request("GET", asid, params={"fields": "end_time,status,targeting"})
        names = [i.get("name") for b in r["targeting"].get("flexible_spec", []) for i in b.get("interests", [])]
        print(f"== {cid} {cname}\n   ad set {asid} {aname} end_time={r.get('end_time')} status={r.get('status')}"
              f"\n   interests (read back) {names}\n   age {r['targeting'].get('age_min')}-{r['targeting'].get('age_max')}"
              f" geo {json.dumps(r['targeting'].get('geo_locations'), ensure_ascii=False)[:300]}\n   ads {ads}", flush=True)
        out.append({"campaign": cid, "adset": asid, "ads": ads})
    print("IDS " + json.dumps(out, ensure_ascii=False))
    print("DONE")


if __name__ == "__main__":
    main()
