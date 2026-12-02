
import json

from planner import create_plan
from executor import execute_step
from report import save_reports
from llm import generate_json, generate_text


def select_real_urls(goal, search_results, limit=3):
    """
    Ask Gemini to select useful webpages from actual search results.
    Only URLs returned by the search tool are accepted.
    """

    prompt = f"""
Research goal:
{goal}

Actual web search results:
{json.dumps(search_results, indent=2)}

Select up to {limit} useful and relevant webpages for this research.

Return only this JSON structure:
{{
    "selected_urls": [
        "exact URL copied from the search results"
    ]
}}

Rules:
- Select URLs only from the supplied search results.
- Never invent or modify a URL.
- Prefer authoritative and relevant sources.
- Return no more than {limit} URLs.
"""

    try:
        selection = generate_json(
            prompt,
            system_prompt=(
                "You are a research assistant. Select relevant sources "
                "strictly from the supplied search results. Return valid JSON."
            )
        )

        allowed_urls = {
            item.get("url")
            for item in search_results
            if item.get("url")
        }

        selected_urls = selection.get("selected_urls", [])

        # Validate every URL against actual search results.
        valid_urls = [
            url for url in selected_urls
            if isinstance(url, str) and url in allowed_urls
        ]

        if valid_urls:
            return valid_urls[:limit]

    except Exception as error:
        print("Gemini URL selection failed:", error)

    # Safe fallback: use actual URLs, never invented ones.
    print("Using fallback: selecting URLs directly from search results.")

    return [
        item["url"]
        for item in search_results
        if item.get("url")
    ][:limit]


def synthesize_research(goal, webpage_results):
    """
    Generate a research summary using successfully extracted webpages.
    """

    evidence = []

    for item in webpage_results:
        if not item.get("success"):
            continue

        result = item.get("result", {})

        evidence.append({
            "url": item.get("input", {}).get("url"),
            "title": result.get("title", "Untitled"),
            "content": result.get("content", "")[:7000]
        })

    if not evidence:
        return (
            "No webpages were successfully retrieved. "
            "A reliable research summary could not be generated."
        )

    prompt = f"""
Research goal:
{goal}

Extracted webpage evidence:
{json.dumps(evidence, indent=2)}

Write a structured research report containing:

1. Three key AI developments, if supported by the evidence.
2. A short explanation of each development.
3. Potential real-world applications.
4. Important limitations or concerns.
5. Source URLs for each relevant finding.

Important rules:
- Use only the supplied webpage evidence.
- Do not invent facts, dates, statistics, or sources.
- If the evidence does not support three developments, say so.
- Clearly distinguish potential applications from proven applications.
- Write in clear language suitable for a technical assessment.
"""

    return generate_text(
        prompt,
        system_prompt=(
            "You are a careful research analyst. "
            "Produce an accurate report grounded in the supplied evidence."
        )
    )


def run_agent(goal):

    print("\n" + "=" * 60)
    print("AUTONOMOUS RESEARCH AGENT")
    print("=" * 60)

    print("\nUSER GOAL:")
    print(goal)

    # PHASE 1: PLANNING
    print("\nPHASE 1: GENERATING PLAN")

    plan = create_plan(goal)

    print("\nVISIBLE PLANNING TRACE:")
    print(json.dumps(plan, indent=4))

    execution_results = []

    # PHASE 2: EXECUTE SEARCH STEPS
    print("\nPHASE 2: EXECUTING WEB SEARCH")

    search_steps = [
        step for step in plan.get("steps", [])
        if step.get("tool") == "web_search"
    ]

    if not search_steps:
        search_steps = [{
            "step": 1,
            "tool": "web_search",
            "input": {
                "query": goal
            },
            "reason": "Find relevant sources for the user's research goal."
        }]

    all_search_results = []

    for step in search_steps:
        result = execute_step(step)
        execution_results.append(result)

        if result.get("success"):
            tool_result = result.get("result", {})
            found = tool_result.get("results", [])
            all_search_results.extend(found)

    # Remove duplicate URLs.
    unique_results = []
    seen_urls = set()

    for item in all_search_results:
        url = item.get("url")

        if url and url not in seen_urls:
            seen_urls.add(url)
            unique_results.append(item)

    print("\nACTUAL SEARCH RESULTS:")
    print(json.dumps(unique_results, indent=4))

    if not unique_results:
        print("\nNo search results were found.")
        research_summary = (
            "Research could not proceed because web search returned "
            "no usable results."
        )
        selected_urls = []

    else:
        # PHASE 3: SELECT REAL URLS
        print("\nPHASE 3: GEMINI SELECTS REAL SOURCE URLS")

        selected_urls = select_real_urls(
            goal,
            unique_results,
            limit=3
        )

        print("\nSELECTED SOURCE URLS:")
        print(json.dumps(selected_urls, indent=4))

        # PHASE 4: READ WEBPAGES
        print("\nPHASE 4: READING SELECTED WEBPAGES")

        webpage_results = []

        for index, url in enumerate(selected_urls, start=1):

            step = {
                "step": index,
                "tool": "read_webpage",
                "input": {
                    "url": url
                },
                "reason": (
                    "Read an actual webpage returned by web search "
                    "to collect research evidence."
                )
            }

            result = execute_step(step)
            webpage_results.append(result)
            execution_results.append(result)

        # PHASE 5: SYNTHESIS
        print("\nPHASE 5: GENERATING RESEARCH SUMMARY")

        try:
            research_summary = synthesize_research(
                goal,
                webpage_results
            )
        except Exception as error:
            research_summary = (
                "Research synthesis failed: " + str(error)
            )

    # PHASE 6: FINAL OUTPUT
    successful = sum(
        1 for item in execution_results
        if item.get("success")
    )

    failed = len(execution_results) - successful

    recovered = sum(
        1 for item in execution_results
        if item.get("recovered")
    )

    output = {
        "goal": goal,
        "plan": plan,
        "selected_urls": selected_urls,
        "execution_results": execution_results,
        "research_summary": research_summary,
        "summary": {
            "total_steps": len(execution_results),
            "successful_steps": successful,
            "failed_steps": failed,
            "recovered_steps": recovered
        }
    }

    # PHASE 7: REPORT GENERATION
    print("\nPHASE 6: GENERATING REPORTS")

    report_paths = save_reports(output)

    print("\nFINAL RESEARCH SUMMARY:")
    print(research_summary)

    print("\nFINAL EXECUTION SUMMARY:")
    print(json.dumps(output["summary"], indent=4))

    print("\nREPORT FILES:")
    print(json.dumps(report_paths, indent=4))

    return output


if __name__ == "__main__":

    goal = input(
        "\nEnter your research goal: "
    ).strip()

    if goal:
        run_agent(goal)
    else:
        print("Please enter a research goal.")
