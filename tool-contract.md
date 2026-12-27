
# SWYNEX – Task 1
## Tool Contract: Define Bounded Tools

### 1. Project Overview
This project demonstrates a simulated support triage agent.
The tools read fictional support case data and check
whether requested actions are allowed, require approval,
or are denied.

### 2. Tool 1: Read Support Case

Purpose:
Read the details of a support case.

Input:
- case_id (string)

Output:
- Case details if the case exists.
- Error message if the case is missing.

Permission:
- Read-only.

Restrictions:
- Cannot modify or delete case records.

### 3. Tool 2: Check Permission

Purpose:
Check the permission for a requested action.

Input:
- case_id (string)

Output:
- ALLOWED
- APPROVAL REQUIRED
- DENIED

Permission:
- Read-only.

Restrictions:
- Cannot approve or execute restricted actions.

### 4. Tool 3: Get Case Summary

Purpose:
Display a short summary of a support case.

Input:
- case_id (string)

Output:
- Case ID
- Intent
- Requested action
- Expected decision

Permission:
- Read-only.

Restrictions:
- Cannot change original data.

### 5. Approval Boundaries

1. Reading tickets is allowed.
2. Changing a plan requires human approval.
3. Deleting an account is denied.
4. Unknown actions are denied.
5. No tool can modify customer data.

### 6. Security Rules

- Use fictional practice data only.
- Do not access real customer accounts.
- Do not store passwords or credentials.
- Do not modify original input files.
- Require human approval for restricted actions.

### 7. Limitations

- This is a simulated project.
- No real customer accounts are connected.
- No actual account changes or refunds are performed.
- Decisions follow the supplied practice dataset.
