"""East+Midwest 12/16 live — three new-type campaigns (operator 2026-12-13: 「全新的 跳脱框框的」 → 「都要 123」,
「不要再用林书豪广告了」 — no 林書豪 creative in any of them).

  R1  US East+Midwest | 再营销 暖受众 | CBO 1-1-3 | 12/16
      audiences: [EM] 报名页访客 30天 (website, kidsgrowthformula URLs) + [EM] FB专页+IG 互动 60天 (engagement)
      × 新V6 + 华人孩子（双语）+ V7 MC — RM60/day
  R2  US East+Midwest | 再邀请 过去报名者 16–90天 | CBO 1-1-3 | 12/16
      audience: [EM] 过去报名者 90天 (CompleteRegistration) minus the 15-day registrants (existing exclusion)
      × 15歲 + 新V6 + V7 MC — RM50/day
  R3  US East+Midwest | Advantage+ 全自动受众 | CBO 1-1-3 | 12/16
      no interests, Advantage+ audience ON, 7州+Ontario, Chinese locales, age 25+
      × 新V6 + 华人孩子（双语）+ 新馬V7 — RM100/day
  All: geo / locales / placements from campaign B's ad set (7州+Ontario); exclude the 15-day registrants and the
  paid-student list (buyers). OUTCOME_SALES, Highest volume, pixel CompleteRegistration. Creatives = the ones already
  running in this account (approved copy) — do NOT edit them (an edit got the L/W copies rejected).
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

AUD_VISIT = "120256348567550558"    # [EM] 报名页访客 30天
AUD_ENGAGE = "120256348567820558"   # [EM] FB专页+IG 互动 60天
AUD_REG90 = "120256348568050558"    # [EM] 过去报名者 90天
EXCL = [{"id": "120254451454000558"},   # [美東美中 US] 15days complete registration
        {"id": "120256336364620558"}]   # EM US PAID STUDENTS (buyers)

ADS = {"新V6": "120255769891890558", "华人孩子": "120255680363530558", "V7MC": "120254483493500558",
       "15歲": "120254483492810558", "新馬V7": "120256164342220558"}

BUILD = [
    ("US East+Midwest | 再营销 暖受众 | CBO 1-1-3 | 12/16", "暖受众 报名页访客30天+专页IG互动60天 | 新V6+华人孩子+V7MC",
     "warm", ["新V6", "华人孩子", "V7MC"], 6000),
    ("US East+Midwest | 再邀请 过去报名者 16–90天 | CBO 1-1-3 | 12/16", "过去报名者 16–90天 | 15歲+新V6+V7MC",
     "reg", ["15歲", "新V6", "V7MC"], 5000),
    ("US East+Midwest | Advantage+ 全自动受众 | CBO 1-1-3 | 12/16", "Advantage+ 7州+Ontario | 新V6+华人孩子+新馬V7",
     "broad", ["新V6", "华人孩子", "新馬V7"], 10000),
]


def main() -> None:
    g = throttle_tolerant(graph_client(load_settings()))
    cre = {}
    for k, ad in ADS.items():
        r = g._request("GET", ad, params={"fields": "name,creative{id}"})
        cre[k] = (r["name"], r["creative"]["id"])
        print(f"  {k}: creative {cre[k][1]}  {cre[k][0]}", flush=True)

    base = clean(g._request("GET", BI_SRC, params={"fields": "targeting"})["targeting"])
    base.pop("flexible_spec", None)
    base["excluded_custom_audiences"] = EXCL

    warm = dict(base, custom_audiences=[{"id": AUD_VISIT}, {"id": AUD_ENGAGE}],
                targeting_automation={"advantage_audience": 0})
    reg = dict(base, custom_audiences=[{"id": AUD_REG90}], targeting_automation={"advantage_audience": 0})
    broad = dict(base, targeting_automation={"advantage_audience": 1})
    broad["age_min"] = 25
    broad.pop("age_max", None)
    targets = {"warm": warm, "reg": reg, "broad": broad}
    for k, t in targets.items():
        print(f"  targeting {k}: {json.dumps(t, ensure_ascii=False)[:700]}", flush=True)

    camps = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/campaigns", {"fields": "id,name", "limit": 500})}
    out = []
    for cname, aname, tkey, vids, daily in BUILD:
        cid = camps.get(cname) or g.create_campaign(
            ACCT, name=cname, objective="OUTCOME_SALES", buying_type="AUCTION", status="PAUSED",
            special_ad_categories=[], daily_budget=daily, bid_strategy="LOWEST_COST_WITHOUT_CAP")["id"]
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
        print(f"== {cid} {cname}\n   ad set {asid} {aname} end_time={r.get('end_time')} "
              f"status={r.get('status')}\n   ads {ads}", flush=True)
        out.append({"campaign": cid, "adset": asid, "ads": ads})
    print("IDS " + json.dumps(out, ensure_ascii=False))
    print("DONE")


if __name__ == "__main__":
    main()
