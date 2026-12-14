"""East+Midwest 12/16 live — 财富兴趣 CBO 1-1-5 (operator 2026-12-14: 「1-1-5 财富 keywords no advantage+ 35-60
你 pick 变现最好的 5 个广告内容 受众 keywords 看我截图」).

  US East+Midwest | 财富兴趣 | CBO 1-1-5 | 12/16   RM100/day
  Ad set: 7州+Ontario (geo / locales / placements from campaign B's ad set), age 35–60, Advantage+ audience OFF.
  Detailed targeting, one OR group (as in the operator's screenshot), IDs verified via adbot-targeting-search:
    interests First-class travel 6003076027139 · Wealth management (banking) 6003484864669 ·
              Investor (investing) 6003587074473 · portfolio (finance) 6003686523238 ·
              High-net-worth individual 6007695620311
    behaviors Engaged shoppers 6071631541183
  Exclude the 15-day registrants and the paid-student list (buyers).
  5 creatives = best US paid-sales creatives that exist in this account, 林書豪 excluded (operator rule 12/13):
    Video 1 华人孩子（双语）(32 US sales) · Video 3 孩子要長到175以上（双语）(4) · Video 4 吃饭喝水，咬咬吞（双语）(4)
    · Video: 15-16-17歲孩子 (2, both EM) · Video: 孩子160有機會突破175嗎 (2)
  Creatives reused as-is (link kidsgrowthformula.com/us-register) — never edited. OUTCOME_SALES, Highest volume,
  pixel CompleteRegistration. NO end_time. Built PAUSED (operator sets strategy type). Idempotent by name.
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

ADS = ["120255680363530558",   # Video 1：华人孩子在美国很难长高（双语）
       "120255680364640558",   # Video 3：孩子要長到175以上（双语）
       "120255680366390558",   # Video 4：吃饭喝水，咬咬吞（双语）
       "120254427884230558",   # Video: 15-16-17歲孩子
       "120254413380670558"]   # Video: 孩子160有機會突破175嗎

FLEX = [{"interests": [{"id": "6003076027139", "name": "First-class travel (travel and tourism business)"},
                       {"id": "6003484864669", "name": "Wealth management (banking)"},
                       {"id": "6003587074473", "name": "Investor (investing)"},
                       {"id": "6003686523238", "name": "portfolio (finance)"},
                       {"id": "6007695620311", "name": "High-net-worth individual (business and finance)"}],
         "behaviors": [{"id": "6071631541183", "name": "Engaged shoppers"}]}]

CNAME = "US East+Midwest | 财富兴趣 | CBO 1-1-5 | 12/16"
ANAME = "财富兴趣 35–60 7州+Ontario | 华人孩子+175+咬咬吞+15-16-17+160破175"
DAILY = 10000


def main() -> None:
    g = throttle_tolerant(graph_client(load_settings()))
    cre = []
    for ad in ADS:
        r = g._request("GET", ad, params={"fields": "name,creative{id}"})
        cre.append((r["name"], r["creative"]["id"]))
        print(f"  creative {r['creative']['id']}  {r['name']}", flush=True)

    t = clean(g._request("GET", BI_SRC, params={"fields": "targeting"})["targeting"])
    t.pop("flexible_spec", None)
    t["flexible_spec"] = FLEX
    t["excluded_custom_audiences"] = EXCL
    t["age_min"], t["age_max"] = 35, 60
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
