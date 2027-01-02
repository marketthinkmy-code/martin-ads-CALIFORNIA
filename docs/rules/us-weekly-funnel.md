# US weekly funnel — operating rules (decided 2026-11-04)

Source plan: Google Doc "US 2days funnel" (北美华人孩子长高突围营). Earlier East+Midwest
history: docs/handoff/east-midwest-session.md. Where they conflict, this file wins.

## Live schedule (operator, 2026-11-12) — Wednesdays 8–10 PM local, West / East alternating
| # | US date | MYT | Side | Owner |
|---|---|---|---|---|
| 1 | 2026-11-11 | 11/12 12:00 | West | Qing |
| 2 | 2026-11-18 | 11/19 09:00 | East | Shirley |
| 3 | 2026-12-02 | 12/3 12:00 | West | Qing |
| 4 | 2026-12-09 | 12/10 09:00 | East | Shirley |
| 5 | 2026-12-16 | 12/17 12:00 | West | Qing |
| 6 | 2026-12-23 | 12/24 09:00 | East | Shirley |
| 7 | 2027-01-06 | 1/7 12:00 | West | Qing |
| 8 | 2027-01-13 | 1/14 09:00 | East | Shirley |
| 9 | 2027-01-20 | 1/21 12:00 | West | Qing |
| 10 | 2027-02-03 | 2/4 09:00 | East | Shirley |
| 11 | 2027-02-10 | 2/11 12:00 | West | Qing |
| 12 | 2027-02-17 | 2/18 09:00 | East | Shirley |
| 13 | 2027-02-24 | 2/25 12:00 | West | Qing |
**Operator 2026-12-07: 「美西应该不跑了。应该之后都是跑美东美中」** — West ads stop after the 12/2 live
(加州 account stays paused); from now on only East+Midwest (美東美中) runs ads. The West rows (#5, 7, 9, 11,
13) no longer get an ad week.
**Operator 2026-12-08 20:15 MYT: 「每周做」** — EM lives become weekly (every US Wednesday 8 PM EST, next 12/16 =
MYT 12/17 09:00). Ads still pause before each live (MYT Thu 06:00) and come back on for the next week's session
once the registration page points at it. Re-activation time, line-up, week budget and holiday weeks (12/23, 12/30)
to be confirmed with the operator.

No live on 11/25 (Thanksgiving), 12/30 or 1/27 — those weeks have no side to promote, so the
"switch sides every Thursday" rule pauses; confirm each switch-on date with the operator.
Holiday weeks (Thanksgiving 11/26, Christmas Eve 12/24, New Year's Eve 12/31) need extra care
with attendance and ad costs.

## Rotation
- Free live session every **US Wednesday 8:00 PM local**, West and East+Midwest alternating.
- Only one side runs ads at a time. Operator turns the running side OFF on **Malaysia
  Thursday morning** (before the US-Wednesday live), then the other side goes ON, pointing at
  the next week's session.
- Ignore the four-day main-course dates for ad logic.

| | West | East+Midwest |
|---|---|---|
| Ad account | `act_1629566827721449` (加州) | `act_921653460987535` (美東美中) |
| Pixel | `1921735088376759` | `2035639583602118` |
| Landing page | https://kidsgrowthformula.com/register | https://kidsgrowthformula.com/us-register |
| Time zone rule | Pacific (PST) only | Eastern (EST) only |
| Geo | California + Washington + Doc cities (Cupertino, Fremont, Arcadia, Irvine, Walnut, Saratoga, Milpitas, Bellevue, Redmond) | Doc cities (West Windsor, East Brunswick, Princeton, Bayside, Fresh Meadows, Flushing, Lexington, Rockville, Potomac) + Eastern-time Midwest (Michigan, Ohio, Indiana) + Toronto/Ontario |
| Excluded | **Vancouver** (BC is UTC-7 since 2026-03-08, live would be 9 PM) | **Texas, Illinois, Minnesota** (Central time, live would be 7 PM) |

Toronto goes in the normal ad sets — no separate ad set.

## A/B test: state-level vs city-level
- Two campaigns per side, identical except geo.
- Campaign A = whole states/province, **excluding** campaign B's cities so audiences don't overlap.
- Campaign B = the cities (+ radius; Queens neighbourhoods by ZIP).
- Judge on CPL → show-up rate → cost per paid student, over 2–3 rotations, not one.

## Audiences
Test all three: Parents 3-17 + Engaged, Family and Relationships, Broad (Advantage+).

Advantage+ audience (US West build, 2026-11-04, operator's choice — keep as is):
- 城市级 ad sets: Advantage+ audience ON (Meta flagged the audience as too small);
  age_min 25 with 35–65 as a suggestion. Location stays a hard limit, so the 9 cities
  are still the only geo and the 州级 city exclusion still holds.
- 州级 ad sets: Advantage+ audience OFF, age 35–65 fixed.
- Caveat when reading results: 州级 vs 城市级 now differ in geo AND Advantage+.

## Monitoring (US West A/B, confirmed by operator 2026-11-04; revisit later)
Checks at 10:13 / 16:13 / 21:13 MYT, report in 华语. Account rules (config/config.yaml):
CPL line RM85 is advisory only (auto-pause on CPL was turned off 2026-07-24 because it
killed paid winners); CPA target RM1,000, ≤ RM1,300 healthy, > RM1,700 pause candidate,
> RM2,200 with real sales = pause; CPA judged only after 14 days and ≥ RM1,000 spend.

During a one-week test CPA can't be judged, so in-week decisions are CPL-based
(operator, 2026-11-12 — replaces RM130/RM130, and before that RM150/RM170):
- 关: ad set spend ≥ RM100 with 0 registrations, or ≥ RM100 with CPL > RM100.
  Every ad set is judged on its own: no per-check limit, and NO "keep ≥ 1 per campaign"
  rule (removed by the operator 2026-11-12). If every ad set of a campaign gets paused, the
  campaign simply has nothing running — record that cell's result in the report.
- ⚠ flag only: CPL RM85–100.
- 开: no reopening during the week unless the operator asks.
- Scale: no budget changes during the week unless the operator asks. CPL ≤ RM85 with ≥ 3
  registrations → list it; next rotation that ad set gets +20% budget.
- CPA (≥ 14 days after the live and ≥ RM1,000 spend): ≤ RM1,300 healthy/scale, > RM1,700
  pause candidate, > RM2,200 with real sales = pause.

### Operator decisions during the 11/4–11/12 West test
- 2026-11-07: operator paused the 8 old ad sets with 0 registrations at ~RM133–145.
- 2026-11-08: operator chose to pause the 5 zero-registration V10 ad sets early (V10: 1 reg on
  ~RM693) and the whole 州级 F&R campaign (verdict: lost — 0 registrations on ~RM645 across
  V1/V3/V4/V2/V10). Operator raised 城市级 F&R V4 (3 reg, CPL RM61) from RM50 to RM65/day —
  an approved exception to "no budget changes during the test week".
- 2026-11-09 (12:30 MYT): 11/8 spent RM1,255 for 3 registrations (CPL RM418) — RM620 of it on
  14 ad sets that were paused only after the US day had already run (0 registrations). To cap
  spend before the 11/11 live, operator chose plan "D": pause the 3 CPL ~RM130 ad sets
  (城市级 Broad V1, 城市级 F&R V3, 城市级 Parents V3 — this leaves 城市级 Broad and 城市级 Parents
  with nothing running; operator accepted losing those cells' data), raise 城市级 F&R V1
  (5 reg, CPL RM54) RM50→RM65 and 州级 Parents V2 (3 reg, CPL RM64) RM50→RM60. Running after:
  4 ad sets, RM240/day.
- 2026-11-11 (15:41 MYT, just before the live-day US morning): results worsened (11/10 RM631 /
  3 reg; 11/11 to 10:13 RM298 / 0 reg; pixel healthy). Operator paused 7 ad sets early, before
  they reached the rule line: new V1/V3/V4/V6 (0 reg on RM66–82 each), 州级 Parents V2 (3 reg,
  CPL ~RM114), 城市级 F&R V4 (4 reg, ~RM103), 州级 Broad V4 (4 reg, ~RM100). Kept: 城市级 F&R V1
  (6 reg, CPL ~RM71) + new V2/V5/V7/V8 (1 reg each) ≈ RM185/day.
- 2026-11-11: East+Midwest — operator decided to switch on everything as built (18 state/city
  A/B ad sets + all 8 new-video ad sets at RM50, ≈ RM1,300/day), NOT trimmed by West results,
  so EM runs its own full test. Switch-on: Thu 11/12 13:00 MYT (EST midnight = start of the EM
  account day), after setting Strategy type + WhatsApp on all 26 in the morning.
- Lesson (timing): the 加州 account's day is Asia/KL, so the US day (08:00–24:00 PST) is
  KL 00:00–16:00. A pause decided at the 10:13 or 16:13 check comes after that day's money is
  spent. Make pause calls at the 21:13 MYT check, before the US day starts.

### East+Midwest new-video build (2026-11-09, for the 11/18 live)
- Operator approved copy + plan: campaign `US East+Midwest | 城市级 | F&R | 新影片 V1–V8`
  (120255732277170558), 8 ad sets × RM50 (RM400/day), PAUSED. Targeting cloned from the
  EM 城市级 F&R V1 ad set (West's winning cell). Per-video copy: scripts/new8_copy.py.
- Ad names = operator's script titles ("Video 3：完蛋了！"). Drive files "Martin Sep Video
  0N" = Video N — confirmed by speech-to-text of each opening (adbot-drive-video-frames)
  before the build. Old and new "Video N" share numbers but are different videos.
- West copy of the same build (operator, 2026-11-09): `US West | 城市级 | F&R | 新影片 V1–V8`
  (120249156726090259), 8 ad sets × RM50, PAUSED, /register, targeting cloned from West
  城市级 F&R V1 (incl. its 4 paid-list/registrant exclusions). Same 8 videos attached by id
  from the 美東美中 uploads. If the operator switches any of it on during a West week, the
  scheduled checks monitor those ad sets under the same rules.
- 2026-11-09 evening: operator switched on the West new-video campaign (edited the creatives
  in Ads Manager first) and cut its 8 ad sets from RM50 to RM30/day. West running: old 4
  (RM240) + new 8 (RM240) = RM480/day. At RM30/day a new ad set needs ~5 days to reach the
  RM150 pause line, so this week they are mostly flag-only.
- 2026-11-11 operator decision: East+Midwest is judged on its own — do NOT carry West results
  over. Keep all 26 ad sets (18 state/city A/B + 8 new videos, RM50 each, ≈ RM1,300/day) and
  run the full state-vs-city A/B there too. Switch-on: Thu 2026-11-12 13:00 MYT (midnight EST,
  start of the account day), after setting Strategy type + WhatsApp by hand.
- 2026-11-11: East+Midwest history (register + paid tabs, Aug 22–Sep 16; tool
  adbot-em-adset-rank): all 3 East+Midwest paid sales came from Broad Advantage+ (RM8,478,
  112 registrations, CPL ~RM76); F&R CPL ~RM74 / 0 paid, Food & Drink ~RM94 / 0, Parents
  ~RM124 / 0. Operator approved a second new-video campaign `US East+Midwest | Broad A+ |
  新影片 V1–V8` (120255769879730558): 7 states + Ontario, no city exclusion, Advantage+ ON,
  8 × RM50, PAUSED. East+Midwest now 34 ad sets ≈ RM1,700/day if all on.
- 2026-11-11: operator chose to keep the Broad A+ new-video campaign on the whole region (no
  city exclusion) even though it overlaps every other East+Midwest campaign, including both
  sides of the state/city A/B. Read the A/B with that caveat.
- Spend note: EM now holds 18 + 8 = 26 ad sets (RM1,300/day if all on). Recommended at
  switch-on: old 城市级 9 + new 8 (≈ RM850/day); operator decides.

### West 11/4–11/12 result (CPL only; CPA verdict after 11/26 with the paid list)
- Total RM6,779 / 34 registrations (CPL ~RM199). All 7 US West campaigns paused at campaign
  level 2026-11-12 10:00 MYT (operator request).
- Geo: 城市级 RM3,179 / 18 (CPL ~177; + new-video campaign RM954 / 6) vs 州级 RM2,646 / 10
  (CPL ~265). City wins, but city also had Advantage+ ON and 州级 OFF.
- Cells: 城市级 F&R best (RM1,472 / 12, CPL ~123); 州级 F&R worst (RM659 / 0).
- Old videos: V4 RM1,521 / 10 (~152), V1 RM1,400 / 9 (~156), V3 RM1,121 / 5 (~224),
  V2 RM990 / 3 (~330, all from 州级 Parents), V10 RM793 / 1 (~793).
- New videos (city F&R, from 11/9): V8 RM174 / 3 (~58), V2 RM164 / 1, V5 RM156 / 1,
  V7 RM131 / 1, V1/V3/V4/V6 RM74–90 / 0 each.
- Lessons: too many ad sets at launch (22 → RM1,100+/day) burned budget before the rules
  could act; the KL-day timing gap let V2/V5 run past the line on live day (no check between
  21:13 MYT and the end of the US day) — add a mid-US-day check on the last two days.

### Approved for the next rotations (operator 2026-11-12: "下一场直播就执行所有你发现的和建议的")
Next West (live US Wed 2026-12-02 = MYT Thu 12/3 12:00; switch-on MYT Thu 2026-11-26 — operator
chose option A on 2026-11-12: a full 7 days, accepting Thanksgiving / Black Friday / Cyber Monday
CPMs; watch spend closely 11/26–11/30):
- City level is the core; F&R is the lead audience. State level keeps only Broad + Parents as
  the control — no 州级 F&R.
- Videos: keep old V4 + V1 and new Video 8; retest new Video 2 / 5 / 7; drop V10, old V2
  (except 州级 Parents V2) and new Video 1 / 3 / 4 / 6.
- Start with 10–12 ad sets (not 22). Copy + plan shown to the operator for approval first;
  build PAUSED; operator sets Strategy type + WhatsApp by hand.
- Monitoring: pause calls at the check before the US day starts (West 21:13 MYT, East
  19:13 MYT); on the last two US days before a live, add a mid-US-day check (West ~05:13 MYT,
  East ~02:13 MYT) so nothing runs past the line on live day; tighten early if the last days
  slow down.
- CPA verdict for the 11/4–11/12 West week ~2026-11-26 (14 days after the live) from the paid
  list; scale = CPL ≤ RM85 and ≥ 3 registrations → +20% (operator 2026-11-12).
East+Midwest (11/12–11/19) keeps all 34 ad sets (operator, 2026-11-11) — only the monitoring
lessons apply there.
- 2026-11-12: switched on 06:00 EST; by 08:52 EST it had spent RM1,518 (5 registrations, CPM
  RM170–300) — Meta front-loaded almost a full day's budget in ~3 h. Operator cut all 34 ad
  sets RM50 → RM35/day (≈ RM1,190/day) at ~22:00 MYT and asked to watch closely: EM checks
  run daily at 19:13 / 23:13 / 02:13 / 10:13 MYT (06:13 / 10:13 / 13:13 / 21:13 EST).
- 2026-11-12 ~22:10 MYT, reserve plan (operator): keep only the 5 ad sets with a registration
  running (Broad A+ 新V8, 城市级 F&R 新V6, 城市级 F&R V1, 城市级 Parents V3, 州级 Broad V4);
  pause the other 29 (0 registrations, RM1,349.71 spent) as reserve — not a rule-pause — and
  reopen them at the MYT Sat 11/14 19:13 check (06:13 EST), so the budget is spread over the
  week instead of burnt in the first days. After reopening they're judged by the normal rules
  with spend counted from 11/12.
- Correction ~22:20 MYT: Broad A+ 新V5 had a registration attributed after the read, so it was
  paused by mistake; reopened. The operator put these 6 ad sets back to RM50/day; the 28
  reserve ad sets stay at RM35. Late attribution: re-read registrations right before pausing.
- 11/13: 4 more reserve ad sets showed late registrations (城市级 Broad V3, 城市级 F&R V3, 城市级
  F&R 新V8, 城市级 Parents V1). Operator: reopen them at RM50 only after EST day 1 is over
  (「等 day 1 过完再开」 — day 1 had already spent its budget) → MYT 11/13 13:13.
- 11/13 ~10:15 MYT, operator decision (goal: control spend and CPL): day 1 = RM1,920 / 11
  registrations (CPL ~RM175); the 24 zero-registration reserve ad sets had spent RM1,221 with 0
  registrations, the 10 with registrations CPL ~RM60–66. → CANCEL the 11/14 reserve reopen; run
  only the 10 ad sets with registrations (RM50 each) to the live; pause line stays RM100 (RM85
  tightening not taken). Safety valve, ask first: if < 4 running ad sets and < 3 registrations
  a day by ~11/16, propose reopening the 2–3 reserve ad sets with the most landing page views at
  RM35.
- 11/13 ~13:30 MYT: Broad A+ 新V8 reached 3 registrations at CPL ~RM24 → operator approved +20%
  now (RM50 → RM60), at the start of EST day 2. Rule of thumb from here: a running ad set with
  ≥ 3 registrations at CPL ≤ RM85 can get +20% mid-week, operator approves first.
- 11/13 afternoon (operator): reserves are not dead after ~3 burst hours — judge on link CTR /
  cost per landing page view. Reopened the 8 with the best leading signals at RM35 (MYT 11/13
  19:00); 4 middle kept as backup, 12 weak stay off.
- 11/13: 5 新馬 Sep videos (H1 吃完就上廁所, V7 14歲, V8 鼻塞, V9 鼻子不通, V10 吸收不到) built
  PAUSED in the EM Broad A+ campaign, RM35 each, ad names prefixed 「新馬」; copy = operator's
  新馬 copy adapted to US wording (scripts/newma5_copy.py, 「MC」→「月經」 — V7's audio still
  says MC). Switch-on MYT Sat 11/14 19:00 after the operator sets Strategy type + WhatsApp.
- 11/14: rule pauses 城F 新V2 (RM100.10, 0 reg), A+ 新V7 (RM110, 0), A+ 新V4 (RM106, 0).
  City F&R 新V8 reopened at RM50 after a late 2nd registration.
- 11/15 (operator 「都要」, applied 01:49 EST = start of the EST day): +20% for A+ 新V6
  RM35→42 (4 reg, CPL ~30) and A+ 新V5 RM50→60 (3 reg, CPL ~58); 新馬 V10 paused early on
  leading signals (RM66.73, 0 reg, link CTR 1.04%, ~RM33 per landing page view vs RM4–7 for
  the rest). Days so far: 11/12 RM1,947 / 12 reg, 11/13 RM1,098 / 13, 11/14 ~RM503+ / 6+.
  Best cells: Broad A+ × 新V6 / 新V8; Parents and 州级 clearly weakest.
- 11/15 19:13 MYT: rule pause 城F 新V6 (RM204.54 / 2 reg, CPL 102). Operator approved +20% for
  新馬 V7 (RM35→42, 3→4 reg, CPL ~29) and 城F 新V8 (RM50→60, 4 reg, CPL ~53), applied by a
  one-off task at MYT 11/16 13:02 (start of EST 11/16).
- 11/16 09:51 MYT: rule pauses 新馬 V9 (RM110.55 / 1, CPL 111), 新馬 V8 (RM105.34 / 1, CPL 105),
  城F V3 (RM209.13 / 2, CPL 105). Operator 「那些差不多到线的，帮我密切留意」 → extra near-line
  checks at MYT 21:43 / 01:43 / 04:43 / 06:43 / 08:43 until the live.
- 11/16 10:30 MYT, operator 「可以先关」: paused 州B V1 (RM197 / 2, CPL 98.5) and 城F 新V7
  (RM179 / 2, CPL 90) before they crossed the line. 11/15 was the best day (RM558 / 10 reg,
  CPL ~56). Week to date RM4,160 / 41 reg. Running: A+ 新V8 / 新V6 / 新V5, 城F 新V8, 新馬 H1 /
  V7 ≈ RM299/day.
- 11/16 13:02 MYT (start of EST 11/16): +20% applied — 新馬 V7 RM35→42 (RM120 / 4 reg, CPL 30),
  城F 新V8 RM50→60 (RM221 / 4 reg, CPL 55). Running total ≈ RM299/day (6 ad sets).
- 11/17 13:02 MYT (start of EST 11/17): second +20% on 新馬 V7 RM42→50 (RM176 / 6 reg, CPL ~29,
  link CTR steady ~3.5–4%). Running total ≈ RM307/day. A+ 新V6 / 新V8 / 城F 新V8 not raised again —
  Meta trend showed their CTR falling (early fatigue).
- Bullets verdict (11/16): of the 8 promising reserves reopened 11/13 only A+ 新V6 became a winner
  (CPL ~35); the other 7 spent ~RM906 for 5 reg (CPL ~181). The 5 新馬 new videos did better: 2 winners
  (V7, H1), RM502 / 8 reg overall. Next rotation: fresh creatives beat reopening old reserves.
- Lesson: ad sets with 1–2 registrations sitting near CPL 90–100 rarely recover in time; the
  operator prefers to cut them early and keep budget on the ≥4-registration winners.
- Lesson: on a 34-ad-set launch, most of the first-morning money went to ad sets that never
  converted; next time launch fewer ad sets (proven cells: 城市级, Broad A+, 新V8, V3) and cut
  zero-registration ad sets early.
- Lesson for future switch-ons: start new ad sets at a lower budget (~RM35) and let Meta
  pace; a fresh launch burns its first day's budget in the first US morning hours.
- 11/18 13:00 MYT (start of the EST live day, operator 「帮我安排加预算」 / 「加预算 可以」): +20% on the
  5 qualifying ad sets — 新馬 V7 RM50→60, A+ 新V5 / A+ 新V8 / 城F 新V8 RM60→72, A+ 新V6 RM42→50
  (≈ RM361/day). 11/18 23:50 MYT operator 「H1 可以先关」: 新馬 H1 paused at RM194.97 / 2 (CPL 97.5).
- Pause time (operator 11/18: 「至少直播开始前 3 个小时」): all EM ad sets paused MYT 11/19 06:00
  (5 PM EST), re-checked 06:05 — all 39 PAUSED.
- Live day (EST 11/18) was weak: RM268 / 1 registration (0 until the evening) despite the +20% —
  next time don't raise budgets on the live day; consider pausing at the end of the day before
  the live, or cutting budgets on live day.
- Time zone: Meta's "today" for this account is the EST day = MYT 13:00 → 13:00 next day; the
  operator's list counts MYT days, so the two never match day by day.
- EM week final (11/12–11/18 EST): RM5,226.01 / 55 reg, CPL ≈ 95. Day 1 RM1,947 / 12 (CPL 162);
  days 4–6 CPL 56–68. Final 6 running ad sets: RM2,178 / 39 (CPL ≈ 56).
  - State vs city (different geo AND Advantage+, not a pure geo test): A+ campaign (state geo +
    Advantage+) RM2,348 / 34 (CPL 69); city 新影片 F&R RM1,186 / 12 (99); old city 3 RM949 / 6 (158);
    old state 3 RM743 / 3 (248).
  - Audiences: A+ Broad 69 ≫ F&R 118 > old Broad 161 > Parents 232.
  - Videos: 新V5 RM581 / 11 (53), 新V8 RM929 / 16 (58), 新V6 RM511 / 7 (73), 新馬 V7 RM274 / 6 (46);
    新V7 145; 新V1–V4 RM464 / 0; old V1 164, V3 155, V4 417; 新馬 H1 98, V8–V10 weak.
  - Meta: A+ 新V5 and 新V8 overlap in auctions (merge next time); CTR falling on all running
    videos → new creatives needed.
  - CPA verdict for this week from the paid list after ~12/2 (14 days after the live, ≥ RM1,000).

### West 11/4–11/12 CPA verdict (2026-11-26, 14 days after the 11/11 live)
- 1 paid student (USD 997) from the week: 城市级 Broad V1 (old V1 华人孩子（双语）), on RM6,779 total
  spend → account CPA ≈ RM6,779 (target RM1,000; > RM2,200 with real sales = pause level).
- By campaign: 城市级 Broad RM854 / 1 sale (CPA ≈ RM854, but < RM1,000 spend → not judgeable);
  城市级 F&R RM1,474 / 0 (best CPL cell, no sale); 州级 Parents RM996 / 0; 州级 Broad RM991 / 0;
  城市级 Parents RM853 / 0; new-video F&R RM956 / 0; 州级 F&R RM659 / 0.
- By video: old V1 RM1,400 / 1 (≈ RM1,400); V4 RM1,521 / 0; V3 RM1,121 / 0; V2 RM990 / 0; V10 RM793 / 0;
  new videos RM956 / 0.
- For the 12/2 rotation: V1 stays the anchor (already in Broad A+ and all 5 interest ad sets);
  V2/V3/V4/V10 stay out; low CPL (city F&R) did not turn into sales — judge on 10+ registrants
  and sales, not CPL alone. One sale is a thin sample.

### West 12/2 live rotation (operator 2026-11-24: 「定 / 照建议 / RM50」)
- Decision: 州级 is the geo from now on (whole CA + WA, cities included, no exclusion) with
  Broad + Advantage+ audience ON. Reason: city CPL looked lower (177 vs 265) but ~60% of city
  registrants had children under 10 (never buyers); per 10+ registrant state ≈ RM380 vs city
  ≈ RM410; EM's state + A+ cell won; historic West sales came from whole-California campaigns.
- Built PAUSED (adbot-build-west-dec2): campaign 120249369724880259 "US West | 州级 | Broad A+
  | 12/2 live", spend_cap RM4,000 (operator: this live = RM4,000 conversion + RM1,000
  engagement). 5 ad sets × RM50: V1 华人孩子（双语）(West best seller, ~20 of 44 West sales),
  新V8, 新V5, 新V6, 新馬 V7 (new creative; first time in West). V1/新V5/新V6/新V8 reuse the
  creatives of the West ads that ran them 11/4–11/12.
- Schedule: ON MYT Thu 11/26 22:00 (06:00 PST); checks 05:13 / 10:13 / 21:13 MYT; pause MYT
  12/3 09:00 (3 h before the 12:00 live), recheck 09:05; summary 12/3 10:13.
- Engagement test (operator 2026-11-24, RM1,000): campaign 120249370209540259 "US West | 州级 |
  Engagement | 12/2 live" (OUTCOME_ENGAGEMENT, POST_ENGAGEMENT, spend_cap RM1,000), same
  targeting, 4 IP videos × RM38: 黑豆 (《黑豆水抹茶冬天喝法卡》), 脾胃 (《冬天顧脾胃的5道甘苦早餐》),
  原因 (《長不高的5個原因自我檢查表》), 好眠 (《考試週好眠清單》); 量身高三大誤區 dropped. Viewer
  comments the keyword → operator's ABC Sales AI (Page 1180683238455992 + IG martinyaoshi.us)
  DMs the gift → 5 min later the webinar invite with /register?utm_source=ABC_AI&utm_medium=DM
  &utm_campaign=US_West_Engagement_Dec2&utm_content=<keyword>. 黑豆 and 原因 run the operator's
  rewritten copy (ads "…｜v2"); the first-copy ads 120249370279940259 / 120249370282710259 stay
  PAUSED. Videos copied into the SA-readable California creatives folder for the build.
  Switches on/off with the conversion campaign (11/26 22:00 → 12/3 09:00).
- Winning ad × audiences (operator 2026-11-24: 「winning ads try different ad sets」, Advantage+ OFF;
  then 「新開一個 campaign，不要跟 broad A 參在一起」): own campaign 120249371380290259 "US West |
  州级 | 兴趣 × V1 | 12/2 live" (spend_cap RM2,000; Broad A+ cap lowered to RM2,000 so the two
  conversion campaigns together = RM4,000), 5 ad sets, each the V1 creative at RM50,
  age 35–65, interests cloned from the historic "CALIFORNIA - … - Dec 5" ad sets — Family and
  Relationships, Fast Food, Food and Drink + Milk, Cartoon, Business & Industry (West sales by
  audience: F&R 10, Fast Food 9, Food & Drink 5, Cartoon 4, B&I 4, Parents 4, Broad/A+ 3 of 44).
  Note: those historic ad sets ran with Advantage+ audience ON (age suggestion 35–55).
  Conversion total RM500/day. Meta end_time 12/3 09:00 on all ad sets (start_time can't be moved
  once an ad set exists). A teammate's Publish on 11/24 16:36 switched the conversion campaign
  on early (RM12.95) — paused 17:09; keep campaigns OFF when publishing edits.
- Switched on MYT 11/26 22:00 (31 ids ACTIVE, read back). First 7 h = US Thanksgiving: conversion
  CPM ≈ RM400 vs RM244 in West 11/4–11/12; RM777.51 / 5 registrations (CPL ≈ 155; previous West
  week CPL ≈ 200). Operator 2026-11-27: 「照原规则执行」 — holiday CPM does not loosen the RM100
  pause rule.
- 11/27 10:04 paused by rule: Broad A+ V1 (RM110.70 / 0 reg), Business & Industry (RM102.45 / 1 reg).
  Engagement had RM130 / 0 comments after 12 h → operator 2026-11-27: 「花到 RM60 还 0 留言就停」
  (each engagement ad set: spend ≥ RM60 and 0 comments = pause). Freed conversion money is not
  re-spent unless the operator approves.
- 11/27 10:15 operator 「直接现在做吧」: whole interest × V1 campaign PAUSED (5 ad sets, ~RM472,
  1 registration — F&R 99.77/0, Fast Food 95.03/0, Food & Drink 82.57/0, Cartoon 91.67/0,
  B&I 102.45/1). Lesson: V1 × interests with Advantage+ OFF did not register this week (V1 also
  0 in Broad A+). Same time, +20% early (operator-approved, below the ≥3-reg threshold): 新V5 /
  新V6 / 新馬 V7 RM50 → RM60 (2 reg each, CPL ≈ 46–53). 新V8 stays RM50.
- 11/27 ~10:20 新V8 paused on operator's word (「V8 也一起关掉吧」, RM86.59 / 0). Broad A+ now runs
  only 新V5 / 新V6 / 新馬 V7.
- CBO 1-1-3 test (operator 2026-11-27: 「A but CBO 1-1-3 … CBO RM100 per day」), built by
  scripts/build_west_dec2_cbo.py — one campaign per audience, campaign budget RM100/day, 1 ad set
  (CA+WA, Chinese, age 35–65, Advantage+ audience OFF, FB/IG/WhatsApp/Threads — no Audience
  Network, end 12/3 09:00) × 3 ads 新V5 / 新V6 / 新馬 V7 (existing creatives):
  Parents 3-17 + Engaged 120249414090430259, Family and Relationships 120249414092010259,
  Food and Drink + Milk 120249414094180259. Built with spend_cap RM500 each; operator removed the
  caps (「不要上限」) and switched all three on by hand MYT 11/27 ~11:20. Pause rule per campaign
  (= its single ad set); never pause single ads inside a CBO ad set.
- 11/27 14:22 a teammate re-activated interest × V1 campaign + Business & Industry in Power Editor
  (it then reached RM114.74 / 2 reg, CPL ≈ 57 — kept under the normal pause rule). Lesson again:
  status changes outside the bot must be told to the operator; monitoring now checks the activity log.
- 11/27 21:13 engagement campaign paused by rule: 黑豆 67.11 / 脾胃 63.54 / 原因 63.87 / 好眠 61.41,
  0 comments each (RM256). Keyword-comment ads with no CTA did not get a single comment in 47 h.
- 11/27 21:13 lead quality (Register sheet, label "US 马丁药师 webinar_dec3"): 9 registrants, 4 with a
  child 10+ — 新V6 2/2, 新馬 V7 1/2, B&I 1/2, 新V5 0/3 (all under 10). CBO 1-1-3: Meta puts most spend
  on 新馬 V7 (Parents 77%, F&R 64%); Food & Drink favours 新V6 (53%).
- Operator 2026-11-27 (after the 21:13 report): 「不关」 — Business & Industry stays on (teammate's
  re-activation accepted) and 新V5 stays on despite 0/3 registrants with a child 10+. Projected
  conversion spend ≈ RM4,200 (≈ RM200 over RM4,000) accepted. Do not re-propose these two pauses;
  only the CPL rule applies to them.
- 11/28 05:13 all three CBO 1-1-3 campaigns paused by rule after ~18 h (US Black Friday daytime):
  Parents 3-17 + Engaged RM106.95 / 0, Family and Relationships RM102.20 / 0, Food and Drink + Milk
  RM109.00 / 0 (RM318, 28 landing-page views, 0 registrations). Same videos kept registering in
  Broad A+ (Advantage+ audience ON) — this week, narrowing the audience with interests lost twice
  (V1 × 5 interests, then V5/V6/V7 × 3 audiences).
- 11/28 operator 「全部跟你的建议」: (1) Business & Industry (V1) +20% RM50 → RM60, scheduled for the
  start of the KL day 11/29 00:01 (rule-qualified: 3 reg, CPL ≈ 57); (2) new ad set Business & Industry
  × 新馬 V7 120249432931650259 (ad 120249432932680259) in the interest × V1 campaign, RM50/day, same
  B&I audience, age 35–65, Advantage+ audience OFF, no Audience Network, end 12/3 09:00 — built by
  scripts/build_west_dec2_bi_v7.py; operator 「今晚 22:00 开，你帮我开」 → scheduled MYT 11/28 22:00.
- 11/28 22:00 B&I × 新馬 V7 switched on (bot). 22:56 a teammate raised B&I (V1) to RM60 in Power
  Editor before the 00:01 task (same value — task did nothing).
- 11/29 05:13 Broad A+ 新V5 (RM238 / 2, CPL 119), 新V6 (RM239 / 2, CPL 120), 新馬 V7 (RM227 / 2,
  CPL 113) paused by the CPL > RM100 rule — no new registrations for ~2 days over the Black Friday
  weekend. Left running: B&I (V1) RM60 (3 reg, CPL ≈ 78), B&I × 新馬 V7 RM50 (1 reg at RM53 after 7 h).
- 11/29 10:13 Meta back-filled late registrations: 新V5 2 → 3 (CPL ≈ 79), 新V6 2 → 3 (CPL ≈ 78) — the
  05:13 pauses were premature. Operator 「照你建議」: both re-activated at RM60/day; 新馬 V7 stays paused
  (still 2 reg, CPL ≈ 111).
- RULE CHANGE (operator 2026-11-29, 「照你建議」) — pause confirmation for attribution lag: when a
  conversion ad set first meets the pause rule (spend ≥ RM100 with 0 reg, or CPL > RM100), mark it
  「待关」 in the report and do NOT pause yet; pause at the next scheduled check (≥ 5 h later) only if,
  after a fresh re-read, it still meets the rule. Exception: spend ≥ RM150 with 0 registrations → pause
  immediately. On the last check before the live-day pause the normal rule applies without waiting.
- 11/29 operator target 「撇开 engagement 广告，我要总花费预算去到 5000」: conversion spend ≥ RM5,000 by
  12/3 09:00 (≈ RM870/day from 11/29 22:00). WORKING RULE (operator 2026-11-29, after I started a build
  unasked): when the operator gives a budget, PROPOSE the structure and the reasons first — never build
  until they approve it. The scale-up build had already run (PAUSED); operator 「留着，照这个结构，今晚
  22:00 开」. Structure (scripts/build_west_dec2_scale.py): Broad A+ CBO 放量 120249440516720259 (CBO
  RM520/day, ad set 120249440516800259, Broad A+ targeting, ads 新V5 / 新V6 / 新馬 V7); interest campaign
  + B&I × 新V6 120249440517550259 and Parents 13-17 + Engaged × 新V6 120249440518800259 (RM50 each);
  新V5 / 新V6 RM60 → RM72 at 11/30 00:01. Switch-on scheduled MYT 11/29 22:00.
  Operator answers 11/29: (1) 「去掉」 — Audience Network removed from the CBO 放量 ad set (13:04, read
  back: FB/IG/WhatsApp/Threads, Advantage+ audience still ON); (2) A — Parents 13-17 + Engaged keeps the
  historic OR structure (teen parents OR Engaged Shoppers); (3) 「加回 CBO」 — money freed by rule pauses
  goes to the CBO 放量 budget to stay on the RM5,000 path; the bot proposes the amount, operator approves.
- 11/29 22:00 scale-up switched on. 11/30 05:13 CBO 放量 RM343 / 1 reg and B&I (V1) RM317 / 3 →
  「待关」; 10:13 re-read still over the line → both paused by rule (CBO 放量 RM417 / 1 — Meta put 81% of
  its spend on 新V5, whose registrants all have children under 10; B&I (V1) RM326 / 3). Lesson: a CBO with
  新V5 in it starves the better-quality videos; next time leave 新V5 out or cap it.
- 11/30 operator: first 「B，新V5 加」, then — after I pointed out the new CBO would duplicate Broad A+
  新V6 (same audience + same video) — 「A. 守 CPL」. RM5,000 target dropped; nothing new built; run
  what is live to 12/3 09:00 (≈ RM3,500 conversion). 新V5 +20% (RM60 → RM72) still scheduled for
  12/1 00:01 (4 reg, CPL ≈ 77).
- 11/30 operator: 9 new-video CBO campaigns for West (「美国新视频 8 支 拆分成 2 campaigns CBO 1-1-4 …
  新馬视频 5 支 … CBO 1-1-5」 × Broad A+ / F&R / Parents 3-17 + Engaged; 「美西，照你的分组，每个 RM60」).
  Groups: A = 新V5 / 新V6 / 新V8 / 新V7, B = 新V1–V4 (by EM 11/12-week results); 新馬 H1 / V7 / V8 / V9 / V10.
  Built by scripts/build_west_dec2_newvid9.py (新馬 H1 / V8 / V9 / V10 uploaded from Drive, first time in
  West). WORKING RULE (operator 2026-11-30): 「你建好了，paused，给我检查了，我才自己手动开」 — the
  bot builds PAUSED and reports IDs; the operator reviews and switches on by hand. Never switch new
  builds on unless the operator explicitly asks the bot to.
  - 11/30 ~16:20 MYT the operator switched on A组 Broad A+ (campaign 120249450589690259) and A组
    F&R (120249450634590259). Read-back: ACTIVE, RM60 CBO, end 12/3 09:00, FB/IG/WA/Threads only,
    all 8 ads ACTIVE. Added to monitoring (pause rule judged per CBO campaign, per-ad split, >80%
    one-ad flag, overlap watch on Broad A+ 新V5/新V6) and to the 12/3 09:00 pause / 09:05 recheck.
    The other 7 stay PAUSED until the operator switches them on.
  - 11/30 ~16:35 MYT the operator: 「全部开了」. Build finished (run 46372954506 success; 9th campaign
    新馬 Parents 120249451030850259 / ad set 120249451084320259). All 9 campaigns ACTIVE, 39 ads (4/4/5 per
    group). But 2 ad sets were still PAUSED (campaign on, ad set off → no delivery): A组 Parents
    120249450761260259 and B组 Broad A+ 120249450834250259 — told the operator, not switched on by the bot.
    Operator on the Broad A+ 新V5/新V6 overlap: 「没事」 — report numbers only, no warning.
  - 16:46 recheck: both ad sets still PAUSED. Operator: 「开」 → the bot set 120249450761260259 and
    120249450834250259 ACTIVE (adbot-set-status run 46386418082, ~17:00 MYT). Read-back: all 9 campaigns,
    9 ad sets and 39 ads ACTIVE (earlier in-review ads approved).
- 11/30 21:13 report: Broad A+ 新V6 RM328 / 3 (CPL 109) and Parents 13-17 × 新V6 RM108 / 1 hit the line → 「待关」.
  Register sheet (12/3 rows, 20 so far, 55% 10+): 新V5 0/5 registrants with a 10+ child (all 3–9);
  新V6 Broad 3/3 are 10+. Operator 「照你建议」:
  - Broad A+ 新V6 120249369801570259 is exempt from the raw-CPL rule this week. It is judged on cost per
    10+ registration from the Register sheet. Pause it only if cost per 10+ registration > RM150, or if it
    spends another RM100 after 11/30 21:13 with no new 10+ registration.
  - Parents 13-17 × 新V6 follows the normal rule.
  - 新V5 +20% (scheduled 12/1 00:01) cancelled: its registrants are all under-10.
  - Lesson for future weeks: judge on cost per 10+ registration, not raw CPL (see Lead quality).
  - REVERSED the same evening (operator 11/30 ~22:40): 「我不建议按孩子 10 岁以上来算，因为不一定其他报名者不给钱，
    你不能有偏见。」 Decisions go back to raw CPL for every ad set. 新V6 is judged on the normal rule
    again: it stays 「待关」 (RM329 / 3, CPL ≈ 110) and is paused at the next check only if a fresh re-read still
    meets the rule. The 新V5 +20% at 12/1 00:01 is restored with its original condition (≥3 reg and CPL ≤ RM85).
    The 10+ share is shown in reports only as reference, never as a pause or raise criterion.
- 12/1 pauses by rule:
  - 05:13: Broad A+ 新V6 (RM355 / 3, CPL 118) and Parents 13-17 × 新V6 (RM147 / 1).
  - 10:13: B&I × 新V6 (RM128 / 1).
  - B&I × 新馬 V7 recovered to CPL 69 after a late registration.
- RULE CHANGE (operator 12/1 ~10:40): 「可以改成花到 RM100、0 报名就直接关，不等第二次检查。」
  - Spend ≥ RM100 with 0 registrations → pause at once, with no 「待关」 step. This applies to ad sets and to CBO
    campaigns at campaign level.
  - The two-check 「待关」 step stays only for CPL > RM100 with ≥1 registration.
  - Applied immediately: A组 F&R CBO campaign 120249450634590259 paused (RM107 / 0).
- Operator confirmed (12/1) that the 11/30 10:22 budget raises by Thelyin Siew (B&I × 新馬 V7 and
  Parents 13-17 × 新V6, RM50 → RM60) were the operator's own.
- 12/1 16:13 extra check: 6 new-video CBOs paused at ≥RM100 with 0 reg (A Broad, A Parents, B Broad, B F&R,
  新馬 F&R, 新馬 Parents). 9-CBO total RM1,008 / 2 reg.
- 12/2 05:13: Broad A+ 新V5 (RM432 / 4, CPL 108) and CBO 新馬 Broad A+ (RM136 / 1) paused on second check.
  CBO B组 Parents recovered to CPL 74 after a late registration.
- 12/2 (live day) operator: 「我会把 100 cpl 左右，有 leads的，都开起来」 then 「让他跑」. Ad sets the operator
  re-activates are left running untouched until the 12/3 09:00 pause (reported only). Normal rules still
  apply to the 2 never-paused ones (B&I × 新馬 V7, CBO B组 Parents).
- 12/3 09:00: all 16 West campaigns paused (09:05 recheck clean; account has no ACTIVE campaign).
  WEEK RESULT 11/26–12/3 (conversion, excl. engagement RM258 / 0 comments): RM4,915 / 25 Meta reg, CPL ≈ RM197.
  - Broad A+ RM1,477 / 11 (CPL 134): 新V6 451 / 5 (90), 新V5 458 / 4 (115), 新馬 V7 369 / 2 (185), 新V8 87 / 0, V1 111 / 0.
  - Interest RM1,543 / 10 (154): B&I × 新馬 V7 327 / 4 (82), Parents 13-17 × 新V6 193 / 2 (97), B&I × V1 460 / 3 (153),
    B&I × 新V6 192 / 1 (192), Cartoon / F&D / Fast Food / F&R × V1 371 / 0.
  - CBO tests RM1,896 / 4 (≈474): 1-1-3 × 3 RM321 / 0; 放量 RM423 / 1; 11/30 new-video CBO × 9 RM1,152 / 3
    (A组 332 / 0; B组 439 / 2 — Parents V1「是誰說的？」131 / 1 + V4 38 / 1; 新馬 381 / 1 — Broad H1 115 / 1).
  - 12/2 re-activations added RM540 / 3 reg (≈RM180 each; 新V6 +2, Parents 13-17 × 新V6 +1).
  LESSONS: multi-video CBOs (1-1-3/4/5, 放量) failed in West — Meta piles spend on one ad and the rest never
  learn; one-video-per-ad-set ABO did 2–3× better. Budgets started mid-KL-day spend into US night.

### East+Midwest 12/9 live (MYT 12/10 09:00)
- 11/12–11/18 EM week CPA check (12/3, 14 days on): RM5,226 / 55 reg → 0 paid students from that week's
  registrants. The 11/19 live's 1 sale (USD 997) was an Aug lead (Food兴趣 1-1-4, MAR Video 5 林書豪story).
- WORKING RULES (operator 2026-12-03):
  - 「不要重新建，而是直接开回去，我想累积 learning…累积 engagement」 — reuse and re-activate proven ad sets
    instead of rebuilding.
  - 「下次建广告不要有结束时间」 — no end_time on new ad sets. Pauses are done by the scheduled pause/recheck tasks.
- Plan (operator 「今天晚上7点开，林書豪也加 RM50/天」): re-activate at MYT 12/3 19:00 (06:00 EST), RM50 each:
  - A+ 新V5 120255769888460558, A+ 新V8 120255769894410558, A+ 新V6 120255769890600558, A+ 新馬 V7
    120255804644770558 (campaign 120255769879730558)
  - 城F 新V8 120255732348620558 (campaign 120255732277170558)
  - 林書豪: Aug CBO 120254483482930558 set to RM50, ad set 120254483484520558, only ad 120254483493750558
    left ACTIVE (the other 3 ads paused). Geo is IL / MA / NJ / NY / TX / Ontario with Audience Network on;
    targeting left untouched to keep its learning.
  - None of the 6 has an end_time. Pause at MYT 12/10 06:00, recheck 06:05; checks at 02:13 / 10:13 / 19:13
    MYT; summary 12/10 10:13. Same rules as West (0 reg at RM100 → pause now; CPL > RM100 two checks; no
    live-day raise).
- Operator 12/3: 「我建议要那种 1-1-3 的，不要一个campaign 一个视频而已，太没有效率了」 (EM Aug 1-1-4 Food did CPL 58,
  見證證明 1-1-3 CPL 63 — unlike West's failed CBO tests). 「A、B、C 都要」, 「B、C 你7点一起开，D 星期日你帮我开」:
  - A: Food campaign 120254483482930558 back to 1-1-3 at RM100 (林書豪 + Video 7 MC + 15歲; 15-16-17歲 stays off).
  - B: 120256164340800558 / ad set 120256164341250558 — 州级 7州+Ontario × Business & Industry × 新馬V7+新V5+新V8, CBO RM60.
  - C: 120256164342990558 / ad set 120256164344360558 — 城市级 F&R (cloned from 城F 新V8) × 新V5+新V6+新馬V7, CBO RM60.
  - D: 120256164348800558 / ad set 120256164349310558 — 州级 Broad A+ × 新馬 H1/V7/V8/V9/V10 CBO 1-1-5 RM60;
    reserve, the bot switches it on MYT Sun 12/6 19:00. Operator doesn't mind overlap — 「我就想看哪个有结果」.
  - Built by scripts/build_em_dec9_cbo.py (creatives = the running EM ads' creatives; no end_time). The bot
    switches on the 6 + A + B + C at MYT 12/3 19:00 (≈ RM470/day; RM530 from Sunday).
  - Operator checked B/C/D (12/3) and kept the 林書豪 ad set's Aug geo (IL/MA/NJ/NY/TX/Ontario) and Audience Network as is.
  - Reporting cadence (operator 12/3 「每 2 个小时才汇报我」 → US daytime): check + report every 2 h, MYT 19:13 → 11:13
    (06:13 → 22:13 EST); 19:13 = full report. 「待关」 confirmation needs a re-read ≥ 4 h after the first hit.
- 12/7 01:13 MYT: C paused under the rules (RM237 / 2 reg, CPL RM119, confirmed 4 h after the first hit).
- Raises approved by the operator: 城F 新V8 RM50 → 60 (12/6); B RM72 → 86 (planned 12/7 13:01).
- SCALE-UP (operator 12/7, week budget RM7,000, ~RM1,966 spent by 12/7 11:13 MYT): 「還是想多用一些」
  「現在 cpl 便宜，尽可能 scale」「建新广告 也可以，加预算也可以」.
  - Step 1, MYT 12/7 13:01: +50% on the four winners — B → RM108, A → RM180, 新V6 → RM75, 城F → RM90 (D stays RM60).
  - Step 2, MYT 12/8 13:01: another +50% where CPL since 12/3 ≤ RM70 and the 12/7 day held; never on the live day.
  - New builds (scripts/build_em_dec9_scale.py, PAUSED, proven creatives only, RM100 each, no end_time):
    E 120256235585090558 / ad set 120256235585560558 — 州级 7州+Ontario × Food兴趣 (A's interests moved to the EM
    geo, no TX/IL) × 林書豪 + 15歲 + V7 MC; F 120256235588060558 / ad set 120256235588390558 — B's B&I audience ×
    林書豪 + 15歲 + 新V6. Operator sets WhatsApp + strategy type by hand before they go on.
- E/F checked by the operator (WhatsApp + strategy type) and switched on 12/7 11:45 MYT.
- NEW AUDIENCES (operator 12/7 「还有什么全新的受众可以尝试吗？」 → 「1 - 3」), scripts/build_em_dec9_newaud.py,
  PAUSED, RM60 each, B's targeting with only the interests swapped (IDs resolved live; Tutoring / Kumon /
  supplements / TCM / pediatrics have no Meta interest):
  - G 120256235943100558 / ad set 120256235943620558 — 篮球运动 (Basketball, NBA, University basketball,
    Basketball players, Volleyball, team sport) × 林書豪 + 15歲 + 新V6
  - H 120256235945420558 / ad set 120256235945970558 — 教育升学 (SAT, College admissions US, Private school,
    Mathematics, Educational technology, High school) × 15歲 + 新V8 + 新V5
  - I 120256235947920558 / ad set 120256235948460558 — 健康营养 (Human nutrition, Healthy diet, Vitamins &
    supplements, Health and wellness, The Vitamin Shoppe) × 新V6 + 林書豪 + V7 MC
- SCALE-UP RESULT: the four +50% raises (12/7 13:01) collapsed the old winners' EST 12/7 day — RM417 / 1 reg by 2 PM
  EST, while the new E/F/G/H/I spent RM365 / 4. Account EST 12/7: RM887 / 6 (CPL ~148) vs RM47–62 the days before.
  Operator 12/8 09:50 MYT 「把 A、B、新V6、城F 调回 RM120、RM72、RM50、RM60」 → reverted and read back. Step 2 now only
  looks at E/F/G/H/I. D paused 12/8 09:13 MYT by the rule (RM111 / 1). Caveat (daily read 12/8): the four were already
  slipping before the raise (B day CPL 19 → 38 → 51, A 42 → 42 → 77) and each makes only 1–3 reg/day, so one 0-reg day
  is partly noise; B's cost per landing-page view did double on 12/7 (5.08 → 10.04). Working lesson, not proven: scale
  with new parallel campaigns (E/F worked) or +20% steps rather than +50% on small proven budgets.
- END OF 12/9 WEEK: G/H/I paused by the rules 12/8 (none worked), 城F 新V8 + F paused 12/9 (CPL > RM100 confirmed 4 h
  apart). Operator 12/9 21:30 MYT 「现在关吧」 → all paused early. Week total RM3,870 / 46 reg (CPL ≈ RM84) of RM7,000.
  Survivors: 新V6 (~RM62), B (~RM62), E (~RM59), A (~RM75).
- SALES (🇺🇸 Paid Student List, 12/10): 1 confirmed USD 997 sale from the 12/9 live — E × MAR Video 5 林書豪story; the 4 other
  12/10 USD 997 rows are NOT real sales (operator 12/10: 「那 4 笔不是真的」) — placeholders, like the blank rows before. The 11/19 sale was also 林書豪 (A).
  LESSON: 林書豪 has a high registration CPL (A: ~RM112) but sources the sales — judge creatives on sales, not CPL alone.
- 12/16 WEEK (operator 12/10 「每周做」 + 「帮我schedule 开回去广告」): A (all 3 ads incl. 林書豪; 15-16-17歲 off) RM120,
  B RM72, 新V6 RM50, E RM120 = RM362/day, switched on MYT 12/10 19:00; daily rule check 13:13 MYT 12/11–12/16; pause-all
  MYT 12/17 06:00 + 06:05 recheck. 12/9 week = 1 sale on RM3,870 (about break-even on ad spend) → no raise; hold RM362/day. Raise later only on more sales, in +20% steps on the sales-sourcing campaigns.
- 12/12 (EST 12/10–12/11, RM721 / 5, CPL ≈ RM144): only A held (RM239 / 4). B (RM145 / 0) and 新V6 (RM107 / 0) paused by
  the 0-reg rule (operator 「全部照你建议」); E 「待关」 (RM230 / 1) with a 4 h recheck.
- NEW BUILDS 12/12 (operator 「两个」), scripts/build_em_dec16_lal.py, PAUSED, RM100 each, no end_time:
  L 120256336365160558 / ad set 120256336365260558 — 付费学员 Lookalike US 1% (audience 120256336365100558, seed
  120256336364620558 = 117 hashed buyers from the 🇺🇸 Paid Student List, built in this account) on B's targeting minus
  interests, Advantage+ audience OFF × 林書豪 + 华人孩子（双语）+ V7 MC.
  W 120256336366320558 / ad set 120256336366450558 — A's Food兴趣 targeting 1:1 × 华人孩子（双语）+ 林書豪 (CBO 1-1-2).
  Note: 华人孩子 had already spent ≈ RM1,360 / 10 reg (CPL ≈ RM136) in this account across Aug–Nov tests — not the
  ~RM700 in the Aug handoff. 15歲 is NOT a new-test candidate: Aug paid data = many registrations, few sales.
- 12/12–12/13: E paused by the rule (RM259 / 2, CPL ≈ RM130, 4 h recheck). The 林書豪 ads in L and W were DISAPPROVED by Meta
  after the operator's WhatsApp edit made new creatives; the operator could not get them back (same video still runs in A).
  L paused 12/13 by the 0-reg rule (RM112 / 0, ran without 林書豪). W 「待关」 (RM108 / 1). A held (RM418 / 6, CPL ≈ RM70).
  Lesson: a new ad reusing a proven creative can still be rejected after the WhatsApp edit — check review status right after
  switch-on and keep the old live ad as the fallback.
- RULE (operator 2026-12-13): 「新广告都不要用林书豪了，如果 A 里的那支还在跑，就继续跑」 — no 林書豪 (MAR Video 5) creative in ANY new
  build; the existing 林書豪 ad in A (120254483493750558) keeps running. A raised RM120 → RM144 (12/13). New 12/13 builds, all
  without 林書豪: A2 copy of A (120256347908720558, 15歲 + V7 MC), R1 再营销 暖受众 (120256348572850558; audiences 报名页访客 30天
  120256348567550558 + 专页/IG 互动 60天 120256348567820558), R2 再邀请 过去报名者 16–90天 (120256348574630558; audience
  120256348568050558), R3 Advantage+ 全自动受众 (120256348576520558) — scripts/build_em_dec16_a2.py, build_em_dec16_warm.py.
- W raises (operator 「W 加预算」, +20% steps): RM100 → RM120 (MYT 12/13 ~23:56), RM120 → RM144 (MYT 12/14 09:51, W at
  RM218 / 6 since 12/12, CPL ≈ RM36). 12/14 09:14 MYT: A2 「待关」 (RM100.19 / 1), 4 h recheck at 13:25 MYT.
- RULE (operator 2026-12-14): 「给我完整 campaign 名字，不要给我字母」 — every report names campaigns by their full Meta
  campaign name, never by internal letters (A, W, A2, R1…).
- 12/14 11:13 MYT: 「US East+Midwest | Advantage+ 全自动受众 | CBO 1-1-3 | 12/16」 paused by the 0-reg rule (RM106 / 0).
- 12/14 13:13–14:40 MYT: Meta insights outage (MCP + Graph [400] intermittent); status reads still worked. Fallback read-only
  workflow adbot-em-week-read.yml added. 14:42 MYT: 「US East-Midwest | Food兴趣 | CBO 1-1-3 | A2 copy | 12/16」 paused by the
  「待关」 rule (RM119 / 1, CPL RM119, over RM100 since 09:14). EST 12/13 day: RM667 / 6.
- 12/14 20:00 MYT build (operator: 「1-1-5 财富 keywords no advantage+ 35-60，你 pick 变现最好的 5 个广告内容」): campaign
  120256366547690558 「US East+Midwest | 财富兴趣 | CBO 1-1-5 | 12/16」 RM100, ad set 120256366548860558 — 7州+Ontario, 35–60,
  Advantage+ audience off, one OR group: First-class travel 6003076027139, Wealth management 6003484864669, Investor
  6003587074473, portfolio (finance) 6003686523238, High-net-worth individual 6007695620311, behavior Engaged shoppers
  6071631541183; excludes 15-day registrants + buyers. Creatives = top US paid-sales creatives in this account, no 林書豪:
  华人孩子（双语）32 sales, 孩子要長到175以上 4, 吃饭喝水咬咬吞 4, 15-16-17歲孩子 2 (EM), 孩子160有機會突破175嗎 2.
  Built PAUSED (scripts/build_em_dec16_wealth.py).
  Switched on 12/14 20:51 MYT (operator 「done，财富兴趣开吧」); operator edited the 5 ads in Power Editor first (new creative
  versions, Audience Network removed) — all approved. 12/14 MYT 13:00–~23:30: Meta reporting outage (status page: Ads
  Reporting + creation/editing 'high disruptions'); EST 12/14 showed RM0 until ~EST 10:00, then data resumed.
- 12/15 01:14 MYT: 「US East+Midwest | 再营销 暖受众 | CBO 1-1-3 | 12/16」 paused by the 0-reg rule (RM103 / 0).
  At 05:13 a delayed registration showed up (RM110 / 1, CPL RM110 > RM100) — after the reporting outage, registrations can
  arrive hours late; with CPL still > RM100 it stays paused (待关 outcome). 12/15 05:14 MYT: 「US East+Midwest | 再邀请 过去报名者
  16–90天 | CBO 1-1-3 | 12/16」 paused by the 0-reg rule (RM114 / 0).
- EST 12/14 day: RM455 / 2 reg (weakest day; reporting outage). 12/15 13:14 MYT: 「US East-Midwest | Food兴趣 x 4强素材 | 1-1-4」
  「待关」 (RM722 / 7, CPL RM103; 林書豪 RM362/4, 15歲 RM328/3, V7 MC RM33/0); recheck 17:25 MYT; operator asked whether to
  keep it (sales source) or pause only 15歲 + V7 MC. The +20% raise for it is off (CPL > RM85). 「财富兴趣」 first reg (RM83 / 1).
- DECISION (operator 12/15 16:27 MYT 「好的」): in 「US East-Midwest | Food兴趣 x 4强素材 | 1-1-4」 only the 15歲 + V7 MC ads were
  paused; the 林書豪 ad runs alone at RM144 to the live, judged on its own CPL. Sales check (🇺🇸 Paid list UTM): the 11/19 sale
  came from this campaign's 林書豪 ad (an Aug-28 registrant); the 12/10 sale came from the 林書豪 ad in 「…| Food兴趣 | 12/9 scale」
  — same video + Food interest, different campaign. Lesson: credit sales to video × audience, name the campaign precisely.
- RULE CHANGE (operator 2026-12-15 22:39 MYT 「超过 100 就关呀」): spend ≥ RM100 and CPL > RM100 → pause immediately, no 4-hour
  「待关」 wait and no asking first — including the 林書豪 ad. Applied at once: 「US East+Midwest | 财富兴趣 | CBO 1-1-5 | 12/16」
  (RM130 / 1) and 「US East-Midwest | Food兴趣 x 4强素材 | 1-1-4」 (林書豪 RM434 / 4) paused. Left running: 「US East+Midwest |
  Food兴趣 | CBO 1-1-2 | 华人孩子+林書豪 | 12/16」 RM144 (RM475 / 6, CPL RM79).
- EXCEPTION (operator 12/15 22:42 MYT 「有成交的…就开回去吧」): ads with a paid-sales history are reopened and exempt from the
  CPL rule until the 06:00 pause-all. Reopened: 「US East-Midwest | Food兴趣 x 4强素材 | 1-1-4」 with only its 林書豪 ad running.
  Also reopened 「US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Food兴趣 | 12/9 scale」 (RM120; its 林書豪 ad sold on 12/10) with
  only 林書豪 running (15歲 + V7 MC ads paused). Other EM sales creatives (old, other campaigns): 15-16-17歲孩子 2 sales (Aug),
  孩子15歲以上 1 sale (Sep, Broad A+) — not reopened.
  12/15 22:54 MYT (operator 「要」): 「US East+Midwest | 财富兴趣 | CBO 1-1-5 | 12/16」 reopened with only 「Video: 15-16-17歲孩子」
  running (other 4 ads paused), exempt like the 林書豪 campaigns.
- 12/15 23:34 MYT the operator reopened by hand (「我把之前的都重开了」): 「US East+Midwest | 城市级 | F&R | 新影片 V1–V8」
  (新V8 ad set RM60), 「US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Business & Industry | 林書豪+15歲+新V6 | 12/9 scale」
  (RM100), 「US East+Midwest | Broad A+ | 新影片 V1–V8」 (新V5 / 新馬V7 / 新V6, RM50 each) and 「US East+Midwest | 州级 7州+Ontario |
  CBO 1-1-3 | Business & Industry | 12/9 live」 (RM72). None has a sale in the paid list, so the CPL rule applies, counted only on
  spend since the reopen (fresh RM100 test per budget owner) unless the operator says otherwise.
- 12/15 ~23:45 MYT (operator 「花太少了」 → 「可以，加」): 「US East+Midwest | Food兴趣 | CBO 1-1-2 | 华人孩子+林書豪 | 12/16」 raised
  RM144 → RM173 (+20%); read back ACTIVE at RM173.
- 12/16 ~09:40 MYT (operator 「我还可以怎么建」 → 「可以 建 现在，也加」):
  · 「US East+Midwest | Broad A+ | 新影片 V1–V8」 ad sets 新V5 + 新V6 RM50 → RM60 (+20%, before the live day starts at
    MYT 13:00); read back ACTIVE at RM60. 新馬V7 stays off (operator switched it off again at 23:36).
  · Built PAUSED 「US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Food兴趣 × 13–17岁孩子父母 | 12/16」 (120256391622070558,
    RM100, age 35–55, Advantage+ audience off): Food 1-1-4 interests AND Parents with teenagers (13-17) 6023005681983;
    ads 15-16-17歲 + 孩子15歲以上 + Video 6 (no 林書豪). Why: all buyers' children are 10+; CA's food-interest-AND-parents
    audience sold. Script: scripts/build_em_dec16_food_teen_parents.py. Untested combos checked first: 健康营养 / 教育升学 /
    篮球运动 新受众, Broad A+ 新馬 5 支 and 城市级 F&R 12/9 live all ran 12/9 week at CPL > RM100.
  · Operator switched it on at MYT 10:32 (new creative versions in Power Editor, IG Explore removed); delivering 11:07.
- 12/16 13:14 MYT (EST day 12/15 closed: RM970 / 3): 「US East+Midwest | Food兴趣 | CBO 1-1-2 | 华人孩子+林書豪 | 12/16」
  paused by rule — RM606 / 6, CPL RM101 (> RM100). Week at that point RM3,272 / 22 (CPL ≈ RM149).
- 12/16 ~16:15 MYT (operator: 「我看到有些星期四到现在的广告，cpl 有点贵」 → 「跟你的建議，3 个豁免的 campaign 都关掉」):
  exemption ended. Paused 「US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Food兴趣 | 12/9 scale」 (RM390 / 2, CPL RM195;
  its 林書豪 RM137 / 0 since 12/10), 「US East+Midwest | 财富兴趣 | CBO 1-1-5 | 12/16」 (RM183 / 1) and 「US East-Midwest |
  Food兴趣 x 4强素材 | 1-1-4」 (RM877 / 7, CPL RM125). Read back PAUSED. Left running (≈ RM452/day): B&I 林書豪+15歲+新V6
  12/9 scale (RM111 / 2 since 12/15; its 林書豪 ad RM43 / 3 this week), Broad A+ 新V5 / 新V6, B&I 12/9 live, 城市级 F&R 新V8,
  Food兴趣 × 13–17岁孩子父母. Lesson: sales-history exemptions let three campaigns run at CPL RM125–195 — next week apply the
  CPL rule to every campaign from the start.
- 12/16 ~21:08 MYT operator 「21:30 关」 (same as the 12/9 live, paused MYT 12/9 21:30): pause-all moved from MYT 12/17
  06:00 to MYT 12/16 21:30 (trig_013BDzXSEmkEiBEHnuCvPgC5), recheck to 21:35 (trig_01UqiuYk4n2w1pGw8TQdKUKW). Last
  2-hourly report MYT 21:13; the 12/17 01:13–05:13 live-day reports disabled.
- 12/16 21:14 MYT: 「US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Business & Industry | 12/9 live」 paused by the 0-reg
  rule (RM115 / 0 since the reopen). 21:16 MYT operator 「现在关」 → the last four paused at once (B&I 林書豪+15歲+新V6 12/9
  scale RM176 / 4 since 12/15, Broad A+ 新影片 V1–V8, 城市级 F&R 新影片, Food兴趣 × 13–17岁孩子父母 RM67 / 0); read back —
  nothing ACTIVE. 21:30 pause task deleted (not needed); 21:35 recheck kept.
  END OF 12/16 WEEK: RM3,533 / 24 reg, CPL ≈ RM147 (12/9 week: RM3,870 / 46, CPL ≈ RM84). Best this week: B&I 林書豪+15歲+新V6
  12/9 scale (CPL ≈ RM44 since 12/15; its 林書豪 ad RM43 / 3). Sales verdict after the 12/16 live from the paid list.
- 12/16 21:35 recheck: all 40 EM campaigns PAUSED. Operator 21:4x 「先不要开广告」: EM stays OFF until the operator says
  otherwise — no reopen schedule exists; the 2-hourly report task is disabled. Do not reopen or build anything without an
  explicit operator go-ahead.
- 12/17 15:00 MYT sales check (operator 「直播后帮我对付费学员表看成交」): the paid tab has 3 rows dated 2026-12-17 (rows
  158–160, $997 each) but no contact, webinar (K) or UTM (L–N) yet — not attributable; possibly placeholders (as with the
  blank 11/19 / 11/26 rows). New read-only workflow adbot-us-match-new-sales.yml (scripts/us_match_new_sales.py) matches new
  sales to 🇺🇸 Register inside the runner and prints only date / amount / source / UTM. Re-check MYT 12/18 12:30.
  Operator 12/17: 「不是真的成交」 — rows 158–160 are placeholders, not sales. 12/16 live: 0 confirmed sales so far.
  12/18 12:30 MYT re-check: sheet unchanged (no new rows from 12/16 on) — still 0 confirmed sales; asked the operator.
  Operator 12/18: 「没有成交」 — FINAL: 12/16 EM live = 0 sales on RM3,533 ad spend (24 reg). Last two EM lives: 1 sale on
  RM7,403. EM ads stay OFF until the operator decides; any restart should change the creative first (CTR fell 7.7% → 5.0%).

### East+Midwest 12/31 new hooks (operator 2026-12-29)
- Operator brief: 6 new videos (Drive 马丁 US H1#–H6#, scripts 「马丁 美国 NOV 2026 Video Scripts」 Hook 1–6), 2 campaigns
  × 3 ads, start 12/31 00:00. Audience pick from the US paid list (74 ad-attributed US sales, Canada + email excluded):
  parents audiences 27, Food 17, F&R 10, Broad 7, other 13. Operator chose kids 3–17 and the ad set names
  「Food & Drink + Bread + Milk」 / 「Parents 3-17 + Engaged」; ad names 「Hook N：標題」 (MY format).
- Copy (operator, 繁體): per-ad opening (4–5 lines) + the operator's fixed common block and ending (👨‍🏫 想讓孩子健康長高？…
  hashtags), verbatim, converted to 繁體. Stored in scripts/data/em_dec31_copy.json.
- Built PAUSED 12/29 (scripts/build_em_dec31_hooks.py, run 52529322005), RM100/day CBO each, age 35–65, Advantage+ audience
  off, geo / placements from the 7州+Ontario B&I ad set, exclude 15-day registrants + buyers, ad set start 2026-12-31
  00:00 MYT (= 12/30 11:00 EST), no end_time:
  · 120256570896810558 「US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Food & Drink + Bread + Milk | Hook 1–3 | 12/31」
    ad set 120256570897170558; ads Hook 1 120256570905290558, Hook 2 120256570912880558, Hook 3 120256570926300558.
  · 120256570926800558 「US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Parents 3-17 + Engaged | Hook 4–6 | 12/31」
    ad set 120256570928220558; ads Hook 4 120256571037590558, Hook 5 120256571070880558, Hook 6 120256571079230558.
  Operator to set strategy type / IG account / placements by hand, then switch on.
  Parents 3-17 + Engaged is one OR group (parents 3–17 OR Engaged Shoppers OR shopping interests), as in Nov; operator
  12/29 「保持原样」 — keep it as is.
- Monitoring (operator 12/29 「要，开始投放后照规则盯，每2小时汇报」): scheduled tasks trig_01CVVXq1ZmfvjXyf5LDz2VA6 (12/31)
  and trig_01YAt9HrLTMY7XhDdb7TSbbf (January), MYT :13 at 01/03/05/07/09/11/13/19/21/23. Rules per ad and per campaign:
  ≥ RM100 with 0 reg → pause; ≥ RM100 and CPL > RM100 → pause; ⚠ RM85–100; no raises without the operator.
- Reopen (operator 12/30 「Okay」 to the review of all paused EM campaigns, 11/1–12/16 numbers): at MYT 12/31 00:00
  (trig_01LS5gw3rz6T8yfms51kcmcJ) activate 「US East+Midwest | 州级 7州+Ontario | CBO 1-1-3 | Business & Industry |
  林書豪+15歲+新V6 | 12/9 scale」 (RM401 / 6, CPL RM67; RM100) and 「US East+Midwest | Broad A+ | 新影片 V1–V8」 (RM3,473 / 46,
  CPL RM76; only 新V5 + 新V6 ad sets, RM60 each). Not reopened: Food 1-1-4 and Food 12/9 scale (CPL ≈ RM90 overall but
  RM125–200 last week, and they overlap the new Food & Drink + Bread + Milk campaign), B&I 12/9 live (0 reg after the
  12/15 reopen), 华人孩子+林書豪 (RM101), 城市级 F&R (RM106 / RM119), all 12/16-week tests. Daily total with the two new
  campaigns ≈ RM420. Monitors updated to cover all four; reopened ones counted from 12/30 EST.
- BUDGET RULE (operator 12/30): every new campaign / ad set starts at ≤ RM100/day (also 1-1-3 CBO); scale later in +20%
  steps with the operator's OK. Weekly target ≈ RM5,000.
- SG/MY videos for the US (operator 12/30 「照三个方案建」): the 16 new SG/MY hooks (Drive folder 1iuXZfRz…, scripts 「马丁 新马
  NOV 2026 Video Scripts」) were transcribed (adbot-transcribe-drive-videos.yml). Not for the US — they name 新馬 / Malaysia /
  Singapore / Milo: H2, H6, H8, H11, H12, H14, H16. MY winners checked (MY repo adbot-inspect-videos.yml): Sinus Hook Edit 08 ✅
  (country list only), 我13歲173 ✅, MAY Hook 1 ✗ (「400 多個馬來西亞和新加坡的家庭」). Built PAUSED, RM100 CBO each, start 12/31
  00:00 MYT (scripts/build_em_dec31_sgmy.py, run 52670715614; copy scripts/data/em_dec31_sgmy_copy.json):
  · 120256577447600558 「… | Broad Advantage+ | 新馬 生長板 H3/H5/H13 | 12/31」 (Advantage+ audience on, 25–65 / suggest 35–65)
  · 120256577534040558 「… | Family & Relationships | 新馬 基因 H10/H9/H7 | 12/31」
  · 120256577580110558 「… | Health & Wellness | 新馬赢家 | 12/31」 (H15 購物車, Sinus Hook Edit 08, 我13歲173)
  Daily total if all switched on: RM720 (≈ RM5,040 / week). Monitors cover all seven campaigns.
- 12/30 ~12:40 MYT operator 「我开启了」 (edited the ads in Power Editor; Audience Network now off on all five ad sets) but the
  read-back showed the five new campaigns and the three SG/MY ad sets still PAUSED at their own level. Activated them via
  adbot-set-status (run 52681276158): five campaigns + 3 ad sets → ACTIVE; all 15 ads ACTIVE. No spend before the ad set
  start 2026-12-31 00:00 MYT. The two old campaigns still reopen at 00:00 via trig_01LS5gw3rz6T8yfms51kcmcJ.
- 12/31 00:00 MYT reopen done (run 52786714908): 「… | Business & Industry | 林書豪+15歲+新V6 | 12/9 scale」 and 「US East+Midwest |
  Broad A+ | 新影片 V1–V8」 ACTIVE; in Broad A+ only 新V5 / 新V6 ad sets ACTIVE (all others PAUSED). Running now: 7 campaigns, 20
  ads, RM720/day. No ad disapproved among the running ones.
- 12/31 ~02:02 MYT operator 「广告先暂时关掉，星期五 1 号 早上 10am 才开」: all seven campaigns paused at campaign level (run
  52808516049; read back, nothing ACTIVE). First hour 12/31 00:00–01:13: RM86 / 1 reg (新馬 Hook 13). Reopen scheduled Fri
  2027-01-01 10:00 MYT (trig_01QsUchxL1HcdStKSJB2ogX5); the 12/31 monitor trigger disabled; the January monitor stays silent
  until the reopen and reports from 1/1 11:13 MYT.
- 2027-01-01 10:01 MYT reopen done (run 53072912426): all seven campaigns ACTIVE, 8 ad sets (Broad A+ 新影片 only 新V5 / 新V6),
  20 ads ACTIVE, none disapproved. RM720/day. 2-hourly monitor resumes 11:13 MYT.
- 1/1 13:13 MYT rule pause (run 53093138749): 「US East+Midwest | Broad A+ | 新影片 V1–V8」 RM120.79 / 0 reg since 12/30 EST
  (新V5 RM61.42, 新V6 RM59.37) → campaign ≥ RM100 with 0 reg → PAUSED. Read back PAUSED. 6 campaigns left, RM600/day.
  ⚠ 「… | Business & Industry | 林書豪+15歲+新V6 | 12/9 scale」 RM98.42 / 1 (CPL 98, in RM85–100 band).
- 1/1 19:13 MYT rule pause (run 53130517972), since 12/30 EST: 「… | Business & Industry | 林書豪+15歲+新V6 | 12/9 scale」
  RM130.05 / 1 (CPL 130; ad MAR Video 5 林書豪story DISAPPROVED by Meta 1/1 04:07 EST) and 「… | Food & Drink + Bread + Milk |
  Hook 1–3 | 12/31」 RM113.00 / 1 (CPL 113; all from Hook 3 RM90) → CPL > RM100 → both PAUSED, read back. 4 campaigns left,
  RM400/day. Total since start RM704.95 / 5 reg. Broad A+ 新影片 (paused 13:13) got a late reg: RM125.03 / 1.
- 1/1 21:13 MYT rule pause (run 53143541554), since 12/30 EST: 「… | Broad Advantage+ | 新馬 生長板 H3/H5/H13 | 12/31」
  RM108.13 / 1 (CPL 108), 「… | Family & Relationships | 新馬 基因 H10/H9/H7 | 12/31」 RM102.40 / 1 (CPL 102), 「… | Parents
  3-17 + Engaged | Hook 4–6 | 12/31」 RM105.26 / 0 → all PAUSED, read back. Only 「… | Health & Wellness | 新馬赢家 | 12/31」
  still running (RM112.33 / 2, CPL 56; 新馬 Video：我13歲身高173 RM89.77 / 2), RM100/day. Total RM800.83 / 7 reg, CPL 114.
- 1/1 22:29 MYT operator 「把关的那些帮我开回去，因为我发现我忘记换了热气，所以才会导致到 CPL 高。我现在换。」: the six paused
  campaigns re-activated (run 53151917216); read back: 7 campaigns / 8 ad sets ACTIVE (Broad A+ 新影片 only 新V5 / 新V6), RM720/day.
  RM100 rules reset: from now they count only spend / reg after the reopen (baselines stored in trig_01YAt9HrLTMY7XhDdb7TSbbf).
- EST 1/1 full day (7 campaigns): RM1,086.13 / 15 reg, CPL 72. Since reopen to 1/2 13:13 MYT: RM789.56 / 12 reg, CPL 66
  (Food Hook 1–3 RM94 / 4; B&I 12/9 scale RM123 / 3; Parents Hook 4–6 RM108 / 2 — Hook 6 got both).
- 1/2 13:13 MYT rule pause (run 53252820033): 「… | Broad Advantage+ | 新馬 生長板 H3/H5/H13 | 12/31」 since reopen RM101.06 / 1
  (CPL 101 > RM100) → PAUSED, read back. 6 campaigns left, RM620/day. ⚠ Broad A+ 新影片 since reopen RM182.65 / 2 (CPL 91).
- 1/2 14:54 MYT operator 「可以 加」: +20% on the two best since reopen — 「… | Food & Drink + Bread + Milk | Hook 1–3 | 12/31」
  and 「… | Business & Industry | 林書豪+15歲+新V6 | 12/9 scale」 RM100 → RM120 (run 53262837072, read back RM120). Total RM660/day.
- 1/2 19:13 MYT rule pause (run 53289452312): 「… | Family & Relationships | 新馬 基因 H10/H9/H7 | 12/31」 since reopen
  RM102.79 / 0 → PAUSED, read back. 5 campaigns left, RM560/day. Since reopen total RM895.35 / 14 (CPL 64); Broad A+ 新影片
  RM206.49 / 4 (CPL 52). ⚠ Health & Wellness 新馬赢家 RM98.12 / 0.
- 1/2 21:13 MYT rule pause (run 53302363756): 「… | Health & Wellness | 新馬赢家 | 12/31」 since reopen RM117.32 / 0 → PAUSED,
  read back. 4 campaigns left (Food RM120, B&I RM120, Parents RM100, Broad A+ 新影片 2×RM60) = RM460/day. Since reopen
  RM1,003 / 14 (CPL 72). Meta: account 「Payment Needed」 1/2 06:47 EST → billed, Active again 06:57 EST.

## Timing
- No scheduled start/end times on ad sets. The operator switches sides by hand on Malaysia
  Thursday morning (2026-11-04 decision).
- 加州 account time zone is Asia/Kuala_Lumpur; 美東美中 is America/New_York.

## Identity
- Every ad: Facebook Page **馬丁藥師｜兒童身高管理專家 `1180683238455992`** + Instagram
  **martinyaoshi.us**. API id `17841415309062626`; Ads Manager shows the same account as
  `36101311622850677` (the API rejects that format). Threads = use Instagram account.
  WhatsApp +60 11-2548 7541 comes from the Page link — verify on one ad after each build.
- **Always create new posts** (new creatives via object_story_spec). Do NOT reuse existing
  post IDs — this supersedes the existing-post approach in the East+Midwest handoff.

## Build rules
- **ABO, RM50/day per ad set**, one video per ad set, `is_adset_budget_sharing_enabled=False`.
- Objective OUTCOME_SALES, optimise CompleteRegistration on that side's pixel.
- Exclude people who registered in the last **15 days** (per-account website audience).
- Age 35–65, locales 20/21/22 (all Chinese), location type home + recent.
- Region / interest IDs resolved live and read back — never guessed.
- Built **PAUSED**; operator approves before anything goes live.
- UTM: `utm_source={{adset.name}}&utm_medium={{placement}}&utm_campaign={{campaign.name}}&utm_content={{ad.name}}`
- Naming prefix: `US West | …` and `US East+Midwest | …`; ad sets named after targeting.
- Videos uploaded via CI (the MCP upload path is not open on these accounts).

## After every build — operator sets these by hand (2026-11-06)
The API route for these two was not found (WhatsApp `wamo_whatsapp_identity_spec` read back
empty even on operator-edited creatives; no strategy-type field showed in the ad set diff).
The operator chose to keep doing them by hand, so every build report must remind them:
1. **Customer life cycle strategy → Strategy type = "Get conversions from all audiences"**
   on every new ad set.
2. **Identity → WhatsApp phone number = +60 11-2548 7541** on every new ad (Page
   馬丁藥師｜兒童身高管理專家, Instagram martinyaoshi.us, Threads = Use Instagram account).
3. **Publish** after editing (Ads Manager saves bulk edits as a draft first).
If a later before/after read-back on one object reveals the fields, automate them then.
Tool for that: `adbot-diff-object-fields` with `only_fields` (cheap; the full dump gets
rate-limited).

## Copy rules
- Name: **馬丁醫師**. Script: **繁體**. Punctuation: full-width （，。！？：）.
- Paragraph blocks, lines stacked inside a block, blank line only between blocks. No markdown.
- One best version only; show copy for approval before building.
- Compliance: the operator reviewed the funnel doc's lines and chose to keep the original
  claims, including 「每年實現健康增高6cm-8cm」, ethnic/peer height comparison and the 醫師
  framing (2026-11-04). Brand number is 10,000+ 名孩子.

## Sales data
- Paid students: sheet tab `🇺🇸 Paid Student List ($799)`, matched by UTM ad name. Operator
  confirmed it is current as of 2026-11-04 (latest sale 2026-10-09).
- Rankings: `adbot-us-top-ads` workflow (merges name variants, excludes Canada).
- 2026-11-20 check (operator confirmed the only real new sale is the one below; blank 11/19 /
  11/26 rows in the tab are placeholders): EM 11/12–11/18 week = 0 sales from its 53 new
  registrants so far; the 11/19 live sold 1 (USD 997) to an Aug lead (美東美中 webinar_aug28,
  Food & Drink interest, MAR Video 5 林書豪 story, child 13–15). West 11/12 week: 1 sale (城市级
  Broad, old V1) on RM6,779. Final CPA verdicts still at 11/26 (West) / 12/2 (EM).
- Lead quality (23 US buyers matched to the 🇺🇸 Register quiz): every buyer's child is 10+
  (10–12: 8, 13–15: 10, 16+: 5); 157 registrants with a child aged 3–9 → 0 buyers. Conversion:
  10–12 ≈ 4.2%, 13–15 ≈ 3.7%, 16+ ≈ 3.1%. The EM week had 19/53 (36%) under-10 registrants vs
  ~20% historically (新V5 4/9, 城F 新V8 4/7; 新馬 V7 only 1/6); West 11/12 week ~19/37.
  → Judge ads on cost per 10+ registration, not raw CPL (EM week ≈ RM154 vs raw RM95). At ~3.7%
  conversion the RM1,000 CPA target needs ~RM37 per 10+ registration. Next rotation: creatives and
  copy aimed at 10–15 / puberty, and retest MAR Video 5 林書豪 story.
