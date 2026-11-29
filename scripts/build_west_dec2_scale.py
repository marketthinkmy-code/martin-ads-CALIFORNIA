"""US West 12/2 live — scale-up to RM5,000 conversion spend (operator 2026-11-29:
「我要花到至少 5000 预算」 / 「撇开 engagement 广告，我要总花费预算去到 5000」).

Builds, all PAUSED, idempotent by name:
  1. Campaign "US West | 州级 | Broad A+ CBO 放量 | 12/2 live" — OUTCOME_SALES, campaign budget
     RM520/day (CBO), no spend cap; 1 ad set with exactly the Broad A+ targeting (CA+WA, Chinese,
     age 25–65 suggested 35–65, Advantage+ audience ON, registrants/paid lists excluded) × 3 ads
     新V5 / 新V6 / 新馬 V7 (existing creatives) so Meta allocates between them.
  2. In the interest × V1 campaign: "Business & Industry | 州级 CA+WA | 新V6" (RM50/day) and
     "Parents 13-17 + Engaged | 州级 CA+WA | 新V6" (RM50/day; audience cloned from the historic
     "Parents with Kids 13-17" ad set), age 35–65, Advantage+ audience OFF, no Audience Network.
All ad sets end 12/3 09:00 +0800.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_west_ab_nov as west  # noqa: E402
from build_west_ab_nov import throttle_tolerant  # noqa: E402
from build_west_dec2 import targeting as broad_targeting  # noqa: E402

from adbot.commands import graph_client  # noqa: E402
from adbot.settings import load_settings  # noqa: E402

ACCT = west.ACCT
END_TIME = "2026-12-03T09:00:00+0800"
INTEREST_CAMPAIGN = "120249371380290259"
CBO_NAME = "US West | 州级 | Broad A+ CBO 放量 | 12/2 live"
CBO_DAILY = 52000                                      # RM520/day
V5 = ("Video 5：飯桌生活細節場景", "2345501816295894")
V6 = ("Video 6：具體數字目標", "1462768695231750")
V7 = ("新馬 Video 7：14歲了，還有機會長高嗎", "1178236997968310")
NEW_ADSETS = [  # (name, historic ad set to clone flexible_spec from, ad)
    ("Business & Industry | 州级 CA+WA | 新V6", "120235284014140259", V6),
    ("Parents 13-17 + Engaged | 州级 CA+WA | 新V6", "120223967603420259", V6),
]
PROMO = {"pixel_id": west.PIXEL_ID, "custom_event_type": "COMPLETE_REGISTRATION"}


def strip(flex):
    out = []
    for block in flex:
        nb = {k: [{"id": str(i["id"])} for i in v if isinstance(i, dict) and i.get("id")]
              for k, v in block.items() if isinstance(v, list)}
        nb = {k: v for k, v in nb.items() if v}
        if nb:
            out.append(nb)
    return out


def ensure_ads(g, asid, ads):
    have = {r["name"] for r in g._get_all(f"{asid}/ads", {"fields": "id,name"})}
    for name, crid in ads:
        if name in have:
            continue
        adid = g.create_ad(ACCT, name=name, adset_id=asid, creative={"creative_id": crid}, status="PAUSED")["id"]
        print(f"    ad {adid} {name}", flush=True)
        time.sleep(3)


def main() -> None:
    g = throttle_tolerant(graph_client(load_settings()))
    camps = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/campaigns", {"fields": "id,name", "limit": 500})}
    cid = camps.get(CBO_NAME) or g.create_campaign(
        ACCT, name=CBO_NAME, objective="OUTCOME_SALES", buying_type="AUCTION", status="PAUSED",
        special_ad_categories=[], daily_budget=CBO_DAILY, bid_strategy="LOWEST_COST_WITHOUT_CAP")["id"]
    print(f"== campaign {cid} {CBO_NAME} ==", flush=True)
    aname = "Broad A+ | 州级 CA+WA | V5+V6+V7"
    have = {r["name"]: r["id"] for r in g._get_all(f"{cid}/adsets", {"fields": "id,name"})}
    # operator 2026-11-29 「去掉」: no Audience Network — FB / IG / WhatsApp / Threads only
    cbo_tgt = dict(broad_targeting(), publisher_platforms=["facebook", "instagram", "whatsapp", "threads"])
    asid = have.get(aname)
    if asid:
        g._request("POST", asid, data={"targeting": json.dumps(cbo_tgt)})
        print(f"  ad set {asid} targeting updated (no Audience Network)", flush=True)
    else:
        asid = g.create_adset(
            ACCT, campaign_id=cid, name=aname, end_time=END_TIME, optimization_goal="OFFSITE_CONVERSIONS",
            billing_event="IMPRESSIONS", promoted_object=PROMO, targeting=cbo_tgt, status="PAUSED")["id"]
    t = g._request("GET", asid, params={"fields": "targeting"})["targeting"]
    print(f"  ad set {asid} {aname} platforms {t.get('publisher_platforms')} adv {t.get('targeting_automation')}", flush=True)
    time.sleep(3)
    ensure_ads(g, asid, [V5, V6, V7])

    have = {r["name"]: r["id"] for r in g._get_all(f"{INTEREST_CAMPAIGN}/adsets", {"fields": "id,name"})}
    for name, src, ad in NEW_ADSETS:
        raw = g._request("GET", src, params={"fields": "targeting"})["targeting"].get("flexible_spec", [])
        flex = strip(raw)
        print(f"  source {src} flexible_spec: {json.dumps(flex)[:400]}", flush=True)
        tgt = {"geo_locations": {"regions": west.RESOLVED_STATES, "location_types": ["home", "recent"]},
               "locales": [20, 21, 22], "excluded_custom_audiences": west.EXCLUDE,
               "age_min": 35, "age_max": 65, "targeting_automation": {"advantage_audience": 0},
               "flexible_spec": flex,
               "publisher_platforms": ["facebook", "instagram", "whatsapp", "threads"]}
        a = have.get(name) or g.create_adset(
            ACCT, campaign_id=INTEREST_CAMPAIGN, name=name, daily_budget=5000, end_time=END_TIME,
            bid_strategy="LOWEST_COST_WITHOUT_CAP", optimization_goal="OFFSITE_CONVERSIONS",
            billing_event="IMPRESSIONS", promoted_object=PROMO, targeting=tgt, status="PAUSED")["id"]
        print(f"  ad set {a} {name}", flush=True)
        time.sleep(3)
        ensure_ads(g, a, [ad])
    print("DONE")


if __name__ == "__main__":
    main()
