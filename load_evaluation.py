import sqlite3
import json

with open("data/expected_decisions.json") as file:
    decisions = json.load(file)

with open("data/test_claims.json") as file:
    claims = json.load(file)

claim_ids = {claim["claim_id"] for claim in claims}
decision_ids = {item["claim_id"] for item in decisions}

assert claim_ids == decision_ids, "Claim IDs do not match"

conn = sqlite3.connect("answer_key.db")

conn.execute("PRAGMA foreign_keys = ON")

cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS evaluation_claim_ids (
        claim_id TEXT PRIMARY KEY
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS expected_decisions (
        claim_id TEXT PRIMARY KEY,
        decision TEXT,
        reason TEXT,
        FOREIGN KEY (claim_id)
            REFERENCES evaluation_claim_ids(claim_id)
    )
""")

for claim in claims:

    cursor.execute("""
        INSERT OR IGNORE INTO evaluation_claim_ids
        VALUES (?)
    """, (claim["claim_id"],))

for item in decisions:

    cursor.execute("""
        INSERT INTO expected_decisions
        VALUES (?, ?, ?)
        ON CONFLICT(claim_id) DO UPDATE SET
            decision = excluded.decision,
            reason = excluded.reason
    """, (
        item["claim_id"],
        item["decision"],
        item["reason"]
    ))

conn.commit()

cursor.execute("SELECT COUNT(*) FROM expected_decisions")

print("Expected decisions loaded:", cursor.fetchone()[0])

conn.close()