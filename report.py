
import json
from pathlib import Path
from datetime import datetime


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def format_json(data):
    """Convert Python data into readable JSON."""
    return json.dumps(data, indent=4, ensure_ascii=False)


def get_execution_status(result):
    """Return a readable execution status."""
    if result.get("success"):
        return "SUCCESS"
    return "FAILED"


# --------------------------------------------------
# MARKDOWN REPORT GENERATION
# --------------------------------------------------

def generate_markdown_report(agent_output):

    goal = agent_output.get("goal", "Not provided")
    plan = agent_output.get("plan", {})
    results = agent_output.get("execution_results", [])
    summary = agent_output.get("summary", {})
    research_summary = agent_output.get(
        "research_summary",
        "No research summary was generated."
    )

    selected_urls = agent_output.get("selected_urls", [])

    lines = [
        "# Autonomous Research Agent Report",
        "",
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "---",
        "",
        "## 1. Research Goal",
        "",
        goal,
        "",
        "---",
        "",
        "## 2. Execution Plan",
        ""
    ]

    # Display planning steps.
    for step in plan.get("steps", []):

        lines.extend([
            f"### Step {step.get('step', '?')}: {step.get('tool', 'Unknown tool')}",
            "",
            f"**Reason:** {step.get('reason', 'Not provided')}",
            "",
            "**Input:**",
            "",
            "```json",
            format_json(step.get("input", {})),
            "```",
            ""
        ])

    # Display selected source URLs.
    lines.extend([
        "---",
        "",
        "## 3. Selected Research Sources",
        ""
    ])

    if selected_urls:
        for url in selected_urls:
            lines.append(f"- {url}")
    else:
        lines.append("No source URLs were selected.")

    lines.extend([
        "",
        "---",
        "",
        "## 4. Execution Results",
        ""
    ])

    # Display individual tool execution results.
    for index, item in enumerate(results, start=1):

        tool_name = item.get("tool", "Unknown tool")
        status = get_execution_status(item)
        original_input = item.get("input", {})
        tool_result = item.get("result", {})

        lines.extend([
            f"### Result {index}: {tool_name}",
            "",
            f"**Status:** {status}",
            "",
            f"**Recovered after retry:** {item.get('recovered', False)}",
            ""
        ])

        if original_input:
            lines.extend([
                "**Input:**",
                "",
                "```json",
                format_json(original_input),
                "```",
                ""
            ])

        if item.get("success"):

            # Web search results.
            if tool_name == "web_search":

                lines.extend([
                    "**Search query:** "
                    + str(tool_result.get("query", "")),
                    "",
                    "**Search results:**",
                    ""
                ])

                search_results = tool_result.get("results", [])

                if search_results:
                    for source in search_results:

                        title = source.get("title", "Untitled")
                        url = source.get("url", "")
                        snippet = source.get("snippet", "")

                        lines.extend([
                            f"- **{title}**",
                            f"  - URL: {url}",
                            f"  - Description: {snippet}",
                            ""
                        ])
                else:
                    lines.append("No search results were returned.")

            # Webpage reading results.
            elif tool_name == "read_webpage":

                lines.extend([
                    "**Page title:** "
                    + str(tool_result.get("title", "Unknown")),
                    "",
                    "**Extracted content:**",
                    "",
                    str(tool_result.get("content", "No content extracted")),
                    ""
                ])

            # Calculator results.
            elif tool_name == "calculator":

                lines.extend([
                    "**Calculation result:**",
                    "",
                    "```text",
                    str(tool_result.get("result", "Not available")),
                    "```",
                    ""
                ])

        else:

            lines.extend([
                "**Error:**",
                "",
                str(item.get("error", "Unknown error")),
                ""
            ])

        # Display attempt history.
        attempts = item.get("attempts", [])

        if attempts:

            lines.extend([
                "**Attempt history:**",
                ""
            ])

            for attempt in attempts:

                attempt_status = (
                    "Success"
                    if attempt.get("success")
                    else "Failed"
                )

                lines.append(
                    f"- Attempt {attempt.get('attempt', '?')}: "
                    f"{attempt_status}"
                )

                if attempt.get("error"):
                    lines.append(
                        f"  - Error: {attempt.get('error')}"
                    )

            lines.append("")

    # Display Gemini-generated research synthesis.
    lines.extend([
        "---",
        "",
        "## 5. Research Findings and Applications",
        "",
        research_summary,
        "",
        "---",
        "",
        "## 6. Execution Summary",
        "",
        f"- Total steps: {summary.get('total_steps', len(results))}",
        f"- Successful steps: {summary.get('successful_steps', 0)}",
        f"- Failed steps: {summary.get('failed_steps', 0)}",
        f"- Recovered steps: {summary.get('recovered_steps', 0)}",
        "",
        "---",
        "",
        "## 7. Limitations",
        "",
        "- Search results depend on external search provider availability.",
        "- Some webpages may block automated requests or return errors.",
        "- Webpage extraction may not capture dynamically loaded content.",
        "- Research findings depend on the quality and relevance of retrieved sources.",
        "- AI-generated summaries should be checked for accuracy.",
        "",
        "---",
        "",
        "## 8. Project Information",
        "",
        "**Project:** Autonomous Research Agent",
        "",
        "**Language:** Python",
        "",
        "**LLM:** Google Gemini API",
        "",
        "**Tools:** DuckDuckGo Search, Webpage Reader, Calculator",
        "",
        "**Output formats:** JSON and Markdown",
        ""
    ])

    return "\n".join(lines)


# --------------------------------------------------
# SAVE JSON AND MARKDOWN REPORTS
# --------------------------------------------------

def save_reports(agent_output):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Add report-generation metadata.
    agent_output["report_metadata"] = {
        "project": "Autonomous Research Agent",
        "generated_at": timestamp,
        "output_directory": str(OUTPUT_DIR)
    }

    # JSON report.
    json_path = OUTPUT_DIR / "report.json"

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(
            agent_output,
            file,
            indent=4,
            ensure_ascii=False
        )

    # Markdown report.
    markdown_path = OUTPUT_DIR / "report.md"

    markdown_content = generate_markdown_report(agent_output)

    with open(markdown_path, "w", encoding="utf-8") as file:
        file.write(markdown_content)

    print("\nREPORTS GENERATED SUCCESSFULLY")

    print("\nJSON REPORT:")
    print(json_path)

    print("\nMARKDOWN REPORT:")
    print(markdown_path)

    return {
        "json": str(json_path),
        "markdown": str(markdown_path)
    }


# --------------------------------------------------
# MAIN
# --------------------------------------------------

if __name__ == "__main__":

    print("=" * 55)
    print("AUTONOMOUS RESEARCH AGENT - REPORT MODULE")
    print("=" * 55)

    print("\nOutput directory:")
    print(OUTPUT_DIR)

    print("\nThis module generates reports when called by agent.py.")
    print("Run 'python agent.py' to generate a new research report.")
