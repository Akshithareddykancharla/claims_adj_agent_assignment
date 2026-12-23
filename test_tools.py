from tools import (
    get_claim,
    get_customer,
    get_policy,
    get_policy_exclusions,
    get_claim_history,
    get_claim_documents
)

tests = [
    ("Get Claim",
     get_claim("CLM001").get("claim_id") == "CLM001"),

    ("Get Customer",
     get_customer("CUST001").get("customer_id") == "CUST001"),

    ("Get Policy",
     get_policy("POL001").get("policy_id") == "POL001"),

    ("Get Exclusions",
     "intoxication" in get_policy_exclusions("POL001")),

    ("Get Claim History",
     len(get_claim_history("CUST001")) > 0),

    ("Get Documents",
     "police_report" in get_claim_documents("CLM001")),

    ("Invalid Claim",
     "error" in get_claim("INVALID"))
]

passed = 0

for name, result in tests:
    if result:
        print(f"{name}: PASSED")
        passed += 1
    else:
        print(f"{name}: FAILED")

print(f"\nFinal result: {passed}/{len(tests)} passed")