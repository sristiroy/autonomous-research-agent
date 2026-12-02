# Autonomous Research Agent

An autonomous AI research agent built using Python and Google Gemini. It accepts a natural-language research goal, creates an execution plan, searches the web, reads relevant webpages, handles tool failures, and generates structured research reports.

## 1. Project Overview

The Autonomous Research Agent demonstrates a basic agentic workflow in which an AI model plans tasks and coordinates external tools to achieve a user-defined research goal.

### Key Features

- **Goal Understanding:** Accepts research goals in natural language.
- **Autonomous Planning:** Uses Google Gemini to break a goal into smaller steps.
- **Tool Orchestration:** Uses web search, webpage reading, and calculator tools.
- **Failure Handling:** Records tool attempts and supports retries and alternative webpage URLs.
- **Research Synthesis:** Uses Gemini to summarize information gathered from successful webpages.
- **Structured Reporting:** Generates Markdown and JSON reports.
- **Execution Trace:** Displays the plan, tool execution results, and recovery information.

## 2. Architecture

The system follows this workflow:

1. User submits a research goal.
2. Gemini generates an execution plan.
3. The agent identifies and executes relevant tool operations.
4. Web search retrieves candidate sources.
5. Gemini selects URLs from the retrieved search results.
6. The agent reads selected webpages.
7. Failed operations are recorded and recovery is attempted where configured.
8. Gemini synthesizes the available research findings.
9. The reporting module saves JSON and Markdown reports.

See the `architecture/` directory for the architecture documentation.

## 3. Technology Stack

- Python 3.11
- Google Gemini API (`google-genai`)
- DuckDuckGo Search (`ddgs`)
- Requests
- BeautifulSoup4
- Pydantic
- python-dotenv
- Pytest

## 4. Project Structure

```text
autonomous-research-agent/
│
├── architecture/
│   └── architecture.md
├── logs/
├── outputs/
│   ├── report.json
│   └── report.md
├── samples/
│   ├── recovery_test.md
│   ├── sample_run_1.md
│   ├── sample_run_2.md
│   └── sample_run_3.md
├── test-results/
│
├── agent.py
├── planner.py
├── executor.py
├── tools.py
├── llm.py
├── config.py
├── report.py
│
├── test_executor.py
├── test_llm.py
├── test_recovery.py
├── test_setup.py
├── test_tool.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 5. Setup Instructions

### Prerequisites

- Python 3.11 or later
- Git
- A Google Gemini API key

### Clone the repository

```bash
git clone https://github.com/sristiroy/autonomous-research-agent.git
cd autonomous-research-agent
```

### Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure the API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Keep the `.env` file private. Never commit API keys to GitHub.

## 6. Run the Agent

Start the agent:

```bash
python agent.py
```

Enter a research goal when prompted.

Example:

```text
Research recent applications of artificial intelligence in healthcare.
```

The agent will plan the task, execute its research workflow, synthesize findings, and save the generated reports in the `outputs/` directory.

## 7. Run Tests

Execute the test suite:

```bash
python -m pytest -v
```

The tests cover the Gemini integration, tool execution, and failure-recovery behavior.

## 8. Generated Outputs

After execution, the reporting module generates:

- `outputs/report.md` — Human-readable research report.
- `outputs/report.json` — Structured report data.

Sample execution records and recovery demonstrations are available in `samples/`.

## 9. Failure Handling Demonstration

The project includes a recovery test that deliberately attempts to read an invalid webpage URL and provides a valid alternative URL.

Run:

```bash
python -m pytest -v test_recovery.py
```

This demonstrates how the executor records a failed attempt and attempts recovery using an alternative URL.

## 10. Limitations

- Search results and webpage accessibility depend on external websites and network availability.
- Some websites block automated requests or require authentication.
- PDF and non-HTML webpage extraction is not fully supported.
- Research quality depends on the sources retrieved and the language model's synthesis.
- The agent is a prototype and does not guarantee factual completeness.

## 11. Future Improvements

- Add dynamic replanning based on execution feedback.
- Support PDF and additional document formats.
- Introduce source credibility scoring and improved evidence verification.
- Add persistent memory and task history.
- Implement stronger automated evaluation and monitoring.

## 12. Author

**Sristi Roy**

GitHub: https://github.com/sristiroy

---

*Developed as a take-home assessment project for the Agentic AI Engineer Intern opportunity.*