import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "claims.db"


def get_claim(claim_id: str):
    with sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True) as conn:
        conn.row_factory = sqlite3.Row

        claim = conn.execute(
            "SELECT * FROM test_claims WHERE claim_id = ?",
            (claim_id,)
        ).fetchone()

    if claim:
        return dict(claim)

    return {"error": "Claim not found"}


def get_customer(customer_id: str):
    with sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True) as conn:
        conn.row_factory = sqlite3.Row

        customer = conn.execute(
            "SELECT * FROM customers WHERE customer_id = ?",
            (customer_id,)
        ).fetchone()

    if customer:
        return dict(customer)

    return {"error": "Customer not found"}


def get_policy(policy_id: str):
    with sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True) as conn:
        conn.row_factory = sqlite3.Row

        policy = conn.execute(
            "SELECT * FROM policies WHERE policy_id = ?",
            (policy_id,)
        ).fetchone()

    if policy:
        return dict(policy)

    return {"error": "Policy not found"}


def get_policy_exclusions(policy_id: str):
    with sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True) as conn:
        rows = conn.execute(
            "SELECT exclusion FROM policy_exclusions WHERE policy_id = ?",
            (policy_id,)
        ).fetchall()

    return [row[0] for row in rows]


def get_claim_history(customer_id: str):
    with sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True) as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute(
            "SELECT * FROM claim_history WHERE customer_id = ?",
            (customer_id,)
        ).fetchall()

    return [dict(row) for row in rows]


def get_claim_documents(claim_id: str):
    with sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True) as conn:
        rows = conn.execute(
            "SELECT document FROM claim_documents WHERE claim_id = ?",
            (claim_id,)
        ).fetchall()

    return [row[0] for row in rows]


if __name__ == "__main__":
    print("Exclusions:", get_policy_exclusions("POL001"))
    print("History:", get_claim_history("CUST001"))
    print("Documents:", get_claim_documents("CLM001"))