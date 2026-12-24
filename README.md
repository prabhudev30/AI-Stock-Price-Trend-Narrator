# My AI Portfolio

**Name:** Prabhudev B
**Course:** T.I.M.E. Generative AI Module (Campus Training, T.I.M.E. Chennai)
**Batch / Year:** 2026
**College:** Sathyabama Institute of Science and Technology, Chennai
**GitHub:** https://github.com/prabhudev30

## About me
I am Prabhudev B, a student at Sathyabama Institute of Science and Technology. In this Generative AI course I learned to direct AI tools with clear prompts, verify their output, and build a working AI mini-project instead of only chatting with a chatbot.

## Skills I learned
- Prompt engineering: role, task, context, constraints, output format
- Checking AI output for hallucination, wrong format and unsafe advice
- AI-assisted coding and debugging with my own tests
- Python, Streamlit and Pandas for a live data app
- Data analysis: moving averages, daily returns and volatility
- CSV validation, Git/GitHub and Streamlit Community Cloud deployment
- Keeping API keys secret in environment variables / Streamlit secrets

## My work
| Day | Folder | What is inside |
|-----|--------|----------------|
| 1 | [day1](day1/) | Hallucination log, tool comparison |
| 2 | [1-prompt-templates](1-prompt-templates/) | 5 best prompts, before and after, score sheet |
| 3-4 | [2-ai-coding](2-ai-coding/) | Code the AI wrote, a bug I found and fixed |
| 4 | [3-productivity](3-productivity/) | Summary, email, slide outline |
| 5 | [4-mini-project](4-mini-project/) | Individual mini-project AI-48 and my role |
| 5 | [5-reflection.md](5-reflection.md) | What AI did well, where it failed, what I will do differently |

Lab input used in Day 2: [lab-inputs/sample-emails.md](lab-inputs/sample-emails.md)

---

# AI-48 — Stock Price Trend Narrator (individual mini-project)

A historical stock-market analysis and AI explanation application built with Python, Streamlit, Pandas and Groq. The app code lives in [`Mini Project/`](Mini%20Project/) — see [4-mini-project](4-mini-project/) for my role and how it works.

## Live application
[Launch AI-48 — Stock Price Trend Narrator](https://ai-stock-price-trend-narrator-hs7hnht6c5oriuyyegwpbb.streamlit.app/)

## Testing
T.I.M.E. Chennai re-check on 24 Dec 2026: app opens with no errors, its own tests **39 passed, 0 failed**, and the live AI explanation works. Earlier local recorded result: 24 passed. See [`Mini Project/test-log.md`](Mini%20Project/test-log.md).

## Security
Never commit `.env` files, API keys or `secrets.toml`. Configure Groq credentials privately using environment variables or Streamlit Community Cloud Secrets.

## Disclaimer
For educational purposes only. Historical data does not predict future performance. This application does not provide investment advice.
