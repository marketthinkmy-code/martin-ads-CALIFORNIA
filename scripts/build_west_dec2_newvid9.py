"""US West 12/2 live — 9 CBO campaigns for the new videos (operator 2026-11-30:
「美国新视频 8 支 拆分成 2 campaigns CBO 1-1-4 … 新馬视频 5 支 … CBO 1-1-5」 × Broad A+ /
Family & Relationships / Parent 3-17 + Engaged; 「美西，照你的分组，每个 RM60，現在」).

  * US new videos split by last week's EM results: A = 新V5 / 新V6 / 新V8 / 新V7, B = 新V1–V4.
  * 新馬 5: H1 / V7 / V8 / V9 / V10.
  * 9 campaigns, OUTCOME_SALES, campaign budget (CBO) RM60/day each, Highest volume, no cap;
    1 ad set each (CA+WA, Chinese, registrants/paid lists excluded, FB/IG/WhatsApp/Threads —
    no Audience Network, end 12/3 09:00 +0800):
      Broad A+  — Broad A+ targeting, Advantage+ audience ON (age 25–65, suggested 35–65)
      F&R       — interests cloned from historic F&R ad set, age 35–65, Advantage+ audience OFF
      Parents   — cloned from the 11/6 "Parents 3-17 + Engaged" ad set, age 35–65, Advantage+ OFF
  * Creatives: the latest West creative of each video (12/2 Broad A+ ads, else the 11/9 West
    新影片 campaign); 新馬 H1 / V8 / V9 / V10 never ran in West → uploaded from Drive with the
    approved copy (scripts/newma5_copy.py) and the West /register link.
  * Built PAUSED. Idempotent by name.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_west_ab_nov as west  # noqa: E402
from build_west_ab_nov import throttle_tolerant  # noqa: E402
from build_west_dec2 import new_creative, targeting as broad_targeting  # noqa: E402
import new8_copy  # noqa: E402
import newma5_copy  # noqa: E402

from adbot.commands import graph_client  # noqa: E402
from adbot.settings import load_settings  # noqa: E402

ACCT = west.ACCT
DAILY = 6000                                   # RM60/day per campaign (CBO)
END_TIME = "2026-12-03T09:00:00+0800"
PLATFORMS = ["facebook", "instagram", "whatsapp", "threads"]
PROMO = {"pixel_id": west.PIXEL_ID, "custom_event_type": "COMPLETE_REGISTRATION"}
N8 = {v["n"]: v for v in new8_copy.VIDEOS}
NM = {v["tag"]: v for v in newma5_copy.VIDEOS}

# existing West creatives (latest use first)
US_CREATIVE = {5: "2345501816295894", 6: "1462768695231750", 8: "3019675391707175",
               7: "980614438450276", 1: "2476766812811216", 2: "1865622854854897",
               3: "956677800598513", 4: "1489633119752841"}
NM_CREATIVE = {"V7": "1178236997968310"}       # others are created from Drive

GROUPS = [  # (campaign label, ad set suffix, [(ad name, key)])
    ("美国新视频 A组", "新V5+V6+V8+V7", [("us", 5), ("us", 6), ("us", 8), ("us", 7)]),
    ("美国新视频 B组", "新V1+V2+V3+V4", [("us", 1), ("us", 2), ("us", 3), ("us", 4)]),
    ("新馬 5 支", "新馬 H1+V7+V8+V9+V10", [("nm", "H1"), ("nm", "V7"), ("nm", "V8"), ("nm", "V9"), ("nm", "V10")]),
]
AUDIENCES = [  # (label, historic ad set to clone flexible_spec from, or None for Broad A+)
    ("Broad A+", None),
    ("Family and Relationships", "120235282642840259"),
    ("Parents 3-17 + Engaged", "120249101506230259"),
]


def strip(flex):
    out = []
    for block in flex:
        nb = {k: [{"id": str(i["id"])} for i in v if isinstance(i, dict) and i.get("id")]
              for k, v in block.items() if isinstance(v, list)}
        nb = {k: v for k, v in nb.items() if v}
        if nb:
            out.append(nb)
    return out


def main() -> None:
    s = load_settings()
    g = throttle_tolerant(graph_client(s))

    print("== creatives ==", flush=True)
    creative = {}
    for k, cid in US_CREATIVE.items():
        creative[("us", k)] = (N8[k]["ad_name"], cid)
    for tag in ("H1", "V7", "V8", "V9", "V10"):
        v = NM[tag]
        cid = NM_CREATIVE.get(tag)
        if not cid:
            have = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/adcreatives", {"fields": "id,name", "limit": 500})}
            cid = have.get(v["ad_name"]) if have.get(v["ad_name"]) not in west.STALE_CREATIVES else None
            if not cid:
                cid = new_creative(g, s, v)
                print(f"  新馬 {tag}: new creative {cid}", flush=True)
                NM_CREATIVE[tag] = cid
                time.sleep(3)
        creative[("nm", tag)] = (v["ad_name"], cid)
    for key, (name, cid) in creative.items():
        print(f"  {key}: {cid} {name}", flush=True)

    targets = {}
    for label, src in AUDIENCES:
        if src is None:
            t = dict(broad_targeting())
        else:
            flex = strip(g._request("GET", src, params={"fields": "targeting"})["targeting"].get("flexible_spec", []))
            t = {"geo_locations": {"regions": west.RESOLVED_STATES, "location_types": ["home", "recent"]},
                 "locales": [20, 21, 22], "excluded_custom_audiences": west.EXCLUDE,
                 "age_min": 35, "age_max": 65, "targeting_automation": {"advantage_audience": 0},
                 "flexible_spec": flex}
        t["publisher_platforms"] = PLATFORMS
        targets[label] = t

    camps = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/campaigns", {"fields": "id,name", "limit": 500})}
    out = []
    for glabel, suffix, items in GROUPS:
        for alabel, _ in AUDIENCES:
            cname = f"US West | 州级 | CBO 1-1-{len(items)} | {glabel} | {alabel} | 12/2 live"
            cid = camps.get(cname) or g.create_campaign(
                ACCT, name=cname, objective="OUTCOME_SALES", buying_type="AUCTION", status="PAUSED",
                special_ad_categories=[], daily_budget=DAILY, bid_strategy="LOWEST_COST_WITHOUT_CAP")["id"]
            time.sleep(2)
            aname = f"{alabel} | 州级 CA+WA | {suffix}"
            have = {r["name"]: r["id"] for r in g._get_all(f"{cid}/adsets", {"fields": "id,name"})}
            asid = have.get(aname) or g.create_adset(
                ACCT, campaign_id=cid, name=aname, end_time=END_TIME, optimization_goal="OFFSITE_CONVERSIONS",
                billing_event="IMPRESSIONS", promoted_object=PROMO, targeting=targets[alabel], status="PAUSED")["id"]
            time.sleep(3)
            have_ads = {r["name"]: r["id"] for r in g._get_all(f"{asid}/ads", {"fields": "id,name"})}
            ads = []
            for key in items:
                name, crid = creative[key]
                adid = have_ads.get(name) or g.create_ad(ACCT, name=name, adset_id=asid,
                                                         creative={"creative_id": crid}, status="PAUSED")["id"]
                ads.append(adid)
                time.sleep(2)
            print(f"== {cid} {cname}\n   ad set {asid} {aname}\n   ads {ads}", flush=True)
            out.append({"campaign": cid, "adset": asid, "ads": ads})
    print("IDS " + json.dumps(out))
    print("DONE")


if __name__ == "__main__":
    main()
