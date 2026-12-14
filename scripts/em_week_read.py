"""Read-only fallback: East+Midwest campaign and ad spend / registrations for a window.

Used when the Meta MCP insights read fails. Prints campaign/ad names, spend and pixel
registrations only — no customer data. Args: since until (YYYY-MM-DD, account time zone).
"""
from __future__ import annotations

import sys

from adbot.commands import graph_client
from adbot.monitor_cpl import extract_results, result_action_type
from adbot.settings import load_settings

ACCT = "act_921653460987535"


def main() -> None:
    since, until = sys.argv[1], sys.argv[2]
    s = load_settings()
    g = graph_client(s)
    tok = result_action_type(s.meta.conversion_event)
    tr = {"since": since, "until": until}
    for level, fields in (("campaign", "campaign_id,campaign_name,spend,actions"),
                          ("ad", "campaign_name,ad_id,ad_name,spend,actions")):
        print(f"\n=== {level} {since}..{until} (event {tok}) ===")
        tot_s = tot_r = 0.0
        for r in g.account_insights(ACCT, level=level, fields=fields, time_range=tr):
            sp = float(r.get("spend") or 0)
            rg = float(extract_results(r.get("actions"), tok) or 0)
            tot_s += sp
            tot_r += rg
            name = r.get("campaign_name", "") if level == "campaign" else \
                f"{r.get('campaign_name', '')} :: {r.get('ad_name', '')} ({r.get('ad_id', '')})"
            print(f"{sp:9.2f}  {rg:4.0f}  {name}")
        print(f"TOTAL {tot_s:.2f} / {tot_r:.0f}")


if __name__ == "__main__":
    main()
