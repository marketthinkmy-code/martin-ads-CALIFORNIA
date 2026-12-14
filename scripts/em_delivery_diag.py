"""Read-only: why is the East+Midwest account not delivering? Prints account spend-limit / billing
fields and the issues_info / delivery status of every ACTIVE campaign, ad set and ad. No customer data."""
from __future__ import annotations

import json

from adbot.commands import graph_client
from adbot.settings import load_settings

ACCT = "act_921653460987535"


def show(label, obj):
    print(f"{label}: {json.dumps(obj, ensure_ascii=False)}", flush=True)


def safe(g, path, params):
    try:
        return g._request("GET", path, params=params)
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)[:400]}


def main() -> None:
    g = graph_client(load_settings())
    show("ACCOUNT", safe(g, ACCT, {"fields": "account_status,disable_reason,spend_cap,amount_spent,balance,"
                                             "is_prepay_account,currency,timezone_name,min_daily_budget,"
                                             "funding_source_details,has_page_authorized_adaccount"}))
    for lvl in ("campaigns", "adsets", "ads"):
        rows = g._get_all(f"{ACCT}/{lvl}", {"fields": "id,name,effective_status,configured_status,issues_info,"
                                                     "recommendations", "limit": 200,
                                            "effective_status": json.dumps(["ACTIVE", "WITH_ISSUES", "IN_PROCESS",
                                                                            "PENDING_BILLING_INFO"])})
        print(f"\n=== {lvl} ({len(rows)}) ===", flush=True)
        for r in rows:
            print(f"{r.get('effective_status')}/{r.get('configured_status')}  {r.get('name')} ({r.get('id')})"
                  f"  issues={json.dumps(r.get('issues_info'), ensure_ascii=False)}", flush=True)
    for preset in ("today", "yesterday"):
        rows = g.account_insights(ACCT, level="account", fields="spend,impressions,reach", date_preset=preset)
        show(f"INSIGHTS {preset}", rows)


if __name__ == "__main__":
    main()
