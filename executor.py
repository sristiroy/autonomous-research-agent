
import time
from tools import execute_tool

ALLOWED_TOOLS = {
    "web_search",
    "read_webpage",
    "calculator"
}

MAX_RETRIES = 2


def execute_step(step):
    """Execute a tool with failure detection and recovery."""

    tool_name = step.get("tool")
    original_input = step.get("input", {})
    reason = step.get("reason", "No reason provided")

    print("\n" + "=" * 55)
    print(f"EXECUTING STEP {step.get('step', '?')}")
    print(f"Selected tool: {tool_name}")
    print(f"Reason: {reason}")

    if tool_name not in ALLOWED_TOOLS:
        return {
            "success": False,
            "tool": tool_name,
            "error": "Tool is not allowed.",
            "attempts": [],
            "recovered": False
        }

    if not isinstance(original_input, dict):
        return {
            "success": False,
            "tool": tool_name,
            "error": "Tool input must be a dictionary.",
            "attempts": [],
            "recovered": False
        }

    # Preserve the original plan.
    tool_input = original_input.copy()

    # Read optional fallback URLs.
    fallback_urls = original_input.get("fallback_urls", [])

    if not isinstance(fallback_urls, list):
        fallback_urls = []

    # Do not pass fallback URLs to the webpage reader.
    tool_input.pop("fallback_urls", None)

    attempts = []

    # Retry web tools; calculator errors are deterministic.
    max_attempts = (
        MAX_RETRIES + 1
        if tool_name in {"web_search", "read_webpage"}
        else 1
    )

    # Normal execution and retry loop.
    for attempt in range(1, max_attempts + 1):

        print(f"\nAttempt {attempt}/{max_attempts}")
        print("Input:", tool_input)

        try:
            result = execute_tool(tool_name, tool_input)

            if not isinstance(result, dict):
                result = {
                    "success": False,
                    "error": "Tool returned an invalid response."
                }

        except Exception as error:
            result = {
                "success": False,
                "error": str(error)
            }

        attempts.append({
            "attempt": attempt,
            "input": tool_input.copy(),
            "success": result.get("success", False),
            "error": result.get("error")
        })

        if result.get("success") is True:
            print("Tool execution successful!")

            return {
                "success": True,
                "tool": tool_name,
                "input": original_input,
                "result": result,
                "attempts": attempts,
                "recovered": attempt > 1
            }

        print("Tool execution failed:", result.get("error"))

        if attempt == max_attempts:
            break

        print("RECOVERY: Trying another approach...")

        # Modify search query for the next search attempt.
        if tool_name == "web_search":
            query = tool_input.get("query", "")

            if "official sources" not in query.lower():
                tool_input["query"] = query + " official sources"
            else:
                tool_input["query"] = query + " documentation"

        time.sleep(attempt)

    # Alternative URL recovery for webpage reading.
    if tool_name == "read_webpage" and fallback_urls:

        for fallback_url in fallback_urls:

            print("\nRECOVERY: Trying alternative URL:")
            print(fallback_url)

            fallback_input = tool_input.copy()
            fallback_input["url"] = fallback_url

            try:
                fallback_result = execute_tool(
                    "read_webpage",
                    fallback_input
                )

                if not isinstance(fallback_result, dict):
                    fallback_result = {
                        "success": False,
                        "error": "Invalid tool response."
                    }

            except Exception as error:
                fallback_result = {
                    "success": False,
                    "error": str(error)
                }

            attempts.append({
                "attempt": len(attempts) + 1,
                "input": fallback_input.copy(),
                "success": fallback_result.get("success", False),
                "error": fallback_result.get("error"),
                "recovery_strategy": "Alternative URL"
            })

            if fallback_result.get("success") is True:

                print("RECOVERY SUCCESSFUL!")

                return {
                    "success": True,
                    "tool": tool_name,
                    "input": original_input,
                    "result": fallback_result,
                    "attempts": attempts,
                    "recovered": True,
                    "recovery_url": fallback_url
                }

            print(
                "Alternative URL failed:",
                fallback_result.get("error")
            )

    print("All recovery attempts failed.")

    return {
        "success": False,
        "tool": tool_name,
        "input": original_input,
        "error": attempts[-1].get("error") if attempts else "Execution failed.",
        "attempts": attempts,
        "recovered": False
    }


def execute_plan(plan):
    """Execute all steps in the generated plan."""

    steps = plan.get("steps", [])
    execution_results = []

    print("\nSTARTING PLAN EXECUTION")
    print("Total steps:", len(steps))

    for step in steps:
        result = execute_step(step)
        execution_results.append(result)

    successful = sum(
        1 for item in execution_results
        if item.get("success")
    )

    failed = len(execution_results) - successful

    recovered = sum(
        1 for item in execution_results
        if item.get("recovered")
    )

    print("\n===== EXECUTION SUMMARY =====")
    print("Total steps:", len(execution_results))
    print("Successful:", successful)
    print("Failed:", failed)
    print("Recovered:", recovered)

    return execution_results
