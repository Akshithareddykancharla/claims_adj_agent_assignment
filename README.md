
# claims_adj_agent_assignment

## Project Overview

A relational data storage and retrieval foundation for a claims adjudication agent using Python and SQLite.

## Technologies

- Python
- SQLite
- JSON
- SQL
- Relational Database Design

## Dataset

Self-generated fictional insurance data:

| File | Records |
|---|---:|
| customers.json | 50 |
| policies.json | 50 |
| claim_history.json | 46 |
| test_claims.json | 11 |
| expected_decisions.json | 11 |

These are synthetic training records, not the original assignment files.

## Features

- Relational database schema with primary and foreign keys
- Normalized policy exclusions and claim documents
- ISO-formatted dates
- Parameterized SQL inserts
- Idempotent data loading
- Separate evaluation database to prevent answer-key leakage
- Automated database validation

## Database Structure

### claims.db

- customers
- policies
- claim_history
- test_claims
- policy_exclusions
- claim_documents

### answer_key.db

- evaluation_claim_ids
- expected_decisions

The evaluation database is isolated from the runtime claims database.

## Execution

Python 3 is required. No external dependencies are needed.

Generate the fictional dataset:

    python generate_data.py

Load the claims database:

    python load_claims.py

Load the evaluation database:

    python load_evaluation.py

Validate database correctness:

    python validate_database.py

## Validation

- Expected data row counts
- Foreign key integrity
- SQLite database integrity
- Exclusion filtering
- Policy date comparisons
- Answer-key isolation
- Repeatable data loading

Expected outcome: 13/13 automated validation checks passed.

## Future Enhancements

- Integrate an LLM-based claims adjudication agent.
- Retrieve policy and claim evidence using SQL tools.
- Implement decision-support rules.
- Evaluate proposed decisions against the answer key.
- Add human review and audit logging.
