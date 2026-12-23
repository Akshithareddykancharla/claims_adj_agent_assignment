import sqlite3

conn = sqlite3.connect("claims.db")

conn.execute("PRAGMA foreign_keys = ON")

cursor = conn.cursor()

cursor.executescript("""

CREATE TABLE IF NOT EXISTS customers (
    customer_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    policy_id TEXT NOT NULL,
    FOREIGN KEY (policy_id) REFERENCES policies(policy_id)
        DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE IF NOT EXISTS policies (
    policy_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    policy_type TEXT,
    start_date TEXT,
    end_date TEXT,
    coverage_limit REAL,
    deductible REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE IF NOT EXISTS policy_exclusions (
    policy_id TEXT NOT NULL,
    exclusion TEXT NOT NULL,
    PRIMARY KEY (policy_id, exclusion),
    FOREIGN KEY (policy_id) REFERENCES policies(policy_id)
);

CREATE TABLE IF NOT EXISTS claim_history (
    history_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    policy_id TEXT NOT NULL,
    incident_date TEXT,
    claim_type TEXT,
    claim_amount REAL,
    decision TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (policy_id) REFERENCES policies(policy_id)
);

CREATE TABLE IF NOT EXISTS test_claims (
    claim_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    policy_id TEXT NOT NULL,
    incident_date TEXT,
    claim_type TEXT,
    claim_amount REAL,
    incident_cause TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (policy_id) REFERENCES policies(policy_id)
);

CREATE TABLE IF NOT EXISTS claim_documents (
    claim_id TEXT NOT NULL,
    document TEXT NOT NULL,
    PRIMARY KEY (claim_id, document),
    FOREIGN KEY (claim_id) REFERENCES test_claims(claim_id)
);

""")

conn.commit()

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
)

for table in cursor.fetchall():
    print("Table created:", table[0])

import json
from pathlib import Path


def read_json(filename):

    with open(Path("data") / filename, "r") as file:
        return json.load(file)


customers = read_json("customers.json")
policies = read_json("policies.json")


# Insert customers
for customer in customers:

    cursor.execute("""
        INSERT INTO customers (
            customer_id, name, policy_id
        )
        VALUES (?, ?, ?)
        ON CONFLICT(customer_id) DO UPDATE SET
            name = excluded.name,
            policy_id = excluded.policy_id
    """, (
        customer["customer_id"],
        customer["name"],
        customer["policy_id"]
    ))


# Insert policies
for policy in policies:

    cursor.execute("""
        INSERT INTO policies (
            policy_id, customer_id, policy_type,
            start_date, end_date, coverage_limit,
            deductible
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(policy_id) DO UPDATE SET
            customer_id = excluded.customer_id,
            policy_type = excluded.policy_type,
            start_date = excluded.start_date,
            end_date = excluded.end_date,
            coverage_limit = excluded.coverage_limit,
            deductible = excluded.deductible
    """, (
        policy["policy_id"],
        policy["customer_id"],
        policy["policy_type"],
        policy["start_date"],
        policy["end_date"],
        policy["coverage_limit"],
        policy["deductible"]
    ))


conn.commit()

print("Customers loaded:", len(customers))
print("Policies loaded:", len(policies))

# Load policy exclusions
for policy in policies:

    cursor.execute(
        "DELETE FROM policy_exclusions WHERE policy_id = ?",
        (policy["policy_id"],)
    )

    for exclusion in policy["exclusions"]:

        cursor.execute("""
            INSERT INTO policy_exclusions
            VALUES (?, ?)
        """, (
            policy["policy_id"],
            exclusion
        ))


# Load historical claims
history = read_json("claim_history.json")

for claim in history:

    cursor.execute("""
        INSERT INTO claim_history
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(history_id) DO UPDATE SET
            customer_id = excluded.customer_id,
            policy_id = excluded.policy_id,
            incident_date = excluded.incident_date,
            claim_type = excluded.claim_type,
            claim_amount = excluded.claim_amount,
            decision = excluded.decision
    """, (
        claim["history_id"],
        claim["customer_id"],
        claim["policy_id"],
        claim["incident_date"],
        claim["claim_type"],
        claim["claim_amount"],
        claim["decision"]
    ))


# Load test claims
test_claims = read_json("test_claims.json")

for claim in test_claims:

    cursor.execute("""
        INSERT INTO test_claims
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(claim_id) DO UPDATE SET
            customer_id = excluded.customer_id,
            policy_id = excluded.policy_id,
            incident_date = excluded.incident_date,
            claim_type = excluded.claim_type,
            claim_amount = excluded.claim_amount,
            incident_cause = excluded.incident_cause
    """, (
        claim["claim_id"],
        claim["customer_id"],
        claim["policy_id"],
        claim["incident_date"],
        claim["claim_type"],
        claim["claim_amount"],
        claim["incident_cause"]
    ))

    # Normalize claim documents
    cursor.execute(
        "DELETE FROM claim_documents WHERE claim_id = ?",
        (claim["claim_id"],)
    )

    for document in claim["documents"]:

        cursor.execute("""
            INSERT INTO claim_documents
            VALUES (?, ?)
        """, (
            claim["claim_id"],
            document
        ))


conn.commit()

# Verify row counts
tables = [
    "customers",
    "policies",
    "policy_exclusions",
    "claim_history",
    "test_claims",
    "claim_documents"
]

print("\n--- Database Row Counts ---")

for table in tables:

    cursor.execute(f"SELECT COUNT(*) FROM {table}")

    print(table, ":", cursor.fetchone()[0])


conn.close()