"""East+Midwest — SG/MY videos for the US, 3 CBO campaigns x 3 ads, RM100/day each, 12/31 00:00 MYT.

Operator 2026-12-30 「照三个方案建」 (budget cap: every new campaign / ad set starts at ≤ RM100):
  A 「… | Broad Advantage+ | 新馬 生長板 H3/H5/H13 | 12/31」          Broad, Advantage+ audience ON
  B 「… | Family & Relationships | 新馬 基因 H10/H9/H7 | 12/31」       F&R interests (EM v4/v6 set)
  C 「… | Health & Wellness | 新馬赢家 | 12/31」                       Health and wellness / Fitness and
       wellness / Human nutrition (IDs from adbot-targeting-search) — H15 + MY winners Sinus, 我13歲173
Videos: the 7 new SG/MY hooks from Drive (transcripts checked: no 新馬 / Malaysia mentions); the two MY
winners re-uploaded from the MY ad account's video source. Copy: scripts/data/em_dec31_sgmy_copy.json
(approved openings + the operator's common block, 繁體). Geo / locales / placements from the 7州+Ontario
B&I ad set; age 35–65 (Broad: 25–65 with suggestion 35–65); exclude 15-day registrants + buyers; ad set
start 2026-12-31 00:00 MYT; no end_time; everything PAUSED. Idempotent by name.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_em_dec9_cbo import clean  # noqa: E402
from build_west_ab_nov import throttle_tolerant  # noqa: E402

from adbot.commands import drive_client, graph_client  # noqa: E402
from adbot.settings import load_settings  # noqa: E402

ACCT = "act_921653460987535"
PAGE_ID = "1180683238455992"
PROMO = {"pixel_id": "2035639583602118", "custom_event_type": "COMPLETE_REGISTRATION"}
LINK = "https://kidsgrowthformula.com/us-register"
UTM = "utm_source={{adset.name}}&utm_medium={{placement}}&utm_campaign={{campaign.name}}&utm_content={{ad.name}}"
GEO_SRC = "120256164341250558"
EXCL = [{"id": "120254451454000558"}, {"id": "120256336364620558"}]
START = "2026-12-31T00:00:00+0800"
DAILY = 10000

SRC = {  # ad-name prefix -> ("drive", file id) | ("meta", MY-account video id)
    "新馬 Hook 3": ("drive", "15L4SqjZ4bcxGX0Irsn_HyJ5BnBy20yA5"),
    "新馬 Hook 5": ("drive", "1URWq52UsGWYNjKqxHyDtTzd1hR8QfqkO"),
    "新馬 Hook 13": ("drive", "1ru1ti5--nExmLdrNo5xQd27Qi50Zrlu5"),
    "新馬 Hook 10": ("drive", "1qkea7spZlhp31lkcPZBbIkUTu3PdrxuM"),
    "新馬 Hook 9": ("drive", "18uIaCw5iuJbjOhFc8aAc5Ztidw8DsmXW"),
    "新馬 Hook 7": ("drive", "1V4dDrYBR-VzSX-O8cKy1_9NWn3qVygmO"),
    "新馬 Hook 15": ("drive", "130LvshB15-u9rT9Pt_rWE5P-1c4Fd1Oj"),
    "新馬 Hook Edit 08": ("meta", "1412249231030959"),
    "新馬 Video": ("meta", "2195805324482751"),
}

FR = [{"interests": [{"id": "6002991239659"}, {"id": "6003101323797"}, {"id": "6003232518610"},
                     {"id": "6003409392877"}, {"id": "6003445506042"}, {"id": "6003476182657"},
                     {"id": "6004100985609"}]}]
HW = [{"interests": [{"id": "6003258544357", "name": "Health and wellness (personal care)"},
                     {"id": "6003384248805", "name": "Fitness and wellness (fitness)"},
                     {"id": "6002933862573", "name": "Human nutrition (science)"}]}]

CAMPAIGNS = [
    {"name": "US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Broad Advantage+ | 新馬 生長板 H3/H5/H13 | 12/31",
     "adset": "Broad Advantage+", "aud": "BROAD", "ads": ["新馬 Hook 3", "新馬 Hook 5", "新馬 Hook 13"]},
    {"name": "US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Family & Relationships | 新馬 基因 H10/H9/H7 | 12/31",
     "adset": "Family & Relationships", "aud": "FR", "ads": ["新馬 Hook 10", "新馬 Hook 9", "新馬 Hook 7"]},
    {"name": "US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Health & Wellness | 新馬赢家 | 12/31",
     "adset": "Health & Wellness", "aud": "HW", "ads": ["新馬 Hook 15", "新馬 Hook Edit 08", "新馬 Video"]},
]


def meta_source(g, secret, vid):
    info = g._request("GET", vid, params={"fields": "source,from"})
    if info.get("source"):
        return info["source"]
    page = (info.get("from") or {}).get("id")
    ptok = g._request("GET", page, params={"fields": "access_token"}).get("access_token")
    q = {"fields": "source", "access_token": ptok,
         "appsecret_proof": hmac.new(secret.encode(), ptok.encode(), hashlib.sha256).hexdigest()}
    return json.loads(urllib.request.urlopen(
        "https://graph.facebook.com/v21.0/" + vid + "?" + urllib.parse.urlencode(q)).read())["source"]


def main() -> None:
    s = load_settings()
    g = throttle_tolerant(graph_client(s))
    copy = json.loads((Path(__file__).parent / "data" / "em_dec31_sgmy_copy.json").read_text())
    copy = {c["ad_name"].split("：")[0]: c for c in copy}
    assert set(copy) == set(SRC), copy.keys()

    base = clean(g._request("GET", GEO_SRC, params={"fields": "targeting"})["targeting"])
    for k in ("flexible_spec", "exclusions", "custom_audiences", "age_range"):
        base.pop(k, None)
    base["excluded_custom_audiences"] = EXCL
    targ = {
        "BROAD": dict(base, age_min=25, age_max=65, age_range=[35, 65],
                      targeting_automation={"advantage_audience": 1}),
        "FR": dict(base, age_min=35, age_max=65, flexible_spec=FR, targeting_automation={"advantage_audience": 0}),
        "HW": dict(base, age_min=35, age_max=65, flexible_spec=HW, targeting_automation={"advantage_audience": 0}),
    }

    vids = {r.get("title"): r["id"] for r in g._get_all(f"{ACCT}/advideos", {"fields": "id,title", "limit": 200})}
    camps = {r["name"]: r["id"] for r in g._get_all(f"{ACCT}/campaigns", {"fields": "id,name", "limit": 500})}
    dl = Path("/tmp/em_sgmy")
    dl.mkdir(parents=True, exist_ok=True)
    out = {}
    for c in CAMPAIGNS:
        cid = camps.get(c["name"]) or g.create_campaign(
            ACCT, name=c["name"], objective="OUTCOME_SALES", buying_type="AUCTION", status="PAUSED",
            special_ad_categories=[], daily_budget=DAILY, bid_strategy="LOWEST_COST_WITHOUT_CAP")["id"]
        time.sleep(2)
        have = {r["name"]: r["id"] for r in g._get_all(f"{cid}/adsets", {"fields": "id,name"})}
        asid = have.get(c["adset"]) or g.create_adset(
            ACCT, campaign_id=cid, name=c["adset"], optimization_goal="OFFSITE_CONVERSIONS",
            billing_event="IMPRESSIONS", promoted_object=PROMO, targeting=json.dumps(targ[c["aud"]]),
            start_time=START, status="PAUSED")["id"]
        time.sleep(3)
        have_ads = {r["name"]: r["id"] for r in g._get_all(f"{asid}/ads", {"fields": "id,name"})}
        ads = []
        for key in c["ads"]:
            cp = copy[key]
            name = cp["ad_name"]
            if name in have_ads:
                ads.append(have_ads[name])
                continue
            vid = vids.get(name)
            if not vid:
                kind, ref = SRC[key]
                path = dl / f"{abs(hash(key))}.mp4"
                if kind == "drive":
                    drive_client(s).download_file(ref, path)
                else:
                    urllib.request.urlretrieve(meta_source(g, s.secrets.meta_app_secret, ref), path)
                print(f"  [{key}] downloaded {path.stat().st_size} bytes", flush=True)
                vid = g.upload_video(ACCT, str(path), name)
                path.unlink(missing_ok=True)
                vids[name] = vid
                print(f"  [{key}] uploaded video {vid}", flush=True)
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
            print(f"  [{key}] creative {crid} ad {adid}", flush=True)
            time.sleep(2)
        r = g._request("GET", asid, params={"fields": "start_time,end_time,status,targeting"})
        tt = r.get("targeting", {})
        print(f"== {cid} {c['name']}\n   ad set {asid} {c['adset']} start={r.get('start_time')} "
              f"end={r.get('end_time')} status={r.get('status')}\n   age {tt.get('age_min')}-{tt.get('age_max')} "
              f"automation={tt.get('targeting_automation')} excl={[a.get('id') for a in tt.get('excluded_custom_audiences', [])]}\n"
              f"   flexible_spec={json.dumps(tt.get('flexible_spec'), ensure_ascii=False)[:400]}\n   ads {ads}", flush=True)
        out[c["name"]] = {"campaign": cid, "adset": asid, "ads": ads}
    print("IDS " + json.dumps(out, ensure_ascii=False))
    print("DONE")


if __name__ == "__main__":
    main()
