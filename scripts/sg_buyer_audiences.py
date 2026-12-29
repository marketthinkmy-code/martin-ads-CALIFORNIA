"""READ-ONLY: which audiences (UTM ad set) / campaigns / ads sold to SINGAPORE parents.

Reads 'Paid Student List (RM1997)' (MY + SG buyers). A buyer counts as SG when the phone,
normalised inside the runner, starts with 65 (8-digit SG number) or is listed with country SG in
'AUDIT · SG only'. Prints ONLY aggregate counts by UTM ad set / campaign / ad / kid age / year —
never a name, email or phone. No writes.
"""
from __future__ import annotations

import re
from collections import Counter

from adbot.clients.sheets import SheetsClient
from adbot.settings import load_settings

PAID = "Paid Student List (RM1997)"
AUDIT = "AUDIT · SG only"


def digits(v):
    return re.sub(r"\D", "", v or "")


def is_sg(d):
    return (d.startswith("65") and len(d) == 10 and d[2] in "689") or (len(d) == 8 and d[0] in "89" and False)


def main() -> None:
    s = load_settings()
    sc = SheetsClient(s.secrets.google_sa_json)
    ssid = s.cpa.spreadsheet_id

    sg_phones = set()
    try:
        au = sc.read_tab(ssid, AUDIT)
        hdr = [c.strip().lower() for c in au[0]]
        pc = next(i for i, c in enumerate(hdr) if "phone" in c)
        cc = next((i for i, c in enumerate(hdr) if c == "country"), None)
        st = next((i for i, c in enumerate(hdr) if "source" in c), None)
        src = Counter()
        for r in au[1:]:
            d = digits(r[pc] if pc < len(r) else "")
            ctry = (r[cc] if cc is not None and cc < len(r) else "").strip().upper()
            if d and (ctry in ("SG", "SINGAPORE") or d.startswith("65")):
                sg_phones.add(d[-8:])
                src[(r[st] if st is not None and st < len(r) else "").strip()] += 1
        print(f"AUDIT · SG only: {len(sg_phones)} SG phones; by source tab: {dict(src.most_common(10))}")
    except Exception as e:  # noqa: BLE001
        print("AUDIT tab not usable:", e)

    rows = sc.read_tab(ssid, PAID)
    h = [c.strip().lower() for c in rows[0]]
    def col(*k):
        return next((i for i, c in enumerate(h) if any(x in c for x in k)), None)
    c_phone, c_amt, c_date = col("whatsapp"), col("purchase amount"), col("報名日期")
    c_src, c_camp, c_set, c_ad = col("source"), col("campaign name"), col("utm ads set"), col("utm ads name")
    c_age, c_kid = col("kids age"), col("几岁")
    print("cols:", c_phone, c_amt, c_date, c_src, c_camp, c_set, c_ad, c_age, c_kid)

    def g(r, i):
        return r[i].strip() if i is not None and i < len(r) else ""

    by_set, by_camp, by_ad, by_src, by_age, by_camp_set = Counter(), Counter(), Counter(), Counter(), Counter(), Counter()
    n_sg = n_all = n_sg_utm = 0
    for r in rows[2:]:
        if not g(r, c_amt) and not g(r, c_camp):
            continue
        d = digits(g(r, c_phone))
        if not d:
            continue
        n_all += 1
        if not (is_sg(d) or d[-8:] in sg_phones and d.startswith("65")) and not (d[-8:] in sg_phones and not d.startswith("60")):
            continue
        n_sg += 1
        camp, aset, ad = g(r, c_camp), g(r, c_set), g(r, c_ad)
        by_src[g(r, c_src) or "(blank)"] += 1
        by_age[g(r, c_age) or g(r, c_kid) or "(blank)"] += 1
        if camp or aset:
            n_sg_utm += 1
            by_set[aset or "(blank)"] += 1
            by_camp[camp or "(blank)"] += 1
            by_ad[ad or "(blank)"] += 1
            by_camp_set[(camp, aset)] += 1
    print(f"\npaid rows with phone: {n_all} · SG buyers: {n_sg} · SG with UTM: {n_sg_utm}")
    for title, c, k in (("AD SET (audience)", by_set, 30), ("CAMPAIGN", by_camp, 30), ("AD", by_ad, 25),
                        ("SOURCE / webinar", by_src, 25), ("KID AGE", by_age, 15)):
        print(f"\n== SG buyers by {title}")
        for name, v in c.most_common(k):
            print(f"{v:4d}  {name}")
    print("\n== SG buyers by CAMPAIGN › AD SET (top 25)")
    for (cp, st), v in by_camp_set.most_common(25):
        print(f"{v:4d}  {cp} › {st}")


if __name__ == "__main__":
    main()
