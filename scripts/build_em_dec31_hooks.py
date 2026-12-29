"""East+Midwest — 6 new hook videos, 2 CBO campaigns x 3 ads, scheduled 2026-12-31 00:00 MYT.

Operator 2026-12-29 (「照繁體版本建」):
  US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Food & Drink + Bread + Milk | Hook 1–3 | 12/31
      ad set 「Food & Drink + Bread + Milk」  -> Hook 1, 2, 3
  US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Parents 3-17 + Engaged | Hook 4–6 | 12/31
      ad set 「Parents 3-17 + Engaged」       -> Hook 4, 5, 6
  RM100/day each (CBO). Geo / locales / placements from the 7州+Ontario B&I ad set; age 35–65;
  Advantage+ audience OFF; exclude 15-day registrants + paid buyers. Food interests copied live
  from the Food 1-1-4 ad set; Parents 3-17 + Engaged = the spec used in build_em_ab_nov.py.
  Videos from the operator's Drive folder (马丁 US H1#–H6#), copy in scripts/data/em_dec31_copy.json
  (approved 繁體 text). Ad set start_time 2026-12-31 00:00 MYT, NO end_time. Everything built
  PAUSED (operator sets the strategy type and switches on). Idempotent by name.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_em_dec9_cbo import clean  # noqa: E402
from build_west_ab_nov import throttle_tolerant  # noqa: E402

from adbot.commands import drive_client, graph_client  # noqa: E402
from adbot.settings import load_settings  # noqa: E402

ACCT = "act_921653460987535"
PAGE_ID = "1180683238455992"
PIXEL_ID = "2035639583602118"
PROMO = {"pixel_id": PIXEL_ID, "custom_event_type": "COMPLETE_REGISTRATION"}
LINK = "https://kidsgrowthformula.com/us-register"
UTM = "utm_source={{adset.name}}&utm_medium={{placement}}&utm_campaign={{campaign.name}}&utm_content={{ad.name}}"
GEO_SRC = "120256164341250558"   # 州级 7州+Ontario B&I ad set (geo / locales / placements)
FOOD_SRC = "120254483484520558"  # Food 1-1-4 ad set (Food & Drink / Bread / Milk interests)
EXCL = [{"id": "120254451454000558"},   # [美東美中 US] 15days complete registration
        {"id": "120256336364620558"}]   # EM US PAID STUDENTS (buyers)
START = "2026-12-31T00:00:00+0800"
DAILY = 10000

DRIVE = {"Hook 1": "13UH-BLUQRqHQpwl3d5R4IJGPxf0TA8GJ",   # 马丁 US H1#
         "Hook 2": "1dKoHPTtUohiySZTJH8SGxrkh1ACpRJLJ",   # 马丁US H2#
         "Hook 3": "1QeyRTSn99dgHsmEJuW7JfP1xZ63iptaG",   # 马丁 US H3#
         "Hook 4": "1o54-jVDyD5lkJluQcNObP6KiThIQB0AO",   # 马丁 USH4#
         "Hook 5": "1R6hKzHMOJZZXhAAMawWOvzt3YJ37XYAo",   # 马丁 USH5#
         "Hook 6": "1tq8mrtXM0h-ZLTogRJvwmCrGTr7jdpn3"}   # 马丁 USH6#

PARENTS_FLEX = [{"interests": [{"id": "6003263791114"}, {"id": "6003346592981"}],
                 "behaviors": [{"id": "6071631541183"}],
                 "family_statuses": [{"id": "6023005529383"}, {"id": "6023005570783"},
                                     {"id": "6023005681983"}, {"id": "6023080302983"}]}]

CAMPAIGNS = [
    {"name": "US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Food & Drink + Bread + Milk | Hook 1–3 | 12/31",
     "adset": "Food & Drink + Bread + Milk", "flex": "FOOD", "hooks": ["Hook 1", "Hook 2", "Hook 3"]},
    {"name": "US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Parents 3-17 + Engaged | Hook 4–6 | 12/31",
     "adset": "Parents 3-17 + Engaged", "flex": "PARENTS", "hooks": ["Hook 4", "Hook 5", "Hook 6"]},
]


def main() -> None:
    s = load_settings()
    g = throttle_tolerant(graph_client(s))
    copy = {c["ad_name"].split("：")[0]: c
            for c in json.loads((Path(__file__).parent / "data" / "em_dec31_copy.json").read_text())}
    assert set(copy) == set(DRIVE), copy.keys()

    base = clean(g._request("GET", GEO_SRC, params={"fields": "targeting"})["targeting"])
    for k in ("flexible_spec", "exclusions", "custom_audiences"):
        base.pop(k, None)
    base["excluded_custom_audiences"] = EXCL
    base["age_min"], base["age_max"] = 35, 65
    base.pop("age_range", None)
    base["targeting_automation"] = {"advantage_audience": 0}
    food = g._request("GET", FOOD_SRC, params={"fields": "targeting"})["targeting"].get("flexible_spec") or []
    food = [{k: v for k, v in grp.items() if k in ("interests", "behaviors")} for grp in food]
    food = [grp for grp in food if grp]
    if not food:
        raise SystemExit("Food ad set has no interest flexible_spec")
    flexes = {"FOOD": food, "PARENTS": PARENTS_FLEX}

    vids = {r.get("title"): r["id"] for r in g._get_all(f"{ACCT}/advideos", {"fields": "id,title", "limit": 200})}
    camps = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/campaigns", {"fields": "id,name", "limit": 500})}
    dl = Path("/tmp/em_dec31")
    dl.mkdir(parents=True, exist_ok=True)
    out = {}
    for c in CAMPAIGNS:
        cid = camps.get(c["name"]) or g.create_campaign(
            ACCT, name=c["name"], objective="OUTCOME_SALES", buying_type="AUCTION", status="PAUSED",
            special_ad_categories=[], daily_budget=DAILY, bid_strategy="LOWEST_COST_WITHOUT_CAP")["id"]
        time.sleep(2)
        t = dict(base, flexible_spec=flexes[c["flex"]])
        have = {r["name"]: r["id"] for r in g._get_all(f"{cid}/adsets", {"fields": "id,name"})}
        asid = have.get(c["adset"]) or g.create_adset(
            ACCT, campaign_id=cid, name=c["adset"], optimization_goal="OFFSITE_CONVERSIONS",
            billing_event="IMPRESSIONS", promoted_object=PROMO, targeting=json.dumps(t),
            start_time=START, status="PAUSED")["id"]
        time.sleep(3)
        have_ads = {r["name"]: r["id"] for r in g._get_all(f"{asid}/ads", {"fields": "id,name"})}
        ads = []
        for h in c["hooks"]:
            cp = copy[h]
            name = cp["ad_name"]
            if name in have_ads:
                ads.append(have_ads[name])
                continue
            vid = vids.get(name)
            if not vid:
                path = dl / f"{h.replace(' ', '')}.mp4"
                drive_client(s).download_file(DRIVE[h], path)
                print(f"  [{h}] downloaded {path.stat().st_size} bytes", flush=True)
                vid = g.upload_video(ACCT, str(path), name)
                path.unlink(missing_ok=True)
                vids[name] = vid
                print(f"  [{h}] uploaded video {vid}", flush=True)
            vd = {"video_id": vid, "title": cp["title"], "message": cp["body"],
                  "call_to_action": {"type": "LEARN_MORE", "value": {"link": LINK}}}
            thumb = g.get_video_thumbnail(vid)
            if thumb:
                vd["image_url"] = thumb
            crid = g.create_adcreative(ACCT, name=name,
                                       object_story_spec={"page_id": PAGE_ID, "video_data": vd},
                                       url_tags=UTM)["id"]
            adid = g.create_ad(ACCT, name=name, adset_id=asid,
                               creative={"creative_id": crid}, status="PAUSED")["id"]
            ads.append(adid)
            print(f"  [{h}] creative {crid} ad {adid}", flush=True)
            time.sleep(2)
        r = g._request("GET", asid, params={"fields": "start_time,end_time,status,targeting"})
        tt = r.get("targeting", {})
        print(f"== {cid} {c['name']}\n   ad set {asid} {c['adset']} start={r.get('start_time')} "
              f"end={r.get('end_time')} status={r.get('status')}\n   age {tt.get('age_min')}-{tt.get('age_max')} "
              f"automation={tt.get('targeting_automation')} excl={tt.get('excluded_custom_audiences')}\n"
              f"   flexible_spec={json.dumps(tt.get('flexible_spec'), ensure_ascii=False)[:600]}\n   ads {ads}",
              flush=True)
        out[c["name"]] = {"campaign": cid, "adset": asid, "ads": ads}
    print("IDS " + json.dumps(out, ensure_ascii=False))
    print("DONE")


if __name__ == "__main__":
    main()
