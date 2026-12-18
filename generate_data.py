import json
from pathlib import Path

data_folder = Path("data")
data_folder.mkdir(exist_ok=True)

customers = []
policies = []

for i in range(1, 51):

    customer_id = f"CUST{i:03d}"
    policy_id = f"POL{i:03d}"

    customer = {
        "customer_id": customer_id,
        "name": f"Sample Customer {i}",
        "policy_id": policy_id
    }

    policy = {
        "policy_id": policy_id,
        "customer_id": customer_id,
        "policy_type": "Auto Insurance",
        "start_date": "2026-01-01",
        "end_date": "2026-12-31",
        "coverage_limit": 50000,
        "deductible": 500,
        "exclusions": [
            "intoxication",
            "intentional damage",
            "unlicensed driving"
        ]
    }

    customers.append(customer)
    policies.append(policy)


def save_json(filename, records):

    with open(data_folder / filename, "w") as file:
        json.dump(records, file, indent=4)

    print(f"Created {filename}: {len(records)} records")


save_json("customers.json", customers)
save_json("policies.json", policies)
claim_history = []

for i in range(1, 47):
    history = {
        "history_id": f"HIST{i:03d}",
        "customer_id": f"CUST{i:03d}",
        "policy_id": f"POL{i:03d}",
        "incident_date": "2026-03-15",
        "claim_type": "Vehicle Damage",
        "claim_amount": 1000 + (i * 100),
        "decision": "Denied" if i % 5 == 0 else "Approved"
    }

    claim_history.append(history)

save_json("claim_history.json", claim_history)
test_claims = []
expected_decisions = []

for i in range(1, 12):

    claim = {
        "claim_id": f"CLM{i:03d}",
        "customer_id": f"CUST{i:03d}",
        "policy_id": f"POL{i:03d}",
        "incident_date": "2026-06-15",
        "claim_type": "Vehicle Damage",
        "claim_amount": 2000 + (i * 500),
        "incident_cause": "collision",
        "documents": [
            "claim_form",
            "police_report",
            "repair_estimate"
        ]
    }

    decision = "Approved"
    reason = "Valid policy and required documents available"

    if i in [3, 8]:
        claim["incident_cause"] = "intoxication"
        decision = "Denied"
        reason = "Incident falls under policy exclusion"

    elif i in [5, 10]:
        claim["documents"] = ["claim_form"]
        decision = "Pending"
        reason = "Required documents are missing"

    elif i == 11:
        claim["incident_date"] = "2027-01-10"
        decision = "Denied"
        reason = "Incident occurred outside policy period"

    test_claims.append(claim)

    expected_decisions.append({
        "claim_id": claim["claim_id"],
        "decision": decision,
        "reason": reason
    })

save_json("test_claims.json", test_claims)
save_json("expected_decisions.json", expected_decisions)
