# ResearchMind

ResearchMind is a Python-based multi-agent AI application that researches a topic, gathers recent web information, creates a structured report, and evaluates the report using an automated critic.

The project combines LangChain agents, OpenAI GPT-4o mini, Tavily web search, BeautifulSoup web scraping, and a Streamlit interface.

## Features

- Searches the web for recent, reliable information
- Retrieves titles, URLs, and snippets from Tavily
- Selects and scrapes a relevant web page
- Generates a structured research report
- Reviews the report and provides:
  - A score out of 10
  - Strengths
  - Areas for improvement
  - A one-line verdict
- Displays pipeline progress and raw agent outputs
- Downloads the final report as a Markdown file
- Supports both a Streamlit interface and command-line execution

## Technology Stack

- Python
- LangChain
- OpenAI GPT-4o mini
- Tavily Search
- Requests
- BeautifulSoup
- Streamlit
- python-dotenv
- Rich

## Project Structure

```text
.
├── app.py          # Streamlit application and interactive pipeline
├── agents.py       # LangChain agents, writer chain, and critic chain
├── pipeline.py     # Command-line pipeline
├── tools.py        # Tavily search and web scraping tools
├── requirements.txt
└── .env            # Local API configuration; do not commit secrets
```

## Prerequisites

- Python 3.9 or newer
- An OpenAI API key
- A Tavily API key
- Internet access

## Installation

1. Clone or download the project.

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   pip install streamlit
   ```

4. Create a `.env` file in the project root:

   ```env
   OPENAI_API_KEY=your_openai_api_key
   TAVILY_API_KEY=your_tavily_api_key
   ```

   Never commit real API keys to source control.

## Running the Streamlit Application

From the project directory, run:

```bash
streamlit run app.py
```

Open the URL shown in the terminal, enter a research topic, and start the pipeline.

Example topics:

- LLM agents in 2025
- CRISPR gene editing
- Fusion energy progress

## Running from the Command Line

Run:

```bash
python pipeline.py
```

Enter a research topic when prompted. Search results, scraped content, the final report, and critic feedback are printed to the terminal.

## How the Pipeline Works

1. **Search Agent**
   - Uses Tavily to find up to five relevant web results.
   - Returns result titles, URLs, and snippets.

2. **Reader Agent**
   - Reviews the search results.
   - Selects a relevant URL and scrapes its content.
   - Removes scripts, styles, navigation, and footer elements.

3. **Writer Chain**
   - Combines search results and scraped content.
   - Uses GPT-4o mini to generate an introduction, key findings, conclusion, and sources.

4. **Critic Chain**
   - Evaluates the generated report.
   - Produces a score, strengths, areas for improvement, and a final verdict.

## Configuration

The language model is configured in `agents.py`:

```python
ChatOpenAI(model="gpt-4o-mini", temperature=0)
```

The Tavily client is initialized in `tools.py` using `TAVILY_API_KEY`.

## Limitations

- The application requires valid OpenAI and Tavily API keys.
- Web scraping depends on external websites and internet access.
- JavaScript-heavy or anti-bot websites may not scrape correctly.
- Scraped content is limited to approximately 3,000 characters.
- Search results passed to the reader are currently truncated.
- Generated reports and factual claims should be independently verified.
- The project has no automated test suite or deployment configuration.
- Streamlit is used by `app.py` but is not currently included in `requirements.txt`, so it is installed separately above.

## License

Add a license for the project before publishing or distributing it.
