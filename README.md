
# SWYNEX – Define Bounded Tools

## 1. Project Overview
This project demonstrates a simulated support triage agent.
It uses Python to read support cases and check permission
boundaries for requested actions.

## 2. Objective
To define read-only tools and approval boundaries
for a simulated support system.

## 3. Technologies Used
- Python 3.13
- Pandas
- CSV
- JSON
- Visual Studio Code

## 4. Tools Developed

### Tool 1: Read Support Case
Reads support case details using case_id.

### Tool 2: Check Permission
Checks whether an action is allowed,
requires approval, or is denied.

### Tool 3: Get Case Summary
Returns a short summary of a support case.

## 5. Approval Boundaries
- Reading tickets is allowed.
- Changing plans requires human approval.
- Deleting accounts is denied.
- Unknown decisions are denied.

## 6. Project Structure
- data: Original practice input files.
- src: Python implementation.
- docs: Tool contract.
- outputs: Working output and validation results.

## 7. Validation
Three validation scenarios:
1. Normal input.
2. Missing input.
3. Constraint violation.

All three scenarios were tested against
their expected results.

## 8. How to Run

Install pandas:

py -m pip install pandas

Run the project:

py src/bounded_tools.py

## 9. Limitations
- Uses fictional practice data.
- Does not connect to real customer accounts.
- Does not execute account modifications.
- Decisions follow the supplied practice dataset.

## 10. Conclusion
The project demonstrates bounded, read-only tools
and approval boundaries for a simulated support
triage agent.



### Dataset Validation Results

- Total records tested: 24
- Passed: 24
- Failed: 0
- Validation accuracy: 100%

The tool independently evaluates requested actions
and compares its decisions with the expected decisions
provided in the practice dataset.

All 24 records matched the expected decisions.
