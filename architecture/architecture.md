
# Autonomous Research Agent — Architecture

```mermaid
flowchart TD
    A[User Research Goal] --> B[Gemini Planner]
    B --> C[Visible Planning Trace]
    C --> D[Agent Executor]

    D --> E[DuckDuckGo Web Search]
    E --> F[Gemini Source Selection]
    F --> G[Webpage Reader]
    G --> H[Research Evidence]
    H --> I[Gemini Research Synthesis]
    I --> J[Report Generator]

    J --> K[JSON Report]
    J --> L[Markdown Report]

    D -.-> M[Retry and Error Handling]
    M -.-> D
```
