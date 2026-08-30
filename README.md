# Business Intelligence Agent

A conversational Business Intelligence agent that connects to Monday.com and provides founder-level insights from Deals and Work Orders data.

## Live Application

https://bi-agent-m6h6.onrender.com

## GitHub Repository

https://github.com/nandita-rajesh/bi-agent

## Features

- Reads live data from Monday.com
- Supports Deals and Work Orders boards
- Natural-language business questions
- Executive-level summaries and insights
- Handles missing data and incomplete records
- Provides data-quality caveats
- Graceful handling of API/service failures
- Simple web-based conversational interface

## Architecture

User
↓
Web Interface
↓
FastAPI Backend
↓
Monday.com GraphQL API
↓
Data Cleaning
↓
Gemini API
↓
Business Insight
↓
User

## Technology Stack

- Python
- FastAPI
- Monday.com GraphQL API
- Google Gemini API
- Pandas/data processing
- HTML/CSS/JavaScript
- Render

## Data Sources

The application reads two Monday.com boards:

1. Deals
2. Work Orders

The application does not hardcode the provided CSV/XLSX data. Data is retrieved dynamically from Monday.com.

## Data Resilience

The agent is designed to handle:

- Missing values
- Incomplete records
- Inconsistent data
- Missing deal values
- Missing work-order fields
- API failures

When information is unavailable, the agent communicates the limitation rather than inventing values.

## Example Questions

- How is our pipeline looking?
- What are our biggest deals?
- Which work orders are currently at risk or on hold?
- What data quality issues should leadership know about?

## Leadership Updates

The optional leadership-update requirement was interpreted as producing concise, executive-friendly summaries containing:

- Key metrics
- Important trends
- Risks
- Missing or unreliable data
- Areas requiring attention

## Assumptions and Trade-offs

The project prioritizes a working end-to-end prototype within the assignment time limit.

Rather than implementing a complex agent framework, the system uses a simple FastAPI service with live Monday.com retrieval and an LLM reasoning layer. This keeps the architecture understandable and easy to maintain.

## AI Tools Used

AI assistance was used during development for:

- Code generation
- Debugging
- API integration guidance
- Architecture decisions
- Documentation

All implementation decisions were reviewed and tested during development.

## Limitations

- The prototype currently sends retrieved board data to the LLM for analysis.
- Advanced caching and query optimization were not implemented due to the assignment time constraint.
- Business metrics are dependent on the quality and completeness of the Monday.com data.
- Authentication is currently handled through environment variables.

## Future Improvements

With additional development time, the system could include:

- More structured analytical calculations before LLM processing
- Better date and currency normalization
- Query-specific data filtering
- Conversation history
- More advanced data-quality reporting
- Authentication for application users
- Automated leadership-report generation