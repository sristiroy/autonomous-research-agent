
# Autonomous Research Agent — Architecture

## System Workflow

```mermaid
flowchart TD
    A[User submits research goal] --> B[Gemini LLM]
    B --> C[Planner creates execution plan]
    C --> D[Agent orchestrator]
    D --> E[Web Search Tool]
    E --> F[Search results and candidate URLs]
    F --> G[Gemini selects relevant URLs]
    G --> H[Executor]
    H --> I[Webpage Reader Tool]
    I --> J{Page retrieved successfully?}
    J -->|Yes| K[Collect webpage content]
    J -->|No| L[Retry or try fallback URL]
    L --> I
    K --> M[Gemini research synthesis]
    M --> N[Report Generator]
    N --> O[Markdown Report]
    N --> P[JSON Report]
```

## Main Components

1. **User Interface:** Accepts a research goal in natural language.
2. **Planner:** Uses Google Gemini to generate a sequence of research steps.
3. **Agent Orchestrator:** Coordinates planning, search, source selection, execution, and synthesis.
4. **Web Search Tool:** Retrieves candidate webpages using DuckDuckGo search.
5. **URL Selection:** Uses Gemini to select URLs from the actual search results.
6. **Executor:** Executes tools, records attempts, and handles configured retries and fallback URLs.
7. **Webpage Reader:** Retrieves and extracts text from accessible HTML webpages.
8. **Research Synthesis:** Uses Gemini to summarize information from successfully retrieved pages.
9. **Report Generator:** Saves the final research output as Markdown and JSON.

## Failure Recovery

The executor records failed tool attempts and can retry operations or use configured alternative webpage URLs. The recovery test uses an intentionally invalid URL and a valid fallback URL.

## Technologies

- Python 3.11
- Google Gemini API
- DuckDuckGo Search
- Requests and BeautifulSoup
- Pytest
