
from executor import execute_step
import json

test_step = {
    "step": 1,
    "tool": "calculator",
    "input": {
        "expression": "125 * 4 + 50"
    },
    "reason": "Testing the calculator tool."
}

print("Running calculator test...")

result = execute_step(test_step)

print("\n===== COMPLETE EXECUTION RESULT =====")
print(json.dumps(result, indent=4, default=str))

print("\n===== DIAGNOSTIC =====")

if result.get("success") is True:
    print("Calculator execution successful!")
else:
    print("Calculator execution failed.")
    print("Returned error:", result.get("error"))
    print("Tool result:", result.get("result"))
