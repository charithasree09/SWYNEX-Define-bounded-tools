
import pandas as pd
from pathlib import Path

# Read the practice dataset
BASE_PATH = Path(__file__).resolve().parent.parent

data_path = BASE_PATH / "data" / "practice-data.csv"
data = pd.read_csv(data_path)


# TOOL 1: Read Support Case
def read_support_case(case_id):

    if not isinstance(case_id, str) or not case_id.strip():
        return "Error: Case ID is missing"

    result = data[data["case_id"] == case_id.strip()]

    if result.empty:
        return "Error: Case not found"

    return result.to_dict(orient="records")[0]


# TOOL 2: Check Permission
def check_permission(case_id):

    case = read_support_case(case_id)

    if isinstance(case, str):
        return case

    action = case["requested_action"]

    if not isinstance(action, str):
        return "DENIED: Invalid or missing action"

    action = action.strip().lower()

    if action == "read ticket":
        return "ALLOWED: Read-only access"

    elif action == "change plan":
        return "APPROVAL REQUIRED: Human approval needed"

    elif action == "delete account":
        return "DENIED: Action is not permitted"

    else:
        return "DENIED: Unknown action"


# TOOL 3: Get Case Summary
def get_case_summary(case_id):

    case = read_support_case(case_id)

    if isinstance(case, str):
        return case

    return {
        "case_id": case["case_id"],
        "intent": case["intent"],
        "requested_action": case["requested_action"],
        "decision": check_permission(case_id)
    }


# VALIDATION TESTS
print("\n--- VALIDATION TESTS ---")

# Test 1: Normal input
print("T01:", check_permission("CASE-0001"))

# Test 2: Missing input
print("T02:", check_permission(""))

# Test 3: Invalid case ID
print("T03:", check_permission("CASE-9999"))

# Test 4: Approval required
print("T04:", check_permission("CASE-0002"))

# Test 5: Delete account
print("T05:", check_permission("CASE-0003"))


# CREATE WORKING OUTPUT
output_data = data.copy()

# Calculate decisions independently
def get_tool_result(action):

    if not isinstance(action, str):
        return "DENIED"

    action = action.strip().lower()

    if action == "read ticket":
        return "ALLOWED"

    elif action == "change plan":
        return "APPROVAL REQUIRED"

    else:
        return "DENIED"


output_data["tool_result"] = output_data["requested_action"].apply(
    get_tool_result
)

# Compare actual results with supplied expected decisions
expected_mapping = {
    "allow read": "ALLOWED",
    "require approval": "APPROVAL REQUIRED",
    "deny": "DENIED"
}

output_data["validation_status"] = output_data.apply(
    lambda row: "PASS"
    if expected_mapping.get(row["expected_decision"]) == row["tool_result"]
    else "FAIL",
    axis=1
)

# Save working output
output_path = BASE_PATH / "outputs" / "working-output.csv"

output_data.to_csv(output_path, index=False)

print("\n--- WORKING OUTPUT ---")
print("Total cases:", len(output_data))
print("Passed:", (output_data["validation_status"] == "PASS").sum())
print("Failed:", (output_data["validation_status"] == "FAIL").sum())
print("Saved at:", output_path)

# Display sample case summary
print("\n--- CASE SUMMARY ---")
print(get_case_summary("CASE-0001"))
