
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


---

## Week 2 - Tool Development

### Objective

Develop reusable Python tools to retrieve insurance
claims, customer information, policy coverage,
exclusions, claim history and submitted documents
from SQLite.

### Implemented Tools

| Tool | Description |
|---|---|
| get_claim | Retrieves claim details |
| get_customer | Retrieves customer information |
| get_policy | Retrieves insurance policy details |
| get_policy_exclusions | Retrieves policy exclusions |
| get_claim_history | Retrieves previous customer claims |
| get_claim_documents | Retrieves submitted claim documents |

### New Files

- tools.py - Contains reusable database retrieval functions
- tool_definitions.py - Defines function-calling JSON schemas
- test_tools.py - Validates tool functionality

### Execution

```bash
python generate_data.py
python load_claims.py
python test_tools.py
python tool_definitions.py
```

### Test Results

| Test | Result |
|---|---|
| Get Claim | PASSED |
| Get Customer | PASSED |
| Get Policy | PASSED |
| Get Exclusions | PASSED |
| Get Claim History | PASSED |
| Get Documents | PASSED |
| Invalid Claim | PASSED |

- Total tools implemented: 6
- Tests passed: 7/7

### Security and Data Integrity

- Parameterised SQL queries
- Read-only database access for tools
- Normalised relational database structure
- Separate evaluation database
- No access to expected decisions from runtime tools

### Scope

This project uses synthetic insurance data for educational
purposes. The current phase focuses on developing and
testing reusable tools.

LLM integration, automated claim decisions and agent
orchestration are reserved for future development.

## Current Organized Project Commands

```powershell
python ingestion\generate_data.py
python ingestion\load_claims.py
python ingestion\load_evaluation.py
python -m tests.test_tools
python -m tests.validate_database
python tools\tools_definations.py
---

## Updated Project Organization

The project is organized as follows:

```text
data/
ingestion/
tools/
tests/
claims.db
answer_key.db
README.md