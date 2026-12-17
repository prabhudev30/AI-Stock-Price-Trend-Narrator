# Stock Price Trend Narrator — T.I.M.E. AI-48

A Streamlit application for historical stock-price analysis using Pandas and Groq.

**For learning only — not investment advice.** No buy, sell or hold recommendations or future price predictions.

## Live Application

[Launch Stock Price Trend Narrator](https://ai-stock-price-trend-narrator-hs7hnht6c5oriuyyegwpbb.streamlit.app/)

Deployed using Streamlit Community Cloud.

## Features

- CSV upload, preview and validation.
- Daily returns, 20-day moving average and historical volatility.
- Historical line chart, statistics and biggest daily moves.
- Groq-powered historical narration, symbol comparison and terminology explanations.
- AI safety filtering and empty-period handling.

## Dataset

`data/stock_prices.csv` contains 600 synthetic observations for ALPHA and BETA across 300 business days.

Required columns: `date,symbol,open,high,low,close,volume`

## Technology

Python 3.12, Streamlit, Pandas, NumPy, Plotly, Groq API and pytest.

## Run on Windows

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Set `GROQ_API_KEY` in your local `.env` file. The model defaults to `openai/gpt-oss-120b` when `GROQ_MODEL` is not configured. Never publish secrets.

## AI Workflow

Pandas calculates all numerical statistics. Only compact calculated statistics are sent to Groq. The configured model defaults to `openai/gpt-oss-120b`.

The runtime system prompt is embedded in `src/groq_client.py`. Files in `prompts/` are reference documents and are not loaded by the application.

## Responsible AI

- No trading recommendations or future price predictions.
- AI responses are checked by a conservative lexical safety filter.
- Historical analysis only; learning purposes, not investment advice.
- The safety filter cannot guarantee detection of every unsafe statement.

## Tests

Run:

```powershell
.\.venv\Scripts\python.exe -m pytest tests\ -q
```

Latest recorded result: **24 passed, 0 failed**. See `test-log.md` for details and outstanding verification checks.

## Deployment

The application is deployed on Streamlit Community Cloud.

Live application:
https://ai-stock-price-trend-narrator-hs7hnht6c5oriuyyegwpbb.streamlit.app/

- Repository: prabhudev30/AI-Stock-Price-Trend-Narrator
- Branch: main
- Entrypoint: Mini Project/app.py

Deployment startup and an application update were confirmed in Streamlit logs. The exact deployed Git commit remains unverified.## Limitations

- Uses synthetic sample data.
- Sudden price changes are not automatically adjusted or classified as stock splits.
- AI availability depends on the Groq service.
