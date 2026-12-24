# 4 — Mini-Project: AI-48 Stock Price Trend Narrator — Prabhudev B

**Allotted project:** AI-48 Stock Price Trend Narrator (individual mini-project)
**Live application:** [Launch AI-48](https://ai-stock-price-trend-narrator-hs7hnht6c5oriuyyegwpbb.streamlit.app/)
**App code:** [`../Mini Project/`](../Mini%20Project/) in this same repository (not moved, so deployment keeps working)

## What it does
- Explore global historical stock data, or upload your own CSV (validated)
- Charts, historical statistics, moving averages, daily returns and volatility — calculated by Python/Pandas
- AI-powered narration of the historical trend in simple words, restricted to the calculated data
- Two-symbol comparison and financial-term explanations
- Educational only: no future prediction, no investment advice

## My role
I built the Streamlit app, the Pandas calculations and CSV validation, the restricted AI prompt (Prompt 01), the automated tests, and the Streamlit Community Cloud deployment. AI assisted with code suggestions and explanations; I verified numbers by hand, chose the validation and safety rules, and rejected suggestions that predicted prices.

## How it works
Streamlit UI → Pandas loads/validates price history → Python calculates returns, moving averages and volatility → Groq API explains only those calculated historical results, with a no-prediction/no-advice restriction and disclaimer.

## Testing
T.I.M.E. Chennai re-check, 24 Dec 2026: app opens with no errors, **39 tests passed, 0 failed**, live AI explanation works. Earlier local recorded result: 24 passed. See [`../Mini Project/test-log.md`](../Mini%20Project/test-log.md).

## Run it
See [`../Mini Project/README.md`](../Mini%20Project/README.md) for setup. In short: install `requirements.txt`, set your Groq key in environment variables or Streamlit secrets (never commit it), and run the Streamlit app from `Mini Project/`.
