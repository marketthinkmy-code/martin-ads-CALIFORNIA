"""East+Midwest 12/16 live — Food兴趣 × 13–17岁孩子父母 CBO 1-1-3 (operator 2026-12-16 MYT ~09:30: 「可以 建 现在」).

  US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Food兴趣 × 13–17岁孩子父母 | 12/16   RM100/day
  Ad set: 7州+Ontario (geo / locales / placements from the B&I ad set), age 35–55, Advantage+ audience OFF.
  Detailed targeting = Food & Drink / Bread / Milk interests (flexible_spec copied from the Food 1-1-4 ad set)
  AND family_statuses Parents with teenagers (aged 13-17) 6023005681983 (verified via adbot-targeting-search).
  Why: every US buyer's child is 10+; CA's 「Parents match milk & bread ｜ 35-55」 (food interest AND parents) sold.
  Exclude the 15-day registrants and the paid-student list (buyers).
  3 creatives, approved, aimed at older kids, no 林書豪 (operator rule 12/13):
    Video: 15-16-17歲孩子 (2 EM sales) · Video: 孩子15歲以上還有機會長高嗎? (1 sale) · Video 6：具體數字目標 (新V6, RM615/9 since 11/26)
  Creatives reused as-is — never edited. OUTCOME_SALES, Highest volume, pixel CompleteRegistration.
  NO end_time. Built PAUSED (operator sets strategy type). Idempotent by name.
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
PROMO = {"pixel_id": em.PIXEL_ID, "custom_event_type": "COMPLETE_REGISTRATION"}
BI_SRC = "120256164341250558"   # B — 州级 B&I ad set (geo / locales / placements template)
EXCL = [{"id": "120254451454000558"},   # [美東美中 US] 15days complete registration
        {"id": "120256336364620558"}]   # EM US PAID STUDENTS (buyers)

FOOD_SRC = "120254483484520558"  # Food 1-1-4 ad set (interest flexible_spec template)
ADS = ["120254427884230558",   # Video: 15-16-17歲孩子
       "120254483492810558",   # Video: 孩子15歲以上還有機會長高嗎?
       "120255769891890558"]   # Video 6：具體數字目標 (新V6)

PARENTS = {"family_statuses": [{"id": "6023005681983", "name": "Parents with teenagers (aged 13-17)"}]}

CNAME = "US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Food兴趣 × 13–17岁孩子父母 | 12/16"
ANAME = "Food兴趣 × 13–17岁孩子父母 35–55 7州+Ontario | 15-16-17+15歲+新V6"
DAILY = 10000


def main() -> None:
    g = throttle_tolerant(graph_client(load_settings()))
    cre = []
    for ad in ADS:
        r = g._request("GET", ad, params={"fields": "name,creative{id}"})
        cre.append((r["name"], r["creative"]["id"]))
        print(f"  creative {r['creative']['id']}  {r['name']}", flush=True)

    t = clean(g._request("GET", BI_SRC, params={"fields": "targeting"})["targeting"])
    food = g._request("GET", FOOD_SRC, params={"fields": "targeting"})["targeting"].get("flexible_spec") or []
    food = [{k: v for k, v in grp.items() if k in ("interests", "behaviors")} for grp in food]
    food = [grp for grp in food if grp]
    if not food:
        raise SystemExit("Food ad set has no interest flexible_spec")
    print(f"  food flex from {FOOD_SRC}: {json.dumps(food, ensure_ascii=False)}", flush=True)
    t.pop("flexible_spec", None)
    t["flexible_spec"] = food + [PARENTS]
    t["excluded_custom_audiences"] = EXCL
    t["age_min"], t["age_max"] = 35, 55
    t["targeting_automation"] = {"advantage_audience": 0}
    print(f"  targeting: {json.dumps(t, ensure_ascii=False)[:900]}", flush=True)

    camps = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/campaigns", {"fields": "id,name", "limit": 500})}
    cid = camps.get(CNAME) or g.create_campaign(
        ACCT, name=CNAME, objective="OUTCOME_SALES", buying_type="AUCTION", status="PAUSED",
        special_ad_categories=[], daily_budget=DAILY, bid_strategy="LOWEST_COST_WITHOUT_CAP")["id"]
    time.sleep(2)
    have = {r["name"]: r["id"] for r in g._get_all(f"{cid}/adsets", {"fields": "id,name"})}
    asid = have.get(ANAME) or g.create_adset(
        ACCT, campaign_id=cid, name=ANAME, optimization_goal="OFFSITE_CONVERSIONS",
        billing_event="IMPRESSIONS", promoted_object=PROMO, targeting=json.dumps(t), status="PAUSED")["id"]
    time.sleep(3)
    have_ads = {r["name"]: r["id"] for r in g._get_all(f"{asid}/ads", {"fields": "id,name"})}
    ads = []
    for name, crid in cre:
        adid = have_ads.get(name) or g.create_ad(ACCT, name=name, adset_id=asid,
                                                 creative={"creative_id": crid}, status="PAUSED")["id"]
        ads.append(adid)
        time.sleep(2)
    r = g._request("GET", asid, params={"fields": "end_time,status,targeting"})
    tt = r.get("targeting", {})
    print(f"== {cid} {CNAME}\n   ad set {asid} {ANAME} end_time={r.get('end_time')} status={r.get('status')}"
          f"\n   age {tt.get('age_min')}-{tt.get('age_max')} automation={tt.get('targeting_automation')}"
          f"\n   flexible_spec={json.dumps(tt.get('flexible_spec'), ensure_ascii=False)}\n   ads {ads}", flush=True)
    print("IDS " + json.dumps({"campaign": cid, "adset": asid, "ads": ads}))
    print("DONE")


if __name__ == "__main__":
    main()
