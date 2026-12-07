"""East+Midwest 12/9 live — scale-up builds (operator 2026-12-07: 「現在 cpl 便宜，尽可能 scale」,
「建新广告 也可以，加预算也可以」). Two more CBO 1-1-3 campaigns on proven parts only, RM100/day each:

  E  US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Food兴趣 | 12/9 scale
     = campaign A (Food兴趣, CPL ~RM49, result rate top of its cohort) moved to the EM geo: interests /
     age / placements cloned 1:1 from A's ad set; geo, locales and exclusions from the EM Broad A+ 新V5
     ad set (7 states + Ontario, no TX/IL). Ads: A's three — 林書豪 + 15歲 + Video 7 MC.
  F  US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Business & Industry | 林書豪+15歲+新V6 | 12/9 scale
     = campaign B's audience (CPL ~RM42, cheapest this week) with the other winning videos.
     Targeting cloned 1:1 from B's ad set. Ads: 林書豪 + 15歲 + 新V6.
  * OUTCOME_SALES, campaign budget RM100/day, Highest volume; pixel CompleteRegistration.
  * Creatives: the exact creatives already running on those ads (copy already approved).
  * NO end_time. Built PAUSED (operator checks WhatsApp + strategy type by hand). Idempotent by name.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_em_ab_nov as em  # noqa: E402
from build_em_dec9_cbo import clean, strip_flex  # noqa: E402
from build_west_ab_nov import throttle_tolerant  # noqa: E402

from adbot.commands import graph_client  # noqa: E402
from adbot.settings import load_settings  # noqa: E402

ACCT = em.ACCT
DAILY = 10000
PROMO = {"pixel_id": em.PIXEL_ID, "custom_event_type": "COMPLETE_REGISTRATION"}

ADS = {"林書豪": "120254483493750558", "15歲": "120254483492810558", "V7MC": "120254483493500558",
       "新V6": "120255769891890558"}
GEO_SRC = "120255769888460558"   # EM Broad A+ 新V5 (7州+Ontario)
FOOD_SRC = "120254483484520558"  # A — Food兴趣 ad set
BI_SRC = "120256164341250558"    # B — 州级 B&I ad set

BUILD = [
    ("US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Food兴趣 | 12/9 scale",
     "Food兴趣 | 7州+Ontario | 林書豪+15歲+V7MC", "food", ["林書豪", "15歲", "V7MC"]),
    ("US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Business & Industry | 林書豪+15歲+新V6 | 12/9 scale",
     "Business & Industry | 7州+Ontario | 林書豪+15歲+新V6", "bi", ["林書豪", "15歲", "新V6"]),
]


def main() -> None:
    g = throttle_tolerant(graph_client(load_settings()))
    cre = {}
    for k, ad in ADS.items():
        r = g._request("GET", ad, params={"fields": "name,creative{id}"})
        cre[k] = (r["name"], r["creative"]["id"])
        print(f"  {k}: creative {cre[k][1]}  {cre[k][0]}", flush=True)

    geo = g._request("GET", GEO_SRC, params={"fields": "targeting"})["targeting"]
    food = clean(g._request("GET", FOOD_SRC, params={"fields": "targeting"})["targeting"])
    for k in ("geo_locations", "excluded_geo_locations", "locales", "excluded_custom_audiences"):
        food.pop(k, None)
    geo_c = clean({"geo_locations": geo["geo_locations"]})["geo_locations"]
    food["geo_locations"] = geo_c
    if geo.get("excluded_geo_locations"):
        food["excluded_geo_locations"] = geo["excluded_geo_locations"]
    food["locales"] = geo.get("locales", [20, 21, 22])
    food["excluded_custom_audiences"] = ([{"id": str(a["id"])} for a in geo.get("excluded_custom_audiences", [])]
                                         or em.EXCLUDE)
    bi = clean(g._request("GET", BI_SRC, params={"fields": "targeting"})["targeting"])
    targets = {"food": food, "bi": bi}
    for k, t in targets.items():
        print(f"  targeting {k}: {json.dumps(t, ensure_ascii=False)[:900]}", flush=True)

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
    print("IDS " + json.dumps(out, ensure_ascii=False))
    print("DONE")


if __name__ == "__main__":
    main()
