# Generative AI Portfolio — Prabhudev B

## About me
- **Name:** Prabhudev B
- **Course:** Generative AI (Campus Training, T.I.M.E. Chennai) — student at Sathyabama Institute of Science and Technology, Chennai
- **GitHub:** https://github.com/prabhudev30

## Skills
- Python, Streamlit, Pandas
- Prompt engineering for LLMs (Groq API)
- AI-assisted coding and debugging
- Data analysis: moving averages, daily returns, volatility
- CSV data validation and cleaning
- Git and GitHub, Streamlit Community Cloud deployment
- Automated testing with pytest

## Portfolio contents
| # | Section | File |
|---|---------|------|
| 1 | README (name, course, skills) | This file |
| 2 | Prompt templates — 5 prompts, before/after, score | [PROMPT_TEMPLATES.md](PROMPT_TEMPLATES.md) |
| 3 | AI coding — code + bug found and fixed | [AI_CODING.md](AI_CODING.md) |
| 4 | Productivity — summary, email, slide outline | [PRODUCTIVITY.md](PRODUCTIVITY.md) |
| 5 | Individual AI mini-project | AI-48 below |
| 6 | Reflection | [REFLECTION.md](REFLECTION.md) |

---

# AI-48 — Stock Price Trend Narrator

A historical stock-market analysis and AI explanation application built with Python, Streamlit, Pandas and Groq.

## Live application

[Launch AI-48 — Stock Price Trend Narrator](https://ai-stock-price-trend-narrator-hs7hnht6c5oriuyyegwpbb.streamlit.app/)

## Features

- Global historical stock data exploration.
- CSV upload and validation.
- Stock-price charts and historical statistics.
- Moving averages, daily returns and volatility.
- AI-powered historical trend narration.
- Two-symbol comparison.
- Financial terminology explanations.
- Educational AI assistant.

## Project structure

The assignment project is located in:

`Mini Project/`

See [`Mini Project/README.md`](Mini%20Project/README.md) for setup and usage instructions.

## Testing

Previously recorded local automated test result: **24 passed, 0 failed**.
T.I.M.E. Chennai re-check on 24 Dec 2026: app opens with no errors; its own tests **39 passed, 0 failed**; live AI explanation works.

See [`Mini Project/test-log.md`](Mini%20Project/test-log.md) for recorded test results and outstanding verification details.

## Security

Never commit `.env` files, API keys or `secrets.toml`. Configure Groq credentials privately using environment variables or Streamlit Community Cloud Secrets.

## Disclaimer

For educational purposes only. Historical data does not predict future performance. This application does not provide investment advice.
