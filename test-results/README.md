# Autonomous Research Agent

An LLM-powered research agent built with Python and Google Gemini. It accepts a research goal, creates a visible execution plan, searches the web, selects relevant sources, extracts webpage content, and generates structured research reports.

## Features

- **LLM-based planning:** Uses Google Gemini to break a research goal into steps.
- **Visible planning trace:** Displays the generated plan before executing tools.
- **Web search:** Uses DuckDuckGo to discover relevant webpages.
- **Source selection:** Selects URLs from actual search results rather than relying on predefined URLs.
- **Webpage extraction:** Uses Requests and BeautifulSoup to retrieve webpage content.
- **Safe calculator:** Uses Python AST parsing to support arithmetic operations without using `eval()`.
- **Error handling:** Records tool errors and retry attempts.
- **Report generation:** Produces JSON and Markdown reports.

## Architecture

The project follows a modular architecture:

1. User submits a research goal.
2. Gemini generates an execution plan.
3. The executor runs the planned tools.
4. DuckDuckGo returns search results.
5. Gemini selects source URLs from the returned results.
6. The webpage reader extracts content.
7. Gemini generates a research summary from the extracted evidence.
8. The report module saves JSON and Markdown outputs.

See [Architecture Diagram](architecture/architecture.md).

## Technologies Used

- Python
- Google Gemini API
- DuckDuckGo Search (`ddgs`)
- Requests
- BeautifulSoup
- Python AST
- JSON and Markdown

## Project Structure

```text
autonomous-research-agent/
├── agent.py
├── planner.py
├── executor.py
├── tools.py
├── llm.py
├── report.py
├── config.py
├── requirements.txt
├── README.md
├── DESIGN_DECISIONS.md
├── .gitignore
├── architecture/
│   └── architecture.md
├── outputs/
│   ├── report.json
│   └── report.md
├── logs/
├── test_tools.py
├── test_executor.py
├── test_recovery.py
├── test_llm.py
└── test_setup.py
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/autonomous-research-agent.git
cd autonomous-research-agent
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create a virtual environment

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_supported_gemini_model
```

Use a Gemini model supported by your API account. Never commit your `.env` file or share your API key.

## Run the Agent

Start the application:

```bash
python agent.py
```

Enter a research goal when prompted. For example:

```text
Research recent developments in artificial intelligence and explain their potential applications.
```

The agent displays its planning trace, executes the tools, and generates reports in the `outputs/` directory.

## Run Tests

Run the tests individually:

```bash
python test_tools.py
python test_executor.py
python test_recovery.py
```

The failure-handling test deliberately uses an invalid domain to check error and retry recording. This test does not demonstrate successful recovery.

## Output Files

The agent generates:

- `outputs/report.json` — structured execution details and research results.
- `outputs/report.md` — readable research report.

## Limitations

- Search depends on the availability of the external search provider.
- Some websites may block automated requests.
- Dynamically loaded webpage content may not be extracted.
- LLM-generated plans and summaries may contain inaccuracies.
- The current implementation does not provide persistent long-term memory.
- Retry handling is implemented, but successful recovery and dynamic replanning are not guaranteed.

## Future Improvements

- Add dynamic replanning after tool failures.
- Add source credibility and factual consistency checks.
- Support PDF document extraction.
- Introduce persistent research memory.
- Add more tools and a user interface.

## Security

- Store API credentials in `.env`.
- Keep `.env` and virtual environment folders out of Git.
- Do not publish API keys or other private credentials.
