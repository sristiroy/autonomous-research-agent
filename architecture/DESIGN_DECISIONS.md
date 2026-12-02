
# Design Decisions, Limitations and Future Improvements

## 1. Design Decisions

The Autonomous Research Agent is implemented in Python using a modular architecture. Google Gemini is used for planning, source selection and research synthesis. Python executes the tools.

The system uses three tools:

- DuckDuckGo Search to discover relevant webpages.
- Requests and BeautifulSoup to retrieve and extract webpage content.
- A safe calculator using Python AST parsing for arithmetic operations.

The planner produces a visible execution plan before tool execution. Search results are used to select actual source URLs. The executor records tool results, errors and retry attempts.

## 2. Limitations

- Search results depend on the external search provider.
- Some websites block automated webpage requests.
- Dynamically loaded content may not be extracted.
- Gemini-generated plans and summaries can contain inaccuracies.
- The current system has limited memory and does not maintain long-term research context.

## 3. Future Improvements

- Add more research and data-analysis tools.
- Implement dynamic replanning after failed tool calls.
- Add source credibility and factual consistency checks.
- Introduce persistent memory for multi-step research tasks.
- Add a user interface and support for PDF research documents.
