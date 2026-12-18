import sqlite3

conn = sqlite3.connect("claims.db")
cursor = conn.cursor()

passed = 0
total = 0


def check(name, condition):

    global passed, total

    total += 1

    if condition:
        passed += 1
        print(f"PASS: {name}")
    else:
        print(f"FAIL: {name}")


# Check expected row counts
expected_counts = {
    "customers": 50,
    "policies": 50,
    "claim_history": 46,
    "test_claims": 11,
    "policy_exclusions": 150,
    "claim_documents": 29
}

for table, expected in expected_counts.items():

    cursor.execute(f"SELECT COUNT(*) FROM {table}")

    actual = cursor.fetchone()[0]

    check(f"{table}: {actual} rows", actual == expected)


# Check foreign key relationships
cursor.execute("PRAGMA foreign_key_check")

check("Foreign key integrity", len(cursor.fetchall()) == 0)


# Check database integrity
cursor.execute("PRAGMA integrity_check")

check("Database integrity", cursor.fetchone()[0] == "ok")


# Check exclusion filtering
cursor.execute("""
    SELECT COUNT(*)
    FROM policy_exclusions
    WHERE exclusion = ?
""", ("intoxication",))

check("Exclusion filtering", cursor.fetchone()[0] == 50)


# Check policy date comparison
cursor.execute("""
    SELECT COUNT(*)
    FROM test_claims c
    JOIN policies p ON c.policy_id = p.policy_id
    WHERE c.incident_date BETWEEN p.start_date AND p.end_date
""")

check("Policy date comparison", cursor.fetchone()[0] == 10)


# Check answer key isolation
cursor.execute("""
    SELECT name FROM sqlite_master
    WHERE type = 'table'
    AND name = 'expected_decisions'
""")

check("Answer key excluded from claims database",
      cursor.fetchone() is None)

conn.close()


# Validate evaluation database
evaluation = sqlite3.connect("answer_key.db")

cursor = evaluation.cursor()

cursor.execute("SELECT COUNT(*) FROM expected_decisions")

check("Expected decisions count", cursor.fetchone()[0] == 11)

cursor.execute("PRAGMA foreign_key_check")

check("Evaluation foreign key integrity",
      len(cursor.fetchall()) == 0)

evaluation.close()


print(f"\nFinal Result: {passed}/{total} checks passed")