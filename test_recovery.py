
from executor import execute_step


def test_successful_recovery():
    """Test recovery from an invalid URL using a valid fallback URL."""

    step = {
        "step": 1,
        "tool": "read_webpage",
        "reason": "Testing failure recovery with an alternative webpage.",
        "input": {
            "url": "https://this-domain-does-not-exist-12345.example",
            "fallback_urls": [
                "https://example.com"
            ]
        }
    }

    result = execute_step(step)

    print("\n===== RECOVERY TEST RESULT =====")
    print("Success:", result["success"])
    print("Recovered:", result["recovered"])
    print("Attempts:", len(result["attempts"]))

    assert result["success"] is True, "Fallback webpage should load."
    assert result["recovered"] is True, "Agent should report successful recovery."
    assert len(result["attempts"]) >= 2, "Failure and recovery should both be recorded."

    print("\nSUCCESSFUL RECOVERY TEST PASSED!")


if __name__ == "__main__":
    test_successful_recovery()
