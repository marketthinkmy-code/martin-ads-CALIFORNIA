"""READ-ONLY: attribute new US paid sales whose UTM columns are still blank.

Reads 🇺🇸 Paid Student List ($799) rows dated on/after SINCE with an amount, matches each to
🇺🇸 Register by phone (last 9 digits) then email (lowercased) INSIDE the runner, and prints ONLY
non-PII fields: sheet row, purchase date, amount, matched-by (phone/email/none), register
created date, source/webinar, UTM campaign / ad set / ad. Names, emails and phones are never
printed. No writes anywhere.
"""
from __future__ import annotations

import datetime as dt
import os
import re

from adbot.clients.sheets import SheetsClient
from adbot.settings import load_settings

PAID_TAB = "🇺🇸 Paid Student List ($799)"
REG_TAB = "🇺🇸 Register"


def p9(v):
    d = re.sub(r"\D", "", v or "")
    return d[-9:] if len(d) >= 7 else ""


def em(v):
    v = (v or "").strip().lower()
    return v if "@" in v else ""


def pdate(v):
    v = (v or "").strip()
    for f in ("%B %d, %Y", "%d/%m/%Y", "%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y %H:%M:%S", "%Y-%m-%d %H:%M:%S"):
        try:
            return dt.datetime.strptime(v, f).date()
        except ValueError:
            pass
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})", v)
    if m:
        try:
            return dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        except ValueError:
            return None
    return None


def hdr(rows, must):
    for i, row in enumerate(rows[:20]):
        low = [str(c).strip().lower() for c in row]
        if any(must in c for c in low):
            return i, low
    raise SystemExit(f"no header with {must!r}")


def col(low, *keys, exclude=()):
    for j, c in enumerate(low):
        if any(k in c for k in keys) and not any(x in c for x in exclude):
            return j
    return None


def cell(row, j):
    return row[j].strip() if (j is not None and j < len(row)) else ""


def main() -> None:
    since = dt.date.fromisoformat(os.environ.get("SINCE", "2026-12-16"))
    s = load_settings()
    sc = SheetsClient(s.secrets.google_sa_json)
    ssid = s.cpa.spreadsheet_id

    paid = sc.read_tab(ssid, PAID_TAB)
    pi, pl = hdr(paid, "email")
    p_email = col(pl, "email")
    p_phone = col(pl, "whatsapp", "phone", "號碼", "号码")
    p_date, p_amt = 4, 5          # E, F
    p_web, p_camp = 10, 11        # K, L
    print(f"paid header row {pi + 1}: email col {p_email}, phone col {p_phone}")

    reg = sc.read_tab(ssid, REG_TAB)
    ri, rl = hdr(reg, "email")
    r_email = col(rl, "email")
    r_phone = col(rl, "whatsapp", "phone", "號碼", "号码")
    r_date = col(rl, "created", "date", "日期")
    r_src = col(rl, "source")
    r_camp = col(rl, "utm campaign", "campaign")
    r_set = col(rl, "ads set", "adset", "ad set")
    r_ad = col(rl, "ads name", "ad name")
    print(f"register header row {ri + 1}: cols email {r_email} phone {r_phone} date {r_date} "
          f"source {r_src} campaign {r_camp} set {r_set} ad {r_ad}")
    print("register header labels (non-PII):", [rl[j] for j in (r_date, r_src, r_camp, r_set, r_ad) if j is not None])

    by_p, by_e = {}, {}
    for row in reg[ri + 1:]:
        rec = (pdate(cell(row, r_date)), cell(row, r_src), cell(row, r_camp), cell(row, r_set), cell(row, r_ad))
        k = p9(cell(row, r_phone))
        if k:
            by_p.setdefault(k, []).append(rec)
        k = em(cell(row, r_email))
        if k:
            by_e.setdefault(k, []).append(rec)

    n = 0
    for i, row in enumerate(paid[pi + 1:], start=pi + 2):
        d = pdate(cell(row, p_date))
        amt = cell(row, p_amt)
        if not d or d < since or not amt:
            continue
        n += 1
        recs, how = by_p.get(p9(cell(row, p_phone))), "phone"
        if not recs:
            recs, how = by_e.get(em(cell(row, p_email))), "email"
        has_contact = bool(p9(cell(row, p_phone)) or em(cell(row, p_email)))
        print(f"\nSALE sheet row {i}: date {d} amount {amt} | sheet K={cell(row, p_web)!r} L={cell(row, p_camp)!r}"
              f" | has phone/email: {has_contact}")
        if not recs:
            print("   no Register match")
            continue
        recs = sorted(recs, key=lambda r: (r[0] or dt.date.min))
        before = [r for r in recs if r[0] and r[0] <= d] or recs
        best = before[-1]
        if not best[2]:
            withutm = [r for r in before if r[2]]
            if withutm:
                best = withutm[-1]
        print(f"   matched by {how}; {len(recs)} registration(s); chosen created {best[0]}")
        print(f"   source: {best[1]}\n   UTM campaign: {best[2]}\n   UTM ad set: {best[3]}\n   UTM ad: {best[4]}")
        others = [r for r in recs if r is not best]
        for r in others[-4:]:
            print(f"   (other reg {r[0]} | {r[1]} | {r[2]} | {r[4]})")
    print(f"\nTOTAL sales since {since}: {n}")


if __name__ == "__main__":
    main()
