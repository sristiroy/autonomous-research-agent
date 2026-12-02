
import json
from llm import generate_json

PLANNER_SYSTEM_PROMPT = """
You are the planning module of an autonomous research agent.

Convert the user's goal into a sequence of clear, actionable steps.

Available tools:
1. web_search: Search the internet for information.
   Input: {"query": "search query"}

2. read_webpage: Read and extract content from a webpage.
   Input: {"url": "https://example.com"}

3. calculator: Perform basic mathematical calculations.
   Input: {"expression": "25 * 4"}

Rules:
- Break the goal into a maximum of 8 steps.
- Use only the available tools.
- Each step must have a valid tool name and input.
- Include a short reason for each step.
- Do not invent research findings.
- Return valid JSON only.

Required JSON structure:
{
  "goal": "user's goal",
  "steps": [
    {
      "step": 1,
      "tool": "web_search",
      "input": {"query": "example query"},
      "reason": "Why this action is necessary"
    }
  ]
}
"""


def create_plan(goal):
    if not isinstance(goal, str) or not goal.strip():
        raise ValueError("Please provide a valid research goal.")

    prompt = f"""
Create an execution plan for this goal:

{goal}

Return the required JSON structure.
"""

    plan = generate_json(
        prompt,
        system_prompt=PLANNER_SYSTEM_PROMPT
    )

    if not isinstance(plan, dict) or not isinstance(plan.get("steps"), list):
        raise ValueError("Gemini returned an invalid plan.")

    if len(plan["steps"]) > 8:
        raise ValueError("The plan contains more than 8 steps.")

    allowed_tools = {"web_search", "read_webpage", "calculator"}

    for step in plan["steps"]:
        if not isinstance(step, dict):
            raise ValueError("Invalid step in the plan.")

        if step.get("tool") not in allowed_tools:
            raise ValueError(
                f"Unsupported tool: {step.get('tool')}"
            )

        if not isinstance(step.get("input"), dict):
            raise ValueError("Each step must have a dictionary input.")

    return plan


if __name__ == "__main__":
    research_goal = (
        "Research three recent developments in artificial intelligence "
        "and explain their potential applications."
    )

    result = create_plan(research_goal)

    print("\n===== GEMINI GENERATED PLAN =====")
    print(json.dumps(result, indent=4))
