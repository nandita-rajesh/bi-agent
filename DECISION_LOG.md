# Decision Log

## 1. Key Assumptions

- Monday.com is treated as the source of truth for current business data.
- Deals and Work Orders are maintained as separate Monday.com boards.
- Missing values are treated as unknown rather than zero unless the source data explicitly indicates zero.
- The agent should communicate important data-quality limitations to the user.
- Founder-level questions should receive concise business insights rather than raw database records.

## 2. Architecture Decision

I chose Python with FastAPI because it allowed rapid development of a lightweight API-based prototype within the assignment time limit.

The application retrieves data dynamically from Monday.com's GraphQL API. The retrieved data is cleaned and provided to an LLM for natural-language analysis. A simple HTML/JavaScript interface provides the conversational experience.

## 3. Trade-offs

The priority was a working end-to-end workflow rather than a highly complex agent architecture.

The prototype does not implement advanced caching, a vector database, a complex multi-agent framework, or a sophisticated analytics engine. These were intentionally avoided because they would increase implementation complexity without being necessary for demonstrating the core business intelligence workflow.

The application currently sends retrieved board data to the LLM for analysis. A production implementation would perform more deterministic calculations in the backend before using the LLM for interpretation.

## 4. Data Resilience

The source data contains missing and inconsistent fields. The application therefore avoids assuming that missing values represent zero and instructs the AI to mention incomplete information.

API failures are also handled gracefully so users receive a meaningful error message rather than an application crash.

## 5. Leadership Updates Interpretation

I interpreted "help prepare data for leadership updates" as generating concise executive-level summaries.

A leadership update should highlight:

- Important business metrics
- Pipeline and operational trends
- Significant deals or projects
- Risks and areas requiring attention
- Data-quality limitations

## 6. What I Would Improve With More Time

- Add deterministic backend calculations for financial and operational metrics.
- Normalize dates, currencies, statuses and sector names systematically.
- Filter the data before sending it to the LLM based on the user's question.
- Add conversation history and follow-up questions.
- Improve Markdown rendering in the frontend.
- Add authentication for application users.
- Add automated leadership-report generation.
- Add automated tests and monitoring.

## 7. AI Tools Used

AI tools were used during development for code generation, debugging, API integration guidance, architecture decisions and documentation.

The generated implementation was tested manually against the live Monday.com data and the deployed application.