# Stock Price Trend Narrator — T.I.M.E. AI-48

A Streamlit application for historical stock-price analysis using Python, Pandas and Groq.

**For educational purposes only — not investment advice.** This application does not provide buy, sell or hold recommendations or future price predictions.

## Live Application

[Launch Stock Price Trend Narrator](https://ai-stock-price-trend-narrator-hs7hnht6c5oriuyyegwpbb.streamlit.app/)

Deployed using Streamlit Community Cloud.

## Features

- CSV upload, preview and validation.
- Daily returns, 20-day moving average and historical volatility.
- Historical stock-price charts, statistics and biggest daily moves.
- Groq-powered historical trend narration.
- Two-symbol stock comparison.
- Financial terminology explanations.
- Educational AI assistant.
- AI safety filtering and empty-period handling.

## Dataset

`data/stock_prices.csv` contains 600 synthetic observations for ALPHA and BETA across 300 business days.

Required columns:

`date,symbol,open,high,low,close,volume`

**Note:** The included dataset contains synthetic sample data, not live market prices.

## Technology Stack

- Python 3.12
- Streamlit
- Pandas
- NumPy
- Plotly
- Groq API
- pytest

## Project Structure

```text
Mini Project/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── .streamlit/
├── data/
├── prompts/
├── scripts/
├── src/
├── tests/
├── README.md
└── test-log.md
```

## Run on Windows

### 1. Create a virtual environment

```powershell
py -3.12 -m venv .venv
```

### 2. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Configure Groq

Set your Groq API key using a local `.env` file or an environment variable.

```env
GROQ_API_KEY=your_groq_api_key
```

`GROQ_MODEL` is optional. The application defaults to:

`openai/gpt-oss-120b`

Never publish API keys, `.env` files or Streamlit secrets.

### 4. Run the application

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## AI Workflow

- Pandas calculates the numerical stock statistics.
- Only compact calculated statistics are sent to Groq for historical narration.
- The configured model defaults to `openai/gpt-oss-120b`.
- The runtime system prompt is embedded in `src/groq_client.py`.
- Files in `prompts/` are reference documents and are not loaded directly by the application.

## Responsible AI

- No buy, sell or hold recommendations.
- No future stock-price predictions.
- AI responses are checked using a conservative lexical safety filter.
- Historical analysis is intended for educational purposes.
- The safety filter cannot guarantee detection of every unsafe statement.
- Users should independently verify information and understand the limitations of historical data.

## Tests

Run the automated test suite:

```powershell
.\.venv\Scripts\python.exe -m pytest tests\ -q
```

Latest recorded result: **24 passed, 0 failed**.

See [`test-log.md`](test-log.md) for recorded test results and verification details.

## Deployment

The application is deployed on Streamlit Community Cloud.

- **Repository:** [prabhudev30/AI-Stock-Price-Trend-Narrator](https://github.com/prabhudev30/AI-Stock-Price-Trend-Narrator)
- **Branch:** `main`
- **Entrypoint:** `Mini Project/app.py`
- **Live application:** [Stock Price Trend Narrator](https://ai-stock-price-trend-narrator-hs7hnht6c5oriuyyegwpbb.streamlit.app/)

Deployment startup and an application update were confirmed in Streamlit logs. The exact deployed Git commit has not yet been independently verified.

## Limitations

- The included sample dataset is synthetic.
- Historical analysis does not guarantee future performance.
- Sudden price changes are not automatically adjusted or classified as stock splits.
- AI narration depends on Groq service availability.
- AI-generated explanations may contain inaccuracies and should not be treated as financial advice.

---

**Project:** T.I.M.E. AI-48 — Stock Price Trend Narrator  
**Purpose:** Educational historical stock-market analysis and AI-assisted explanation.
