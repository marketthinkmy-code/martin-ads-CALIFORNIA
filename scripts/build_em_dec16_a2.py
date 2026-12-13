"""East+Midwest 12/16 live — A2, a parallel copy of campaign A (operator 2026-12-13: 「A 加到 RM144，A2 也建」).

  A2  US East-Midwest | Food兴趣 | CBO 1-1-3 | A2 copy | 12/16
      = campaign A's ad set targeting cloned 1:1 (Food interests, IL/MA/NJ/NY/TX/Ontario, age, placements,
        Advantage+ audience as in A) and A's three live ads with the exact creatives they run now
        (林書豪 + 15歲 + V7 MC), so no creative edit is needed (an edit made the 林書豪 copies in L/W get rejected).
  * OUTCOME_SALES, campaign budget RM100/day, Highest volume; pixel CompleteRegistration.
  * NO end_time. Built PAUSED (operator sets strategy type; leave the creatives as they are). Idempotent by name.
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
DAILY = 10000
PROMO = {"pixel_id": em.PIXEL_ID, "custom_event_type": "COMPLETE_REGISTRATION"}
FOOD_SRC = "120254483484520558"  # A — Food兴趣 ad set
ADS = ["120254483493750558", "120254483492810558", "120254483493500558"]  # A: 林書豪, 15歲, V7 MC
CAMP = "US East-Midwest | Food兴趣 | CBO 1-1-3 | A2 copy | 12/16"
ASET = "Food兴趣 | A geo | 林書豪+15歲+V7MC (A2)"


def main() -> None:
    g = throttle_tolerant(graph_client(load_settings()))
    cre = []
    for ad in ADS:
        r = g._request("GET", ad, params={"fields": "name,creative{id}"})
        cre.append((r["name"], r["creative"]["id"]))
        print(f"  {ad}: creative {r['creative']['id']}  {r['name']}", flush=True)
    targ = clean(g._request("GET", FOOD_SRC, params={"fields": "targeting"})["targeting"])
    print(f"  targeting: {json.dumps(targ, ensure_ascii=False)[:900]}", flush=True)

    camps = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/campaigns", {"fields": "id,name", "limit": 500})}
    cid = camps.get(CAMP) or g.create_campaign(
        ACCT, name=CAMP, objective="OUTCOME_SALES", buying_type="AUCTION", status="PAUSED",
        special_ad_categories=[], daily_budget=DAILY, bid_strategy="LOWEST_COST_WITHOUT_CAP")["id"]
    time.sleep(2)
    have = {r["name"]: r["id"] for r in g._get_all(f"{cid}/adsets", {"fields": "id,name"})}
    asid = have.get(ASET) or g.create_adset(
        ACCT, campaign_id=cid, name=ASET, optimization_goal="OFFSITE_CONVERSIONS",
        billing_event="IMPRESSIONS", promoted_object=PROMO, targeting=json.dumps(targ), status="PAUSED")["id"]
    time.sleep(3)
    have_ads = {r["name"]: r["id"] for r in g._get_all(f"{asid}/ads", {"fields": "id,name"})}
    ads = []
    for name, crid in cre:
        adid = have_ads.get(name) or g.create_ad(ACCT, name=name, adset_id=asid,
                                                 creative={"creative_id": crid}, status="PAUSED")["id"]
        ads.append(adid)
        time.sleep(2)
    r = g._request("GET", asid, params={"fields": "end_time,status"})
    print(f"== {cid} {CAMP}\n   ad set {asid} {ASET} end_time={r.get('end_time')} status={r.get('status')}\n   ads {ads}")
    print("IDS " + json.dumps({"campaign": cid, "adset": asid, "ads": ads}))
    print("DONE")


if __name__ == "__main__":
    main()
