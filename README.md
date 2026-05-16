# Financial Researcher

A CrewAI-powered application for comprehensive financial research and analysis of companies.

## Overview

This project uses CrewAI to create a multi-agent system that conducts thorough research on companies and generates detailed financial reports. The system consists of a researcher agent that gathers information and an analyst agent that synthesizes the findings into a professional report.

## Architecture

```mermaid
flowchart TD
    A[User Input<br/>Company & Year] --> B[CrewAI System]
    B --> C[Researcher Agent]
    C --> D[Web Search Tool<br/>SerperDevTool]
    D --> E[Research Task<br/>Gather Company Data]
    E --> F[Analyst Agent]
    F --> G[Analysis Task<br/>Generate Report]
    G --> H[Output<br/>report.md]

    style B fill:#e1f5fe
    style C fill:#f3e5f5
    style F fill:#f3e5f5
    style D fill:#fff3e0
    style H fill:#e8f5e8
```

**Architecture Overview:**

- **User Input**: Company name and year for research
- **CrewAI System**: Orchestrates the multi-agent workflow
- **Researcher Agent**: Uses web search tools to gather comprehensive company data
- **Analyst Agent**: Analyzes research findings and generates professional reports
- **Output**: Structured markdown report saved to `output/report.md`

## Features

- Automated company research using web search tools
- Comprehensive financial analysis and reporting
- Structured output with executive summaries and insights
- Configurable agents and tasks via YAML files

## Prerequisites

- Python 3.10 - 3.13
- OpenAI API access
- Serper.dev API key for web search functionality

## Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd financial_researcher
   ```

2. Create a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -e .
   ```

## Environment Variables

The application requires the following environment variables to be set:

- `MODEL`: The OpenAI model to use (e.g., `gpt-4o-mini`)
- `OPENAI_API_KEY`: Your OpenAI API key
- `SERVER_API_KEY`: Your Serper.dev API key for web search

You can set these in a `.env` file in the project root:

```env
MODEL=gpt-4o-mini
OPENAI_API_KEY=your_openai_api_key_here
SERVER_API_KEY=your_serper_api_key_here
```

## Usage

### Running the Crew

To run the financial researcher with default inputs (Tesla, 2026):

```bash
financial_researcher
```

Or using the Python module:

```bash
python -m financial_researcher.main
```

### Available Commands

The project includes several CLI commands defined in `pyproject.toml`:

- `financial_researcher` or `run_crew` - Run the financial research crew
- `train` - Train the crew (if applicable)
- `replay` - Replay a previous crew execution
- `test` - Run tests
- `run_with_trigger` - Run with specific triggers

### Custom Inputs

You can modify the inputs in [src/financial_researcher/main.py](src/financial_researcher/main.py):

```python
inputs = {
    'company': 'Your Company Name',
    'year': '2024'
}
```

### Output

The analysis report will be saved to `output/report.md`.

## Project Structure

```
financial_researcher/
├── src/financial_researcher/
│   ├── __init__.py
│   ├── crew.py              # Main crew definition
│   ├── main.py              # Entry point
│   ├── config/
│   │   ├── agents.yaml      # Agent configurations
│   │   └── tasks.yaml       # Task configurations
│   └── tools/
│       ├── __init__.py
│       └── custom_tool.py   # Custom tools
├── knowledge/
│   └── user_preference.txt  # User preferences and settings
├── tests/                   # Test files
├── output/                  # Generated reports
├── pyproject.toml           # Project configuration
├── .env                     # Environment variables (not tracked)
├── .gitignore
└── README.md
```

## Configuration

- **Agents**: Modify `config/agents.yaml` to change agent roles, goals, and backstories
- **Tasks**: Update `config/tasks.yaml` to adjust research and analysis tasks
- **Tools**: Add custom tools in the `tools/` directory

## Dependencies

Core dependencies are defined in `pyproject.toml`:

- `crewai[tools]==1.9.3` - CrewAI framework with built-in tools
- `crewai-tools` - Specialized tools including SerperDevTool for web search
- `python-dotenv` - Environment variable loading

### Setup & Development

For development, ensure you have:

- Python 3.10 - 3.13
- Virtual environment activated
- All dependencies installed via `pip install -e .`

## Disclaimer

This tool is for informational purposes only. The generated reports should not be used as the sole basis for investment decisions. Always conduct your own research and consult with financial professionals.
