# AI-48 — Stock Price Trend Narrator

An AI-powered application that analyses historical stock price data and generates understandable trend summaries. Built with Python, Streamlit, Pandas, Plotly and the Groq API. (T.I.M.E. Generative AI mini-project AI-48, by Prabhudev B.)

Portfolio: [AI-Portfolio](https://github.com/prabhudev30/AI-Portfolio) — this repo contains only the mini-project.

## Live application

[Launch AI-48 — Stock Price Trend Narrator](https://ai-stock-price-trend-narrator-hs7hnht6c5oriuyyegwpbb.streamlit.app/)

## What it does

- Explore global historical stock data, or upload your own CSV (validated)
- Charts, historical statistics, moving averages, daily returns and volatility — calculated by Python/Pandas
- AI-powered narration of the historical trend in simple words, restricted to the calculated data
- Two-symbol comparison and financial-term explanations
- Educational only: no future prediction, no investment advice

## How to run

App code lives in [`Mini Project/`](Mini%20Project/). See [`Mini Project/README.md`](Mini%20Project/README.md) for full setup. In short:

1. Install dependencies: `pip install -r requirements.txt`
2. Set your Groq API key in environment variables or Streamlit secrets (never commit it)
3. Run the Streamlit app from the `Mini Project/` folder

## Testing

T.I.M.E. Chennai re-check, 24 Dec 2026: app opens with no errors, its own tests **39 passed, 0 failed**, and the live AI explanation works. See [`Mini Project/test-log.md`](Mini%20Project/test-log.md).

## Security

Never commit `.env` files, API keys or `secrets.toml`. Configure Groq credentials privately using environment variables or Streamlit Community Cloud Secrets.

## Disclaimer

For educational purposes only. Historical data does not predict future performance. This application does not provide investment advice.
