
from llm import (
    generate_text,
    generate_json,
    test_connection as check_gemini_connection
)


def test_gemini_connection():
    """Test whether Gemini API connection is working."""

    print("\nTEST 1: GEMINI CONNECTION")

    answer = check_gemini_connection()

    assert isinstance(answer, str)
    assert len(answer.strip()) > 0

    print("Gemini connection test passed!")


def test_text_generation():
    """Test Gemini text generation."""

    print("\nTEST 2: TEXT GENERATION")

    answer = generate_text(
        "Explain autonomous AI agents in three sentences."
    )

    print("\nGemini Response:")
    print(answer)

    assert isinstance(answer, str)
    assert len(answer.strip()) > 0

    print("\nText generation test passed!")


def test_json_generation():
    """Test Gemini JSON generation."""

    print("\nTEST 3: JSON GENERATION")

    result = generate_json(
        """
        Return a JSON object with the following structure:

        {
            "project": "Autonomous Research Agent",
            "language": "Python",
            "tools": ["Web Search", "Calculator"]
        }
        """
    )

    print("\nGemini JSON Response:")
    print(result)

    assert isinstance(result, dict)
    assert result["project"] == "Autonomous Research Agent"
    assert result["language"] == "Python"
    assert isinstance(result["tools"], list)

    print("\nJSON generation test passed!")


if __name__ == "__main__":

    test_gemini_connection()

    test_text_generation()

    test_json_generation()

    print("\nALL GEMINI TESTS COMPLETED!")
