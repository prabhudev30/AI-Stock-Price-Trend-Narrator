# Stock Price Trend Narrator - T.I.M.E. AI-48

A Streamlit application for historical stock-price analysis using Pandas and Groq.

**For learning only - not investment advice.** No buy, sell or hold recommendations or future price predictions.

## Features
- CSV upload, preview and validation.
- Daily returns, 20-day moving average and historical volatility.
- Historical line chart, statistics and biggest daily moves.
- Groq historical narration, symbol comparison and terminology explanations.
- AI safety filtering and empty-period handling.

## Dataset
`data/stock_prices.csv` contains 600 synthetic observations for ALPHA and BETA across 300 business days.

Required columns: `date,symbol,open,high,low,close,volume`

## Technology
Python 3.12, Streamlit, Pandas, NumPy, Plotly, Groq API and pytest.

## Run on Windows
    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -m streamlit run app.py

Set `GROQ_API_KEY` and `GROQ_MODEL=openai/gpt-oss-120b` in your local `.env` file. Never publish secrets.

## AI workflow
Pandas calculates all numerical statistics. Only compact calculated statistics are sent to Groq. The configured model is `openai/gpt-oss-120b`.

The runtime system prompt is embedded in `src/groq_client.py`. Files in `prompts/` are reference documents and are not loaded by the application.

## Responsible AI
- No trading recommendations or future price predictions.
- AI responses are checked by a conservative lexical safety filter.
- Historical analysis only; learning purposes, not investment advice.
- The safety filter cannot guarantee detection of every unsafe statement.

## Tests
Run:
    .\.venv\Scripts\python.exe -m pytest tests\ -q

Latest recorded result: **24 passed, 0 failed**. See `test-log.md` for details and outstanding checks.

## Deployment
Streamlit Community Cloud deployment is pending verification. No live URL is claimed yet.

## Limitations
Synthetic sample data; sudden price changes are not automatically adjusted or classified as stock splits. AI availability depends on the Groq service.
